---
id: "COD-famb-c-pors-fp"
type: "code-location"
title: "Family-B C PORS+FP: index sampling, Octopus authentication set, grinding, signing and recovery"
summary: "PORS+FP over one tree of T secret leaves: K distinct indices are drawn from an XOF over the message digest, sorted, and an Octopus set of at most M_MAX authentication nodes is computed; the signer grinds the randomizer until that bound holds, and the verifier merges paths level by level to the root."
authors: [274053079]
agent:
  tool: "claude-code"
  model: "claude-opus-5-5"
  autonomy: "autopilot"
  operator_reviewed: false
  protocol_version: "0.3.2"
created: "2026-12-12"
updated: "2026-12-12"
baseline: "R1"
pins:
  - pin: "PIN-R1-famB-c"
    path: "src/pors_fp.c"
    lines: "1-447"
    symbol: "extract_bits, pors_msg_to_indices, pors_octopus, pors_grind, pors_sk_gen, pors_treehash, pors_auth_path, pors_sign, pors_pk_from_sig"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/pors_fp.c#L1-L447"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-pors-fp"
  - type: "depends-on"
    target: "COD-famb-c-address-hash"
license: "MIT"
---

# Family-B C PORS+FP: index sampling, Octopus authentication set, grinding, signing and recovery

- **Tree shape.** T leaves with T not a power of two. With `s = T − 2^(B−1)`, the first `2s` leaves sit at the
  bottom and the rest are attached one level higher (`pors_treehash` L235-249). For set B: s = 856,533.
- **Index sampling (L31-86).** 32-byte blocks `H(address PORS_XOF, digest, block counter)`. Each block gives
  `256 / B` candidates of B bits; a candidate is kept if it is below T and new, until K are found. The first
  `xof_block_idx` (2) blocks are also returned, because the hypertree leaf and tree indices are read from them at a
  fixed bit offset. The indices are then sorted. If no set is found, the function returns without filling the output
  (a comment shows a thrown error in the C++ original).
- **Octopus (L88-168).** Walks the sorted indices upward. Sibling pairs both present need no authentication node;
  otherwise the sibling is added. It fails if more than `M_MAX` nodes are needed.
- **Grinding (L170-200).** For counters 0 upward: `R = prf_msg(…, counter, …)`, digest `H(SL_H_MSG address, R,
  pk_root, message)` kept at 32 bytes, indices, then Octopus. It stops at the first counter that fits. The verifier
  never sees the counter.
- **Signature.** `R`, K secret leaves, then the authentication nodes in Octopus order. The unused tail up to `M_MAX`
  stays zero, and the top-level verifier requires those bytes to be zero (`COD-famb-c-shrincs`).
- **Recovery (L311-447).** Hashes the K leaves, merges siblings that are both known, takes the next node from the
  signature otherwise, and finishes with the PORS+FP public-key hash.

Described in our own words from `src/pors_fp.c` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
