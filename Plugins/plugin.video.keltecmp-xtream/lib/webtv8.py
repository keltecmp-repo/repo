# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 846608 ^ 920201
_lx1_1 = len("7f2af2")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-632299)
_lx3_3 = 647518 * 0
_lx4_4 = 896297 ^ 303652
_K = '037b179186b90bd74d46ba26bffdd00a1a0c17f9c8ef5c7030b81c9bbf64f35d'
_M = 'hg7mPJZGXrL6rg=='
_D = '==gISjoYMtxUs6NfPpAdBOe4zj6RYGyAOiUpeDXk0/M608g2IKzzJq77i8/PPjWS1VVWNr/eBJ0tEgJ1Pt/JfXD5lmaz1l0PjiPgiFzw79nk2m1We7O2gunocTG2OG5t+i5Sjr6+MeofbaX9yR65MlfUXUjlyMqlq/qYAJRki3rfwxm46vF/+DsVjVKGmz/mz3Ul5yUYf8X3vOlN9hX22F5VBh0Yqzep9tSd5j6dFMxXmJd9mcS5wIvMzbROoEt0wuMOzZw5GKmBHrpzcYvQW+XZiiQDheUcEjTb8A/u3OH7XvMZTw/7TiS2n326N1JISuFlIQT1l9rBfgMJZuXBGrd4JxZdAC4AfNoaVL+qYEPAqPLPzox5BEHuRo/og0YUQFzU0Y3C4wtmJtXHw8HDvWPMqBG6cngCmthjGq9mX4CbFQObWDQLQrBEWUhVusG/oRFwwUD9w0AoNSJ8JtkExnOmlwZpua4tCmy9OLgbUZKFvbeVNxep6VJ3bxNa4Gsfn+7kKqNWdI1DJLjVjvAlIt/wHNQmR6wXTYMJYKJE+huRqKVVS7Ih6ntA7RMtGnHl4Y/hZ7lX1MDqdHI9z8pEdeiTfnlHy/4U+53dRFVx/OXyidKfl0M9akiuM4GyKZKofU4CEggQTqP51jNjgLouNezu+vcRvJinmSvngPsL1xl1lXrtOn+0uu8X5VdJ+WaPy+UDFhrNMDF4TC4EL/ETr/IOGK1A/Gs44O+5WbdKK2/w2O36p+7r/er+u+fBZWNtt0kK7V2X1hVkx0rqoYCqfVT7Ikx4uk+S7fkqPH22zE+LmPamhFvxjljnyz1z/s0C6IRtpAB0PJCxtUv7yN/cJmzsQriXnw4cNpuIYotKLVXYpOehSX5FJkvKzlZSm1qdwpB5g5yQpMf7otjxiq93sSxCbsMeSTW5Hl+m7H9EvszfALUJRc9I32tSy8rCaM6AQyfkHKJaoHDNlKBDSsM1Suw1vSpAjrYoauUYqwX/lJgWPtkKK6R8y46pZZ408Ta/QEEiSDn5QbjjYRsI0qELMk3RcJP/NdTj/kFgK5W7lm9Kgpxqb7wdnTJy1Q8x5YsmyxW1jIRCfzHhUThKZEPMtunIrjIdblpCUw9RJiUBwJpE1MbaGHaHsfxYAw/ViZoqWmLV8E4KFhWuWNs/7Fwq88PhB/HekiaJAPXiR/Zp0MIKP58MTcjaO8y3BlyYmxwffoOp9tVcOP5BPZRecrKWMAWbl01DKzVmPX1Ut6QF7wuyfXBSgY1d0Qlef6t2FBqtmjn5J44FWVgSdxTBpF5K2/viOJVDUIj9lfI0qnVXt+9cTsL8Kv4bUMggryiCM5c8ljKSqce4f2gp8QzcwiS8bKBcf+Eu+34CUeeV516/u8IZGmVGKhJgOKnKEpmBJf4w7uZWgNQWFwglsznEv1Eb0S96Af10aXrWlaciBieXkSrKINt0vIyThS4t9KbkTGx0qA0Dmj3gxwRE2Ifoq8AGkqzQ3hO+C0J0459FAD4iM2vAiZtRkwJER2hyoJMInb+6wWWIMSwHkQOrov9HDgrGd9hSJFW5UsYlV8aGpA/e88QAR2QYgzMgLjFWYe7gPwIRT33TKE8Vp2HvrJ37Fa+SA+lSvpR42vcoyzM3MCpzVreh46KzfRksCQILnRSVeaZgDmbbqY2L3YipY9LBFLmVWbKrX8qIgzAiKuSCMDX7AS/9+jxchglreo7bXjhhJ8kPGrLWQ8yixjg8aJUg1V1qcaO1Yx0nk+sEIQILgX2xiKasLq+r0i7ZvYCrni+eQOxIrJMT5UITh8Co7IB7hXruQ4CKFnOFNR2tZxV+'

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
