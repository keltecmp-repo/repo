# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 121967 ^ 657491
_lx1_1 = len("bdbf0c")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-702073)
_lx3_3 = 677379 * 0
_lx4_4 = 313112 ^ 314154
_K = 'ac0c0fe5558878f471406179b40f7d541d9a54db2fc6ff9dcb8cef303eb39226'
_M = 'gYT1HtzVRH2dfg=='
_D = '=4pQLapv3kBSFogFHvuI9tLnfbkzKmFfArtqKdKT38F2yB9PCU+8I0KVB0FAKrd66mbPJNyucN4AUPUbf6Nie5QDnmupIroy/p7eNeaxG7pCsntYVefVobFxVXclERE+iHePq+qt8Zoz/pRrIYX4ydgk5kemvVYOQxv0nfj9ee1i8B/BR0z5lcNycsj9weU/fE4DoZQYZPy04qK9HUGKIfnQQdjcUy7sBYgW/JscV3c7GdFkPjxLl2csvaatqjCrk3V2gCdFqgGkKRdaYOaMRkJxzrJRnHRiShQdwjt8NGdH6Dc31ZjCAN3f6TlcjjzHVpmWtljRSh+93fBm0GfILyDaxbZw+4HP7bVqwz5EHkHRG48jGtyDNh8eSQcc+gyU8GjDPJ5y950L2z3ILK4E9F0tmgTguE7szBQoDLx57PolT2vCwGevCQuYX56iJNPtzZI6fG07EXtpmn2JQm/76keDSjXZFZk4t8AjE8GyEMKK09XYQukEJ+gBNKsEfAnPBbc1dl2B7hK/rDwJfqalJTlmm60nUh1GpDp2yF074GsyzT4Fj9jWrp++jAVbtzHhbjaNFpyn8d+1jePJhq6Gtx8l0YBOYqqVBajg4rItpoxqvUOBxNWJTRYMDU3aJebH9h/vlbUYhHpNxpNwYU5XtQ1MtinUiCos0JSFrd/qfH0Mi+ObuzjZegF/+5Y7J1kwvjCkY2u75ds3312kRz32ecQfNSTjQgNeikI7E8klDUGyxZia0oLJL7IXBlzCeIomXGt8+ce4vsGE+PkFjzd33RYo5Ih8v1lzrRzx1Yif2abZlgn9XGpLAdtpbl9LG4PEglaUQpJi7Xj4oVaJYdiCK9+/KXpmtRoR7MfKZ4hfNYRRag/rr75ZHbou4Wtpie8/M5kEsr+6fHV0uTXTSo65RzeXqvYa1Ye3FzdHqPsMiyoj6KEiNvDu5hetgXJJNX6I/bqGV5shggWuh6ukpuzwFjupkdDziLriRu/eQgImQYQWTRB/+HG7dMzBX1prZFRwoXxwykkUrXb+cJxGkp7cxYS1PABvWmezp1uAREn1hIkXlu4IaiLUA0yME8f0XJNkqQSYiXbAX52IvGFT+rwMdUPasO7X14Amc8JR6qn0jl2wLYJdHFgJzO/f5U6wFJFMvglsmYOIaiMtOQLk7jPfzfomSrTyiUCiGLSn2MzPtiTYrW9jH8rYhCXAx/xug+XVIwHL3CHnANFp8KiccQJ1xWUZslT8FkEj91PpGSLPLeQy6/wKC3iPt5rxSEeNcMr6+sMzwSWSXzzQlf/2+iVkvReVoyrTAsH0YQz2Y+dGYolmiSENEx9Mjm/N2c7QevkwcfOGpT4a5JIZJrVlGSa4tjIiiDKbfcYcb3idyWw+jEd5Ur/yOTEeWqkSw5bKeGDTgmq42BkIUTLmpjHytQm1/kt+H6/uaoRhJaUg7PHD82Q8dXLXf0yCHbT0dA+cOBt/EinuNa5CY2jaQHKM0xZiuAVLXNrL/+PBz9CCQh0xFwO2qKgxprNdKtGaUuv1kDP7FJXddiYa19kRSsIfaMvLHEJr2GcP67jYDc3+zwUIwCl3PmldSgP0plZcY0ZTUykUZVJxId+J4ib6+tTufrqUbRQhKQeG4QuGWJkptgopTSKBNVV/nCbBrGb0GmYL0mM7eWgAnGXr8YID5APZnCgY47vtIUpu2Ui16Yf6wdCgmpowJ8oJPJpR8M4eiE+e81y5/GRVscLzIdgGSDVkdIS7yoPMbb5kxYFNJivZ9cxCZHXYmRis70nhU0OI1nnJWELzbND2IPqVxWZxMajaLRKDICccwAUEX8yCpyRIZO4n'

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
