# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 931629 ^ 498899
_lx1_1 = len("baa7f1")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-472867)
_lx3_3 = 665369 * 0
_lx4_4 = 465362 ^ 450708
_K = '2b1e9143c2683ea6011a0e17e0edf84a2d8f4883a3abf3a0ac85753bb5084806'
_M = 'MhMy5Eo4sM110g=='
_D = '=kTEQCBWN/gF+7InMzABtTcImYYk/4FuL2kVWGHXxBrlJTHj5WutXFxld5uxziBW9KtQpnBaFWaIZLeFH7hdai6N2NXzIqxcJxDJnHcH1apq/61gn/icT3cej8ckJRM+QsJAMicJZzbO6t+PM0QZI1LsHQfH/eqyj9IRwtT6u+LNr4w5TcADsGBppFA2TijbpDQAAqkEPV/Sx+1h/Q8D51iBifQqhZsAIJy1fT7fxFrWdvCarM02LhYpFYmrgXAFTSe7d0cXbGPoTPcNxMNpFTnBHAy17jyP22qR7xsGXoZDmWLs3Z97T7oq7hNoUYkaPLDyL2CdPvvIOTOFRxX81z5DlwB2ydku243vtTRPjrHhv1Y/SaU4WEQJGnuR25rD5WLQ7ycdnE0sCDhUWNU/JRvrQjD5eq1ZJJZrED8/4+lnem6Yu9/ODgoaSgZfOFbgh0DniNWLdkzzHFYhPVwEr7XoZmRT7sfSyZGwqXvRbKz9gBwOjAXRnEZhoE8+SkfVWRq5PEwq1S1ARiFYe+IuG2uZ0/VPQjRNXsL3cU8I7KPDOYhS9OyMbhV74vmq4AbgaLzYKrNjD8k4vLtBLveLy/9gF8XNTrvobVUrOxDf9U9GwO1d+nIKlZHqMscUQ1I5KiZaatmaF3Koeo/loFkn/lLE6VMEPGSVugWtON9+7EmuZh+3QlBc2Rwz6DNJFbQUqStaCSvE8Kr0MnpGJmmcHGFwTExaqNamz+OIQZP2HLDL3Lk1j6nNWvX2isQf7jOn3gxY2PYzOHFp1OxzOiCaiS15XTIznnzj7pSo3OPJrsVbLec1GrA42qvhieWvaNiJ1Aos8kbHS5ZCiKkverPfiU8DhmVnoytAIUp4DHweIJXXydV9MFmRbRrtASg43cY8Ix9sjBljYe+U+pcnG/W5PBHvaah2d99dVryW4uw61tJjnwIl1mmfiAVRunHZ/pmVWD5UeSBvOl+f850jDKHTZZUSv/35cdy3mm6250nT7LJAW/UtLYfVSOObD4F3r29xvX/pjS4ziJ6hMYxnz2yNBghDhjOPdgHb2Wt89199frFKWk/RQAZ9JsutebMCPuPlktWvXoqYS1FuTyFXR3aOCoAGCFBz+51UBkbkgbSbjP1Fsaxu2HUyqLIfxKxens5CeMkFPyLE6wcAnsOeovA+3uS3BRmmQlN3PhHkqCK8QzDoonxCkIQKAGgqL6Ily0y3ssohenJBjrixdb6OtuJ+uZz95akDvnsBLbhgTybFDFbKO7s0eNN92/GppAeK+fsbG2nqE3seJSIA2nQFYroAI0ElAiWD+w/yOtasiTQhiwCxC9yMc4n21E4yLUhxh3PXT4/DFTrNOcsSqG1AyguqY9xwWmCSYQj/M5LCZabZaEo7rimUwK352dT7BFlbI9Ucdr7U0srGjPWpLv+yBoId8aCwf0db/Q0jc2dZYTPp8lll2nVnZG163UXl2xZ8Ne3pnFcr0XqfdJ9lG9OmER+15FjKhWdJAq42HzNRgbyVHakExmHKaz1oYsF6JljMD1YhWsy3O4pTlSzGSEDfa9J6t343Qo8zDNFeulyI/xdCUyxrYKycpWI4/Bc8QI/xgbQDBtP4wOF5csHj6Bqb9oohM6bnNYFtImvJqtWUlZYtRANskLcOv2F+0CB58zCG06mw0xaFArhzYoFoLj5FZjLQ0L5nGc/2RGZE6zfUEkNVvQjaO2dT8Hg6RPKjb3kmM/8vVw1chZ7+ZiwU3mkKmdPahSG7XlkHvKu16Ro/EqCSGbw+Gb+pVRGVNJw1iNb6Rgy72+JfCGgJAEuu4RZchTgnHLi6t3VPisRPxEbOWqP+cZzf'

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
