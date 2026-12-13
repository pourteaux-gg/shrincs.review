---
id: "COD-famb-c-params"
type: "code-location"
title: "Family-B C parameters: three compile-time sets (B, B32, L) and their sizes"
summary: "constants.h selects one of three parameter sets at compile time (SHRINCS_L if none is defined; the Makefile builds B32) and derives WOTS+C, XMSS, PORS+FP and signature sizes from them, plus PORS+FP index-extraction constants and 18 address type values."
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
    path: "include/constants.h"
    lines: "1-90"
    symbol: "N, R_LEN, W, L, SWN, HSF, HSL, D, T, B, K, M_MAX and derived sizes"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/include/constants.h#L1-L90"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-wots-c"
  - type: "cites"
    target: "CON-uxmss"
  - type: "implements"
    target: "SPC-famb-spec-params"
license: "MIT"
---

# Family-B C parameters: three compile-time sets (B, B32, L) and their sizes

- **Common.** 16-byte hashes and a 32-byte randomizer `R`.
- **Sets (our evaluation of the formulas).**

| Set | Chains | Sum target | Max UXMSS depth | Hypertree | PORS+FP | Max stateful sig | Stateless sig |
|:--|:--|:--|:--|:--|:--|:--|:--|
| B | 16 of 256 steps | 2040 | 141 | 2 × 12 | 6 of 9,245,141, height 24 | 2,564 B | 2,568 B |
| B32 | 16 of 256 steps | 2040 | 210 | 4 × 8 | 11 of 109,571, height 17 | 3,668 B | 3,680 B |
| L (default) | 64 of 4 steps | 140 | 189 | 2 × 12 | as B | 4,100 B | 4,104 B |

- **Sum target.** B and B32 use the midpoint of the digit sum. L uses 140 of a maximum 192, above the midpoint, which
  leaves the verifier 52 chain steps.
- **Size gap.** In every set the stateless size is only 3 to 12 bytes above the largest stateful size, and the
  verifier tells the two apart by length alone (`COD-famb-c-shrincs`).
- **Addresses.** Type values 0 to 0x11 cover stateful WOTS, stateless WOTS, PORS+FP, message hashes and the
  combined root (`COD-famb-c-address-hash`).
- **Builds.** The Ledger app's copy defaults to B (`PIN-R1-famB-ledger`, file `shrincs/constants.h`), the Makefile to B32, the header to L.

Described in our own words from `include/constants.h` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
