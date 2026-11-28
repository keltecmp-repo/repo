# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 102118 ^ 287210
_lx1_1 = len("db53c1")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-663214)
_lx3_3 = 490203 * 0
_lx4_4 = 856987 ^ 301738
_K = '6b6fbfed910f615ada04a5f6cf64d43f29a57e0f0fc898116440ac96b9dfaec3'
_M = 'TRUni3yelvPR+w=='
_D = '==Qdpqpsg17Ne/KYiTapcroZPm/P+A24nJ5SOydiOLYhZiiO8fF0Tz2MX5rfFNTB+e9IK5t88E/Vjiedj3rXTMu1fiOpt591xaVJgna2LriqFGMYr0olh3ZF3+Phl78BHRMEtu1n9IISO3gPgU6zfkvD4cgx0iO3c9PFNoUVupxhR28EpG7/5HeYryT+y8jhU/rMKmWMf/cjvlJ/RoW/Tr9h9JC19ehKXas6Eoz8VsBZKRo4bgsVsNMJzdCod8+Wl+aHCksMWK7VecIBXec7votIba3F0ghkjrXeQS4WQKtQ34fTOEoIrBmfGnw0oH9x0akCFLgAd7jJ5cjWB9WP45vU+T04Nqs3vOIvhunwP7mTHYkA7bfdK3uxlEaHJbfkCEuPW/nm+yuA8qGPPWRTUmEi38k9DARwx/yVrhAw8gY+IfeeoHv8wfqV9CKTppQRRN4VV99FQ0m3+rzYSBKlYIReXcXSEA6yAY1TYYf/t4RhE8SUb8TzRLoeeGhExBnyiLYseQBm3SYm1NjN5gS3JABOiZTAW4D5poClAq4q1QWy7bDlL+FlsOmA+5SrhHfUVk9cbq+fGUPMSpml3b1rakJuFwOx3yI4HN0m1JEzb35kKIsLQcf3zXNZGJe/kSLNuDieRgGJv0VD1+BtERjE7Gkg5WGufuPCKZXZ8XrmqlApaidjcihXzxysahMb1QSyVDgYKwRl+gLg3lxjrkKcmjAmKoqYxxGDu45KwYPFDlv1Ud281jmQ9pER/Qy7rwFhwYFtx97KcztzKL0KcSOa0x9Ggfu2rYJihaTNxA6OHg/SDbni/H8KG+T+VmSk3JGLet9L6Sq7t7f8GeSl4xkC6gJyxHn4WZSHUqHvm8/6jqWxn/zNGXYQwOwFiFtoHKypl68LjsgqEe/wQQ2yRlNynbA+gStdb3BU+TrDKft9IOR/PZtGBKk4Abq8hjIK5REb7g9wLi8oVwy1MBbBII+7E/WJvkqQxHi8Ja0UGIh60/S6rP3PgSXOUdfouMH4asw7ELh5y5zlRmQeuz5KJsXrvc81gzxPaK1jSUBt3yBYOWhprOGRlLQ6wDmDEspeUTc40D62qgSJ1wI1up1gSRpYCkbTlgtnS3nCmDMMr8AVA19oGDMm3pe6k67ncXCu3oqOCpAa3VhbNz/51CtVsNfdoMFWvS15oABAS6LVZtgAbZEXgeosFO9NCTnlqfjF5ee6OzfHdGgpDOsfQxcRWUXMSq7jH6QGuf+NSYShxawgIRkrP/vNWglIbgRf14mP/GCJrQpFjZrU0Jb6JFXFpLapiMorQhqR18ZStJBaGXJ0wjR8F0TzeC6bCE9D66S7f0fsbL+zQkBf7DOTV55Oo4xHElP3kSqYFnMHaU3HoWHXeddI5903S2TiLnoy+JEq1KEK2s+3NRehZkhURovl0+4hlcXxB7Lc7jzj5VVwIMSu1glAzlqgmdW0sHpwiJmutcLAct6G6gg8zWEGgrLXmlFEtSYyDtYcPZPKcRwkVSr4hnzmj5yQzMHIu6TmtKzi4uT1Yz97+/VKKzYM5atEzssT0uJE7lEzGo7e16e6TDFEgu+4a4ZkaRB1FihyigQFLV6mevBvru9YrzAZ5y71mR5oGzBzpBLMPLY9duNszBekvlGLKXyh/ZZcP/k7XnGyjUrnJ4qm63rxBI71rczQsazYeOnqHfxHESMmtONSyNvr+UHM8QPvEZx1TmILSRZsCLESckEK0EE9oParbG1rAhYPXkyTd4gLAb3uImXSG3WDhTsh2UsdCsufJpOK9cIjq/czir7puzoY4vGscD5ZJRGmNHc4wnPWVWzoqKcGLF/Ky1d9'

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
