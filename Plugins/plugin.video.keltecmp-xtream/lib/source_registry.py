# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 172036 ^ 558449
_lx1_1 = len("476b97")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-449005)
_lx3_3 = 445294 * 0
_lx4_4 = 177924 ^ 591320
_K = '3d382f582b718a0734e95a86ca04fc9885409bfbefb99279fadb432a7cc9e510'
_M = 'q3wSfUsqQj8jTg=='
_D = '==gl/i3ojJo2O/J7kR3vblgiTvNzIiC3pYwEB1GA/+cCqvl3A8b/7/44rUrNXbcnQh2XDcsobp8NXXjI8TTMjlb5uw0P+Msm8gUQPJSh5U29nCM+DIygcmNZ5xERa7mEyP6wySERpxfv3ESlWFBzNQSntcauSzDc1ge+PHqZ0+PoLoMoUzhFUlq5IGjuBMP9ZL6p9pZEPWUdp2M5SENPZSDLgQlpug7nUqvUb9SYT2jRaO6Nhn3lTOHsDCFFfVEXg3QjS93z/fh6VYKgC51mnNm5dPUVjw5zWA2RtK2BL8OZ2Mc7w7HrAezaurNbkP3gYnByBKWJrw39J1x48ETH9bw6KkBIaTI/N3Rxe2+PbF7swikVBsPDJgUygR0ZUT2JDS5JHYQkT2rQJEeftUu7g+B5Q3BS0qtk7VnyVR7FOV/GaZTK4f9lFkxA35XW7qbT1zgT5sUvOHGa5/PyjJ3G7nBO3lyVgjdG9iu+Kga2ASdNxZpbR/DUkcx6cqNLbzhA4KqDTs8oxYLT96kryG1DRJ5glBwFZ7hJqL7M+h3aWfoZxzkW7SNsCwHhMeFS48W9OJd91+dknvA8ZLKuzD14KiKI8RRkOPtwWGHiUbtFw1bWuAHl81iMQprTqlp9p4DqJZUz38H+msHicIoB/+2zTm6AVRXd1xFGozhhpk5XKJcSHwvq45ReC4zsWnNgTX7mKyjIU8qD04PPDT4OAkUfrCIK7yp2lvD3tUvjcdpjs9YhK+qCNJ3ZgNNp4r01tAcmg33F/MOLx/ZwqLV7tKMISEnoKGjWpnycbE0LnQrG9IUjlisZlGlDWz0Ea7mzwM7iRxkrX0AhsTM3U2TAiLfiGfTXbDxhugL3oSIhcs5tS+fHWQiBXM8O+PxurK2bdVFCN7oFRTrkTulKabh6zRMduobGfaX873ruVX/UljnxZdkdjnq+haKvW7qkvwpY4DLYLtaSYoiVIg6v5T06H9zroXu9ZJ3RAWG0ysh9cXtwIQeDFtlIHvXbiMQowV71fxRpY5vH0v3tfDBweOhifQTqD+MbxY8bxvlyb2eMNRkVp3CQss+KIQ/3FPTNwSU2Wqp0Fm4UVJrXdVbS/aRh1F1W84gH4UcQDY6YKNfymmSymArvQyohkehdKftIx4BUxWxChn9iauxxkhhkslQsyzfImafCwOCZSzYUh/53bJktYDCqwRBKBxooSoJl6tjT9I1LJArA2pHpHPmYIjSpkx876eQCU81HWFEXTbXJ4fYi57pL4dgAVoltb/epHGKRYT4s4WRhBlBuj6KXJAr9CAK0V4c2qgomodFNzD6XANsHn9awXF94XnynrbYizFfJ47EU5Ln6rkfouBawhSse3v5P6VE6ENxGhPQcb3UJTTBKv5R6YxMKFomqGeFavcFvXlbtmJtj0lHO6IgmgpEdyE5n3YG6aVZrfv5u9s19D6POgV7xZuaybEq5z1Ch+4z3VTJQRUaN4iIZEeQ4l0fo3vWI3ojoYqKE/Jgg8MzKsrG6vGGYx5nu2FFOxkyacQ5Sh50bUnzFPGej2iRoCOyj7UX5P5Jlq7HPFHjauYwAstgGBEg0NnlB7vYauQVb0wPZJqWfA9zuJFi987gdPbR7s0IhnZQf9TbHKxSqkjub6NtN88npMF27uJ+SUglwI8cdMHAiALbfeoZjzuY3T7po2KnUgekbGq2eFAcn1wKqX9SB1HldFLCuEQOah0DAjsbTOe2vhibeOOU3r7Axfr8nDRDceCWSyt3zT8QN/jYsnEy6zIU9q3MRBuBkOLC7UBXcSD4VScZpZZpq3EIUFXvmLemS/vSEKUsQm47Flle5am9Y9nMfFP5rfHFHNVvabxJy+PoE'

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
