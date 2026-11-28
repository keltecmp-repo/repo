# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 933063 ^ 274236
_lx1_1 = len("1efcc0")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-654575)
_lx3_3 = 885597 * 0
_lx4_4 = 555058 ^ 218876
_K = 'cf14ba43cb72f5f62ccecce2626e7867c76dcfbe23bf8ce65fe7c3df24a042b9'
_M = 'XzH2rdyuyNBxRA=='
_D = '=8GsMf5HRXgsBsA39Nt88EJPsQV6EBERDTFsSJcTE21nJg/VUirRJccguGOYMyUaUX7lJBM1o1s5kTUYYBikz2hFXaFgo0WwJ0I59bmjyPlrqQL+GEplf/ZTlOdvpr4vtQ17a/F5fsJOlgkZq11quB1SbkoPoYo3/Wlumk70pLchnQU/cvhDBDJ3jDz1q2unUEputUJXByqtb2xrD8I4lFMhUuu5HmlgaJW7XJoqsfZJqS0Y0TqBv/0Mptwxr0NZdI4fdvUvO1dcEruKNhDXfYq1vwHwN2y5vNz2rqTvKUQWzqpGHXtsaiGG7SxsrxypaukMQiTSKP0aadA00nINQQfqoBWgfw5eV73a6lLFWDJg153e5I61n6KYdVcBEG2NLa1umYNfqpfMuthtt6AsA5+03UWayy1wUDjvjh1IvTo0ICiDD5ytr6IsXFlfwijFtf9PAJ6RGBMK9A7z+sr6czGrm6YJw2JBdTMtaXWcaUiYenpkD7uHGC8TvIPjffL4zhR6wkR9o4njs1kiiAEI8cK4WVWccWmp6BCdrDQZqgf33Ynf/9AVS0SDf++KaKZpsVt0VaVEggX+EIyLuBU1qPF7dhnG0ZMjX9B2nDKOff9N2Q+oE2A29/GqeSDQPVc91AL/4f/YdDQPiTWGhJzppiUEZevhBuFEZWSNO8LzLy7UCtq0G1P9+sEHJl0VvZWMXJCJjK4yIjAQQA49p6HzOn//Oaj0KCO9KBAzFdwY2YuTmOI10AQezSwTXVofSUqeRytQXc+iwVhcGzFx53KkGSG+ZxeWacTiAiF6T42Tz3mcy+teqh4j0jZZ+k5LV85FmSyfra/tyTtbywHaFjYq3EjGQlKc7mB7W5oDvXOw6RnYUrSncqQ9ZmIqNn7IzP4bHAH3IoshT0ZgOSbHK4vhgH6D/jUAk5G8PgRd8I1aagMLEV9YW0QBs11qahVw/ySilx98kc2YEOlr10FKIcYSQtJExnJky3ZLb2FP5vi/RYIFCIkD2MeZqO0ZgE7Vy9prlgqPxkmBg8Qp4yAjpmmuq7QoEGzTmEpqwSnQTv3/f1YOty162hKsI7D8pQSCTzNrUtu9XiQMH4SPmW4OmrB4Tb2HPJd34AxpPQDRF114Yv95z9jy7gwghFgtfSxYMNr/nRLzyEcdmrL4kt79BvY6sChN9UN++zIqq/p/RwETLUQ8Mr8bIliQsoWOrUUXAMjdsK2eoNqjU8VFP4N7hma5UfIgP/NP5ciBDT2wBheaSkaTlx04qWxCXtLvtWjj/pRq73pp+MiCzB5z6zdWViGslvVa5JBzPTBpIpV0yto5HGtc/oivqr7SmYN607VLjQDzmdn8p6JaF0KGrwHhtHytg9GK5qrYsv45JCltWmgfhzeoCN1rho2Nk/DkX8Qxr4PhcXySQExmQII8rxZwm7IoANMq4HR/VMB5DedP2d79LZNORTRfZdGXjSh9FayqEBz/hBUz9RsGSkqvOnmTYVLvUqjYQBDXRKtc8ep9XqOwy66CQp5LyVYOaYTRlUKWg+xYkk9VH5wygVVW2kP1EOrB4tIWLCxMmStie5tHNXphTri+Fu5/GEt1eBesw0Ve64oXIpftp75OlZUIVF9ICm3Xu8uh4+y4kF1VA2hv+wdtdxa+VjnSgvxLVC+BzCSlP53QJzHzG3gCrpnXskn0XtHLxbVSo2VFbXVFXKCdKgOQAbnZ31XJXLiDtUM51b5QNtfli/sP7/tpVKxfN6S9evjLSqeJKI76KaRMMky3NuYhQgjWAJReYcLk0ZUS9ftUWHHCYsECpg8mYETJpYfk3a1c+fUjWY9DsQQI8haQ'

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
