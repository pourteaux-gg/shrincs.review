---
id: "COD-net-node-tf-p2mr"
type: "code-location"
title: "Test framework P2MR module: tree construction, key encodings and signers (bitcoin-dev)"
summary: "test_framework/p2mr.py defines the leaf versions (0xc2 PQC, 0xc4 ECC), key types 0x01, 0x03, 0x07 and the 98-byte ECC hybrid with key_version 0x06, builds P2MR trees and control blocks on the Taproot helpers, wraps a stateful SHRINCS key, and signs each key type, weakest signature first."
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
    path: "test/functional/test_framework/p2mr.py"
    blob: "c60c44d37441c2a1f128e05fe415a28bc49f39b3"
    lines: "1-183"
    symbol: "p2mr_construct, p2mr_control_block, p2mr_sighash, ShrincsKey, sign_* , p2mr_tripwire_script"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/test_framework/p2mr.py#L1-L183"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "SPC-net-node-p2mr-pqc-leaf"
  - type: "cites"
    target: "SPC-net-node-p2mr-ecc-leaf"
  - type: "cites"
    target: "COD-net-node-p2mr-sighash"
  - type: "cites"
    target: "COD-net-node-p521-schnorr"
license: "MIT"
---

# Test framework P2MR module: tree construction, key encodings and signers (bitcoin-dev)

- **Trees.** `p2mr_construct` reuses the Taproot tree helper and outputs `OP_2 <merkle root>`; there is no internal
  key. A control block is the leaf version with the low bit set, then the Merkle branch.
- **Signature message.** BIP 342's, with the key type passed as `key_version` and no code separator.
- **Keys.**
  - PQC: `0x01` + 48-byte SHRINCS key; `0x03` + SHRINCS + 66-byte P-521 key; `0x07` + SHRINCS + P-521 + 32-byte
    x-only secp256k1 key (147 bytes).
  - ECC: a 66-byte P-521 key, or 98 bytes of P-521 + secp256k1 typed by length, with `key_version` 6.
  - The PQC script element limit is 6,000 bytes.
- **SHRINCS key.** Generated from SHA-384 of a seed with a chosen shape and depth. It counts stateful signatures in
  memory and signs with an empty context, statelessly on request.
- **Hybrid signing.** The weakest goes first, and each later signature covers the message plus the signatures
  before it: secp256k1, then P-521 over the message and that signature, then SHRINCS over all of it, then the hash
  type byte. The ECC hybrid omits the hash type byte for the default type.
- **Tripwire.** The script for a given P-521 key is a two-leaf ECC tree with the same key in both leaves.
- **Status.** The module calls itself test-only: slow, deterministic, no durable state.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
