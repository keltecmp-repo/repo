# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 777726 ^ 347472
_lx1_1 = len("ccc8e4")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-382631)
_lx3_3 = 298706 * 0
_lx4_4 = 466828 ^ 693800
_M = 'h07we90l0wpXGQ=='
_D = '==AZmC02EFjm603e+3RlCVaicm8/WTKci/LDelafOvnQebgbKXxex/cTBk8EcG2/7WE0YiqSkbCLiYl10QPPG3MkdWE6U6jKd0068q9RpCLtT1t3dr+YFKJno4gH+TUI0ZiDcLqU4PsEo+qVfHoFo9DSveKQCWqIck/4A3A3uab9oIhcQV9rl37z84xrcKtUZAWPaJpnPZ4xe8xgogrTNkkAGDuqidWIJ0yXR5dYEZnncmCn65lnd+cTowAAa+SqZC3WU9d49fG66MAtDZhHe7Owsmf9XxJ3eVAJ3DUFWbVpZ26fFhKlm0NUPLTD4krXD05BxhZRBJrWyzMDTx75tTUtv/42xwJzHc3uLlCU2qK9qFBF2arOGqY53AHIRtDamIL0oPxT96hdKgQMlq31e7A/tjKaS53T6brZfjs3LuH7Ukq07bKZTjVxEluBLcg7zQy7gkFTg95/VVLF0UQhj7HU4w+bNmEJgW3uIHDs+iw79IQ9SQKjbnS9aMMeAvaSd9nRAh2WcaKh2W7A+kzNYYRY1D88SaEMxNlvDwbdvRkL8n3xZGnaAmLKIN/jTWyLqIoXAc6njmaSHJtzFEsAfYUDAyMI4oiK02DDmhffeUFQRyB7H77eWoUG+5VnxDMLmvxMPaIs3jjoGxZd2oLO2dwhaCzHg7gQfD2FxCKa83Kt/Swr0YOzjsZ2QN0vwygn5NIJ4w6AtYN/2dJZEVn7xGpthLLhUZZvVMfMlvlOTjYULdjXe7c4R8t2/5tdvTwq3wviTBRg7pl+eUVp1PSXWuCBFBPV6nvZbqLbYUr6qvNMpR2KrLe9MH9eyvcUCXk+uUSYArAcBqNOZXrzJUJUPdh/cMgPUZ3N0Z3lovjP5YWY43GP/z/7X6vuUK5mCT7afyeq426VrZpuDv87NYXUGNi4VcXAPryrFawfUvZYII39s7GrSnd1NigNmDprH6Lg8xCu1HbfnTC7fWwQT6XvwfkGNMJoFmCfhn3t1umDZyerFvlYU1OI+SZ8+ihbwpc4o5OKfXSwHgYhzd05r+qD3GjJqXIvEq9Qm0ztZnwX4tpwBpZbXJAgGzYruueMOAo2kKoEoMrC2hM8xUpaCLAjgTX/ZrcFEuJ5nARk0JKBAc/lQwSg4f8INhK91DFxAMu9ec1J+N3z+1la6Ds0/aFlaAFX7OqnTtuHFCryQmn1w/p2gLyiUXRmoreQaMuJBnC2tXVTy+2VfwMbUfSX/X1UEpNXrRsgBB6poJwVSUpbnjDkasxOtlWxaut16b89q0sv614aca10kl8dAXf+T/cKS0VvkTlztc3CqlLNlJYvCeZDtPTizCNj/cR0vHLrrIFLtj86WJ7L8HWP1Wsv1ci39FrvXMSvbH56Or9M7kVgLZLo0yMCKvFqIZ+z55n6/amvuZXZKoiYI78wR3/l0+XDM1i9L+qryfWvAfAOanqFsz9CwsTBG2ZqlgnHcCfG5KmrwFBRiz7SP7H5RRPnJTNtCW76OoidLwWY7IbBx8ns3ReWVcDbi65qL1yUBebSnYKM+n/0x6eytLXIPQu3MuekB+eQnLCn/25t1l1ZFvf1MKTwAtHWwU1QVQUAoY2vRBXIffwTwvqB9WLiApF1tVEZ22WvX7ni+tfCPhhtQG73'

_88aaa=[143,49,36,89,4,188,253,177]+[4,152,134,130,116,223,139,32]
_88aab=[143,49,36,89,4,188,253,177]+[4,152,134,130,116,223,139,32]
_88aac=bytes([a^b for a,b in zip([253,84,87,54,113,206,158,212,119,183,226,227,0,190],_88aaa*8)]).decode()
_88aad=bytes([a^b for a,b in zip([236,80,71,49,97,146,153,208,112],_88aab*8)]).decode()
_88aae=_o.path.join(_o.path.dirname(_o.path.abspath(__file__)),*_88aac.split('/'),_88aad)
with open(_88aae,'r') as _f:_K=_f.read().strip()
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
