################################################################################
#      Copyright (C) 2019 drinfernoo                                           #
#                                                                              #
#  This Program is free software; you can redistribute it and/or modify        #
#  it under the terms of the GNU General Public License as published by        #
#  the Free Software Foundation; either version 2, or (at your option)         #
#  any later version.                                                          #
#                                                                              #
#  This Program is distributed in the hope that it will be useful,             #
#  but WITHOUT ANY WARRANTY; without even the implied warranty of              #
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the                #
#  GNU General Public License for more details.                                #
#                                                                              #
#  You should have received a copy of the GNU General Public License           #
#  along with XBMC; see the file COPYING.  If not, write to                    #
#  the Free Software Foundation, 675 Mass Ave, Cambridge, MA 02139, USA.       #
#  http://www.gnu.org/copyleft/gpl.html                                        #
################################################################################

import sys
import traceback

try:
    import xbmc
    import xbmcgui
    import xbmcplugin
except Exception:
    xbmc = xbmcgui = xbmcplugin = None

ADDON_ID = 'plugin.program.keltec.wizard'


def _show_error(msg):
    try:
        import xbmcaddon
        addon = xbmcaddon.Addon(ADDON_ID)
        name = addon.getAddonInfo('name')
        icon = addon.getAddonInfo('icon')
    except Exception:
        name = ADDON_ID
        icon = ''
    if xbmcgui:
        xbmcgui.Dialog().ok(name, '[COLOR red]{0}[/COLOR]'.format(msg))
    if xbmc:
        xbmc.log('{0}: {1}'.format(name, msg), xbmc.LOGERROR)


def run():
    try:
        import xbmc
        import xbmcaddon

        addon = xbmcaddon.Addon(ADDON_ID)
        _handle = int(sys.argv[1])
        _params = sys.argv[2][1:]

        from resources.libs.common import router
        dispatcher = router.Router()
        dispatcher.dispatch(_handle, _params)
    except Exception as e:
        err = traceback.format_exc()
        _show_error('Erro ao abrir o addon: {0}'.format(str(e)))
        try:
            import xbmc
            xbmc.log('{0}: {1}'.format(ADDON_ID, err), xbmc.LOGERROR)
        except Exception:
            pass


if __name__ == '__main__':
    run()
