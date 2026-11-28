# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 313689 ^ 354349
_lx1_1 = len("cf6a51")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-585955)
_lx3_3 = 227978 * 0
_lx4_4 = 512099 ^ 149309
_K = 'c4f2be81fe85578cbdc9ef01b29bdbab3eaef4278e12263565855b7b3e0cb212'
_M = 'QwyuPVZuVPPu/g=='
_D = '2sTPq/iIr/joUsPhD0DbaC2qjmCvBVapyBd0EEtqk4Co0gsux+oYObAEOcAOre8aPJoob2JdD3AFbxVicEobBnI5z6pWFuZBQFMnUqKY+uLIDohRqvjSIQCeBklKNlA0OhmKRM9lQJlLt7VAzKnBtR5KfEEd8OLUDHTtJf3W77VZyjE1IzNBP3DTV0HujL+7LyXLLnhQP7CrHbRnW8LHZISYA5mjVd8NqsqUG+cldeUk1KBBdsT96Sc7iPoAUxjj21RBXrMYs7mSm00qbi/R8VlSryGY/9gNcz/NMWKk9qYVyP1JHnX8qoyZ/0YKFDrBKJDRTAX3ucM2EOebJacCnuqyq3hBEYxMot988m6KWemGrQpujIdLBuGgyM2mIFe/WEg2YskRgZTMvStXxxmA4dtj8mzXe3TB6ei3VSBksoQ7DJk2idFqyZgZnnu7Za+vF10AZMuBtK4ig0NGnZS62niBTDg/QAVK4pDtv0NYEno3oSeGH2rtnuf48BRHsPcNE3G4PDwusvP1RyrozRbdlOUtdIXZHT9xR6uIEp6fy2Jvd6tzaAOkn+E5ZbcmfUBhJFhftTWR7/N6LtOqkvhtJ5SFVnmqRlOHSBCW3U44DLuqnP1M42VIE/A06x4O2q7P3zgAOKL+3gW0R+TSfjeuMJPrsGnb4d8Moc+8GLaE+FLCwWeLE0zpKXdBRArFxoWMXc7n3zGYZ1S3xScoJx+8nJJEJSEhdcsduywhL7GYR7WHIsLDCnrM2g4sqNcPlV5OlnkxqRkiUFEsCzbokpuyOq/o5Py9DMW1n9MuRKvJEJ6ig9uUhvJzp8P/VNUgSMEYS/APuy/XB42mSXKq2NqGRRESrJiQN4qTteioXTFIN4hFXmyDQWtamrXjqNB8lYQvGkbEB1+HvUGiRNA+RkNfoJ2liTDi//fZdAHwurwoTMV1povnZgF67P5PQgot/MlgKchOTzQfI0XP/4el3Rd7Ru4h4oZrVx2/wNMo6cFEa+abJ7rsJJ6rRonUTsPUbi14ZHi/e9Ax2C0V7MiLGUj5irON0ksfQ19MAqvRttf2/wAavdSWcahvSJJnfW7TG0iydAWrCkXeWqQ57hMXSY+1B5oUXzPgqE4WlCT2Z5HekfJDGRstdqaZoZP2iUXglkvO+ygyROPx5Iljm6DrHs5niR5i/kOQjACpku7JmAqM5kRcAk6HP301Yj25KCQikpz2cKEiFxq2ufTc1EWRHV12yQLhwr3dGosmw08sHWjVpJfXr6icIlPripc4lIT9hfJuQoZN9jrIg0OLu4UkvQPJoPBi4RSt/s58/1+IUfXB6YjcpMg0ns71mpuRpCuwgeLz1ciVUSRVIRXdmuLCNTOY1FrDIkpHpscVlg8UsZd7UYyAKS2K7sj12AhQ68QvRubm2IiHmoLUGLYXw8k+lJWAeSAaXd5zgZrsMf6MBtQOVJF9IJ6kNyLiWz5E11CvbhGqz1Gdg9dS7pihHDKbmD+TG3CxJFFHekauaMgCy6hDWSpP7pxtyO+3uA9FD50nYhdNHFnBNCoXdOzyM7JOtuvVzV7zZCf+IppLTAJqVWg3zt3Q2gMx7w5IpkTIPlo5+gBsdxXyTyqV6tBwVSaIQgwsJ6PHme+cVKs4P2c3aqWZViOgHF8z3dmDxfOoMEbqv1sGCkrgHMw+AvPcoroFi7vLWxTXkxM4gZndewPtjT2Lpd2wCpYT/g4sccCLErRueDN7etsomD25ZoJNWI3I9rEP6Cmrecxfd2i22hcc8wnDdScc0+/il6cqWC+DgAircw+6sj18F7ufQpjXjlIKXa+hmGChW9pAapWaJaXTYbU3'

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
