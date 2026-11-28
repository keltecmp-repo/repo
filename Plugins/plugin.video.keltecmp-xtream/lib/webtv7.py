# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 663526 ^ 443401
_lx1_1 = len("9ab678")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-972012)
_lx3_3 = 957391 * 0
_lx4_4 = 785983 ^ 836824
_K = '83583856e308bf504f88d978069c666f5df5208b33193fbc59b6a9c5b18db482'
_M = '9jEhnKXGYylFvQ=='
_D = '==gB6YUrAvKllaceun+9aPwP3KetqY2Sm+kgUdI6+vUhWaEE0wqJ9sYW3cztlrnSnebT5U8vOcywUd8obNIWnmfxjzsrhzAObBhB2BM7/82QfQXNSAauou20mSsEyysT4eUhVa28Wd/vSaWQ4U9XmyfxXhX1/g6fLBDtdhcdUEpPP+QQV3+CpC2eFkph7MH82/7hiMgaNVZCN3pB5WQkoe//bgYAOcXNzVFHHssgHv5/D+SxwNOJ5T8KLBmFa2wiwji2rickdq084Joj4gP+dWHiLvX5fDdv4G0ll6ysNdSmpBn801Bj/Jj2amscBFjX9MRNgJJ5pdHKrpVpFs2U1yvPyGdSv0aE9zt+8HlvMC8sa73Wohtgawq4pVtXdYK8YtjHv2p1Nvj65pHCg6ItyYPwAZ/8bGI9gnzYs2840nU5bERZQLCS+k1kGQF5hIMu09xQd5NQGQVm8fTEbhS1qAw4exN8w/GZp69qfB6iIgXVQUZx0UY0nNifKn0pVQowcF2GM/Lqbrvbo26xM3cLRZMabC30XiaQivsAOvtlw35TCmW8BLekDqpXA+6E3F+j9mAWC2g1wVfwxcJpXjMJDu0HrBw6JQ6sQC2j2FtO/cJw+gUPyJ7K9gLYZ84LQ0a9VSm4nwnd3Li8OLsKbzX8ygORpighZjcreRWJ8SUnuPCyjh5nWn1RToA0S01LgfLaiYiTKmGCSp2RBD2l8rxh+XPEBk0RhZbF44K7oew9pwQWOjS9Ki9PRYMt0EMwLCWeu6heosC4bBQxXAZNJMfcM4QXWGxM2tHM6zw18sCOLDlLIj1fyGJdQ6H9plrEaGkkNROGVgUFbQGjuj7P1SS3vBRqST2UsnzMUAUT8GKxEHg+PnIIDe3ohm7N4UH8MEzF4DhjP4999JAiRVQzWnlqgYVPyQSpvXsXOtZAU4tU67UjBkW9J5RdffJabFg7GMZpD9dX5TDfYaPDZeouRcTLboxnz+kaJjUqjOjXfdEGOU2hZ5+M1nxOWnqqWRh84XUJDrZNomAATsxOHYuhjSC93kwK+WdXxWjN2T7UZjszRZgN8jvzPsyetU/X4rKkjOCQ8GZMHsXs5hliFQBw/5RO4xMpUryqkHwqE98lpPLyxYdL7RfT9yGRTVL2iVPn8GwVGCqT6VXzh/6Krrac/8XDIF9J9KG5/VEKYrTBLyyCcQLGrmJ+N48ksK8xJj0mAURSM/w6A/rjDOTv4Ljp6BNQDPQymeGtKXeJfl+R6cbkxcZwkiwXrThVKyGwqhrPXkiq5F+CudEvSaB/B5htRrIprA1TO+Vq/M3MgqmS6myaBfI0l7PGZ0OHF/YG6ufyP4W64Ts7y4AeiCif9hxduJjtBT5FL+uJDbiuHL1U+XDdttMd+LDwKjhExzQnJtmcV60cRk/+h8hUFHru0TgGFiQJBsQTzsgF7ceuQU1TUZBlookJ8IwHCPWaWjGKQ3WNCZFM0VAjbwFWrHKbTjYhB06AkQXeXfbTSQYBASI21o7yc+V3s9oxfDobTKGanASLm0N7o1P2g3ICBy884v7/B8ttJLCcVT2b4khBBCvQFoIqcmH1o79WIQuNZQVp6rmggrTBqEk5b/zfSH8bkJkL8jd360HrdZlyinSBGMXvF4GbwEdbCradvBMSKz0lW1i/joKktNV5fZBXJ9XH9sJUqdQl5hV3xiX0FPEb4ToEXGDal8QxmzqaQecCcx1FjqUEhO74SJW2BuBhmuxqapCMd2yHvC76pOtD6kwruHwQwrdjGtovycSPlf/TB5BFy6q8hCWkTs2R8eFe4vlLa2pzS75QJD98Ta64pXZE9orm'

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
