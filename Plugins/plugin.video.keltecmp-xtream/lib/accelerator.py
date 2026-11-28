# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 762922 ^ 834536
_lx1_1 = len("dc9fc5")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-201012)
_lx3_3 = 646937 * 0
_lx4_4 = 363972 ^ 385724
_K = 'c04ef124bf9ef74acd7b8729ff451ffaf5ee9b534ad7b2a9208f7108a47461ed'
_M = 'NP7+VEwLjLUYqg=='
_D = 'FeMaBlBVvFJj10BTBShwDgyXxFV6iHkyDUleU9UxVHp8/8H5+0g4fcxRPWX16l2d3DQxstyjWAr6FOafwx4OEmF/skchS9iiyAVx7UhJWpBVfNsSHkwUanVyHWxyXn/2DFE4OaYmdL8jC1fREyeD2C1rK2EvYhlKgp727RWVzGsu8L12Rzl1i/LkPFa0boz2vZUQ2L+EhxlmSK/4nHnScVFVmm3IwpyA0wDyjV1haZ1kX8hzJqW2LsSy6d4yxUqWgtZ3UMx00jw6SsqIdNMxsG7OxXyP6s5urSI7Mo521SUIk9d4aKDpwDMB1NS0lWP/oPIJ/r6h2ow9TktlZZ9wI5tjbdboznWhrspANStEky1qlqb7fC40GrZyRqHrd7jMeXzYGWS2aYZi8Panp/jHpb5epLTX6PPrKGKJM2Yf3ywD+gAFAbty0U7CAtZhmXFyR3A5hbgFc/gwH4o+40x4doWY3GL/A3q+CfaapK9i0Z4anA7nhn2Jd8v1DwBRX7jMOAf6PGDc+lA7l/NX0gMltWEi4a5v6S7iHRtPKxK7nVJzIgrdQP5tlsbwDgEds9BxBU26wiqlcQdciX7FQQD9lpp1BQbY3DvvFykrlGvdnMWYM7j1IAdOzzymrQVvCIgDfc1j5BiMp7kzDPdnlwJjWFNlY4p+O3fvj99Y1SGrTif7kSAKbc60FJ31zwdkMdwwCJmsuyKL5azrv6Ex1L3K1lbgoklPbSvXIQN+FzLmZt1Uo7wZqq+dwyTmdNAnM8SWpTPAGShXaPkKXc/IjrK/bg5j7W6y8KgHJWRy96uv4PCxjWW9kBaRxCu0fiRpSYExJhDQS+aEbL46zg2oxl6fYJF4IPM4mi2zaoxjTdoHhxD2EdOJurt50Nd8zqLXktslUJ1brwBn54U+Hgz3begKLy6n1I0kSqnYSUcubgtipCTMMZO62f5J39Nc6okvhudpPhD2H/5Vbg0ATRUOzPz55DMbXmkTVsvn26Ymdk0AdULzM8SDKNT+Yg9tanrCUGkHVg5+h8z/95bHgTC/9Tj9Ig6hqVo9RaZsyzUXkezEkUNSI5YnDXq3wfhFjBMW0zvXnFAY7xurLis9jQBzaygzhFO0budJvBMk98OXk93fNoyuSpqrYgE+f7/W+bLv2KUXxmMtTKiKf/Gs0pg9TJL3RnILsSKZ7jIbHCisUkjnvO3cTyyWrjk8yUiG0V3PKKZreLTx67kcJo7yB4uAikP3/LPDWq2Lj9wSeTxCjfCRtRqi2EugaGiXTKc6Y8qIABE+TCV1X1ZaS6xl+MIwjj84SLQzE+ymAzUrGmE+rMWNn/8H+F1RTkKfXHdZFSLdWTYW/KkAgB6xWI848jPq47QyzdRWhqr3oW/6Rszo8je62SS2ELJdwyFrv7kzfbiWdR1FT2Qzs6K0R2MMAW9K91lAAITw4+RmSVwrBQoaPfSdyKyzw/uWu09zqUcuI2mrqWuZNNbqnT4fVJJa7uU4aQLMIb1zRSlR8fYub5sp6R5JW3FP7U0Im5gqPI5Wi++UE2SGsh/On/EdPOZmw+L9OGhtwSAZ39CVFFj0zB1aRacj5idsPIiNrnN4PtoTJCjiu+UyKtXQZboOXj2gCP6xQrnZ+kHNYBhz6rFR17ijZoXOqyWWkpe3AO3yUjWEV2NqeMdyq590DdlQrOXbdp6dgW0PAhnvgrR+8C9dGjmhZlCmdCmHl+XEqkEg5w5hkL97FbWYKtLlRPoNwF+Ey8C5s4Xgrx9lrRxefrzevNRy7nNyF7kGm9I6dqgEXeLV/JUryR93kFMDimokUJ1BL5OL72H6kw1+l3OBxh+a+yqgoLpPk6QraSm9Um5Yj2bP'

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
