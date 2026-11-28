# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 600955 ^ 839812
_lx1_1 = len("ddf538")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-529554)
_lx3_3 = 641696 * 0
_lx4_4 = 304073 ^ 737226
_K = '54acfa226281e53c05ec31ad121a33552c1f52cb88ae910adcc50eb12fdef6a4'
_M = 'vuUGMjJe/p5cxA=='
_D = 'FKEo6fcg/W2iPVc4l+psLZ4TjEc/j6ZdL1HPX6plqg8X9v1fBr3YSJYHnqlV06DPG4tOYGWSoexwg67qSi/jDkzV1ijZdWgXNItH/DPK3I6KcE9gl0+6bD45YlV6NdGYUpb6zRxCJFzkJaz7sU5XJyZx3tH99LbhUYUk8P8z6YJd+Q5bOF1K5LrTXBE+qUnTjCq1NhSp/3a3GL2XnNYPGi8V8oXgxyQRNnphIjNvo6HlnylUBCwXLxy3C2fqI4S1iwroaZDvyrVfrZ4trq4pZj9dZRDo/TWZOexw0YKyRaEOlUQH/VueioI6ldZfs9fm7qIYXo9/StjwZrgNGCepukFc+PBKaDmYzJjZOYlBriE+SArJjdS4kNC7mlXcoC1vS6F3GAkm4Pi5vuQj/odTgacJ/1N31rOCWDzV3lXbM59hyShei/A58BTng2IHS9RYk1yDbQ4kJnx8xjcUsOU4jvsr6CQFA5/k4RWU/LOByXKtpQqjJNVNngn8X6TL7xn+wEB6mcuxbd/G5NO4CCekCcNIuyjW/VFIFYEgRZZ0HRuZ+0y7V9l0wvkcxC3C/Fp8u14z0qvtJM1tsxzcBngPu1aVoHeIxMnTYFucY3W/ImS1C8/fqaPU/fnTWdG1hOh5/jDGnpuHEOVEnflUYTxVERTNZy7VTas2gPw8v5js8hLKGA298Z9SW9Ir25J8ihbUPM6H+v/SArGyoJagEJFBYdgmmLjw63fzwJ3HZ0OqhZXx446efTzszVeP/XlWQWBFjwnT2OfVUN6/Ndg8v+Fq0EQrcNXEMGWoQKmAvXOWfQRgHBDQQ/guWsICU682Lhd+jy/7KdrAoDT4usiD+F7pFk/L4WoqTUtQe/x+amSZXEhiNLgWMcCyF/AIGtpYsml+mRzW7bHo+zJ8HssXyUfOQDOYfi+255uzpx38HSyJYdNChweiOvM68BR33vB65bb+k9dZbhltPUPgmSOoZWth6tr72YJ/c3JEPoepYLLCfAPlHT4epmDVppe3DZJ+627O59pov5x0Uk3xjDDjs6Bx/Qes8FlFJhkm9/pPMRm2ftASqxLdYGA+csk7n4wypqmJygovvxidMRyL3XTv44oIWPoprE/ziLdyRS+SsIf8rsAcYnX8eu0KhvDlMTNBonQHyJU15cQ/sQbOLDRJlC0ia/Te0bXhyVEZL/4XHSpdlMdVjPwFSd++LusKvqtGiDwmwg1d5BaJgeIOHY5OSRyE+PCSywyMJS+bumffsnXnuVytTuugEhb3cEo5HOzJBSK1XD3GQSt8eOjUp6Gjiq7XfAA1XcKCuvvtn2355pyIXxs/ISx7ahjmhlGzPhscDTqj7iW2kigfo5BfimnwIW38S2p151BGj+hy5fhGrIDXo8rmyExefACeiNVx+GOmMfcxjZzRX4hTrf48TIh3l5zAnf2tHEC8y9akYUWFKc0TnKDWQrRUJWJQ17yO5JCF4x7qP72Tra98Q/X6Ot9rpqmrAFQY7xYd1K39Fjbf2Euy9ii0xKxjPnE6i1d7QrVvYeXyTAkLVPR4aPw12njCV0B17w65nEHKiq6P//s8oDV+9t16qjgTsXV0jYThPMnP/1EJYLyuRL8KFAoaG8eDWsPYe0GSht9T+wTZqmswulD9iYSz/fkcE6j1TIN9RhHdxKvVR7N6h4h2JcdwvT7ixdATGrr2G3Rzc5l8BCBIJ+uwCB42fUocoSw4KX0jE+T0cd7Yb68R5wHzOhvsS8sDRnQzeFXNCD+Rp1GrqxGhtYUUW+P/bw0pht1CGDnWpxaigVxXmIomxZx66CJy+TeSwzl2ltq/xjMOAis3jZZwikbxY/uSVEHaEt0Hy9ro'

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
