# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 568970 ^ 191364
_lx1_1 = len("d7313e")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-292258)
_lx3_3 = 347520 * 0
_lx4_4 = 353911 ^ 619855
_K = 'd2f898076fbc6c84726a91f8dc129031b951f7a906f1ea8b76758144ec2dee46'
_M = 'HN8lkEuv6pVhrQ=='
_D = '==w2nBKtP9KbWl6y754vgYH3+e7W3TRGBasnER2mp6m9J/kCdR2rnhDm9xu2DV7olJsbfoO1UMLDBVporQQdE9PQbF97sZGvwDb4Sj6Rgp5r++GuR9QpFh+xmDvzdnLFlcLve84IXQ+Br3DfRRs+kBAnqRRdI0ulM3q43zUuRL3yMpWVgtUeaY9lIOVfQkUEjqsFLmTN7FMa06h07nu59Ki6dx60LPR8QPTEXtCeL5FVInX0OHeZUWfHq2r2uQfdoSOLi8W7DqlhiUDZ5fPZetTkeEpZ3Rrg9k29WdSHomcIGfvkGVn+W3Ozq7spW5OLXxAeKoi8f2qBDbP/cU35XfMI/40xZqRYoceQGOZPKrnTc3YZgyl/ggmDfUhuKHnu9/uXaDgEWSwfR6kCitFY26F6VK0yBeMkJ4zpD7wlZihITSSjVP8XRqjxeOo8a7F8bRg29aaywflDb0bM/nLY+5BsodTuZ92EvNlMC3Cfo1JH47Wa1dy2VLI89weTbBbTQgKINGNC3rRo0Xme6VNVcvK0yQnc0rKPYm2HMw8Wnw6TtgtX1cRWUAv/nd4unGSkZx2wg3eMlTxXBTbwPnMNeYrxxqqHxtbkErkwKGez6T3VO86lxpoUTk8DwA0J7hZqvqvdd6+FsqboIJYn90yuytmlfzLAvm2LYXQ63LUDir3o+ExzIgdIAy17oFwaQdOvSWJnYG2SOzHZnkohe3jII0HbitCKuhV37lGbEai1ne79JAeeLGZulZNuURpn2kkDv9UMnWCWgGRu9zdh8ST+OIwWCg9zsjrafQ6fISlWn+046J73UW770QsKg6748FIJ87/GXslhFarGk1zKVVEetoOYoL49cNqWnK2jzlKddJMGE8FY2lAfggGCeQG1dWXjx71/SozqPlTgOgtsD827/o8vM4LyivSatyIChp+l+aNItoQaL0rJKxbtOgmU1vJS5aTK0bUM7btNgQTQRgP192TtTJ/txlVjOxuvOPo8IyRiBRMDkIaGvPYbUFXoRz1/nhidbeuK3xTrG5zPI7DF44iOfn1i5S6jUDysq8D+iN9gFbg6RBrQ0LMRRFJbz8KSTYR9s5veJikhWic+bp2j1oFMuyr2dDI/SirzHUCWrEecg2GxzjWM3fHHoPMQsyIBJNBJVAkSqFU13FNfLwFAJQNdFTtTZLVytjTQQwoVf4mktYESxe09+gRT0uvjWsA9hsuIXH1X4stmtK+YXz6Lcs0DSaWVDFR8qx7UNnhySMT+Z31U5oJFj1MVgVuQs4kr1Z87u3CjZQaHH2YkNhc2Eo/y612YrQNKBelByYj2gTWm9WupjZhhOL49Dghuw4LM5J2kSvEW0TZVwGPZ03XKOxrnw49t5DuQLra0OtnDdgXIC7xH/h8i61hEwG/GCzXIN6x3g+v6KvewUuOt/51LvzCmzCnmvdWhA4C/KkLBjFC8X0ey0XE1ClP2iagaGfopedhkIon12ZYhJesmhSTarlmFDcfTSZw4qKInRxErYByif88iqRX14mtFEIQ/3B62GnGgBZmGbkTo0O5wtKy3vFzif6lmG72FSTpv4xyb2uOsifTjfPc4iI3s+E21+HYnckhOODifQJ8Umj6iA5dtVXCJgqPtIPPCTAg6GhX0skp/fsKNlO+/zl9WOw4RJxp0rC1FzLl+yskR8pH4D/NxVMamda1jGKalp//zxZu/ZJie8hZAFkKa4FtaDDWIeiKmXmfDdL4YNpBEAAQkkPUENwMoZRUvLTN5+13KMvZ/8DiqCMobaVyV/4JFRJ6E2Er9J6VQmjwquTPqnZE8jc+DaJgPbvL0Jp/h9Ksgp10UTWuH'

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
