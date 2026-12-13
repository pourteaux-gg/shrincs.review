---
id: "COD-bip-impl-meta-stateless-params"
type: "code-location"
title: "Stateless parameter model: WOTS-TW costs, FORS forgery bound and SLH-DSA comparison"
summary: "StatelessParameterSet takes h, d, a, k, w, a signature budget and a security level and computes sizes and SHA-256 compression counts for keygen, signing and verification, plus the FORS multi-target bound sigma via a rewritten SPHINCS+ formula at high Decimal precision."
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
    path: "impl/meta/stateless_params.py"
    blob: "6e3d4d0cd8d97ebdbac76b4baa942e643c795673"
    lines: "1-291"
    symbol: "wots_tw_chain_counts, compute_sigma, StatelessParameterSet, compute_sigma_bhk19"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/meta/stateless_params.py#L1-L291"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "implements"
    target: "SPC-stateless-parameters"
  - type: "cites"
    target: "SPC-performance"
    note: "source of the stateless rows"
  - type: "depends-on"
    target: "COD-bip-impl-meta-common"
license: "MIT"
---

# Stateless parameter model: WOTS-TW costs, FORS forgery bound and SLH-DSA comparison

- **WOTS-TW helpers.** Chain counts for any width. The checksum digit count is the checksum maximum's bit length
  divided by the width, rounded up; `shrincs.py` instead counts powers of `w` up to the maximum. Both give 3 at
  width 16.
- **Verification extremes.** The cheapest message is all 0xFF and the dearest all zero, with the checksum digits
  accounted for. Per layer that is 64 or 529 compressions, so a whole signature costs 467 to 2,792 with FORS (143)
  and the message hash (4). Our own arithmetic gives the same numbers.
- **Keygen and signing.** Keygen generates the 512 WOTS-TW keys of the top tree: 512 × 570 + 511 = 292,351. Signing
  averages over message digits and recomputes every FORS tree and every XMSS layer.
- **Security term.** `compute_sigma` evaluates the probability that a fresh `H_msg` output is covered by FORS
  signatures already published, for 2^45 leaves and a 2^40 budget. It works with about 232 significant digits and
  clamps negative rounding residue to zero. The original SPHINCS+ loop is kept as `compute_sigma_bhk19` for
  reference.
- **Comparison set.** `impl/meta/__init__.py` also builds SLH-DSA-SHA2-128s (`h = 63`, `d = 7`, `a = 12`, `k = 14`)
  with this class for the size and cost comparisons in SHRINCS.md.

Described in our own words from `impl/meta/stateless_params.py` at R1 (`PIN-R1-bip-impl`, commit `4a01ad5`); no code is copied (the file is treated as unlicensed, `baseline/THIRD_PARTY.md`).
