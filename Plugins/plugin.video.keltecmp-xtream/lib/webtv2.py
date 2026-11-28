# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 724371 ^ 446254
_lx1_1 = len("d4be1a")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-331038)
_lx3_3 = 994591 * 0
_lx4_4 = 872314 ^ 883827
_K = '094e0b0281ed9e543b482d0f415621ca03cf975794bbb5b430a3e9c4637a9a6f'
_M = 'wjuhpoZ4c6PcgQ=='
_D = 'akh6pFBf5DUnTRJt8T/XENEz9XPbAOdhT5SLKhOQ1B70BRA1F0KkyVRNuEwbWApz+rAEsSKmDCq1u+zOZsoHoqnreuDl17UtEWcIHijIYikvWysWmyb13IyJLPA+tofwREDamE4CnZ0iLpCIbriHAo4+VVBQSo5MaKS4PD8GLGthrnqpi+nvQdHVZC3xisfk8EHeRA1jNDxSTtiDJ1C15ysgfswKsrHJ6Xf4xtgyyedgq/JTfSW88cVZvznRT39C3SzBC9JVdeWM46tWGyqXMvJCR+N8h57qiJ8tyKRcyKO5YQduEzQlw7bYAEjeBTpovEaB9C1F8efSK8XNzLkf7QSYolp/Q/tzwC+j4TJ7jAD77vviyoapf3K2ZewDJOOY/Ru1ACbPeh8AOcSP6LdlBOS2KK5UulmiJplX/8fwUFx05tofpklL6TAhKIyQ0bb0pZjaoBOn76dfpE6XkhNr2flXIECE+pvF0LLURmQQyq440LPsiCp9AdtPcSsqgcB3dAjLyA8nD/ZilhXJpzFGF2kz8AynUNYAmgkCFtY9N4HS+CrxPO+0TooQxmkypr6lDAa04HGkAObqjIgMSyjrUx5GUE2OvEvtReXJv86HADZv5MdKfAFIl+YzXvAvscvt4wtDBf0cYpuce1Xyyv5lyGA3pRwovH8ToO62F/L73TJoofPNXWjQFgBWZs9Eiaj5dxSfklKksHd+pVJ2Oc5h+Atchr9FviisjkUp+UMRArh1Lz9cTWC07s4ZnkbE3XgR6Pw03cPE5FDiQ8bkSscLOpQlk3pEhXfYAtUq347W3oNj90bXeYZtnMHbIsWRagI3AUWws2elXGYQF1NiZDLeNtY/v5cnShBf0+Asq0HVh3WMLdBxyf977pUGD8W6u/sAPO5ppJFJq8yVo3dMsNuxC8BUuuuKx3davNF52ZCV4B8npnNB4rG3DSMnxJxQA+nv8yxOZvPLXZVbN9uBFLqkXOXZcjiZz7YNbWooXffCbyL2JlJ/+Tady8/5CD28K4wchVRa3/8kXZqbTb0FDUJHLdmQiRjOTNP5W41lXI41akD6K1iVGBSP+gY/DfbunDzhfqRKGMrPnY7Ws2UySJ6kup8VtoCsi6pB7t4ojCGVb7m/UG2SWJRUb4Jr8Zk24yel8yhWjx52tCTlOQQ+ICVlny7OEb8E3VszWas6mMfbcaE9GcNI5WZminmlMvPw+r/RLpvoeagNxaEclTN/NgAv3duUohlhWp+8l/F4lY6bId3RcDJER/IF9I3TtHdN2KeUsKv9u/eVbYun8+w1R2d8O+pRhLxJbx8+PUxxKszceOI+gtyv/Syifc40T5M2o7HUwZxpDQg+ehPB+vtXrn9l2p5RPc66byLTAqQXJ51ZaEIRRbBY8b1Z3w9bIyUB5+lI9TzrDj6VFHTvJVqWhQL62u81BXVGr96pKS6VAUDGy2adzVk0/KFxGE/ephAa0DIzmGFUmXtfODrmibrR3Iw37R2urUBgkWlYPgPpZDRz5pA716ynGimy3ZMxkQS2Um57H0E/eEC1fxgNp/X47qCCXStSt1dR17VaB2Y/0K8oPXyec1xFkxWLeajMkaVLmgmkLdUFzTjlNq8mRBSX47yieCP1mlPVK7w/5VB9ozA2TbIh87tNkayrxnlvvh3phoCitfeE38wUV6DhWs60Yk4BTYie/ryY8Jn0B3+C7tQFoxywI/P26ky2veBL3ZFjRvejB8pdtyTYE3md/aMoZXXWAW5j238rPdmsFSpXscQGMFbVZmh2CgzeQG/s+0jinKlXmN7wPO6zqpiHaCIqWRjffWfnhOSzsCYQEL908HfW'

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
