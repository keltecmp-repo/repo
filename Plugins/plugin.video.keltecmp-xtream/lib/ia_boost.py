# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 573295 ^ 319917
_lx1_1 = len("00595c")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-883207)
_lx3_3 = 120073 * 0
_lx4_4 = 730189 ^ 848595
_K = 'b32b7738cb71a1aaec82ce4766878df0541c4c0880a29b31ac7defb4e8a12d47'
_M = 'GooOl/0Ek0655A=='
_D = '=A+grnQL8GxHC71Cbzu/CWDyqzt/HQ5zZ3sRN9NF6ONbu3hWFY7n0dvbzqpjRPSpsdOVK1zSe0vOGpdwDYSEJ3v+feh8hFJoSUkEl20uLPlnIDSeW9l7cvWkqtiGvQlooVIrGnJv+8PK/TZBe83QUjECFsDWXwl7akt0Hohtct6gOqRiAnMPqQwM018SDU2X85vFwsg4TRHBSbVxBNuDBm/D1Uxnwb6w/5HjshtIAru38UXzqCwH65wowTXHC+emTjt+q6+vLTo+VUgx5eVR0tgpvzOT+lhOHU0t6r+7l4G/eay5sx689l2AQxhrSKlb+6ZDJNuNy0ix7l3GHNsQh57vAT9Q9fT9thcPHW0xXplkCOCRlC5RHXvEjfuY93QwWZdR7UNxqNYGL0lbYBtmwMI+xBjUlnfPZeHEFnYLuxyOwZWmo78vbnPKekuBAcJ/hAIMcqrx/C39JR/22HYxauAi92ooaPlhjIRffDTQvr602pDmNGey51rVg0m6Bxg6Uc8xeDyG24unaTuK0tFVQuLeCg1T66tQfefzXlyFvCrx/qvhHnGwakfEVijYk99GTQIe5dXJlc6TbX2ODp7CHBmcvAMYAXlmvz6ob1x3oLQ+aKkc0tCGaieR+39X6bofBLujPuF22UdR9LsZdCgT/AKYtdAbVDvhoUONFiiybMKb9e0oM11YcqFMekUc6y9hHle301GeWMKTH1jTt5eIo1G7X9ymcO/eTstp0JhkVJT+fYYqlyccZmKi4kYVTT4gwFfsb9/o+1u58y+PYNdQ+OjqdZ7XU4ZQnhhe7BUzLBO0klf7INNi5qKunm9iRmstjQT+KxaDukOJeJZtWixoxPenvzYQ4FPGIFG7BgtByqFGe0G8oHG1UBnWGVBvJeAqc1tSrttVGWmQHePJdWlu+hGfpYD18ryJ+IIqq5wVSCckkQVeRLcGOZ1wEUFgoEBNyrhA4+JV+9yaGXORF8y9jMDrg60dlO6rE7SDOL/yOYN9N70Ag/+BhMYVkNZFyRvu4Qi6N/B/2pNoXWoCBnazn81h4RnhIBEerCaWukggH3L8lFUsHLQYkBXo3d//+q8t/L3XydEvuHeyHe2QeWSCzqry20xfo3puBoo8+vcLiPWEIpgMIWZbFRbU/9gAVHGhjukzksd+vXItixJt3L8URry3lhVbYhrzgFCVb3RW9Oldo5Iy8z3rRDz6LBARkbGy4FgNcASITe8OTOMXn/jIfSDBKlD0YF19cRsOAeLEqqb5gh0GUVA+IyaDBl5PdlKKsH0gTgC5YdeVps5qOo8JK7cMcGT3kIvf4GJCODGjFHJhZdjf1ghilwMH+FbjLi7123cGsqPznemIMDeuvB/IZ1Do3fosN4PN7A56cIuNt4rkTMto1qRQ5w0d3lMnFf5FNDylDqB9Z4rDU+0jSnI1XNW8LfWRRsGvY5Z//35pn9LxJe8UlvBQg9eEULl5CUwCWUZh4SaIE34b//Zss4GPweZyXmTd3aavoVxmXrVv8zBaz11ikEKoF6adRJCaVlAlWTsFvEiQbcKJq2bVlc4H9qIZBdtsM90qqcnGe05gA+T1yyaZd7WnYQQW+3XnXl7s2lcYoCKKbjIL996ZtEb0TnTnnlroS8CK72DnojQ814nhZhXRqd5oRCbuRuTGqYJFNQIA+EOqnbb41o+Esu/gKuvvQ1rUIxpwj9Lb8/TUgBDdUkSt16XzSjbzq6KT6meXLUvhmBdZTLVdg7e4rn6VZnJa27p5I78Tcs7qxcrcdsnSwq/vluWlGw2QbJ1ElTPNiuIKwofHVtX5TiJkP8Ju0GINWO4QaK41Q2TjHrAFAHdy13eGzYLP'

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
