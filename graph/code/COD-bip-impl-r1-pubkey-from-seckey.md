---
id: "COD-bip-impl-r1-pubkey-from-seckey"
type: "code-location"
title: "Reference public key from secret key at R1: copied fields, nothing recomputed"
summary: "shrincs_pubkey_from_seckey builds the 48-byte public key from bytes 32-64 (pk_seed, sl_root) and 66-82 (sf_root) of the 82-byte secret key. It recomputes no root, so the R1 rule that a signing or imported secret key must equal keygen's output is left to the caller."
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
    lines: "1732-1742"
    symbol: "shrincs_pubkey_from_seckey"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/shrincs.py#L1732-L1742"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "implements"
    target: "SPC-shrincs-keys"
  - type: "implements"
    target: "SPC-shrincs-algorithms"
license: "MIT"
---

# Reference public key from secret key at R1: copied fields, nothing recomputed

- **What it does.** Takes the 82-byte secret key (`sk_seed`, `sk_prf`, `pk_seed`, `sl_root`, the 2 structure bytes,
  `sf_root`) and returns `pk_seed`, `sl_root` and `sf_root` by position. No hashing and no checks.
- **The R1 rule it relies on.** SHRINCS.md lines 2960-2963 note that signing and this function use the stored roots
  without recomputing them. A signing key MUST equal `shrincs_keygen`'s output for its seed and structure, and an
  importer MUST check that.
- **Consequence.** If the stored roots or structure bytes do not match the seed, the public key returned here does
  not match what the seed actually signs. Nothing in this function detects it.
- **Elsewhere.** FND-000347 records an importer in the SHRINCSNET wallet crate that skips this check.

Described in our own words from `impl/shrincs.py` at R1 (`PIN-R1-bip-impl`, commit `4a01ad5`); no code is copied (the file is treated as unlicensed, `baseline/THIRD_PARTY.md`).
