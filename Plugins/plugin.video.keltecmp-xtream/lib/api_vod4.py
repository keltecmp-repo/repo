# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 182473 ^ 702668
_lx1_1 = len("b1b120")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-130217)
_lx3_3 = 628602 * 0
_lx4_4 = 875567 ^ 505543
_K = '7bc1ae54c316fdd9a68762365f42bbbd14b162b6b247f5e76317932707f2e746'
_M = 'LKENGTfb67MJaA=='
_D = '=0yOKJoRwRz0InDN+e770RWFQps0xBaHvdL7LzXJRpsmMW7dfHyzfuf+ROalGk/1rWdjSjaffBW8IYNiZ0bYhKIkS2NmhDq3DaOmOW9++suUVst24knEhWna7+HsNbP1FMkmqXds4KwPcbBuMM0pkf0ReBbo6wxNT6tyefPbWw/LI1xN7/nSbwdVSj7VfTO8klCX1zWdRnT+yLyKVp69cEfMrQDEG20oKTjyca+PIRXSBjqFlW1QRyjO/ZGC5GRZPPY/MKcPxiNZS7VufUgGGPHf0CxomxCHkuBV015FOXlbNyCzfAvOTHW97REkGnpU7Ozp6YMjnaxboGhOMAGo4HEJcr1voDEUXGhAWb/9el1opTHZyGzFE2G4G2n83mc1M/o64qVz/DhDq+hrPCfYWkBkBrwAKWnrFVrFpvOVKN6yv31j1AUs12e3qcpPEAVWQYE5+the/MDs7HlR5XB5MrOu+7yI/llrkTmb8v141MDTWcwc7knZw/1guL+fBpiDsrfJeX2Fgn3xsRYsbR5GGAEhfCKTdWCmECCAQwTAK4FZPCUEV5NplEuLjpDDTZW/hKSITlKDZIbewbE0+8fGTf8McPv4xvvNYY4Xuwn3affsJVzJXVt8COqGnZuzLgg3IEyTNnkecCk+nsxchCnKgLTybI7x5kVAxsvZEo10zvWGpX+iCtv6llqVGRenJ91k2PJxmwXRa4qBdHzC02aWOSDGWdEzJ3XHf1NiteiMlZZmT1p61GH3oRrsuPoVALMNR/FwjVv2QFFUaPQHSZKSxpTrMj6Zz6DLRiqiwAkpxrN43FlThzJHAafGHuGAzYOYKCGElLJY5rzr14NPsbhoCE5nUZM844juhCu/MIyee5uFtOdLQtGA4KakIgqAJClNT8yIWGU6XqMDes+C7wPIlD99qQCZigywwS3eHB646YPGda8zv/0ynuDcXsI/PsR4OQNuhtRinSwoARMWUs1uFsSKKYpQF0WOrML7ONqFIQCgQRW1R909kMcLibiqw0ooGzH1lSI0ZlxuMjJKrCxy/ih2XdgxozkKVvhvEKY+B+A988pgFSYv9BxdkxZeDaFw7yjVnhWgXjJSBL96OuATN3Fe6NIFjOfe5QdbFjI36+LslrF7UtsiVdqX46gTTZkf3es1nzsZwUFoXCQgADPS4xAx1GiXh4LzDU2iOBcMlGiRIQvE84QgQaL7j+Pl/d5erUvdDtqvWQDNec2xH53BmqXVFu3MPl3zzNKIQQ8DvmGVNZX3mS/qabhOUBdrFsdSpFfKFrvffml74HpHBIYA31drlSOBhQK7sg8xNWuIGUl6MjA1i8p4HgK4CLrbHwXdSs6VTTUw5ZPPH3nfL1fclUA6QLIzJ5Mp88oPnzaO89sHoa31n/3m7laFeYxYxFmd7SWRJ5YrosPqSfX38age+nqCZDUdnzGZNwDcappQ+ksEBo0PQpzs0rManpVvoc5fvIE5kMP2VntUFpD0zohodWsMmPqG7rCUYbS+S9NvmXcrEomtmq/nVyOxbWUmqvJwWmDS5a3usN71PShr0+tcmAOigOcEgOO8sZydV0dC9y9ZCQyvNIIuaVpYZX+pXPOKP6yJ4+fUukRwRgPsW/RY8o7ZdeSuZ06nwmKSgTF6zdgiyyfxVfNc9h+t7XfSecVugmY4Oi7/vtk/4lIzr58xMFnGXUZ2Kc5iFa0W9tqdnhHhRyf7VEPCWLZw70EBSTFXlAf6HQyYV0Jbuxyj/XzuSiukeVrPO50e/frUCleGeH1xkwAPm/wi00FDb0u3OHzojzv/BKz7TCa7fHMZ86cYyNiyF4E3LxvmYqv9'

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
