# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 913024 ^ 888093
_lx1_1 = len("669d5e")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-585636)
_lx3_3 = 718916 * 0
_lx4_4 = 358729 ^ 294030
_K = 'a35f276c37c83f9ff871dee6dc3f62a9354bb2935ac90ce1e43d37638720b750'
_M = 'edeFbNbwTZCLTA=='
_D = 'hMuE0u5bHB8Kc11e7SCtkv6RCd/siBJcLA0jXW7oPr4eNaJpzlCdA2lP7oy+UH6uyuq5AO/iQFCr90eLOH3kwej4ePYM2tTAhH9VVbcubrsDyRAhSBvk7CXDwBKG+jEhtoQ1MDSlsFT1bBNJyHWLgKBe/Vfu7ZGNcxYkYOReFQJfyRCGyQKBOBk9gVsm2Rw8Nmam5nF10/WUhy7tGxYSrPOyV0kkXa1cZfeRRWWvR1RKT9RcFFznQa9qKE8xoUEqxCujhzG0VANV+lIQLp8arwHu3RQvHSDJsh2MSNL50erbEkIb8GwdehYjSoXpTpJCD9bEjxtCueOgeqtnA+LSaAYMDscDd4gjKnZ/GO2+vsCuYlF5yWdqsL/jqxm75ZhM+W1p0PVd3zIkYte5iRAzUvHFYr5mBlFv7s2JcZqXFuW7pstQMO2lyQtW9/7vvLVKL5ZFNGZz6rN6JN/ClaKYJCw0KrdSR2EMe8pv2Rk+AjuGGI59QIxJMnHM8rOqtVBIIikGX5i3NB9nH+HW0kRH/6wD7D03l5AVtBzTNBh3KdM5Dg/lZZqDZAK+tnfxtPQCpP9mF1A/5oajOHFkQXdLyv1/e4A4paKcN+UaEeZQslSU8up0wDad8i5HEj1IRyvoyMb7VerUjzPPtNa/BM/JZZXqWLajUduJqVT6hRDAD3TNOEua5uuouEAhsYydbUBTfIxGfvZdBY0hukpYKA2jZ+wyDLYaHCzjQVsHZXpWr+SxmQnArJ2nT6C02qY0ZdMArzAumWKnLJ+w6vmmD+zz4TAll4ojhFVzSP3mNLANTwfbXIeK1gq2wmg0KVuM09j69TavrrCmx/AJdBUY+5rSMStWuwhk3Ev+q7vVWlK5YEGBpqUxotsLBrwE5lN58K8boa2qle5sXAJXsSfln6Fuil3sqAMchgdlQegsJ1auWzgEftD6jXb/vKQBFdpgCDyotqjUoV2iWN702oM6Kpx71+dwXPVQ+EcdzgwzYaG3W62hP5a1VdlTWS4yE/OVc/arIjcwPNei0x4GqCl4ZbdZCdpo9otzD9jjfnVeUX9ta8f5irAzF6LTSSdLOC2rek/lHVbbL2lAUHYsxLklmTq+w77oRQ2LeeWZTVqZWbKsaQ6U7bL1vNwSoJiyoYL171uwLYxodVM8VBcZxJDNRwJJOp4Gxpc3IfIjWvuwB731oJo5U45FSkFVx/39iIsYEukZcHTUGTCE4x9f7/eVUDM5cW/o/ctEw9/O5/rqNhlQQDpRCi3o9hZvQWPQz2NCj/7URb/8t8nNznBMogFYHd6BDP6Hr3QIKQFUa49fpvK/0cNHhF2EftoIfuQm6VdP9Nm2vdieR1Hps1/5DrAK84A6kL/sOACquiPHAH3nhGkSB8KHh1aXh2vTlVzyhrrgwgjbXNG1G1ffTTj0BmUW0VtiZeuZEqlVPz6Zy2pPmcFJ6sdglqAjwc//UPDUVyL1XbU6KxH5XG8xvkPzA7ciQHRGw8zohljJRDpeC3QWBWmFum3/V/rVARci7Dak95EviuNd0dpbPmiaZiwQCiBtMLsnyj/Qjl+pSNnE/FUc1HcB0muMvBmiH48UmL1MYk7TMkOBEgAuqkKxvy7Sv783T1NCA+eveK/L7JED3OIDgmeDqNuDYhxAWnZtOvSO199OKUYqbAGEXbuU93dbj+QlHKOb3eonoEPKEvJJuXbKjJ5IQJBXqHcMMrqsBw20WEf1CAoK79nZJ6AGyZJ6fG+1n+TYHPw/zvmpeWPcFwPlvWUthdgtvoYpC/sedw2uVdznyj1aMUUSIFbggMySgeqsEP9OGfKGIziL4cZ3UKXO9cDUgfXA5m6pU+Ny1m2BlqaU'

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
