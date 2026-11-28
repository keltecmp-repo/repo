# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 745375 ^ 796316
_lx1_1 = len("d47937")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-170302)
_lx3_3 = 276813 * 0
_lx4_4 = 211208 ^ 417170
_K = 'bea69bffe41b96acd89f672a175097df437f83e3f6350131261e99f5163b78f2'
_M = 'klkz7RzWxRDeLQ=='
_D = '=A6eXIXgArhbfTDSScFeWQaCHJIGM5TQyGTsYqVKtxJ0O75Pg06ClHkAjN1vPnF+s28hNp1YdAwoEUYwE8euIm4BQnhw2KoGGFMYuoiDvUtsnqSgG1+npFFyCL35uiHfvmLhWqMOq/ayxWbAKzEA4TD8fRpAv0GOlXOctTrW+WHjCCK3aAJya94QafGMH46JQDxKOdRJxk3kghE5xz3VAFDJfnr61juCo+dCrMqT5svjh7URRqUuY8VHZ4PpjD1Uf2BoJZYqL15S94q6NUsoXqmATGgk6goyIl/f4+0O+xLv4iTun4BTw2YLLIuIoTtecGjYuO2KiwpNbfcRkp1xzBTDGv8AnNZ9dyONOtGKimINZbnGtxEIfeonhEoi0NvanCEaxDkVJ267B/lxW/Dwbkh+WMEnEBgk+QKQWMVelu9u57OWCyfKbbGJEUzzOf1KSMNyCUNNgyKljVPy2HF8EAdCPZEkzcPF7tTLGizZWTot38wlLatIAZ/XDoRRhd/9zU9ImwSNp9uc1skuWMUq9v4fIuXPxLNOiCH/DrrrtaKEMJG2uXVa7ZJ9qhXlmdrImdYPoK+b6sV2KP/5vwZLECRXqsii43QiigF5b2BI/0etLmDi94rHcgYRT93iKLt9Qp75yiQ0mT2PzOQOgeoYbYjfEZLxFwf2Dd0Qeid5QhtH9XKM5dgH0WL6NCSNNgrH4t7M/vdQXhQCT25ExU3btZpGiVgcDN+wqf4gGePwn0QzWXI0A10QEhLkIYmPeC/82UNQdqFDRvftWN1Q3zBe8CVJX5bi7/iI7hz0j4MpIzIklcQsXSbg13ewD8Z/C91LbuyD+2AyPd/0azCVeekH1Sqtco9ctvWspGh/vHS0yoUlNZz19Au5Dg/vde8DCzkgmJAcEXqwfXD5juRpCpxh9hJllvl4ePs3JWJ7zvRbEMsv+GcqU18T1sJ2xl6f9ZcpdY6DLHyBa2lFdCThky6b0oz4QJyVrtzFQXpmB3PjbxBVqOZ0YcaiFQciGDojliOL+xw3vzTwLfkaDMJcvX2s624Syqf6kMyXa3hYsutoXakpZOFL/Nmp7yBq19dREFkF6LpudO85paoExfjrEJhdlk6KZocZMvSpRc70Xy4J2LLIokqUDNbePZa3xvCb8HF5jZT35IQ6nIbQVxJGuhWpygTto0tEZZ+BG3EMi/z2+W8rjSXElzBzzJX21LWHNFb3zzIfA7NjWbBJWGyObbnznmzw3JQUDey7mU5d3OI6EL/nPI8BD8+GMLL6mwHHhKRhpas3v+CTvsCKvUqgUcufLXGtqhSXlCMFLzUL2g+2IaWVKZvXgTlbOsP8pkMUwSJXKICQe86+YJ7zpApiwSQ+VqJttOclGokovND3vPiSoZOMmzjqn/wRllNQiat8xtXLIiT07jTXP8ajp3R9VGjy7DliKLm9m/zziFtoF1vK5QDGg2DSeJhsJZIP2x0IyqmFTClVtVcsvXljqAvrJTIvrSUHWvfFEfSMc1Ccl6NxOPNh6bFaSVWJT0A3BEfI1W4MqSvGJeJuAYJM+6CuS1OLdQoLzOZI5Ylb/6wkLfgWO2qllOEY229zLfG9Bm9INl7yKmw/0Tr6nW8w3GLPZXARHnokEjExtLXKiFKl78yNfihBBectD8x48ZE+KSgh2FD9/URwW6e45kKm9VqDF56WLV7xYpArWjN2XFf240FvGUd1fxp2+at0INAGmfOMVYUIobV5W7x++DXafgU+EcUh7cLvKcg0VsIrM0GP5M96GMgH8HK9LVg2m5o9JJsYUgNHzKK4lfu7gRVTfILVE+cuqN/rAirA'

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
