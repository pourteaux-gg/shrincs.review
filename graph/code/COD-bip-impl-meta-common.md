---
id: "COD-bip-impl-meta-common"
type: "code-location"
title: "Parameter-model helpers: sums of digit combinations and SHA-256 compression counts"
summary: "impl/meta/common.py gives the parameter models two helpers: how many WOTS messages of a given digit count and width sum to a target (inclusion-exclusion, mirrored to the cheaper half), and how many SHA-256 compressions hash an input of a given byte length."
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
    path: "impl/meta/common.py"
    blob: "3f459567217102c53b6778f91086ca083ec665f6"
    lines: "1-23"
    symbol: "num_messages_sum, sha256_compressions"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/meta/common.py#L1-L23"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "implements"
    target: "SPC-derived-constants"
  - type: "cites"
    target: "SPC-performance"
    note: "these helpers produce the compression counts in the Performance tables"
license: "MIT"
---

# Parameter-model helpers: sums of digit combinations and SHA-256 compression counts

- **`num_messages_sum`.** Counts digit strings of `l1` digits in `[0, w)` that sum to `p`: the coefficient of `x^p`
  in `(1 + x + … + x^(w-1))^l1`, by alternating binomial sums. Sums above the midpoint are first reflected below it,
  since the distribution is symmetric. Our own evaluation for 32 hexadecimal digits summing to 240 gives about
  2^121.96 strings, a chance of about 2^-6.04 per grinding counter.
- **`sha256_compressions`.** One block per 64 bytes, plus one more if the remainder leaves room for the padding byte
  and 8-byte length (remainder below 56) and two more otherwise. This is the standard SHA-256 padding count.

Described in our own words from `impl/meta/common.py` at R1 (`PIN-R1-bip-impl`, commit `4a01ad5`); no code is copied (the file is treated as unlicensed, `baseline/THIRD_PARTY.md`).
