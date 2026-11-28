# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 318017 ^ 858556
_lx1_1 = len("3afec9")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-375401)
_lx3_3 = 585289 * 0
_lx4_4 = 900127 ^ 148063
_K = '131763e49ceae3876df2ccd4d02ad9265f14065061afff8699f49025b53b0e7e'
_M = 'DJX0tu5CX/iLTA=='
_D = 'TKhdm4gEXWM7pqVsTVm0hGyQtVyWqjHZHkVggQVlThfMiAFZOB5Y3ZfE9DlmwGu8CoRhICSnufT+dpM8e7CLdiL7VIeUsu6Du+o7WmGjyW96KHr7Dyu7sAmLxszW01Er96gXDEZtJJchf3iykecwvHpLeo+YF/8rz65RIEepDbGRbSgvnsgrg+vBt4BIrwl+yeRJqUBK1srQ9aAOX5A4D8QkWXd1RTeqs5O7dpLbGBY1FoY/XixSk3nUJWqDnB2FSDL+pMaH97ZUQRMIs1LTtjzpztYP1CNL43w1+GneTK7FaMQ+ayexeCXOv9S23IqwKsTMKpqJnVN6HrRhCCALQFGIeh5dApHjFqYxeedK5manIX+CoK4mQkSFbzoJFUZsTLWHeywsI+1/+hMIPSetYvjiO8iu28wRXVKjW5K85SboV07qD3WkVLd9JOeE4I7xpfg91PPi5HaMoLrneSCa9iBN0r4SWCb86/Bnr965LyQZhk5JL+9BPevICT5FdyMZmT9djhtPhlyVZYWNo74xJYJgneZc4Om6DpjxQ6HMJgXRLZBlqsJe7+b1rLl+qTppXWRBNsrEsB+2nAb21DFYPe6Zh7Qz2TaAZEJ4Zi+qdcELaAiVAMjXm43un3ZJI0s/px5WUAJ9k1ghXazkH1Yy8siVH5u1SXjjkd3pt7LTkok4fwmjlAgMi3ob+KeCIYPKNFhNXiT/JQwcl0y4hvmZIk3ij0RS0dVBfdNZeohFv0DLQBRCaMv0QeAEQbIS62Gb8wj8rvkvLdYl8dJXPy8rWnUjBuyW7eRwvUD8MowPKkOOQrBOivID5KUZdOhdIBj2BAu65O12rllDkFSlBuR+DwT/45on18Mhgxcuh2HKaC5MoevY9mu0Rwn/RCxQu0j3/6d9d0LBcKL68Rl7Vbea2k9DbAIvxEDb6Pm3P49to/DwU82g4xFSNPdlksaACXOCb7GeJyRhJWMywaCnb+j887W4sD1bz9j5Lms2xsZ9o3je1FUd0JJZDNrTZAKew13nrouQZ9R9UIkNWFq39jELjjZwrtWH77Y07ZOx7o4MfUl5JjoEtbgBmpZ15ysNqToWCuNFNFK9ZzxbjVb0cdEQQIg0Rtshl/uzi28v8S7mEOzkqhRUgmuh7Cqk+fCdJ4XM0uHwsfRhTAI2bffUQ07GlssTUO84cn3rUSHUZ2n9we1uHNVVp5cmEICSYHwIAHCXlPr4XQhaK5HjnMsiiHi+SsPttn6ND2RX+1VeaxmU9cu0xetLxz87GcOU2oEu90W7w2dUC5DfOGOjftQxn+hFa/52kfQj6vO44lAiC+j2rvuuiLOOvKRnLlISEhuZ2t+emtrVEGT0M9UzeYgzWTv5F/rlO3kJRw4lmoyZWKPeAUB+tWT8vpfThy4cCBhhUgZDvettXjlC1wdOVAxdQEDvy4Az6JbCHK8TGsbN980Ur+B2ombVaPpjdQv1GrhsY1IEF5T6y3Yw7mYCdUc6tW/09XlohOmn6WOBjJn1KJA45LYPGhXuuJQrPj96aTdf74kwtkCAgXLKiUdvCt3u1GJcZWV2v0BKGSQc7xXC/2TF+U6fv33k7jqjsgdnM9ERlRfeE/USvHARym9Uf63WqtCQLJz/GOXGYgv1q1CA5vkTsWseLpZpZJbaUMwAe/8OO7t1kPeD8vk/QWZvZlqhh8qSS+d78Y4sixFHG3jFmng2AA1Tr2LCAqDn/B+nF+tntjZxyKDauprIHk84VBXNOy9Jk0tslWdLU0R0Nziky4CRPrzyfUsZtRsOuKuA2JMF0ZtFCZ7M6KqF25qKac8KTn3sQFSbB76POVGbuxwSxy2aXLK/'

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
