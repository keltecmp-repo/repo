# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 937267 ^ 912666
_lx1_1 = len("dfc846")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-198550)
_lx3_3 = 316396 * 0
_lx4_4 = 678105 ^ 874062
_K = '26da76ce18eb0451fdd58e9d3c53fdcde85a817716f9c22c17f8ee510569a276'
_M = '+3L0BsBVi9HvAA=='
_D = '=wFMDgTprKGTnFVU4VIIb/pVnxPbG1BdS3CfiQUiqyZYl+feviVp8h0QKdfIQrpt8qAc1mrgRQlhA0RnNGh9KS2wc29LcBySwXXWT5MLTQFr7Ga/gC3h7EU/zdzxEqfGQN2iTurJngNWBK9tEuLBE052vyLzGfJRqSRtEPJfyIEzPgwSxHQalToMxjXwUUZnIj837SbJ59Nyk9qvydqEeoBSHDCkhCIvkiMP05DVSPG4AiTf8sECrpFyphCUxv0M02vbU1jHotuBF9yVFEhE19PcgP1oVZ950o0WL2vw7FzKvKXmG0qUAQX2xcEkZcnBUDh5Ro5OoL4jOgkrvKsb44QCq0LVQq9nfRMICxIQZ+r3mNyoY7EX4bcY+rFap15PXpd9LA4SZbQGqVJhhwiBBDTZnNygRu6t77Hp2mdru95NCKgRo/D048VFyPmdh+noL8ppIuWOv3YaEedJqR0FreY5QyW7KBdonPDwmZWXyO9Uxm6im5dZzwmYzwwsndR56ZsVHdv81TRkvIwSk5qLCmxxY36XQjrXnd4HwGSwe978VbCYeLma9l2tzez1DNreZjsI/PAxz1cwNZETLNy42TBaG7dQRY+kbg1hrpfI1IWa0Px315KtDbYRq++KMw+buDheXdqhowXcKfKlxRy5ooj2qezSe3kpV37cgSvixhDdy6vSrZf2j0B6IbUM5a3ZosMY8Kt7QISdvfqSCjxBBeQxMe6HYtSi0yzbr4evCLgJhiPwWAYhNpKKwgiHMfWMJknJBvtTJU8RDiVWVhuwUtj7G8Pjj729rTn7xpEFyvSITX+TavaOPynWe5f7fWFDC3qal9UlHI2vWQNSArMb8umPBM05YPeheYla2e7hQ820siLEQFF3AxJyb/atZmagg1sKSdTWapct8m50n/7RjcoQrblQ7YMDXLEK4fXFxDfofIn4VgrGaHRPpQlQvhBfITthmOuAhyfXGAmpDn/ubR0TrJGH0mwcwVNS7q8BLOmfLOXvHfjZz4MPaNPb2i0+uHk7qsdTMf6c/WweGx9zwEpEHIcUXVxuUQvB7lGZ2EjO7vH1E0E95B15oJp4wzEhfSy+VozFMtQcuNY1rMb6EIPEGWgveIsTXOxCOpC9ulU38BjIrfAPmmboUGI7GbuGUo8luaaIvZCne+Q342Ivr9zEkFalHUZyuE5qOR/HpDFN5he7KjshZntnbIduyn007faCG8LpjvRwnwMTCtRutCCYQ0PT8UY9yQgY02My8ci9SqBUqOBAw72AxCHTkm4rmg7K8ozlIMsTMGKpQAPb8joVQaC28TjHwj7flSxyoqw2WkrC19xbabNnUXJxMAyppvJ3zbNwtrBZaGwut67YsFqcvWXjLpgjL6r4Rm6uUF2cvdE224wU11k4p4XoZrhACBOlqkooBGrWPi6pTP/JxhkXOf1mTIGTq7KZnZI4JfJ5ztC1xSWrLrKzSRKQb5+se9gueL7vL03Zxf9965Fm94TVZBcbojA9vMzFDq1/MH+JFm5O+r1bUw9jvakYGS/K4ansQNuqXZgXYhdrGkdyb9hzvgdWKasyFrecIoUEGfW8wLhDPqfOMjcRgi7S5c+ndOrTC7fdgLcBNNs0LjqTlurdJWdIPmwnlHSdugj0FLh/0g+q2HzDtTTYG+rnke4eIiBCE/WisVmmFM4xEs6sSlfSZVUOcy5ZrUOE5RD7Y8jMAWqlH0nZchAkVNmkmCCbnKFYPAporBc/UnWn6W3y1aeCme3DjQGzr5U4qaiSpzg7EBcNhTPYr2ySxIjTxMsqd9oiLcqLlh3X5rGiW5X5ug7n6ipT'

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
