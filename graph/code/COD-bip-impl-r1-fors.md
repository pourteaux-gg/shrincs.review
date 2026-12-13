---
id: "COD-bip-impl-r1-fors"
type: "code-location"
title: "Reference FORS at R1: secret generation, node computation, signing and root recovery"
summary: "FORS over 10 trees of height 13 with leaves indexed across the whole forest: secrets from PRF, leaves hashed with F, parents with H. Signing splits the 17-byte digest into ten 13-bit leaf choices and returns a preimage and 13 siblings per tree; recovery compresses the 10 roots with T_k."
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
  - pin: "PIN-R1-bip-impl"
    path: "impl/shrincs.py"
    blob: "414ed01cf03ab909cc4c3e1e248b890a33d9b04b"
    lines: "1372-1553"
    symbol: "fors_sk_gen, fors_node, fors_sign, fors_pubkey_from_sig"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/shrincs.py#L1372-L1553"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "implements"
    target: "SPC-fors"
  - type: "cites"
    target: "COD-bip-impl-slh-dsa"
    note: "the stateless signer that calls these"
license: "MIT"
---

# Reference FORS at R1: secret generation, node computation, signing and root recovery

- **Forest-wide indices.** Leaf `l` of tree `t` has index `t * 2^13 + l`, and a node at height `h` uses
  `t * 2^(13 - h) + l`. Addresses therefore never repeat across the ten trees.
- **`fors_sk_gen` (L1374-1404).** Calls `PRF` under a FORS PRF address carrying the keypair and that index. Unlike
  `fors_node`, it has no entry assertion.
- **`fors_node` (L1406-1460).** Asserts the height is at most 13 and the index fits the forest at that height. A leaf
  is `F` of its secret under a FORS tree address of height 0; a parent is `H` of its children under the same address
  type with its height and index.
- **`fors_sign` (L1462-1500).** `base_2b` turns the 17-byte digest into ten 13-bit values (130 of its 136 bits). For
  each tree: the chosen leaf's secret, then the 13 siblings recomputed from scratch, 224 bytes, so 2,240 bytes in
  all.
- **`fors_pubkey_from_sig` (L1502-1553).** Reads each 224-byte block at its offset, hashes the secret into the leaf,
  climbs with the index bits choosing left or right, and compresses the ten roots with `T_k` under the keypair's
  FORS roots address. The result is the message the bottom hypertree layer signs.

Described in our own words from `impl/shrincs.py` at R1 (`PIN-R1-bip-impl`, commit `4a01ad5`); no code is copied (the file is treated as unlicensed, `baseline/THIRD_PARTY.md`).
