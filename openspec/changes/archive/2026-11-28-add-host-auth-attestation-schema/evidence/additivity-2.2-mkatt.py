import struct

def s(b):  # byte string
    L = len(b)
    if L < 24: return bytes([0x40 | L])
    if L < 256: return bytes([0x58, L])
    raise ValueError
def uint(u):
    if u < 24: return bytes([u])
    if u < 256: return bytes([0x18, u])
    if u < 65536: return bytes([0x19]) + struct.pack(">H", u)
    return bytes([0x1a]) + struct.pack(">I", u)

ext_id = b"I" * 16
xmss_pk = b"K" * 32
tree_def = b"T" * 8
merkle_root = b"M" * 32
xmss_sig = b"S" * 40
prev_att = b"P" * 32
counter = 1764000000
nonce = b"N" * 16
leaves = [b"L1" * 8, b"L2" * 8]
chain = b"C" * 32

def mk(with_8_9_10):
    items = [(uint(1), s(ext_id) + ext_id),
             (uint(2), s(xmss_pk) + xmss_pk),
             (uint(3), s(tree_def) + tree_def),
             (uint(4), s(merkle_root) + merkle_root),
             (uint(5), s(xmss_sig) + xmss_sig),
             (uint(6), s(prev_att) + prev_att),
             (uint(7), uint(counter))]
    if with_8_9_10:
        items.append((uint(8), s(nonce) + nonce))
        arr = bytes([0x80 | len(leaves)]) + b"".join(s(l) + l for l in leaves)
        items.append((uint(9), arr))
        items.append((uint(10), s(chain) + chain))
    body = b"".join(k + v for k, v in items)
    return bytes([0xa0 | len(items)]) + body

open("/home/bd/.hermes/cache/scratch/att_v201_min.cbor", "wb").write(mk(False))
open("/home/bd/.hermes/cache/scratch/att_v201_full.cbor", "wb").write(mk(True))
print("wrote samples")
