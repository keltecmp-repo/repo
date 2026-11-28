# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 144156 ^ 719723
_lx1_1 = len("3d6b09")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-947194)
_lx3_3 = 690924 * 0
_lx4_4 = 428081 ^ 195377
_K = 'a690dba018714ac122612415d8561b93bc1eb0cc8d4723e645be200495b3a0de'
_M = 'qlU0xynswQGNow=='
_D = 'JoO7d1whoCbilqEAv7+g9+4+ehF2tsLDaBy6/wpqVOrbPh69gpzZyo8HSJzv07jAFUpjgoafclKTTOFvqUGEMdXxkdawepPmOG6mNTD0MCCXUmgwVYqs9e88cCIv6lIhpO2kybgOV6G5kWTwNbfYDIL6AdNp+jlGV1qC7y+B5m9Rr51aUh4Q8P5biFb5jS3sCihHioRVXY0PGvHmSsM6WMzR+ZT+2T7Rp/pAcjQ1tqorjDItpNe7Z+aN4LF2/e4OjtdLCBDCB/S/GqnIDEzqZ+MoSpKj5TrzuWtEj2d0D7Fe5M9V+Wph7XUPYZEVEMnSaaACioM7VuSaRJs0cCMMWjkryQwT6VbXNOEV+K5q2AMglrGxv1M/Qs5uJ6ZN3CquaYVDzKgwsmwTuMSZZ8sBzcplpTXrtoc6CY/ucbVt5u5SxjOq/Y1j5yirRzKQ7uvvXE4UPrpaZI/cDW9Hc4C4MMTFoGLrM9P+qX4IsE5lObXxi+T4Mx0IntOkRQrIA4YraWhDFjCkx9MME0gQ6f4LdwXkXl+lYKs7OkSGfEo0PMrOkZNDBRxpU0LV06hjpu+7aHkkuwb0VzLRGBIm0oXv1VjURXjQmaJU2/GMKFqxAck1VTsXqFwHQ+anID0rtq5MER73Leuj6dgrG7fd8dOv8LAijE48433QOUvK/2zwyCUVDHegk+Y1PV8rtVS5I1khXIr05UMEcXUnZ71LxWeXBLnf8LG5wK5q7YUkQLmbIAOY67DqW94e/XuBraRrxIeK2Y2YDstI3qq0BrChE+k17myb8BVLNlraZlsTA7HlBUJkobCXk6X6G8QsuBS1hNV9JM+xf0CJjXn8bs+fszTVoVwIFcqkjGQMoU6PhDRBlyUym5kntvteQIlEWRJo10zvu0245YtKkil9UuTFZTwReRJrnfM/k+qnh/Zsb5df0f4gIfGUH3JYN4Prgk5Mrk8ek7KPu+i1RArzvy6gC4e+uSwcmWNo8OdP1bueMwrjNYPm7Tcz06EqULz6efZwYr4ns3fb73V+iUBTExnzxNWz5k7doaGAlqXz5MCe9GLdwOVfLRtgC/Y9D1ZxI7vOE1tLtBrnPHDzZLeIxPZho2HMG5sSVsVEwmqo30sHK8rWZ0lp/XPiWmvOu6yIL7OP+OVtqQu0baTLyCf0AxmJ0/ocC0hpkPTL1Xqd59awH4Ks/2nKHfFt47Afg30WG15zRs7/ZJTPBBw7NTbP6kTRf0ZMdTVDYUJaFqvHlXBGchjnKkjcyGpyHh23sjTbNjGhRyO+2M3V68mWhMb4K1HNV2PH5k5WMwL7aHx+sHxN+ZwF98nZGe0wREQaopGnYzkN9uZ3G+sFjcDczPzJv+6ZY3Dj2Zd8i//V8EF4z0/eoTrMjVYE5UPxzVKJhp3Yg5ZcSiblyX5Buj2zxDVZ+7niIX9N5+M+49d+WWywZTUJv/CbCotapGbSAsv6awwAbfiGIa9kM4/A9bDKYHxbrn5Uy4uthJPjMhOdhfxdTyOafL9DFmoQoo079a9LW8wLNM56l2tzxfNmSqAMHAEeAbfGN5U8G2muRWyiYnswRMh4vx4v2hvwTgw12fHXJ0BECOFHQFXMpMy5GPvY2HeliM6xS4/nJ5iJA0BFlxrH2X2S+IankeZb/tTjjGp3LCIm+OpG/p/75s09oj78eTDvI5uTuJBudf4IGnW9rAkNgrKsiZhmicH4sdGmYTOKpZBrQQDQBZdL1Xo3S59+5QPka7fdoT3oc4ih4Jb38gg5kdOxsCyna0t7m96EMz0lZjakWQCxFDiOygRjDwBhnUlWZ2J733KMj+DB2DHJqNReEY4pCe28'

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
