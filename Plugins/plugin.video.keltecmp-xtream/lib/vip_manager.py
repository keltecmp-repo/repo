# -*- coding: utf-8 -*-
# KelTec MediaPlay 

_lx0_0 = 235999 ^ 761355
_lx1_1 = len("4239c0")
import zlib as _z,base64 as _b,hashlib as _h,sys as _s,os as _o
_lx2_2 = abs(-544059)
_lx3_3 = 160414 * 0
_lx4_4 = 383449 ^ 951691
_K = 'e8e692900ba2ae3d7e8050567ae3634cd4452f831b01a5a72a9487879e988ec3'
_M = '2ipzQN6eaKXktQ=='
_D = '=E5Kz+jCQVogUPXjwVwnJSGK0/vpqEaqJIEpHTgqdxXD9T84RjoVfivlePN57S4+VUXK5ROqyGVNGu46VXjVxd0GSw4ELHUvLUGblxrzQ29AVTqDpWdVVxZCODfJsdH449GEOXoQe0cspjQh+cc0Vdlffjqbqg+Sl/olROnaLHxOUlks7TbR7r8jYA77B9V0sx/NgCsWL532ja7ISdWbzPBS4xZrj3cVKr076wdwSE5JgPDwvWfsGHDprkvS4uh3qa0LYes6IJFcODUsy9dD0fn09E3NDF8Om16rPrEoDZqPSPrM9rpGLoDhpAAzVlMadyL2oGHJA3LZU8/gz0/+TJfLjkQC0gaaknAws1DZZw49ICulDKCZrtrLlfnKvZMEbWH/XIn1wQPurWV8T4KfHX01A5YYafgdbJm1/wUGxrdxV7f0AeTbrgdmu6g8xiBl6z5h5OL4izIj9o8WP/rl0av4dRO8lvcnfOmcQJ25ORYHmCpzjSOUZfZY1Yes2fyolYfNSks25ub99xqoLig2GqrY/QEx+Z2gnU5NBTiku20w9E6feJd4ueWkTe8sLuaH45M+oR/zkjtNBcD6j9aZWy6lyRtarTvz9kvel3hiWe4F06Ho5YOeAnI0ICu5Oye8H4id+AWo7v4xSJ2F0w3RMB39SHm8H6IxFuzQ1aU+Lx11Dc+cpJbinF+gDr9PDOY8JWqhenmYxVbFd+Ai9UM4c0yuO+AP8aMxX30hSkimFdA3c1BioiQGYQ27gTc5arl3asabqeSHR1x3QJzFK0vuMYY5RmzuRjw1ryc9DpONgx9PMZLyU8CZPZjXRKUONRnQu/GO4xNT7GSD3Hv9n9qtofYXJFT/JGy8tsVwN96vE9BPPg5nB7+HyeawwOTi2clo3qKr5HgT3u6zF3WVCkXkLR5BiAAiGzZRw0M3tomg9KMJVxLNK2dDGBAb1Iv2e0TA4YQaJE/XraU5+5v4zVf+Zs5FedP5gNLnqXoa3mjnNVAOGLx/EY+PN1SN+3GthXqLFwEgTyF7OXGMsuVBMo9Q2g5Zub5husRx6VmOZQT4jcDGSyyXNxWGjIFoq3FTmItdmYhy5+yLWvRL8wOMO8bvZPGuwgPp2XTzj9H0C1sspLPzC1uA4zDP8EiRbjI4sGiBf2zv7IQJA7gbTSWaxF72xDzbAmRs1vQbQvQsaJBABDjzsIbfrVaj7RHjV76SxgoETGYYGOdrEho5LyPLA5D3D0eRN7E4vpZUWg7lXJccCXC56At0JTObTCezCpuKzBIfYnFCAbWcWkj8PCqH1/YhEmHqLyX8zY5ZFDedA6OMDLmEXE+rJkg0n3MA+RyiRuO4t+mr7FjpTBTrTgGYjD7t5oyxLrC+VC8wWC3W8UMTLM/G8Ra8KROFh2zfRdr9GS0slsQYRuAyh2p9yB8f2HZX50ZhKmzzRqZaAwOBFSeSUPtV81accL9VG6/Lk3pB4ZfzkQKGY0g2xkSkMkxYcxbGW6rY8Zl1NjFquoNYRVc7j90Q7w3jZqivVC6EdD3qd+J7tXVyi/oBmg2l8JUmGFsHN+oNnMNg8nlx1AVBKh/g++QsLJW4Nk7EzQTiPx4Cd1JZv2kcDZC7XwffNc/dzQE73eq32rZYf1KJ5KHrbirU6oyl4avP78vNd2nZvarakYyMgfap+dBY9tE0C61VkH6zEfI7/GJ9r7erWY3RZzO+ltAtaKIf5XqASdqMmhSc+0Az9yJXoRN0hoeffPZre0o0UPjub8jvDPjYKhAqVHBaKiayxYdi8I3OpYxSAp3O5IGScn+nKXJPap2cPi4MVQHCqtOwgNwKI2p0vXhylkaa7TYH'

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
