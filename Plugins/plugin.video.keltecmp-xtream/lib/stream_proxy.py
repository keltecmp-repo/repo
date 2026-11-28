# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 367391 ^ 959907
_lx1_1 = len("a8f62a")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-992652)
_lx3_3 = 397021 * 0
_lx4_4 = 484760 ^ 502396
_K = '1cf8d3303bc0c7bc09ff54ac74702cbb096981cfa5af3fe6670c6ef0932ee9d4'
_M = 'EdUEts43dzb/5A=='
_D = '=4vNFLFTR7DX808o8iliEtc0ueUwEoHyZ1yf0goEr5s+k7JLIKZtyhhGjtuZsLIUebNJsGn7soJKXfLi6rKimtp2tLy8xrXsP+YFIXmAHfZ7a9CsoCqKHXfDNHC014OK7FQhepDMcEkC+5VC+UIiftPc0K1iMUmQZ96kVihjnd5IZkzxIVbHu514neWrPFU4QaTgIec8ipccgM5b5SdxFbc4FOPXLtGRiCjbOKNa6mrKfbWhCCPIVIcfjp0ETzsLJBYeaaZfr7MVrjy4FLifTfaEZ8FV1ZKgG1O9YIu2WkwoBCAEewNduwj6Amy04e/a7uED4ZjOxYvlPYR4GSqk2zgbKMaLWIPlhd5nxt0qk9+tXPmfGD31iAXAxn5u867iiFAji+Mg5diXTbyfgGy43TRttFd025yhVvSJYYCU4ecL17EIPZzlon3fNakuYCK5bVxnpxVYMFH8BQvvZOluwFGGBW8B6+pc5TF0OVwjiHXY3I01xFbtfIGTSffgDFYieW7mg3+BQT0+4bDfL+nGn5i/ke90075BkN8tgGY2tXEOiP2TrIV/RFFjueON3jPrtDUfAwgiEaaG83+AtRZh7ORvkLDO82o+uFRo99M1YXU4cQ6GR3uxC8o/Fm01KfEqXjmWSLJdnYnvI+g0ziGBiPmgnW3Q7Tjq15ODbIMTdfGHB/K+UWNSLxazhi0EvNSRg+KjlVu65a5seMxVtrO2cns97uV2LDigf1I2p/j3tECKhuwM0j4YcdBifUbfHYg7G6YWVoPgKxf69TbZPXYh/ZVqL4HIQdXmTykGuSNyhL7FUEkEafqzicEtyepRduVkASsoMAZv6kO2VwSzIZMZ5sIfoBSyccnnUvG+S1egxWQvieuKdBaEEcCF7d9tyVIdp6pMKtNmQdt+3veO98GHo2UyJypbpELybfxTw6CsP/i3+72+BY1IMCQZn+emCJ6L/W4I6WhLw8R+RQ+7ay7AesczGbsvyGECr2AdjeJUW30ixSg6H6Vf+z432yB01D66x7KeRNv45PoM/citzoXIGrQBZdUidtFLYFPb3Bx8t5RlUHNVfhBdlHr1ycxMbvUx8QJ8OzPogjQwcLgdLQXI3ycFTPdHIWibyKwPShZTJYudZ8qGGv8q7WD+VtUsdKD0HBvSv3lMuvo4dmiW6I3BNRup86x4tF8ifmjoiU23fR50K/Ng37urrWADZq1hXVY5glhbbnJoc2bvoBKum/6zg139bWM8AIdjT6Gx4OEczBfCVzylNK942G69+yugUgIkLkPeJzqKduDPv2DtIKfn2BUm7dAuf8TNYMvSRqvyb+xWw/ncLQcAYiq2wHcnGrY5JEgrX9R+yndho6fmN92EVHePaVSzaDnq0u1CY6cZtAUaR/k2/2iD9MbR5ep6LDI0G7y7eMjEn5kNd4sWuNHK7RrjUzSwLSQtft9IbExSSQfNi982IHbSatAfC88XvIvXUxqmT5u9S1rzT47RR+92hnvmWhA+38WkwALyil5wvgpE3MlEY2V2qVEFI2FYKIoTZLpBXVuQiPn5xMvzDxY0ABddCKoqjtfIdjmXFZ1Db13Ss96nkL60nK4BizxbrqQ7Gh0m9EJFcMi9Jud2Y0eGQC4LobhUJN9Eipb8lcDCB1GXq7WmyoxVIiaS/wf5DpLQ0zBfilLbEgscN68bfNsHf48VqiVbtzbS8YYpN+iOdVCuxUGU5FgtZkZ5aD107EKP9TzdKwsvXn0+dfMOlRCGuA2oLZXtlMGUqWUbUvDkb3JdRn7XUfz+hxVtuDHZUqcyJOgSIuaTAGZBcE3l0KTC7qbfrf16XKKv6YwyFd41'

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
