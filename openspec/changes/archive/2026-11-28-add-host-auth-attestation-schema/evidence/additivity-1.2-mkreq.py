import struct, sys

def s(b):  # byte string
    L=len(b)
    if L<24: return bytes([0x40|L])
    if L<256: return bytes([0x58,L])
    raise ValueError
def uint(u):
    if u<24: return bytes([u])
    if u<256: return bytes([0x18,u])
    if u<65536: return bytes([0x19])+struct.pack(">H",u)
    return bytes([0x1a])+struct.pack(">I",u)

epoch=b"EPOCH"*3
prev=b"W"*32
nonce=b"N"*16
shcap=b"P"*8
src=[b"srcA",b"srcB"]
chain=b"C"*32
with_leaf=True
tclaim=1764000000

def mk(with8):
    items=[(uint(1),s(epoch)+epoch),(uint(2),s(prev)+prev),(uint(3),s(nonce)+nonce),
           (uint(4),s(shcap)+shcap),
           (uint(5), bytes([0x80|len(src)])+s(src[0])+src[0]+s(src[1])+src[1]),
           (uint(6),s(chain)+chain),
           (uint(7), b"\xf5")]
    if with8: items.append((uint(8),uint(tclaim)))
    body=b"".join(k+v for k,v in items)
    return bytes([0xa0|len(items)])+body

open("/home/bd/.hermes/cache/scratch/req_v200_min.cbor","wb").write(mk(False))
open("/home/bd/.hermes/cache/scratch/req_v200_t8.cbor","wb").write(mk(True))
print("wrote samples")
