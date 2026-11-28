# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 753544 ^ 864787
_lx1_1 = len("87ea68")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-518342)
_lx3_3 = 191920 * 0
_lx4_4 = 586169 ^ 559192
_K = '514ce3190adefddb7254b4933352aa2a61cff6f0e890e53e484ed7a59a2ac0dc'
_M = 'xrJ2HV2CBcqxyw=='
_D = 'YkLmctqePpxc2Wb0HHwCRv/K9pFA7VXCJPCVhfhZOOs9lL8jQziXcmkVH/c7MVycodjdhwW/8mdaMAFoEMoFKzgIa/ItebpTuVsBjmaT3UsVaYndfDjqzky8dXeyzvKYiOr6QrphZHfI5xT6bx5/PiVmPC4jacBhV/jlQo8vp2BkzPqudAiu18/uQ3ee2YxqkEQxvqM7RGqjNvaaDlznkntMct25V8IvChOHael8tJpOoUv1ny34fMATkavCjYGb3AdP/N+jikAygxygErj5xzOTgjY3jttTc56kiYv8IkGTcjVQyD5OoazYWKX6rDLOToes+7XM4z83hr7k5lhu5zViUwxP1CbgTCUYjMolF+9wODRlzgx63JdvEEnmMzVdxqU4bBLnIZ9oE66oFlnRlUnh3mUlhJWrsQe1MiOBGaYQ/6A/vHpKLxDQFwSIMum1vW3rmFiz51E0GUp4U2PTWBxok/Je1YCqAhaJs+wgQe0qbLV0Pj53naAZKmTLVK++kHWyCUXUSNJf3Az7FHPGj3SFYH7l8IF5MYn4J/NSBGT+n+FkP+niBmGNSD8tHdDdE0CSLLvL5h7weZkkOXpXpAStxi7/iKfuM97eiB3DzX2u24Qa2qCRkxmr+AhpIu6QU2N3zoZyuJuiyw8MvleuxfAtRVdoxzzliTaQ/rm9+b9Rjz+xFIArry5fyqWw9YyGB2HWQDU9sk7MS+ehTmfnDo0QQODQogLTqTyhHjjzw6ahBuNOyVpivuzPFPPhK4gD3FhH2lcNlY27U7/C48qE2rUef3fEfYYB3FGkZ3hFxJQJkEIrOyiCOiK04n7BYzcE+YNkPls5BuN2FluoFFN93/yo513Dwz/4qb6O7YQGa29VerdJ9hcpScRs4BmVBgdtjAC0OixZRK3tl0pTtAVgIdL1HHuMqJQtfItVkzCiEhbHkeSAZTFNuctcImn7RnsdwJIHSGzaY/4uGIUOF9UcAEyC3FVtO3BtVGOJH2iVSAr4RUbo58bOzbAPcKBqS1tJ0zr91SBLwzydMRomuAIaQwdfmy+/u/cb/JTyrqdeYlzWoDVglvFHOtdLKXVIrHntFTbXa3nF1ZsnR7cP22Dp0VbPhm4pyBZZjWdB7ZRe+zP6xY/aX5mFSKLAVHrPXsIWQjpwFdKWlQ3gf+XFO3eHFQFjmuV2Qw7929Amf5XKVBZ2h5SZRNnYey/vQwCW9oIcaqDJ0eSs4AtMy1wT2n7jzt9FQXIooEWeChdV7v2YRCyTWHxmY9EeL2kIdnhlGpAX7aHfhV2DW5YIfLz3xxrpJZhdchcTQq8dVLW4alk0yeXGI4qk7ujpJKefqVYbWoKRhxPfqA4nhgHxiCAt5RYOZrHz9nswxG5ZeGkevr2h8Ii2OdFMjfAO+FBcBjjzY2stjNRAqASs8EJr+duERm6JEsVXMfx8gQUCDmbSpFvdvpkk5L1erd3EIhoL5rwwLyy9h8XUixMupR64/Kp8DZQlPiPAryve34O2S/FwzlcxJYMeBw4ZBUm382LFBwFJau1NfpqqZYfHOSprFhzlKcN5NrO4DisiteQWXXDJi4YKM3sDJsq+b4rt6Fozk0bWwbthiZhycrGj0a3+dTg4e3U7t20rUtS4B8x452PofrfUKi2/JFcGLoH/LCBOrpjKbBeqTEEt6a2K5gTjU0vxQRZMySA8aA294EZ+jFj9Ie5/dQKoU3skjnZKUWTrqVn4b474knP8x+ckiIdIrqrGzr4Tgipp/WehKdOHXvKmy1QPbe1JkFQDEPDNSuyMJl9tIO6krb+/N2bUO3ExQSgLSeIhYIL6OtLcodsBIFvtLQezH6ye6z9H'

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
