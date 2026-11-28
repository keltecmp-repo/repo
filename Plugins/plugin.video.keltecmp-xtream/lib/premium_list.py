# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 852930 ^ 330396
_lx1_1 = len("d78d01")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-147906)
_lx3_3 = 352461 * 0
_lx4_4 = 481666 ^ 889528
_K = '5ffc71168f6bfd50452f3036807dc04ef26ff288c266b6ba7bf41cad32975bec'
_M = 'eqQkIR9DxeXcnA=='
_D = '=IWiw0THIznZ3MNOSiicVdbE5kU/GRn5cMUbAoYL/uUTejCBVmcOyhSQipwsP/SWGlLn4UXrvQ9rMtI0WpwM0pn30yfE6+npwsj9OmXyGO+7OX21ZoS3n/vbdJ4bYAMlzvlMG0TXQC3ulSc8ozS38Y02SYodPS3IQcN4Q7keHgxR7qrHA9KmfYPmgU5bWVkOB6l6uPE09SxdMy8aQ/aQHjM/N2+xC6s33NzV1rH7aGyT3oAXgFZCW+im/tX0CgB+ws/AFKCtc13bnBf4yulvy08uZPLQw9GxY08E4DFP7gsXdN4KJmhVhp0+mEm3vR5wli2PBmflcQ0smgzgyChB8jvUbAlsCEe6qUHe9ovgp5DU9BzB+Fk6cK4zGTnTLmRs2Tt1pSH0PINgTPQJ44wUygx0zIN/o/WHWgHv34CD588BhIMatUwLjvd9tlppKzvlMHUvpmWxMc/qmU7AYtMjja85Op0l9JeXYO1xW/S3vyHDqInR3hoZ6rVkaSYm3s7UaxIvlcLs3jAyXojyBeNAdlr2MKY6jiB9xhMFmVuFHh6GOu2ir6revz4ZnZwxhKcvKK98Eyf+wa5TjRtH6bnfbSKUSc87bEkmQMiEvLLff+JfCfLsPFT+QYj/YYOiaesAMY8/4s/TrmB+9jGBk4b8P//zR2NqGDUk8n7T3rR5YsrhcDrNxnvhJyXQOn93W4PNyXf39ZN2KjNlcKVpFbHdmxfhgj7ndvyUZFpXqWydJRbHYX83pe7D2kdVsn/JB+F+DxGg2CXaSB1+zBnwbBFqkJnDil4ffemQrf7VF8Flpa4IVr4fdIsW2tJumFfO6MXctAwL0Noc7UoXC+NLPCyaAQwVSTyWtaIiSTusqjsPfr0uyym/5hpVZ31xsxGYoC9cQfXZy6xrvjmOWjmVb0yGZyTwS5uyHvlMOp/kIMOqDVjHdHj3ZNWUHHfeWwIzmoJ+sxVqpkrbAaP5EiKtprZwsOizAyT+HkVc2SF7pok3CN6dvm0UzzfnQxrbeWcs57OuUx2T5YyD5AfDOgSsN0P0UPlek0bHOJR/sb9vQLVuxu4I+ZWytFQ5MeFqRFTswx6ZQOCHP3OXaQP3fb8MFVlItEa/qk1GyyqDOskbloIqNrKoMar2oCbs/+1uvAwu3xM5qnjd/HohKFYEPHi0bz36stStTgGfHdeoogIKA1XC9X96UUcIA9oW1aT65mWQKQRKhTqOb/LFlkkspM37UtNuJxKK7V8ZCTcSy9TBzCCMdhkcitLjMkmdC8x+7F3pyjkHNpnlFDPBWX3jp4WlZe72M6GS+Ez4o+MtsomHZq+KXFTsUmBHL3t/u11sOGVtwjxb00EjVQq04Tq2SGBdVskuUAJj/pUmZpVnmD2dwzK04lgdYhPgxDF+ICcQMWnqyRCZ3uh4J+5Xuy9YjKYXfoUxaRTVCdDg0gh5TtQ2a0jvOZQRuMfCltd8wbVB++O089cZOYrNKh425LF+59lwcUP/BXpooYSKSQshtSwrgH06JiZEdrH34XnQdr/gImFr6k+bMB1jW0CFX7948k3rGvFQbkiuA441Hi82h2+yR+X7pXyWii/QiEKfNzFUaE0x1tuZDlag4j58GkRMTMwevAEiWtwKuRiq0SktPKHLzxDy/p6aMPL6X0QJd4TOZYkH3LbMyVC2MfuVXY6OQHijhBcNerYUPd0CgiP4ODMynIP1v5pW5Hj515jVBp3uRddt1S0H+hh4w8fKsZpoN1tbKGTwQ62WXlJ23ewunu/GHX4/Bl1LTIpjoos1537Go1f1l1XPH9+UQxblyDYxmuhTU9RXrYgdqaXxsEFNJx+Pjk69xcOP1nkM'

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
