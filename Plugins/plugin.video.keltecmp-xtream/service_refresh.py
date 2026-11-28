# -*- coding: utf-8 -*-
"""
service_refresh.py  -  Servico leve do KelTec Media Play

Deixa o add-on "dinamico" sem precisar reabrir menus:

  1. Fechou as CONFIGURACOES do Kodi (OK/voltar) estando no menu principal
     -> atualiza o menu principal na hora (servidor ativo, conta VIP, parental...).
  2. PAROU (ou terminou) uma reproducao e voltou para uma tela dinamica do add-on
     (menu principal, historico, estatisticas, favoritos)
     -> atualiza a tela na hora (contadores, "ultimos vistos", etc.).
  3. PAROU (ou terminou) uma reproducao -> avisa o painel VIP que o usuario voltou a
     "navegando" (idle), sem esperar o proximo heartbeat.

Observacoes:
  * Sobe o proxy nativo KPN (porta 8090) UMA vez, no boot do Kodi, para que nenhum clique
    (play de Xtream/WebTV) precise iniciar ou reiniciar o proxy. O main.py so inicia o proxy
    como fallback, se a porta estiver fechada.
  * So atualiza quando a janela de configuracoes FECHA ou quando a reproducao ACABA
    (nao a cada setSetting do proprio add-on), evitando laco de atualizacoes.
  * Se o add-on atualizou a tela ha instantes (propriedade 'keltec_menu_refreshed' na
    janela Home), nao atualiza de novo.
"""
import os
import sys
import threading
import time

import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

try:                                    # Python 3
    from urllib.parse import urlparse, parse_qs
except ImportError:                     # pragma: no cover
    from urlparse import urlparse, parse_qs

ADDON_ID = 'plugin.video.keltecmp-xtream'
ADDON_URL = 'plugin://plugin.video.keltecmp-xtream/'
POLL_SECONDS = 0.5
PENDING_WINDOW = 120        # segundos para esperar o menu aparecer apos fechar as configuracoes
SKIP_IF_REFRESHED = 3       # nao repete se o add-on ja atualizou ha menos de 3s
PLAY_SETTLE = 0.1           # espera o Kodi sair da tela cheia do video antes de atualizar
PLAY_PENDING_MAX = 20       # desiste se a tela nao assentar em 20s

# -- Modo de visualizacao: Lista nos menus, Poster so em Filmes/Series ------
VIEW_LIST_DEFAULT = 50
VIEW_POSTER_DEFAULT = 500
VIEW_POSTER_CONTENTS = ('movies', 'tvshows')
VIEW_REENFORCE_SECONDS = 3.0    # janela de correcao depois de abrir a pasta
VIEW_APPLY_INTERVAL = 0.60      # intervalo minimo entre reaplicacoes
VIEW_MAX_APPLIES = 4            # limite quando o Kodi nao informa o ID da view atual
_view_watch = {'path': '', 'content': '', 'until': 0.0, 'last': 0.0, 'tries': 0}

# Telas que mudam com a reproducao (historico, contadores, ultimos vistos...)
DYNAMIC_AFTER_PLAY = ('main', 'enter', 'history_menu', 'history', 'stats_dashboard',
                      'favorites_menu')
# Acelerador de navegacao: o que o STOP realmente muda. O menu principal e os favoritos nao
# dependem da reproducao, entao NAO sao recarregados (retorno instantaneo, sem rodar o add-on).
DYNAMIC_AFTER_PLAY_FAST = ('history_menu', 'history', 'stats_dashboard')


def _fast_mode():
    return str(_setting('nav_fast_mode', 'true')).lower() != 'false'


def _force_list_all():
    return str(_setting('force_list_all', 'true')).lower() != 'false' and \
        str(_setting('force_list_view', 'true')).lower() != 'false'


def _setting(name, default=''):
    try:
        return xbmcaddon.Addon(ADDON_ID).getSetting(name) or default
    except Exception:
        return default


def _list_view_id():
    try:
        custom = int(_setting('list_view_id', str(VIEW_LIST_DEFAULT)) or 0)
        if 1 <= custom <= 99999 and custom != VIEW_LIST_DEFAULT:
            return custom
    except Exception:
        pass
    return VIEW_LIST_DEFAULT


def _poster_view_id():
    try:
        custom = int(_setting('poster_view_id', str(VIEW_POSTER_DEFAULT)) or 0)
        if 1 <= custom <= 99999 and custom != VIEW_POSTER_DEFAULT:
            return custom
    except Exception:
        pass
    try:
        if xbmc.getSkinDir() == 'skin.aeon.nox.silvo':
            return 51
    except Exception:
        pass
    return VIEW_POSTER_DEFAULT


def _current_view_id():
    try:
        return int(xbmc.getInfoLabel('Container.ViewMode') or 0)
    except Exception:
        return 0


def _view_apply_needed(want):
    """True quando vale reaplicar o modo desejado.

    Se o Kodi informar o ID atual (Container.ViewMode numerico) e ele ja for o
    desejado, nao reaplica. Se nao der para ler (a maioria das skins devolve um
    nome, nao um numero), reaplica algumas vezes dentro da janela para vencer a
    restauracao do modo salvo por pasta.
    """
    current = _current_view_id()
    if current == want:
        return False
    if current <= 0 and _view_watch['tries'] >= VIEW_MAX_APPLIES:
        return False
    now = time.time()
    if now - _view_watch['last'] < VIEW_APPLY_INTERVAL:
        return False
    _view_watch['last'] = now
    _view_watch['tries'] += 1
    return True


def _enforce_view_mode():
    """Garante o modo de visualizacao ao abrir cada pasta do add-on.

    O Kodi memoriza o modo por pasta e pode restaurar um modo antigo logo
    depois que o plugin termina. Este vigia reaplica o modo correto por alguns
    segundos: Modo Lista em todos os menus e Poster/Grade somente nos
    conteudos de Filmes e Series (content 'movies'/'tvshows').
    """
    path = xbmc.getInfoLabel('Container.FolderPath') or ''
    if not path.startswith(ADDON_URL):
        _view_watch['path'] = ''
        _view_watch['until'] = 0.0
        return
    if xbmc.getCondVisibility('Player.HasMedia'):
        return

    now = time.time()
    content = (xbmc.getInfoLabel('Container.Content') or '').lower()
    try:
        mode = (parse_qs(urlparse(path).query).get('mode') or ['main'])[0] or 'main'
    except Exception:
        mode = 'main'

    if path != _view_watch['path'] or content != _view_watch['content']:
        _view_watch['path'] = path
        _view_watch['content'] = content
        _view_watch['until'] = now + VIEW_REENFORCE_SECONDS
        _view_watch['last'] = 0.0
        _view_watch['tries'] = 0

    if not _view_watch['until'] or now > _view_watch['until']:
        return

    want_poster = (mode not in ('main', 'enter')) and (content in VIEW_POSTER_CONTENTS) \
        and not _force_list_all()
    if want_poster:
        want = _poster_view_id()
    else:
        # Menu principal e todo o resto: SEMPRE lista (se a opcao estiver ligada)
        if str(_setting('force_list_view', 'true')).lower() == 'false':
            return
        want = _list_view_id()

    if _view_apply_needed(want):
        xbmc.executebuiltin('Container.SetViewMode(%d)' % want)


def _container_mode():
    """Modo (?mode=) da lista do add-on exibida agora; None se nao for o add-on."""
    path = xbmc.getInfoLabel('Container.FolderPath') or ''
    if not path.startswith(ADDON_URL):
        return None
    try:
        return (parse_qs(urlparse(path).query).get('mode') or ['main'])[0] or 'main'
    except Exception:
        return 'main'


def _on_main_menu():
    """True se a lista exibida agora e o menu principal do add-on."""
    return _container_mode() in ('main', 'enter')


def _recently_refreshed():
    try:
        last = float(xbmcgui.Window(10000).getProperty('keltec_menu_refreshed') or 0)
        return (time.time() - last) < SKIP_IF_REFRESHED
    except Exception:
        return False


def _report_idle():
    """Avisa o painel VIP: reproducao acabou -> usuario voltou a 'navegando'. Roda em thread."""
    try:
        addon = xbmcaddon.Addon(ADDON_ID)
        path = xbmcvfs.translatePath(addon.getAddonInfo('path'))
        if path not in sys.path:
            sys.path.insert(0, path)
        profile = xbmcvfs.translatePath(addon.getAddonInfo('profile'))
        from lib.session_manager import report_content_standalone
        report_content_standalone(profile, 'idle')
    except Exception as e:
        xbmc.log('[KelTec] service_refresh: idle: %s' % e, xbmc.LOGDEBUG)


def _do_refresh(reason):
    try:
        xbmcgui.Window(10000).setProperty('keltec_menu_refreshed', str(time.time()))
    except Exception:
        pass
    xbmc.log('[KelTec] %s: atualizando tela' % reason, xbmc.LOGINFO)
    xbmc.executebuiltin('Container.Refresh')


class _PlayerWatcher(xbmc.Player):
    """Avisa o laco principal quando uma reproducao termina (stop, fim ou erro).
    Tambem acompanha o progresso para as etiquetas VISTO / EM ANDAMENTO (lib/watch_marks.py)."""
    def __init__(self):
        xbmc.Player.__init__(self)
        self.ended_at = 0.0
        self._mark_on = False
        self._mark_last = (0.0, 0.0)

    # ---- etiquetas de visto / em andamento ----
    def onAVStarted(self):
        threading.Thread(target=self._wm_show, daemon=True, name='KelTecWM').start()
        try:
            from lib import watch_marks as _wm
            if _wm.get_now():
                self._mark_on = True
                self._mark_last = (0.0, 0.0)
                threading.Thread(target=self._mark_poll, daemon=True, name='KelTecMarks').start()
            else:
                self._mark_on = False
        except Exception as e:
            xbmc.log('[KelTec] marks start: %s' % e, xbmc.LOGDEBUG)

    @staticmethod
    def _wm_show():
        # marca d'agua do KelTec (so em videos pedidos pelo add-on; ver lib/watermark.py)
        try:
            from lib import watermark
            watermark.show()
        except Exception as e:
            xbmc.log('[KelTec] marca d\'agua: %s' % e, xbmc.LOGDEBUG)

    @staticmethod
    def _wm_hide():
        try:
            from lib import watermark
            watermark.hide()
        except Exception as e:
            xbmc.log('[KelTec] marca d\'agua (fechar): %s' % e, xbmc.LOGDEBUG)

    def _mark_poll(self):
        mon = xbmc.Monitor()
        while self._mark_on and not mon.abortRequested():
            try:
                if self.isPlayingVideo():
                    t, d = self.getTime(), self.getTotalTime()
                    if d > 0:
                        self._mark_last = (t, d)
            except Exception:
                pass
            if mon.waitForAbort(5):
                break

    def _mark_finish(self, ended):
        if not self._mark_on:
            return
        self._mark_on = False
        try:
            from lib import watch_marks as _wm
            pos, dur = self._mark_last
            _wm.record_from_player(pos, dur, ended=ended)
            _wm.clear_now()
        except Exception as e:
            xbmc.log('[KelTec] marks fim: %s' % e, xbmc.LOGDEBUG)

    def onPlayBackStopped(self):
        self._wm_hide()
        self._mark_finish(False)
        self.ended_at = time.time()

    def onPlayBackEnded(self):
        self._wm_hide()
        self._mark_finish(True)
        self.ended_at = time.time()

    def onPlayBackError(self):
        self._wm_hide()
        self._mark_on = False
        self.ended_at = time.time()


KPN_PORT = 8090


def _port_open(port, timeout=0.2):
    import socket
    try:
        sk = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sk.settimeout(timeout)
        r = sk.connect_ex(('127.0.0.1', port))
        sk.close()
        return r == 0
    except Exception:
        return False


def _start_kpn_proxy():
    """Inicia o proxy nativo (kpn.py) uma unica vez, se a porta ainda estiver livre."""
    try:
        if _port_open(KPN_PORT):
            return
        addon = xbmcaddon.Addon(ADDON_ID)
        path = xbmcvfs.translatePath(addon.getAddonInfo('path'))
        if path not in sys.path:
            sys.path.insert(0, path)
        from kpn import server_run
        threading.Thread(target=server_run, args=(KPN_PORT,), daemon=True,
                         name='KelTecStreamProxy').start()
        xbmc.log('[KelTec] service_refresh: proxy KPN iniciado na porta %d' % KPN_PORT, xbmc.LOGINFO)
    except Exception as e:
        xbmc.log('[KelTec] service_refresh: proxy KPN: %s' % e, xbmc.LOGWARNING)


def _precompile_background():
    """Gera os .pyc do add-on em segundo plano logo apos o boot.

    Sem isso, o PRIMEIRO clique no add-on compila todos os modulos (lento em TV Box).
    Roda com prioridade baixa, uma vez por versao, e nunca atrapalha a reproducao.
    """
    def _work():
        try:
            # TV Box fraca (perfil ECONOMICO/NORMAL): NAO pre-compila. O Kodi ja grava o .pyc de cada
            # modulo na 1a importacao; compilar o add-on inteiro (47 mil linhas) no boot prendia CPU
            # e o GIL e travava os primeiros cliques por minutos.
            try:
                from lib import accel_engine as _ae
                if _ae.current_tier() != 'turbo':
                    return
            except Exception:
                return
            xbmc.Monitor().waitForAbort(90)          # so depois que o Kodi assentou
            import compileall
            path = xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('path'))
            ver = xbmcaddon.Addon(ADDON_ID).getAddonInfo('version')
            prof = xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('profile'))
            stamp = os.path.join(prof, 'precompiled.stamp')
            try:
                if open(stamp).read().strip() == ver:
                    return
            except Exception:
                pass
            try:
                os.nice(10)
            except Exception:
                pass
            compileall.compile_dir(path, quiet=2, maxlevels=4, workers=1)
            if not os.path.isdir(prof):
                os.makedirs(prof)
            with open(stamp, 'w') as f:
                f.write(ver)
        except Exception as e:
            xbmc.log('[KelTec] precompile: %s' % e, xbmc.LOGDEBUG)
    t = threading.Thread(target=_work, name='KelTecPrecompile')
    t.daemon = True
    t.start()


class _GuardMonitor(xbmc.Monitor):
    """Monitor que vigia as configuracoes: se o controle parental for alterado SEM o PIN
    (ex.: pelo dialogo de configuracoes do Kodi), a mudanca e desfeita na hora."""

    def onSettingsChanged(self):
        try:
            from lib import parental_guard
            parental_guard.enforce()
        except Exception as e:
            xbmc.log('[KelTec] parental_guard: %s' % e, xbmc.LOGDEBUG)


def run():
    _start_kpn_proxy()
    _precompile_background()

    # -- Acelerador: pre-aquecimento em segundo plano ----------------------
    # Desligado por padrao: o Kodi nao baixa/atualiza nada sozinho ao iniciar. O aquecimento
    # acontece quando o usuario abre a skin do add-on. (Opcional: ibo_prewarm_boot = true)
    try:
        if xbmcaddon.Addon(ADDON_ID).getSetting('ibo_prewarm_boot') == 'true':
            _addon_path = xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('path'))
            if _addon_path not in sys.path:
                sys.path.insert(0, _addon_path)
            from lib import accelerator
            accelerator.start_prewarm(delay=12.0)
    except Exception as _acc_e:
        xbmc.log('[KelTec] service_refresh: prewarm: %s' % _acc_e, xbmc.LOGDEBUG)

    # -- Trava do controle parental: adota o estado atual como autorizado (1a vez) ---
    try:
        from lib import parental_guard
        parental_guard.ensure_baseline()
    except Exception as _pg_e:
        xbmc.log('[KelTec] service_refresh: parental_guard: %s' % _pg_e, xbmc.LOGDEBUG)

    # -- Toasts no estilo da skin IBO Pro (este servico e quem desenha os avisos) ---
    try:
        from lib import ibo_dialogs
        threading.Thread(target=ibo_dialogs.toast_host_loop, args=(xbmc.Monitor(),),
                         name='IboToastHost', daemon=True).start()
    except Exception as _toast_e:
        xbmc.log('[KelTec] service_refresh: toast host: %s' % _toast_e, xbmc.LOGWARNING)

    # -- TMDB da Web Novelas: a busca roda AQUI (processo vivo), nao no processo da lista -----
    _addon_path_w9 = xbmcvfs.translatePath(xbmcaddon.Addon(ADDON_ID).getAddonInfo('path'))

    def _tmdb_host():
        try:
            mon = xbmc.Monitor()
            if mon.waitForAbort(4.0):
                return
            if _addon_path_w9 not in sys.path:
                sys.path.insert(0, _addon_path_w9)
            from lib import webtv9
            webtv9.tmdb_service_loop(mon)
        except Exception as _w9_e:
            xbmc.log('[KelTec] service_refresh: webtv9 tmdb: %s' % _w9_e, xbmc.LOGWARNING)
    threading.Thread(target=_tmdb_host, name='WebTV9TmdbHost', daemon=True).start()

    monitor = _GuardMonitor()
    player = _PlayerWatcher()
    settings_was_open = False
    pending_until = 0.0

    while not monitor.abortRequested():
        if monitor.waitForAbort(POLL_SECONDS):
            break
        try:
            # ---------- reproducao terminou: atualiza telas dinamicas ----------
            if player.ended_at:
                elapsed = time.time() - player.ended_at
                if xbmc.getCondVisibility('Player.HasMedia'):
                    player.ended_at = 0.0           # ja comecou outra (ex.: proximo episodio)
                elif elapsed > PLAY_PENDING_MAX:
                    player.ended_at = 0.0
                elif elapsed >= PLAY_SETTLE and \
                        not xbmc.getCondVisibility('Window.IsActive(fullscreenvideo)'):
                    player.ended_at = 0.0
                    threading.Thread(target=_report_idle, daemon=True).start()
                    _dyn = DYNAMIC_AFTER_PLAY_FAST if _fast_mode() else DYNAMIC_AFTER_PLAY
                    if _container_mode() in _dyn and not _recently_refreshed():
                        _do_refresh('Reproducao encerrada')

            # ---------- configuracoes fechadas: atualiza o menu principal ----------
            settings_open = xbmc.getCondVisibility('Window.IsVisible(addonsettings)')
            if settings_open:
                settings_was_open = True
                continue

            if settings_was_open:               # acabou de fechar as configuracoes
                settings_was_open = False
                pending_until = time.time() + PENDING_WINDOW

            if pending_until:
                if time.time() > pending_until:
                    pending_until = 0.0
                    continue
                # configuracoes abertas a partir da ficha do add-on: espera a ficha fechar
                if xbmc.getCondVisibility('Window.IsVisible(addoninformation)'):
                    continue
                pending_until = 0.0
                if _on_main_menu() and not _recently_refreshed():
                    _do_refresh('Configuracoes fechadas')

            # ---------- modo de visualizacao (Lista x Poster) ----------
            _enforce_view_mode()
        except Exception as e:
            xbmc.log('[KelTec] service_refresh: %s' % e, xbmc.LOGDEBUG)


if __name__ == '__main__':
    run()
