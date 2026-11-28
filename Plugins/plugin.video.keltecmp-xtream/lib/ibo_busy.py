# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 950749 ^ 877746
_lx1_1 = len("c47946")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-477171)
_lx3_3 = 360671 * 0
_lx4_4 = 154624 ^ 704009
_K = 'b7571483c00bb351ca5b3438518eda867cfdf54bdebf030019ea110c493f799a'
_M = 'Oh9G+Hqla30LLg=='
_D = '==g3NPL4RsqZUut7fUhFPtik1Cj9EhS+2vFr9b85kPqEYM6RVLW9Bh2a7jJNEmeGl+tlcXj/CsBohiEiFKzmjhZ6pQyvWz3vmWXki8+6X+Sf0ZhZWfNvBuUQb3sJSehHB8SK3fAiIOjwEYLudoebQNxvjXgFEnFK7VmeMQVCXGNdJGJOvqLbN1Dyk30PQ5V9+y9MPVESFlC9Zg0lJHfmkXVUQMy74VuTKJG2jSvjTqqH7y0VsIvXJ7mFm3ReNJE43RnUqgH3EeG0ONeMtWc3Zrprhl5qmUwNqYTRa81rIFfjl0orWgSPTUpqSKabM+IlTV6FMwPVErnA0p7yjV6TahRL7rrgCOLuCJbaV+UaVslZ5NX0hRiEXH/znGoRhvMkYfn2yAVxSQM0qxvUd9BPgP9CNYOIfwiqo3g3nigJ1v9U9HnV34faWgwuUKY2hxjFsenKT2g+K3YRKZNmYneT/WpRvq3Ic8C1dXvFdEbR1tPr1Vxo1sNKSBhiLMHlAiUx2NLdpw/b8LKnKW0ZSugyybDA6XlSFAjWmZiLTje6Unlt0M0z9RdP/OmPyJsEHxYBgFssbgm4pYpGX45HF+a6vzHvOZE/FyHUQb0L2Wvz9e+aP1weTFkqVudlnUju+XoFi/sj9NGuCX6xvgkyn0lCA7bOfLvhj7acCI+YjrEpeWhpx8EhFNw4W1+7sbd+rZn3wvo5Ir6zL3wnMr4olBbQEuCMpKib6oeib6HO/zUTPBbCqpnuRDXLne/mSpiSziA/IEeMQ7LnpGcHDNGPYMWzneguLEJGZhzuGHCOCtAbjifKzkR4oi/ix1VoV0xFOohJYMQqSxpzhAyJPhpTcyKCxBcw0gkG7wj7bXgFBYd8ieKbcxqBpOeg3o3HAwK4sM4sc4N8dEcA8R0K75v38kXueF1dqism/pWnopgdo6jsVaPbqvoLtk40k7fZyFTXGterJjlDQcc+uFukl1Flb2bewKFXdyguDI2Gb9RJCxmOJShLAq8AxEVgTGB5wy/pklXZroqZCBOmfuDeyYsw5QGtlcc3QY4rshvaBfTU205C9raR05LfcPpSWwdz9PdzJqwjbxwcHkbW9cDx+p6TJ4teUeKE5y3XlUQVk5vx35p6o5owI0pi+z9kQSLY74uSj9Uvet/v9rwIuP+uECpvANQnM3f2AU5qg5jHz+Z0T8ub8zCMGPlnJJhHHwzCWYodxYFolEmRYdSD1ec87hHzsrIp/5C20sr6perFSWUvDZFJLvppWVKkF3b4HCUGtMQaLVh57EGthh01oLB8Tro6CyE2xYpziAx/IaORXKZ+oI4og5lnq+FKsS0hAcNBiQhE3YKnPUwRiRB+px3zwOkEsESFl+9ZqvcgSfvA3wkzV26Q0Fqd9uBq/7ShFvmBqCu59o8Nt3k2ILlbWwDt4uwy1mofCCrv31zdECRGxvynBNfYFVDDRlTZ8Zgqd3xX8IxQefuxX4cqQEvOifmH6TIbLWufnmB+2o66ZkEAZ+/Lg23AelFw8gYlgDvFEjMB1WG30nL5NXg7BUp71SnDpXnWoLuiGjse9CCXqXGFvfk0y8rgerNUJdKxh/wq8hCaXOPgzdJdL6MZxDo0zdoQcMWhpcVQr00b2BQo9okkVy1JYfX9vJelxINGlzR8WU4VHf4ALp81JnQ+6cifemURqXV/kcJyZR8lV2QCCuw2a/pfiCSVL5BPU63zItizkxbEHiCYnfibjTdtuvA24WHZZ92lZGDjJJ68K2S/Y6phyjZAYtKUcGOEP21DN1Xe1BKmISXdbNJMneTDPfs3GMLAo93xJ+NnSSkp6yul8ZYcusZKQgyq2C/0ojo5'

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
