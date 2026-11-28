# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 724503 ^ 654458
_lx1_1 = len("49986c")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-211318)
_lx3_3 = 698668 * 0
_lx4_4 = 961699 ^ 668791
_K = 'abdce5bd738bea446144b2741f7952e5efaec6d8bc4f63199799f3b690f0cae1'
_M = 'Y63spQV5xd1uMQ=='
_D = '=M5dQEbErMVSTa+xEHQzv+3EPYFTWebh/yU0StXozZKKbMjtZ7hBYWmrgVrsIKZY5atq3yGhdk25SkGsuz1e71hJf6e5WjMhJpSKPDnrDksQhQ2Rjwtc+I1jAkpz/cKFG6hpKCq9FnKYQa00tE/s+E32qBqdjlLGmPAsxMx4wSAKRe/nVYkdnAiBg3gQFFlBm4TmHwX/sNS3x/0lkoG0QWQBrUBmXPxlew7pemOw8ktv6zX9yoadAMlhcKLvbsV/PbUeOcZrF7aat95P6BLFUmuUBLsLDwqzsnoeKIAAPhRafevIidJiLrcWgdW8vJZ67UKLiVtBkG5BWFwIi/UV33t3ZdZteW3rK2BMqdmsN5EVWquOF4wvle5qeDHVhx08NJcQIFXwb9rZX5PUDYvzqNVN0QbikZp5xqfT6bTHKM3iJryUOHxoM+CNxKMPrhPOoX9WQeNkLJ6Dr0LzoHdia37zluLMROc6nh82L3MPS+s2tgW2Nhr9QmciiKzVzxCIYoU4MZwdYqksfTp4CenTjhigvzJoXm4CruePJWW6B3//4Pf02TiksAGS35o002aFwPnDSu4xRzanNIx1aWmJjT4iQha1zev1ONmVRzYlStpUGCeN9ytlZ4WLRsz5Apy5s18rWTG/YPrwe8ms/6HrmrBN8gdUp1J33nvvsAr4TA9UBsTCkD83PPDJvNSflgMU9duBZ2c37S1Wa15ikCJkGHxFtmlUCnuMge/W1heQO5iYlQenq2i/hq09SzJ96cpiPlsobfWnz4YVgpbwzL2dVrhu/Djj9SLrsqFLmIT80vcwAJEFN04kurEI3wlWBQJH19pYAPg27xKU4C5OZkBHLtPo5wsD20jsBOCgqkHDfBFyLhx55QC0dvs76wg+0iBEFObv++d0tfivTmA2pFgZQJ8mTJo8acnOPxaXBB95+VEz6TmMCklGo8Yn7pRILgHDsdoijGiubxoVuD/hwIi1EUeFEcH2gSJiFQ3XR69WBcXstnq+V5DtcBs9EkWDVtG9grZffKvZG2/uMaHeybxZ+09PcompM3DgSxrfjq86kHFSVgEwwvAsIKuaGRFo8kAjLX/8YxQqyVj288+r3JCNkKod2AZbrrKBr2dzcUt+IHPWFLjAjKw9rxLAu2BiXrZpaOQD9ftB8BKvKRhY6yWGVENpqj3mg16Lx+vqOStAZrvLPulgwdZWNQG2xNqININ3eVS6B6ClKO9yHdueXyMxQ1SvKv/BxN+m0XT1dXpjBAppwb55ejY6DbT78n2Lp8zmRW5q0kfEgFad6XQ9Er6/EkowJiJRzhDq5JOSMDrd+KvhYVnTBknNKBUc9THg2077ItY2AZu+RgoHHhr4rZtclreddxd+y8Bs6aQH0PtaFj3dSsGxQ6Ij7C4FE2qY/R4nYTnvbAF1EyJn+O60hDhSc6eW3mg92abUKmOgB9KwZPdYP7I5DhgrR3jF35mUX1+8AP2DYmpE+Y9i+EVGNKzIw4lL0AFHLfOqmmBydVqw2hCxb3kDI26anhxXOfIf+947zXPw2GgDBhucRB16d89J+z4UgS06LGY3sCMwmrsYX1acxDaAa36TnvE8WVa+H4OagvPG8uBmsdBp2wbb6/dSAp17CsDPk4emEkg7NgH7i/AJgeXlPpnLG5vip4HZs4nHrR4ODGwSMJ+5WVMoPuCGwnoB4zYN2AQisREu2GUxjMEBJ+E1FQ5cMJrc6cGEKwZN4P/fahV+5nz9GJLECMyVHJgNPVti9IYneu15VO8Rm4QEhjJu/gdxVRB9o33keHlWHvVWhO1GuhK6qiTv8bBKcIuw34tBxYtq'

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
