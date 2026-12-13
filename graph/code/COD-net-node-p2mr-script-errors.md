---
id: "COD-net-node-p2mr-script-errors"
type: "code-location"
title: "P2MR script error codes and messages (bitcoin-dev)"
summary: "Eight script errors added for P2MR: control-block low bit, the depth-zero discouragement, wrong public-key size, wrong signature size for the key type, invalid SHRINCS, P-521 and hybrid secp256k1 signatures, and the ECC leaf version being disabled by the Tripwire."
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
    path: "src/script/script_error.h"
    blob: "9d5b49d33c7c75173b65ad32ffdeceabf9b581f6"
    lines: "84-91"
    symbol: "ScriptError_t"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/script_error.h#L84-L91"
  - pin: "PIN-R1-net-node"
    path: "src/script/script_error.cpp"
    blob: "f9d359153b60dc98328fa59f7740f4b013d2b9fe"
    lines: "116-131"
    symbol: "ScriptErrorString"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/script_error.cpp#L116-L131"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-checksig"
  - type: "cites"
    target: "COD-net-node-p2mr-witness"
  - type: "cites"
    target: "SPC-net-node-p2mr-pqc-leaf"
license: "MIT"
---

# P2MR script error codes and messages (bitcoin-dev)

- **Witness structure.** `P2MR_CONTROL_BIT`: the first control-block byte must have its low bit set.
  `DISCOURAGE_P2MR_DEPTH_ZERO`: a one-leaf tree is reserved for upgrades. It is a policy error, so blocks may still
  contain such spends (`COD-net-node-func-p2mr-activation`).
- **Key and signature sizes.** `P2MR_PUBKEY_SIZE`: a key of a known type has the wrong length. `P2MR_SIG_SIZE`: the
  signature length does not fit the key type.
- **Signature checks.** `SHRINCS_SIG`, `P521_SIG` and `P2MR_SECP256K1_SIG` (the secp256k1 part of a hybrid key)
  report a failed verification of each component.
- **Tripwire.** `P2MR_ECC_DISABLED` is returned for any spend through the ECC leaf version (0xc4) after the
  Tripwire has been tripped (`CON-p2mr-tripwire`).
- **Use.** The functional test matches spends against these exact strings, which double as the expected `error`
  fields of `src/test/data/p2mr_script_vectors.json` (`COD-net-node-p2mr-script-vectors`).

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
