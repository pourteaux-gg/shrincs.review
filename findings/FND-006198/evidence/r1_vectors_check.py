#!/usr/bin/env python3
"""Independent check on R1-era signatures (our own code, written from R1 SHRINCS.md).

For every valid stateful vector in the SHRINCSNET node's src/test/data/shrincs_vectors.json
(PIN-R1-net-node at d8b7845, git blob 29175c1f; pass its path), recompute H_msg_sf from the
signature's randomizer and leaf, then the WOTS+C digit sum of H_grind at the signature's counter,
once with R1's 8 zero bytes before the counter and once with libshrincs's 4.
Usage: python3 -I r1_vectors_check.py shrincs_vectors.json
"""
import hashlib, json, sys

def sha(b): return hashlib.sha256(b).digest()

def digit_sum(x16): return sum((b >> 4) + (b & 15) for b in x16)

def check(v, pad):
    pk = bytes.fromhex(v["pubkey"])[-48:]
    pk_seed, sl_root, sf_root = pk[0:16], pk[16:32], pk[32:48]
    sig, msg, ctx = bytes.fromhex(v["sig"]), bytes.fromhex(v["msg"]), bytes.fromhex(v["ctx"])
    h = sig[0]; depth = 255 - h; ib = (min(depth, 64) + 7) // 8
    R = sig[1:17]; index = int.from_bytes(sig[17:17 + ib], "big"); counter = int.from_bytes(sig[17 + ib:19 + ib], "big")
    leaf = bytes([h]) + index.to_bytes(8, "big")
    m = bytes([0, len(ctx)]) + ctx + sl_root + msg  # R1 bound_message (impl/shrincs.py L1864, L1962)
    inner = sha(R + pk_seed + sf_root + leaf + m)
    digest = sha(R + pk_seed + inner + leaf)
    g = sha(pk_seed + bytes(48) + leaf + bytes([22]) + digest + bytes(pad) + counter.to_bytes(2, "big"))[:16]
    return depth, digit_sum(g)

vs = [v for v in json.load(open(sys.argv[1])) if v["valid"] and v["sig"][:2] != "ff"]
ok8 = ok4 = 0
for v in vs:
    depth, s8 = check(v, 8); _, s4 = check(v, 4)
    ok8 += s8 == 240; ok4 += s4 == 240
    print(f"depth {depth:3d}: digit sum {s8} with 8 zero bytes, {s4} with 4")
print(f"{len(vs)} valid stateful vectors: constant sum (240) holds for {ok8} with R1's 8 zero bytes and {ok4} with libshrincs's 4")
