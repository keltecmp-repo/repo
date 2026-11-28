# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 597330 ^ 976378
_lx1_1 = len("3951d6")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-211755)
_lx3_3 = 388575 * 0
_lx4_4 = 590268 ^ 239581
_K = '7d941c681e19cf4ffd31725f976d5c18bb9132200ea02d4213ed9a0b631a3fa8'
_M = 'DV4XtzjiO90Q2Q=='
_D = 'NUOIVgRg9Tj/XAcRg5QEm3SNIEaKZ2RbooA2jmgqj7FX5lvmT5E6np3u3ty7DwenXdAI+amA+t/3+mIbLz8baKQabIyft06Q3OdrhLBSWBf8dxmGwy4BA+y9ScCAVUZOUzuYNbdRuqr/AJmYsMngO+HYjNPhaXC+5d/3jixjK4yrqhpL6goxhXDq3aNJvfLq+M7E/4yn2LrJ2gxzxWA6Cr+Y4fDFv1bYgNMg4TharchGLLx2d7SVSHmRTjILN3I/GJvYcwFDr894klxQyWnvXWQFh0IcPDpmFkYYmOquvqq8vIZfYGz3Iab1Z3+qiVP0Jp3VqeLEdFTQ5KUPVxCSLVQMifIC610PV1JKNmfx2hhC2JPzoAAPumcJascM1WaiLo2I1+MKnL6dVJkmhbttKzP6YpQqnZ/6FAJqaI3tbeJxkZpeLaFJF69xWw7h8VJT9UljgdNAlLAyFr8vCcNx8bynRI5dCd3hYnsWHiKnlMq2hyX0yKnaVik0XlkSo9Tv+iPwDskQhSuPDs80AP6Gn2isBRFj8sQYVtAPENriPAfD0s6oT2HNy+nSZWny/MKxCs0+QkUnCx5c1z6gKuOi7M7QxKDtt+yerCGmmMxD/UqJk0OlupX8h/HqhW2Mm1W99a/tAlMpMJdQW1p/+cQ1sh628yF9IYW7I3T+tGtzpy8aoahyXJ8ia9dbPlvFUF1jsJlfz5aY/0U+InFFfTmYMrCQCJVJlBc1z9HI29pAWM3rst7FzCmZli1z7Ihk20+pa04ykO0199QD5bmVXAshxkKZWh9GKCNoUxBNS8FvtwzXpxs2esMqogEc/hitg1sBqdyZApSSXYIiBJK4JT6rs/MJOYDTiExeumR8ewu3jSUlVJ3DS/KR9yZ/JhFKmy8kC5ZKgJrmfRBNDlrP+Xn+Q6gv88BLCfsNaJcTGARTIPRzx+aq7Ls/sgAVxypMyKPeLuK8H8NCdu9NPXKCtW2qbXFrHapMBrIfjO2Cd29YGt+ULA7w5kVo1QFNGXi4AccuEs9zNX9LnHzJaqwlxD5W9z39wQvIW8OhNbS5YS6bGCLcY28D+grAg6N08lvu8XAUFnSDBYk5MIN0/JDXDT0qIbTy3HxRI4A7tTYQ/fzDflneEKYmOegALN9Y7zeUtAbisdPV9kWSg8zv6BEHTAGEMrKaualjil4jjdLOuMRoovj2/cH3zxOnisczvg1/Rlr8WQ7j1nsZHxbJvBlnMB9TLuTGolfD1JetXL1GHOTaGUgS232RcbRlOt4DkxJIE5SRuXEahfesP8fnatnEDIOHO/ph+ysaptIbkVkcoz7tGH8f8I6aeyBl25aZCMWh0RZNhtctlfkvkGDbDqy72Og+yuy7c0AJj/GRCqj+f6RHJjJL+aaOXKisxjlAUrJEoYHnRKs4VPwKPqE4ti0EcSvu16q+x2WhXpMwnP73TlRggPQiM4oifxXwFm0O1hHpBWzkfyLARR8hEkP/JjCtcLMEiZ/UKP4MCI6Yy+z+u/KA68gZRWXBmZDEb6AyRXPMhqEpUesWf8sIQYaBzhdsgMQo8HOnB+QSdx0YgRgmccYkEfJcoMrIxwV+udZ9tn8B8ab3UnALswUM6gLgf0psFttGXsmmG1BtBe/QSozatQ4mdl10fK9z8MsZ6Jdooe7ZCNaOfQEYoYS3zVbU0WZG3g2avCFbVvX4/cnA+RLJVPWa/uGzs28FW+MaovpQaBVN8sg5vBTUtDd0x3mM79E3RFquvQ9IGNknUAlSo39GrP/7Q+aJY+6ieN709hlhDP8Q6rmxlikaxXSHbIdwMnPslt8F9VjRygbXVI3yAz5UEKc9lBAI80NseI+/'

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
