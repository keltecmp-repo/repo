# -*- coding: utf-8 -*-
"""
watermark.py - Marca d'agua do KelTec Media Play nos videos do add-on

Um icone discreto (sem o nome), semitransparente, no canto inferior direito da tela cheia.

Como funciona
  * mark_playback()  -> chamado pelo add-on (rotas de reproducao e skin) logo antes de tocar algo:
                        grava na janela Home do Kodi o instante do pedido (\"este video e do KelTec\").
  * show() / hide()  -> chamados pelo SERVICO (service_refresh.py) quando o player inicia / termina.
                        So mostra se o pedido e recente: videos de outras fontes do Kodi ficam sem marca.
  * A marca e um CONTROLE DE IMAGEM (ControlImage) adicionado a janela de video em tela cheia do
    proprio Kodi (id 12005) e removido quando o video termina.

CORRECAO DO TRAVAMENTO (4.3.7)
  A versao anterior abria a marca como uma JANELA de dialogo (WindowXMLDialog.show()). No Kodi todo
  dialogo Python entra na pilha de dialogos como "modal": enquanto aberto, ele recebe (e engole)
  as teclas/toques destinados ao video, e a navegacao ficava sem resposta ate parar o video
  (quando a janela fechava). Agora nao existe janela nenhuma: um controle de imagem nao e
  focavel e nunca participa do roteamento de teclas. Os menus do player (OSD, barra de busca) sao
  dialogos desenhados POR CIMA da janela de video, entao cobrem a marca naturalmente.

  * Proximo episodio em sequencia (fim e inicio em poucos segundos) tambem recebe a marca.
Desligavel em Configuracoes (wm_enabled). Qualquer falha e engolida: o video nunca e afetado.
"""
import os
import threading
import time

import xbmc
import xbmcaddon
import xbmcgui

ADDON_ID = 'plugin.video.keltecmp-xtream'
PROP = 'keltec.wm.t'
MARK_TTL = 180.0        # s: pedido de reproducao recente (abrir o link pode demorar)
REPLAY_GAP = 10.0       # s: fim de um video + inicio de outro dentro deste tempo = sequencia (proximo episodio)

WINDOW_FULLSCREEN_VIDEO = 12005
# Posicao/tamanho da marca numa tela de 1920x1080 (convertidos para a resolucao da skin ativa)
_BASE_W, _BASE_H = 1920.0, 1080.0
_BOX = (1756, 950, 116, 82)             # left, top, width, height
_TEXTURE = ('resources', 'skins', 'Default', 'media', 'keltec_wm.png')
_ALPHA = '0x5CFFFFFF'                   # ~36% de opacidade
_VISIBLE = ('!Window.IsVisible(videoosd) + !Window.IsVisible(seekbar) + '
            '!Window.IsVisible(playerprocessinfo)')

_LOCK = threading.RLock()
_S = {'win': None, 'img': None, 'last_end': 0.0}


def _log(msg, level=None):
    try:
        xbmc.log('[KelTec-WM] %s' % msg, level if level is not None else xbmc.LOGDEBUG)
    except Exception:  # noqa: BLE001
        pass


def mark_playback():
    """O add-on vai tocar um video: avisa o servico (qualquer processo/interpretador)."""
    try:
        xbmcgui.Window(10000).setProperty(PROP, str(time.time()))
    except Exception:  # noqa: BLE001
        pass


def enabled():
    try:
        return str(xbmcaddon.Addon(ADDON_ID).getSetting('wm_enabled') or 'true').strip().lower() \
            not in ('false', '0', 'off', 'no')
    except Exception:  # noqa: BLE001
        return True


def _wanted():
    now = time.time()
    try:
        t = float(xbmcgui.Window(10000).getProperty(PROP) or 0)
    except (TypeError, ValueError):
        t = 0.0
    return (now - t) < MARK_TTL or (now - _S['last_end']) < REPLAY_GAP


def _skin_res():
    """Resolucao de coordenadas da skin ativa (os controles Python usam essa escala)."""
    try:
        import xml.etree.ElementTree as ET
        import xbmcvfs
        root = ET.parse(xbmcvfs.translatePath('special://skin/addon.xml')).getroot()
        first = None
        for r in root.iter('res'):
            size = (int(r.get('width')), int(r.get('height')))
            if str(r.get('default', '')).lower() == 'true':
                return size
            if first is None:
                first = size
        if first:
            return first
    except Exception:  # noqa: BLE001
        pass
    return 1920, 1080


def _texture():
    path = xbmcaddon.Addon(ADDON_ID).getAddonInfo('path')
    return os.path.join(path, *_TEXTURE)


def show():
    """Mostra a marca d'agua (chamar de thread de fundo). So se o video foi pedido pelo add-on."""
    try:
        if not enabled() or not _wanted():
            return
        with _LOCK:
            if _S['img'] is not None:
                return
            sw, sh = _skin_res()
            kx, ky = sw / _BASE_W, sh / _BASE_H
            left, top, width, height = _BOX
            win = xbmcgui.Window(WINDOW_FULLSCREEN_VIDEO)
            img = xbmcgui.ControlImage(int(round(left * kx)), int(round(top * ky)),
                                       max(1, int(round(width * kx))), max(1, int(round(height * ky))),
                                       _texture(), 2)          # 2 = reduzir mantendo proporcao
            win.addControl(img)
            _S['win'], _S['img'] = win, img
            # Ajustes opcionais: se algum falhar a marca continua aparecendo normalmente.
            try:
                img.setColorDiffuse(_ALPHA)
            except Exception as exc:  # noqa: BLE001
                _log('opacidade: %s' % exc)
            try:
                img.setVisibleCondition(_VISIBLE, False)
            except Exception as exc:  # noqa: BLE001
                _log('condicao de visibilidade: %s' % exc)
            try:
                img.setAnimations([
                    ('Visible', 'effect=fade start=0 end=100 delay=600 time=1000'),
                    ('Hidden', 'effect=fade start=100 end=0 time=250'),
                ])
            except Exception as exc:  # noqa: BLE001
                _log('animacao: %s' % exc)
            _log('marca d\'agua exibida')
    except Exception as exc:  # noqa: BLE001
        _log('show: %s' % exc, xbmc.LOGWARNING)


def hide():
    """Remove a marca d'agua e encerra o pedido (o proximo video de outra fonte nao recebe marca)."""
    try:
        with _LOCK:
            win, img = _S['win'], _S['img']
            _S['win'] = _S['img'] = None
            if img is not None:
                _S['last_end'] = time.time()
        try:
            xbmcgui.Window(10000).clearProperty(PROP)
        except Exception:  # noqa: BLE001
            pass
        if win is not None and img is not None:
            try:
                win.removeControl(img)
            except Exception as exc:  # noqa: BLE001
                _log('remover marca: %s' % exc)
    except Exception as exc:  # noqa: BLE001
        _log('hide: %s' % exc, xbmc.LOGWARNING)
