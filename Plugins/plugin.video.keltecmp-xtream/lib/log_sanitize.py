# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 390166 ^ 638550
_lx1_1 = len("98aedb")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-838207)
_lx3_3 = 397677 * 0
_lx4_4 = 723168 ^ 757779
_K = 'acf47a7d55482d4efc063d63a52b0a33e64242fde76160a88156e0c1aa3fb013'
_M = 'l1wyOWjzk6vMSA=='
_D = 'mfPPHzHbJiGoL1ik+O+HnojOa0GJPOblsKfZ8Kh7cCMi6lrs66pu+7TZ3RjdUhaZsEO8nJlAnr090jwdZ6wNwE7ZDIori2ccpQn5C5fRLyZc+m0eriBP5HzfUzllFKpWpZuxSLeGoznUi7CZpsaq8Rc2x8FNRd++aI5v32s0+BCSv/JwqFKh6oatpOl3wALyMx9CUv8bF/4MWdtBcIf4ygBUq2dZmKblk0LuSRaPXAjDQyHrdnUIKWLd7fCw8tZ71v37uTQORMFFzMGYS8/HGakSqDroxmWIOe4NBhNmGaqRAbhJcGB3vVE+aCmveyebdDrh7jZYwQ31xa62UhySywRPlq2ypWzFS38RBQWSAcFseM12SB1NoUvEwUZxaTuCGqQ5RL3kSNVzPURcNXAAqiuyuJki98h+/Vr8XdzEzAin4HBe7EKkvIHTPvpUwSpkStAAvncQP1EAYnccyHVf974I9ISVoHZiQcRUoV3z+IIH3fs5yaAts6Cllv1qaQJ2pXsVaehqhI9m8uTibySStYPbIzLmxaMVf9TVvEV4fH13qeLyBiZ5jxHg8nr4f6LadvODZVgWyneilmSU2bq8RvXFCJcE2qpZstZOwklL8EhKUT+ePW/iEbFOwzYOMZUAM6NSZXF1okW0RZQsPIo6N9XdsjCNdnpUrT0JiEeKWBWSxPilo3U0UZVoMGiIUTioj1/VcnxE2BwWwRTrtR/JVmOo+5mo2JJUsmw9pZuHtvV0o3Pctzk2gWbqfGkK5wBNR3Fk9DvhethQK6FarSS/SECIJzXyUws559mf1ORMxO5VDGlGmyueOEpZr/6GFORSivpbNV6EEKhzArrv1s38GYYJbJhcyUk0M4ypjKZnOO6d6T554b93tPw14RXZNBZVm16fPK9TpXLoGQSgTdrOmay+ys5kDer3cY46pkQiF6fj94jDzRu/r/QCZwrTXqBfrRhVpz00k+0j9/ZbtgXhG/Hcr+l3eJ2/3g0if2FtJa5k2mgZ8y01mm3wgRVpIXCSJoIj+uicjtFRbCLiokAbWpHikLiAw8QWZ5A8apUHMpT32PGy8pcOeZZOnNNfiYYqNqoeOSUhusoXXYEXb1xF70HtxGvV+5T0oGASgLJ0IXn08UKzdsienCMpUE7FSkxuI5U4YRlaaHZ912diF9z38+jXIeBvaXcqT8s2gopVz+BQ4Ws7aauNzJO5vUdaHGO7zz0jkIgnmVcGnhJWxQ3VdjXWRnpKIBJ9oKCrUe++IrGhtICocuxghEFo+xczHZbZUN1jHLAUsCnyFUjnZsjVDuIyUfVPA/Ve2IXBDVPGzomkip2Ko4pZrUEUGt+k09BEPTLYoQYtbFTpiBwIiLyRSgHNjwFe8bZg+0Wr2V3bFc2LoL2fI35GpyM+akS4tBojcey7Tye3vbcnFkLGsCbOWkD8XJ6Woas3XYSpyEK+QnSS0wxCG3ZravcZupwJRuzpvywfv6EA+GiO3kaGS5BAkHDxenVgiIu/CHT5VcV0KO/uzuXbAsEwaBmqbOgbdqOm1qxG8BOcFVmbi8daB9lEUpIVGWhKSvqL7UxbqHI9W1oDajmih5S7CBRoFMdGD/Su2TnvOkGZV1Epfn+c7xttypMvuRDUALm33wZu6bRW910qItVUprHHGQungTDQ2Pth0fJbziqIYeSp18axm81W2PF7/r0h0c//DDiwf4afN2nOzdqdlZcToONY7oV39ZFBcpuTi+StWA0Pw3V03YdaM88wxjfh/6uVcLmv+6NQnWHStIcKZEIIPvNE7wnPVXctYwgztsJ9FLDcqoeBXj79jbKd0H5euFdFG//iwy5kvyqjjkfqGEDP'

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
