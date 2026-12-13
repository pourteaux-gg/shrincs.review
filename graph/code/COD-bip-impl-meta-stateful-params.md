---
id: "COD-bip-impl-meta-stateful-params"
type: "code-location"
title: "Stateful parameter model: WOTS+C sums, grinding odds, sizes and compression counts"
summary: "StatefulParameterSet derives the WOTS+C chain count, constant sum and grinding-failure probability from the chain width, and gives signature size and SHA-256 compression counts for verification and for UXMSS or BXMSS signing and keygen; at width 16 these give the spec's figures."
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
    path: "impl/meta/stateful_params.py"
    blob: "e068dca0460b7ecc8f4a23d71c2a31e3a3c92747"
    lines: "1-177"
    symbol: "StatefulParameterSet"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/meta/stateful_params.py#L1-L177"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "implements"
    target: "SPC-derived-constants"
  - type: "cites"
    target: "SPC-performance"
    note: "source of the stateful rows"
  - type: "cites"
    target: "SPC-signing-fallibility"
    note: "grinding-failure probability"
  - type: "depends-on"
    target: "COD-bip-impl-meta-common"
license: "MIT"
---

# Stateful parameter model: WOTS+C sums, grinding odds, sizes and compression counts

- **Chains and sums.** For 128 bits at 4-bit digits: 32 chains, all 4 bits of the last digit used, so the constant
  sum is 240. The count of digit strings hitting a target allows for a last digit with fewer bits.
- **Grinding odds.** Failure after `t` counters is computed in log form as `t * log2(1 - valid/2^128)`. Over the
  2^16 counters, `impl/meta/__init__.py` floors the negated value to 1450, that is a failure chance below 2^-1450.
  Our own computation gives 1450.7.
- **Sizes.** A depth-`d` signature is 1 + 16 + `ceil(min(d, 64) / 8)` index bytes + 2 + 512 + `16d`: 548 bytes at
  depth 1.
- **Costs.**
  - Verification: 4 (message hash) + 1 (grind) + 240 chain steps + 9 (compressing the tips) + `d`. That is 255 at
    depth 1 and 509 at depth 255.
  - Keygen: `(d + 1)` WOTS+C keys of 521 compressions for UXMSS, `2^d` for BXMSS, plus the inner nodes.
  - Signing: adds message hashing, the expected grinding attempts and the regenerated leaves.
- **Check.** Adding the stateless keygen cost of 292,351, our own arithmetic reproduces the Key Generation table,
  for example 425,982 for UXMSS depth 255 and 547,649,022 for BXMSS depth 20.

Described in our own words from `impl/meta/stateful_params.py` at R1 (`PIN-R1-bip-impl`, commit `4a01ad5`); no code is copied (the file is treated as unlicensed, `baseline/THIRD_PARTY.md`).
