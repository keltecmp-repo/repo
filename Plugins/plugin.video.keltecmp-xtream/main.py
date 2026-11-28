# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 369523 ^ 603113
_lx1_1 = len("6a963d")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-894901)
_lx3_3 = 752259 * 0
_lx4_4 = 183847 ^ 652753
_M = 'xv3dmGGeErexUQ=='
_D = '=wd2DMk6ZPgYT7+lrH3voo/V2cboFTnJtZ/MGZ/GUc/h7kpLs72tf9X5Ef/3tUviazETrgxLw7+FJRwV+bdpholylRlBOvLPvt9l3msPAm+kajviXskHhP8ZaSXsBEiBLejOmLPbPdK4jCOvcW+69O6rMLwLM/0jehoBUgylYr7k0/5qTG7ewp8AtvVbb75Et6c+H3OGX8gBvM+S64mDU5TrbnxlAOHPK9gTumraDXjl/lswj2ct8iJMFbCFYhybp4qDmCHgD2i0NQ/562Qj3vKxBoDF1FQyC7YB5ItXoak5g3maUUc/3J4XcUaYLKaVNiRFsc+mMQif3iLjg83qwJFUGk355E4yRAWRhKmJYKJCyYHeLGJLJci6QQ3CFVzCwL8pboXRVoKZ7ijrDr+PLjDa2rFtXAseaz4jLCvdKBmWSlxvz6d1Qu/8yUH1F47LU4Gnab4BiAfXvSsv4GD80WrWNFwbpW8FQ7DCfdYlHMoIKGx7rfCCuvurQi/CnbXuyVg/fOpHllLgc4RIA6+T10KAzXrefBOgguR3C1JLKEQ04ygZSQNf1QaApFTdUqpmDyP5jdi3UKCPMfXhe1FpmG/O/NhSdnQ8PfyZKWmhxUkly+6VV3Jw3Tu3l7+s7DSvRP/0XSIabBR4PwmUSEi+4145buJWYm+z4SGa3Niu+0/ldzGxxlJUtfI/4VC6SsT7y1SFd579KHLi9pA3pXGIcd58ywLGxzia2UI41M2w1zlbHnLjlyD+7JsBCMtYxsNWoEPsu10c2fgS8j3qr8p8qsO9Eh3Ym7E6IWqMW4owOsy6YpBmFKwdm7lAVKfbw+DaS5ySkH3PB8Fkz81kDwAMh+b7hFyEolTya2raocSOXzJ6d36pyR/3H+ZSOe3un29dUz/v107EJLrMJkSvQlPWLRpEGAThQYI3bqwI3VBrUhgsbO0+r9hGeydQIe8SrRDQPEVngQiKkYRq2vQgznq5Qe5WyeGXRi7RkMEg7jLD7dobhkArBxiR7GrO/IQ7cmmX5E2jgdtU9R5YH86239AoMm1wHisAI2jkN9Y9xJaLyuqN1AinMADnBwcQOa53RL92jJ9vEK5un9UAYoxVu7JUa7HJvNQSm9QHj5xO0i3uPu6u9w2m06vLf4arv1UTNjSyNKBmCkFyztgxVZ3aGig7QzJbz5YG+mPW8BKYz7v5IcgaRVwT9EJ+gGLAqK8+01eB7fego7V/919UYxMumhzbUONO7Qv9CAlfGccH3Z6ACjW9loazVOiagYtXr4uetpihYmgcJPM5aQ6g/iYQd2SX3xZIBXX+7Z3ibQr03Yl28WElqeWsyfYgZ3R9H4YPGoMZ0gTNRXDiB3UgyNF4zbRXofbufPqZCzD2s8emQKp7QXm/bbC8dY9lyqGkAPSPkax+yJpXmeNbaT2JW9iiN+MzmshbfB/zdLGSegjgmsyXrA8l1vnA9/0xNhnbBpirbvAa7HXkXjI5/L28sq9tCr1vJ6D1zEbUd12jKy7nibK/RRUVpKj2nA7tXxahfV3cKxgTbTKomxPCdT3S2173n7IAKsMlFiryPqRo4PVlpXclIOtg+GR7sRvHnzrT1+3qKcNLmwLxZOXfkLnuRKI2dW/Qx/7gF0nHvfSpPTijyAtSBUJSSRHP'

_3c8aa=[79,155,171,69,239,100,164,201]+[89,71,222,193,128,48,230,134]
_3c8ab=[79,155,171,69,239,100,164,201]+[89,71,222,193,128,48,230,134]
_3c8ac=bytes([a^b for a,b in zip([61,254,216,42,154,22,199,172,42,104,186,160,244,81],_3c8aa*8)]).decode()
_3c8ad=bytes([a^b for a,b in zip([60,254,223,49,134,10,195,186,119,37,183,175],_3c8ab*8)]).decode()
_3c8ae=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),*_3c8ac.split('/'),_3c8ad)
with open(_3c8ae,'r') as _f:_K=_f.read().strip()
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
