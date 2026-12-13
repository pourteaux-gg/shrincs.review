---
id: "COD-net-node-func-p2mr-tree"
type: "code-location"
title: "P2MR functional test: keys and the 38-leaf script tree (bitcoin-dev)"
summary: "The functional test builds SHRINCS keys (UXMSS depth 60, BXMSS depth 5), P-521 and secp256k1 keys from fixed seeds, then one P2MR tree of 38 leaves across the PQC (0xc2) and ECC (0xc4) leaf versions plus tapscript and unknown versions, and a separate one-leaf tree."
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
  - pin: "PIN-R1-net-node"
    path: "test/functional/feature_p2mr.py"
    blob: "3e9387acd9aec9119c7053ecd25b466d0b985882"
    lines: "145-157"
    symbol: "P2MRTest.set_test_params"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L145-L157"
  - pin: "PIN-R1-net-node"
    path: "test/functional/feature_p2mr.py"
    blob: "3e9387acd9aec9119c7053ecd25b466d0b985882"
    lines: "201-266"
    symbol: "make_keys, make_tree"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L201-L266"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-tf-p2mr"
  - type: "cites"
    target: "SPC-net-node-p2mr-pqc-leaf"
  - type: "cites"
    target: "SPC-net-node-p2mr-ecc-leaf"
license: "MIT"
---

# P2MR functional test: keys and the 38-leaf script tree (bitcoin-dev)

- **Nodes.** Three nodes. Nodes 0 and 1 activate P2MR at height 120 with a Tripwire key the test holds; node 2 never
  activates it and must follow the same chain. Non-standard transactions are refused, so policy is tested too.
- **Keys.** SHRINCS keys `one` and `three` (UXMSS, depth 60) and `two` (BXMSS, depth 5), two P-521 keys and two
  secp256k1 keys, all from fixed strings through the test framework (`COD-net-node-tf-p2mr`).
- **PQC leaves.** SHRINCS, SHRINCS + P-521 (type 0x03) and SHRINCS + P-521 + secp256k1 (type 0x07) keys alone, in
  2-of-3 `CHECKSIGADD` scripts and negated. Also off-curve secp256k1 parts, keys one byte short or long, types 4 to 6,
  an unknown type, a bare P-521 key, an empty key, maximum and over-maximum pushes (6,000 bytes), `CHECKMULTISIG` and
  an `OP_SUCCESS` opcode.
- **ECC leaves.** P-521 and 98-byte P-521 + secp256k1 keys in the same patterns, 97- and 99-byte keys, unknown and
  SHRINCS keys, empty keys and trivially true scripts.
- **Other versions.** One tapscript leaf (0xc0) and one unknown version (0xc6).
- **One-leaf tree.** A single SHRINCS leaf, for the depth-zero rule (`COD-net-node-func-p2mr-activation`).

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
