---
id: "COD-bip-impl-meta-spec-constants"
type: "code-location"
title: "Spec constants module: the values templated into SHRINCS.md"
summary: "impl/meta/__init__.py re-exports shrincs.py's constants and builds the stateless, stateful and SLH-DSA-SHA2-128s parameter sets, from which it computes the named size ratios, compression counts and grinding figures that tools/pydoc_insert.py writes into SHRINCS.md's CONST markers."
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
    path: "impl/meta/__init__.py"
    blob: "eb2ec2cc94b333d84eb7ec0bffa072390adb47b3"
    lines: "1-122"
    symbol: "STATELESS, STATEFUL, SLH_DSA_SHA2_128s and the derived constants"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/meta/__init__.py#L1-L122"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "cites"
    target: "SPC-performance"
  - type: "cites"
    target: "SPC-derived-constants"
  - type: "depends-on"
    target: "COD-bip-impl-meta-stateful-params"
  - type: "depends-on"
    target: "COD-bip-impl-meta-stateless-params"
license: "MIT"
---

# Spec constants module: the values templated into SHRINCS.md

- **Imports.** Star-imports `shrincs.py`, so every parameter and derived constant there can be named by a marker.
- **Parameter sets.** The stateless set from the R1 parameters with a 2^40 budget, the stateful set at 4-bit digits,
  and SLH-DSA-SHA2-128s with a 2^64 budget for comparison.
- **Derived values (37 further names).** Size ratios against SLH-DSA-128s and ML-DSA (whose sizes are written in as 2,420
  and 1,312 bytes), stateless and stateful verification extremes and per-byte rates, signing averages and keygen
  totals at UXMSS depths 31 and 255 and BXMSS depths 5 to 20, the grinding figures, and the share of the stateless
  budget 200 years of 4 MB blocks could use.
- **Consumers.** SHRINCS.md at R1 has 66 distinct CONST markers. The ones we evaluated independently (constant sum,
  verification extremes, the grinding exponent, several keygen totals) match.

Described in our own words from `impl/meta/__init__.py` at R1 (`PIN-R1-bip-impl`, commit `4a01ad5`); no code is copied (the file is treated as unlicensed, `baseline/THIRD_PARTY.md`).
