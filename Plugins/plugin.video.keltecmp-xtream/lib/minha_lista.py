# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 612176 ^ 120881
_lx1_1 = len("a1b51d")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-448896)
_lx3_3 = 287160 * 0
_lx4_4 = 798804 ^ 505007
_K = 'cea216141261fa886c03d5057d89e5654b2cc0b5dd1eff5365dc6901fc5f7606'
_M = '+E8VlueKlAbNLA=='
_D = '=EKH7EvHQaoJk36ujH1hho9U1MXarjFA73MxSxeGC+zOVk0oLtmLLR2tYib6Of1nIm7zpmlOvwOmQKbp5IIeqjcVBJxtJR0wu8RB1iZ0FjDHyEPn7xLMRfnwDr2zrZdzOKlmI851MTYhjxNaM/OLzhWwPgwrrW5iSvDAx2/7qYseVbZkHhRJ8/pwwS1u4tfSW8+v+jY+81ooFFoJIj16nVM6NoYtGFHPWmi6bb1v2IT+bLR+uH8l4f3Cq4XxUqutKtGUIsxHL3OmY+7ZvYp4hvt9LgECOhvU7RZpbFaA4RH+IXbl/F9OPJdM6IZ7zUMECvEnl50x/AJdEEw53YOP9XK0dpTt+jWhASgHXdaPfE2p6klLBjwFXcZBA4MzZ/pKg0gxZzlPfoc8z1wWI07i0d4XViM+ytd/BcF5AiGqHsyrc9lN8y8LkFr5k9z8VibDqPTi3q6xdbxP1ms/T3IbR2aNUd9UdVRUM6ttXAfrUI18Im86dxPvdYejb53Q3VdT5iqbcf1XBXNgGDzPBfy28HiX4PuBMoJkgKt3CJg0G9KXYfgFOxd+YKDUNfq7YZaGyDGCUqIT+3cyrOpJqGzgtTy0Vfrs1C7Y6WpwKu/sePt6uErifV4dXFT6ge+VkzxUxwExPF/33DpGDto2PuNC306VtjTwXHkdcXAbf3RcOF3ZT8B+YWGt/WVQybGnV8GlIABZ4cI6MbhEuSGlKG752Ha6NlkEvRQeUN8hGSnM6g5Yt382sU9T0D8DSWQk6z3GyuVxKLBrJkpUxeBRDb9EB+fti9mBkH39KL0ukArVErFb0VcO4MOBsV1XlSbf2qlWVcVwxewRK+ZcpXWBWMBrMHHT6mgDnnVQpxTqIKlaOt3z7rsC8FHcfw+PCJU3AUPjtAyQbK9JeWzE1aOZk7+60M6vDbpB5JN9s0/cvHtqSFOLlmk5dK4zOANadOSo/FY7udfNVE0TOrLsW3qoU+9R5fwcJrojXLU5E3Z13VWH98A+oQROpFzV4oXTLFZ/jMKM18WLSCpX5aLuB2qka8TDpJj79R5LzzVuozhhCc8I1mxhHPF9Cf1mPuv11PB2dF4Uifz56rAGZmvPpf8Pn8+d13Fkz/jnFXdZRORAWAXRcIlAexwQfH9ntQqN19LPk76cr+0fXPSEEB5emBEvedtfmGDWM6RyvGY63IRoPUvmXECsDaT7JBZUdF+rhGPb2UMt0D6ONOdp/NX6wY//qrKFZsxPkk8P2qB4alhmWWOkN7pqZD17vuzpwfQFb/pgZ6u+o9Ne0/pHEv/NXyvcZHI6AVK6LeLsh3jEwRnjhOtliubuUWcMl2aYh/LDhTo+Lg2Pu1oPWY8v8fxgf54nzupmAjYFRC/6yMPzYzqwWcJd9D9GxxBLalVHLGobAY36zmc8r+E9CCEpOo7tsU/YwNM1qhE9GXftu9ExaxdZaqJhyrfRSEugD6idG2yI9twEs61NnZ5yOEFoxADnsYIRWMT53LZtPF2Kj/7xgZH+OfewcjENBt6PH5T8zxQeLJ0Ub/uys1k0rWM2Ahuu3G2TheBPfYBHulzaOn7QZyTmFLnrG+FKTowPcIFGHbUo6wy1iRUHE6pPPe/ZdgwCqZl3cmKqu183pLjPyEJRJaDEmP+eV8FXcNdOicz+K1UCmAZbqZHnpvyouq9mlzTTraSoZW7bD03jP+sE6bZhSnot/BGLrLdOEOLGd2lRybpsL3fdjlVvwXppoYdcFRcYifAVeHHX/xrq7EzpZiD1nrXjOy9ITmvRgbgmxsqiOaRYB5PZ1CHlL+HsVHQEtqqHaUIAIZsDRRAmUzCo6PVQVqI+X6QZ'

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
