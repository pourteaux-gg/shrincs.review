#!/usr/bin/env python3
"""Independent check (our own code, nothing imported from libshrincs or shrincs-bip).

1. Re-implements H_grind and the WOTS+C digest map with a configurable zero run before the
   counter, and reproduces libshrincs's committed reference vectors (test/spec/vectors/wots_c.kat,
   generated from shrincs-bip 86cfca6) with a 4-byte run.
2. Recomputes the same cases with the 8-byte run of SHRINCS.md at R1 (L1012, impl/shrincs.py
   L495) and reports whether the counters libshrincs signs with still give the constant sum,
   and which counter an R1 signer would use.
Usage: python3 -I h_grind_check.py path/to/wots_c.kat
"""
import hashlib, sys

def adrs10(height, index, typ):
    return bytes([height]) + index.to_bytes(8, "big") + bytes([typ])

def h_grind(pk_seed, height, index, digest, counter, pad):
    pre = pk_seed + bytes(48) + adrs10(height, index, 22) + digest + bytes(pad) + counter.to_bytes(2, "big")
    return hashlib.sha256(pre).digest()[:16]

def digits(x16):
    out = []
    for b in x16:
        out += [b >> 4, b & 15]
    return out

def map_digest(pk_seed, digest, height, index, counter, pad):
    d = digits(h_grind(pk_seed, height, index, digest, counter, pad))
    return d if sum(d) == 240 else None

def lowest(pk_seed, digest, height, index, pad):
    for c in range(1 << 16):
        if map_digest(pk_seed, digest, height, index, c, pad) is not None:
            return c
    return None

def blocks(path):
    cur = {}
    for line in open(path):
        line = line.strip()
        if line.startswith("#"):
            continue
        if not line:
            if cur:
                yield cur
            cur = {}
            continue
        k, v = line.split(" = ", 1)
        cur[k] = v
    if cur:
        yield cur

def main(path):
    ok4 = 0; total = 0; grind_cases = []
    for b in blocks(path):
        f = b["function"]
        if f == "H_grind":
            total += 1
            got = h_grind(bytes.fromhex(b["pk_seed"]), int(b["height"]), int(b["index"]),
                          bytes.fromhex(b["digest"]), int(b["counter"]), 4).hex()
            ok4 += got == b["output"]
        elif f == "wots_c_map_digest":
            total += 1
            got = map_digest(bytes.fromhex(b["pk_seed"]), bytes.fromhex(b["message_digest"]),
                             int(b["node_height"]), int(b["node_index"]), int(b["counter"]), 4)
            exp = None if b["output"] == "none" else [int(t) for t in b["output"].split()]
            ok4 += got == exp
        elif f == "wots_c_grind_to_constant_sum":
            total += 1
            pk, dg = bytes.fromhex(b["pk_seed"]), bytes.fromhex(b["message_digest"])
            h, i = int(b["node_height"]), int(b["node_index"])
            c4 = lowest(pk, dg, h, i, 4)
            exp_c = int(b["output"].split(":")[0])
            ok4 += c4 == exp_c
            grind_cases.append((pk, dg, h, i, exp_c))
    print(f"4-byte run reproduces {ok4}/{total} H_grind, map_digest and grinding vectors")
    for pk, dg, h, i, c in grind_cases:
        d8 = map_digest(pk, dg, h, i, c, 8)
        s8 = sum(digits(h_grind(pk, h, i, dg, c, 8)))
        print(f"height {h} index {i}: libshrincs counter {c}; under R1's 8-byte run its digit sum is {s8}"
              f" ({'constant sum' if d8 else 'not 240, so R1 verification rejects it'}); R1's lowest counter is {lowest(pk, dg, h, i, 8)}")

if __name__ == "__main__":
    main(sys.argv[1])
