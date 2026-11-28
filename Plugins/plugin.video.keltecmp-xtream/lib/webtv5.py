# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 799196 ^ 716536
_lx1_1 = len("f33f8a")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-145994)
_lx3_3 = 729593 * 0
_lx4_4 = 268940 ^ 595622
_K = 'eee5fde2ec735540c3c8ace8ba9cd28f6862de8bc1c3e874b0f50e5d80d63264'
_M = 'kxqM7tis5qW6Mw=='
_D = '=MxTMuK5U9d0JUBvoIRRPGmX1pJFWC+5NOfYKU2PW4a6vvEvZag5m+Pirm/2uKp//A67R0QKOmFBYkLl0IGuNR/hZt0dMIOQSeYyMw6uRDKrXHtny2CJfy58nlSFtSz9q9hqkfGMeKvioWIjme9vuZt1WG+zdoKfJS01SCQfZYCpaaEaiRj+1jP3Xt/f3/P/aAxoGPkv4EYdAZXWkqbGs4uQfD8q3XcrGVBcl+mT+aGCX//pZntPTu5rXQE/TWmZiWBIKwpofpQNtcmkuDbIfDVxDE3NXTCw6SpFikYu5HsvVBIoZ4Rl3yrAuI/MZ7NipiMB1b4WxUiFcBHHfhgbMYqc8gRb6YKHha8oqSjstJQdA2Ml9fYwGYKZvjkMd5dGGm+YRTUOJ2J5OS1tF4SWr8RxaAMomRFyHKOvGbh9+/72+y3J8zmP4tXxLQxctN/mJhpi4ChrDEYR/RFmvbmUgL2atVs/0Mpjl+d7OXNMSVUxKTMJDsUOKiGORTBth7WHbOUSwSEB0Zp5N8MVtuNDbuzz6NzMudNZDslUaqX0cwhedOtMMp5zbURDCD0IxTMZoOqKLXqmrdG+0LM/tP/T4T9edNmdtCPv0diMH4+NeVXxjD6Lawztn4DkPHIV5p833KQZZD74p2mTYGRuyADi5tdwIgaM2/khLIXQW3kYjxtf+/zQoevEzZnvFFe9siqmdyKoL4B0K0aBhntYqoUPtgvRoOwbsuM3+f4JIjvrJE0DtrhibK/deUtSSHalb9b0d8w0t9dbI8eNJEvMei0nC1qrFMPHkLdcuhJzXHsCNLGvbX3l+z/N9cxcWqnMXypA/t4bO0hMUMm3FxnQ90HkDO8wAvsNtQ4vmavF2CfJvElukUI/FhV33orkcYJ1nqBQyRDXEzRZ6rXuZDdz6QFPflfO7tqHAXh1qzh3h5FfsCfq9+G2tgQJudNu4/zuZzlfW7Kz7+x7tKowWtvVMUVCE3TlKA4Fq4tlhmIoNu5vwh8u5wZlLv58hz3eNxzRxyCTS9H4ERe96isv7ITky9+1klf2BedDNyBDabXAZZFudyRf+7nXoXviibrF0kAABWuvHlGBRVnDYYzcTS8/1kO83u8pesoayFLSE5q/NbqhOW8YVvm4c9wAFE1idNMVE3A/33ufPrh4bsQTuGNJx1eAq7WtSZnVJSzFli89GGQ7nhIPUOisUN0MoqopgXJAeEo1Zd0xDqW/ol8f9K/4hXWJIsew1lHUUszaO94gY5qYuBT1UOr8gN3pw1aadXjlodHP5GlfsrpayWzYcslpyKhp/Ux0jdykeuxR8iMSaiKzEdp1mTdrD0qMg4FJUsBnRGROvxKAJGRDQ5BzCdDeW6oQkvIMt7WeiE8Oety8McBJkdbA2152NF9RewsJfiYzdukEOJEZXkNzKNIt3g6dTQlX9BWYGMzPdg1fP9MDAGQKYt+jI+AvYZkZCYnlV75Ed8H/ZEUn7bqZ+0Q454XyQRj7wWnJRWwltVl5LT64USjAjMmwOd1Dy5RZ+zsakNtd7uRcTR3AO/tDUnyCK9RpDnPC613DHLW2Z9gMOodrKByeADNtK4ZZuCHnt0kg10ynnt0RqtuYupond0h2hk3AIAcHNaCeEki0htUalHpKQOMtODgPM6OwBWCP7P2hfqQTe3trnQyJA0V5gGuaPL6M9gvdaUqRMRLAWS/T4aAOcL5Wsxt+cq5aI2C35KaqYhUnTIgi48KBHHk+PBXA6pDQSP+k1yCBc7AJT7Qy0YeJoDsMRnVXIRvO7cQckqzNWRX0LqIRFHX+duKGuGrSqdWFrVe8Y+wORVay6R80'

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
