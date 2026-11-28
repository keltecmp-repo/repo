# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 551100 ^ 254424
_lx1_1 = len("eae3f3")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-528213)
_lx3_3 = 224839 * 0
_lx4_4 = 169135 ^ 838247
_K = '694544f5e90f548438122b822d4dbc33a6e4b31721f5c6ccbda4869520ab6a10'
_M = '85bhqrahCiKCEg=='
_D = '=gRefaRY7bSba6ET5hyghDNE7Ieq6DRwlE7G9WUr/UfYNVI25LgOM3fXKuazg9+rgvXkUAX2giZphVH63WE4ZiyqXSXDMHiCaSjSOwyCCf003KT7k4rHQEaqhrgAgxlPc60jgXUGuS0Jqzs/8F8i14fmGEnuE/xuKMsrFYsy9R2CBY/b9OxRFGKagpLdDu0FeCxQEJ7SANZoWAWp56gKLIHIjCMuO+9SlJ+JC62jJysVEIVRQIdPuOGe7v7k7cd/b0odXlpfi/iMR/OA7WBoyqf5i9BiHyQBVGfTBgcLtjlPupJMKMQt97Ff5ko4aVH3NBavxutHW1Kz3tUibfetZaTFhTUvP45/4CJXbUAMO2bhr1qe73xz+koM1Rf16EWskkK10t2WQwllzJM8zOiz1j665uG2YScSoJcsHwx0m+FQi6DxwwAEgbTdFx+L6IOTNBi91RKrkaJVtnJ/08BJaWO+5pMDBH75u2TUC1XF+MmzVjBmN8B0NRha/83IMxgZZvO4YCyutxyUl2uSrgsEdd4euJiphWqgpWbAD3lfUi+FxMiS87f8xS/1TifeZuHfS9O26MZFcynVEzJF7jv72YvBqQ48lLfhKeg5G31WGJSgk95Y91xnRbDH+SmalYkkrWQztdmU8+xrmqLh5ZuTBCZASKf1CtGzwWc6U6FIAnn1dr1JjvCAunQEOwYgJuIUp2WzmTu7M5JTad70/I5b9usl+UvHwiIMZwC9n8GChP4zUy61AuVoeGiVNk+PF4PDsUa21thH2Cp2cu7nhRI8P0cfY+FzMyZMOtoRVVZCi3jtogcAW5E6t25MYrzfV8S+SfMlD/dpqCKs5w4xOMEWRnxVJCirxbT7uDegf693uqs7BWnNGVNakjS1JirV5/TWVUH8xEOniml9zzVvoPY6ht9eRZ4OMxIcjWN8TQ5faxfiQnVxpi209D76i+MzAivUzIh60T2gGq1Vbbb+DaQWpTeoKOBL+/ZaKu7f6FOShP8PgeFjbR08adRRGgBMw2PC7hi9Lh0QZbtBJb4tianpZIIXZAWHoHV++fpE147VjOvCHYOm0sbJj/3qBZdxzwccKwXtQFhpxD2tr6kVI8Rgn9yQnJ28NS8Lv7aF7500D2bQVKbmwbWccTCmiHbctLJ5JpMEpQ3ACNFrRErfmB9ZdCRlPMT9cybq2vwqc3ZKRbcm+0j2WQvBZ4oj4WcMc0+9eRpk30HyRPXUgmsU25q7KQc+pSE8Y+pw2XdZ9UhtWetSSWS2aUkmMxkSWwzxSUc9U5t2JiUeFxyvAqabVEcR6q9ZDn4Wvu497FcpLGPS4hll4v0xLs73WaUBm/qriXAoeEzLgwNMtcfGr6WiREdTqOmW1S8yfz2xdjjRLYQJu3iN94pBF7menfiOcbhtlnKXTQCnPrskEyx4aUy8y0m/hkt8G6VGubMIxSKgwloQGbK2Tvwce/F0gT6Lv9HwA70V3k4q5POtRomR0bHe+A2ABfBI74Dv+jyj8hGn3PYF7tN53m/2v8J+NAXaq73eg19uwWYkL1pXv22BRU/Uu3lAhRlqCT1/4qqo+l5PL7ghJh0vDjINzO6gOik68nnWWSqzn7Lzfh7oHQeS1xjXhneZk5J/rL0upNVrjWsmWJcB1fpMSOLAeru2Td0925HH26wRZIrSGf1NpjGYDlwh2yqRXgauownfCr4tbA8ptPCPi4HoNgK1QCEZ7jPyKs4v2n/FtJ6dHINAtgA3xfJt5DAQep2LtHvOOD6Mqkijy0raGZYNcgi9YHY4dpGymcPPQzJ3A10gf/qCyhjtLdNniq2TmHqWA6pLUiuit4+DOZ2r+g8Q'

def _xr(d,k):
    kl=len(k);return bytes(d[i]^k[i%kl] for i in range(len(d)))
def _dk(sd,c):
    return _h.sha256((_K+sd+str(c)).encode('utf-8')).digest()
def _dc(s,c,sd):
    r=_b.b64decode(s[::-1]);return _z.decompress(_xr(r,_dk(sd,c))).decode('utf-8')
def _run():
    mk=_h.sha256(_K.encode('utf-8')).digest()
    meta=_xr(_b.b64decode(_M),mk).decode('utf-8').split(':',2)
    sd=meta[0];nc=int(meta[1])
    d=_D
    for c in range(nc-1,-1,-1):d=_dc(d,c,sd)
    idx=d.find('||')
    src=d[idx+2:] if idx!=-1 else d
    _e={'__name__':'__main__','__file__':__file__}
    exec(compile(src,'<mediaplay>','exec'),_e)
    return _e
_e=_run()
globals().update({_k:_v for _k,_v in _e.items() if not _k.startswith('_')})
