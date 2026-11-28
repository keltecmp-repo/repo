# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 622337 ^ 730308
_lx1_1 = len("5bf7ce")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-247488)
_lx3_3 = 859429 * 0
_lx4_4 = 309447 ^ 143898
_K = 'c199557143b4092d3c5ef11b0c82e81dc7c6cb2afccf7090cf078c7d409d0d0c'
_M = '/IBZxNhtRqpW1w=='
_D = '=gz21/nPfGk8XVlzk9C2RHg5wwtt1NMH7ivS6rh94FE5bpxda0ATiO+9pOisXOr9M3iON35Wwykos+kdk0flXcp0WlQUKMkPe35HsE9UlXbxNMCzWFuhTH2gyeF6ao2kV1qejFgXXoFEZeuvyq0cMUguZu3iTDykz51o119hH2hsYl80LRcZffSPP4ZfNCuVjAjEQ4eGXD/m8Uv4Wzx/i3ksWTazCtxKycdTwvNVp2amXe983YwaNLal3/6DjIMn9waNihHXwPh9uQR71+a70SJYIfBZuZ685oqtHhZNsEGszSwgn3lRxwEil9vt4MYrYL4/efEietpEEHu57Nctjv/a+2js1ZalRnxoghHwNMA8U8VTS0buqMHCmImu2o416/ip6S9e9Z3arzGK7Kqc7q8Ow+C25YV8UtYoI1eUXI8dAhdT0edEn50GADMdbKmxgH7aRS+6NYPBuzkWWBmkWrwHbmaxeh09BIV93KrnuJ/SjXEp5Ztdgv47vtnOm9OsHYO7KMlwaoZPL3GsX/qS5z8d6Ib8yUV/6BqY501A7yIvYXEyWROGW/NTC92NuL19+PA+ijqS1K/8ZeqPYeEuv/ov4sIZPVDWEeaGUVaCd/qou8oSlzcS5VD5nWLXyvZFsDxgvCvBWpPuNbljR+EoFMboxy2pt3117Mk2qrCJZ5/wJ/Fm5gH7vVUOsPpi44ZgTslicJ130TCDuxtoWopFSccD2oSSeEmPl5RuLT0b3Rj2G+gJJIauJGKm0VU4z2EkfsX3sMTCbi7ua0g85XgD7u3mNRBmTc4rw58QaX+NIk9Eb9Ob3RsLDAbclXVCM8NccK5uZBC8t8LEJZqRokH+ik3aSfSr+/e1dRs73QsO65gscNHFhnVDHTqZE871iCPw2bviwmW1hj+DE7G3AUndBqAH2mGHpJTGe2lnE78LZRlOwu7wGZYOrJ98APOgfkKZLAs3a+fVB4nZ5foY6XbyrlqnExk/2V0OudLEhEtIZAKjuGHtfIACXy+v018+T5XQLTSHrBwlK0t0+J64xNBq3k5t7qoOSdZUGleU7LVnyOM3QsoIcIeG9DQyeRhV40IMR/wUp8tYXhy9cqUozjctnV9scr6HS5EhqrZxRgU6a5VNv2sBeKle+Ax3zukrz90C66FWYoA+pNgGjzPjJyV/yKXdPg/DN3Ux9AZ11m4kOx/4F0HlGilBnAtwGjpq+z2fdjGdTFpG0k71b08nAibWJEG1mSaHedXmHc2X5Z8/hLAVDwmehkAHXOppQlC3ttfIi1ycMJbUf2UdNZkyYXtbxgD8onQwPZbxeUbPvQTrzIvG5/j4/Y2WcUIckueDRDrm5E1mcG2rUSvAlIsmyyTqCRxjU/31KpKuPdW6mq6KkzCj17cw6JEmQR3QGRkHuY7GQMDe41FAIt3IZ1G+bA0XjjpNnFCdmAMf8VBQsKHp8+CHIw7cxA/ym1d+ismS4Fl+gkeHFIPXIS9gwFXa3R0Rqh0ebV8abHDPVvk74bH3C4ntPXF5tuW505FSWnAZj8EEX/BDfmmlsmlpv3/UaXLVtOhsiS152vLKaJirXJZl2MuRXjA4D4vN5wX7+gcnPEq8fFVoaqX69pDJyxRDMuUClPEbC0MpmyeqDKdJkxarkJX18okxyVWXYJyrCQhXMnBG0SYNfSycBfL7NzHfKzl685m6NTDKGUiYtdlnF/OOPdnItWxT4TdHg7AQPC6VeJ5+3PVobedwD52D80fFy7NsgRKaeMvaSePfb/DV5Y08r1Ju8URRCLT+P5u7lnNh6AWCopwK4pnRcDSxbyIQBo8P4Rbm1RACqUkGP7TkIFXm27Sn'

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
