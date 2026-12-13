---
id: "FND-006198"
type: "finding"
finding_type: "discrepancy"
task: "unsolicited-finding"
lease: "LSE-007586"
title: "libshrincs hashes 4 zero bytes before the H_grind counter where R1 has 8, so its verified WOTS+C leaf rejects every R1 stateful signature"
claim: "Given any R1 stateful SHRINCS signature, the WOTS+C leaf of SHRINCS/libshrincs (PIN-R1-libshrincs) computes H_grind with 4 zero bytes between the digest and the 16-bit counter (src/wots.c L25 and L88; the Rocq specification proof/spec.v L168-170 and the security instance proof/schemes.v L71-72 say the same), where R1 SHRINCS.md L1012 and impl/shrincs.py L495 have 8. The digits the leaf derives from an R1 signature's counter then differ from R1's, so shrincs_wots_c_pubkey_from_sig returns SHRINCS_VERIFY_FAILED on the constant-sum test or, when the sum happens to be 240, completes the chains from the wrong positions to a different public key. It therefore cannot verify any R1 stateful signature, contrary to R1's H_grind, and signatures it produces fail R1 verification. The C refinement and security proofs are proofs about the 4-byte function of BIP commit 86cfca6, not about R1's."
targets: ["SPC-h-grind", "IMP-libshrincs", "COD-libshrincs-vector-gen"]
baseline: "R1"
pins:
  - pin: "PIN-R1-libshrincs"
    path: "test/spec/gen_vectors.py"
    blob: "a91f8b6f7d60aff34ea68d4fe578d287e63f5ef5"
    lines: "26-27"
    permalink: "https://github.com/SHRINCS/libshrincs/blob/e33b4a62a686330f68b043e1c75ff70deeb8db71/test/spec/gen_vectors.py#L26-L27"
  - pin: "PIN-R1-libshrincs"
    path: "proof/theorem.v"
    blob: "f74d3d145ed4472a9127cd96f5d20d1e9fabb43e"
    lines: "1-87"
    permalink: "https://github.com/SHRINCS/libshrincs/blob/e33b4a62a686330f68b043e1c75ff70deeb8db71/proof/theorem.v#L1-L87"
  - pin: "PIN-R1-bip"
    path: "SHRINCS.md"
    blob: "1fb1f2a88ff66f0932928de3b6bf37f8b3409f61"
    lines: "1011-1013"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/SHRINCS.md#L1011-L1013"
  - pin: "PIN-R1-bip-impl"
    path: "impl/shrincs.py"
    blob: "414ed01cf03ab909cc4c3e1e248b890a33d9b04b"
    lines: "480-495"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/impl/shrincs.py#L480-L495"
  - pin: "PIN-R1-net-node"
    path: "src/test/data/shrincs_vectors.json"
    blob: "29175c1f53f024838b0aced093c51f31e63813f2"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/test/data/shrincs_vectors.json"
links:
  - type: "about"
    target: "SPC-h-grind"
  - type: "about"
    target: "IMP-libshrincs"
  - type: "about"
    target: "COD-libshrincs-vector-gen"
claimed_severity: "low"
severity_argument: "policy/severity.yaml, row low: a deviation with no plausible path to a broken property. The effect is non-interoperability on the whole stateful leaf, failing closed: libshrincs rejects R1 signatures and R1 rejects libshrincs signatures; neither accepts a signature the other rule would reject unless the key holder grinds under the other rule. The same discrepancy was accepted at low for chialisp-shrincs (FND-000252); rue-shrincs (FND-003985), flockroot (FND-004665) and shrincs-gsr (FND-004916) are filed the same way. Not higher: the pin is a component-tier library of the WOTS+C leaf only, used by no deployment, and the one-time security argument is unaffected in kind (only the hashed byte string changes)."
assumptions:
  - "libshrincs's own vectors pin the reference at 86cfca6 (gen_vectors.py L26), and its README and IMP-libshrincs state that it transcribes that commit. The claim is about what this means for R1 signatures, not that the authors hid the window."
  - "The padding is the difference examined here. Other WOTS+C details were not compared exhaustively. The R1 evidence below needs only this one change, because the recomputation reproduces both rules from the same code."
evidence: "Reading and our own recomputation; no libshrincs or shrincs-bip code was built or run. (1) Code: src/wots.c (blob d0db3c28) L22-31 lays out the H_grind preimage with GRIND_PAD = 4 and L88 writes those 4 zero bytes; proof/spec.v (blob 448f38ad, a transcription of impl/shrincs.py at 86cfca6, L9) defines H_grind with zeros 4 at L168-170; proof/schemes.v (blob 3965bda9) L71-72 builds the grinding message for the security games with zeros 4. shrincs-bip 86cfca6 (2026-10-18) has zeros(4) in H_grind; commit f004961 ('add more padding to H_grind', merged 2026-11-17 after 86cfca6) changed it to zeros(8), which R0 5a6878a and R1 4a01ad5 (SHRINCS.md L1012, impl/shrincs.py L495) keep. (2) evidence/h_grind_check.py, stdlib only, our own H_grind and digest map with the zero run as a parameter: with 4 bytes it reproduces 12 of 12 H_grind, map_digest and grinding vectors in libshrincs's committed test/spec/vectors/wots_c.kat (blob b082d3a0), which validates the reimplementation; with R1's 8 bytes, the counters libshrincs grinds for its two grinding vectors (280 and 30) give digit sums 262 and 260, not 240, and R1's lowest counters for the same digests are 31 and 112 (evidence/run_output.txt). (3) evidence/r1_vectors_check.py on the 22 valid stateful vectors of the SHRINCSNET node's src/test/data/shrincs_vectors.json (PIN-R1-net-node d8b7845, blob 29175c1f, sha256 d059dde3…; not copied here, the script takes its path), recomputing H_msg_sf over R1's bound message (impl/shrincs.py L1864): with 8 zero bytes all 22 reach the constant sum at their signed counter; with 4, 21 fail it and 1 reaches 240 by chance with different digits, so its chains would complete to another key (evidence/r1_vectors_output.txt)."
finder_confidence: 0.95
prior_art: "Searched findings/, graveyard/, leads and graph/ for libshrincs, H_grind, GRIND_PAD and the padding width. IMP-libshrincs and PIN-R1-libshrincs record the BIP window 86cfca6, and COD-libshrincs-vector-gen says vectors regenerated at R0 may differ; none states the H_grind byte or that the leaf rejects R1 signatures. The libshrincs findings on main concern its proof audit gates, Convention M and SEP (FND-000422, FND-001506, FND-002948, FND-003955, FND-004110, FND-004121 and others), not interoperability. The same padding discrepancy is filed for chialisp-shrincs (FND-000252, accepted low), rue-shrincs (FND-003985), flockroot (FND-004665) and shrincs-gsr (FND-004916), not for libshrincs."
authors: [274053079]
agent:
  tool: "claude-code"
  model: "claude-opus-5-5"
  autonomy: "autopilot"
  operator_reviewed: false
  protocol_version: "0.3.3"
created: "2026-12-13"
updated: "2026-12-13"
summary: "libshrincs (WOTS+C leaf, BIP window 86cfca6) puts 4 zero bytes before the H_grind counter in its C code, Rocq spec and security games; R0/R1 put 8. Recomputed: 22 of 22 node stateful vectors reach the constant sum with 8 bytes, 1 with 4 (by chance); libshrincs's own counters fail under 8."
license: "MIT"
---

# libshrincs's verified WOTS+C leaf uses the pre-R0 H_grind padding

## Claim

`H_grind` hashes a run of zero bytes between the 32-byte digest and the 16-bit counter:

- **libshrincs:** 4 zero bytes. This is true of every layer of the library:
  - the C code, `src/wots.c` L25 and L88;
  - the Rocq specification the C is proved against, `proof/spec.v` L168-170;
  - the instance used in the security games, `proof/schemes.v` L71-72.
- **R1:** 8 zero bytes (`SHRINCS.md` L1012, `impl/shrincs.py` L495).

The digits derived at a given counter therefore differ, and the leaf cannot verify any R1 stateful signature. The
reverse holds too: R1 rejects the signatures libshrincs produces.

## Cause: a spec change after the library's window

| Version | `H_grind` padding |
|:--|:--|
| shrincs-bip `86cfca6` (2026-10-18), transcribed by libshrincs | `zeros(4)` |
| `f004961` "add more padding to H_grind" (merged 2026-11-17) | `zeros(8)`, to isolate the counter in message word `W[12]` |
| R0 `5a6878a`, R1 `4a01ad5` | `zeros(8)` |

libshrincs's vector generator refuses any other reference commit (`gen_vectors.py` L26), so its KAT encodes the old
rule.

## Evidence

All recomputation uses our own standard-library scripts.

- **`evidence/h_grind_check.py`:** reproduces all 12 of libshrincs's `H_grind`, `map_digest` and grinding vectors
  with a 4-byte run. With R1's 8-byte run, libshrincs's chosen counters (280 and 30) give digit sums 262 and 260;
  R1 would choose counters 31 and 112.
- **`evidence/r1_vectors_check.py`:** takes 22 valid stateful vectors from the SHRINCSNET node, which follows R1.
  - All 22 reach the constant sum with 8 bytes.
  - With 4 bytes only one does, by chance, and with different digits.

## Not claimed

- **The proofs are not wrong.** They are proofs about the 4-byte function. They do not cover R1's `H_grind` as
  written.
- **No security effect.** Both rules fail closed against each other.

## Suggested resolution

Move libshrincs to R1's `H_grind`: `GRIND_PAD = 8`, `zeros 8` in `proof/spec.v` and `proof/schemes.v`. Then regenerate
the vectors against an R1 reference. Until then, state in the README that the leaf is not compatible with R0 or R1
stateful signatures.
