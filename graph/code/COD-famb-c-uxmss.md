---
id: "COD-famb-c-uxmss"
type: "code-location"
title: "Family-B C UXMSS: the unbalanced stateful tree with HSF + 1 leaves"
summary: "The stateful tree is a left spine of HSF levels: leaf q (1 to HSF) sits at depth q, and leaves HSF and HSF + 1 share the bottom. The root folds WOTS+C public keys from the bottom up; a leaf's path is the subtree below it followed by the spine leaves above it."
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
    path: "src/uxmss.c"
    lines: "1-129"
    symbol: "uxmss_treehash, uxmss_root, uxmss_auth_path, uxmss_pk_from_sig, uxmss_sign"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/uxmss.c#L1-L129"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-uxmss"
  - type: "depends-on"
    target: "COD-famb-c-wots-c"
license: "MIT"
---

# Family-B C UXMSS: the unbalanced stateful tree with HSF + 1 leaves

- **Indexing.** Leaves are numbered from the top: leaf `q` is the WOTS+C key with keypair index `q`, and its
  authentication path has `q` nodes, except the two bottom leaves (`HSF`, `HSF + 1`), which both have `HSF`.
- **Root (L3-33).** Starts from leaf `HSF + 1` and, going up, hashes the leaf at each level
  on the left of the running value under a tree address whose height counts from the bottom.
- **Paths.** For `q ≤ HSF`, the first node is the root of everything below leaf `q`, recomputed each time, then
  the leaves above it. Signing deep leaves therefore costs a full rebuild of the remaining spine.
- **Recovery.** Folds the path from the leaf up and needs `q`, which the verifier infers from the signature length
  (`COD-famb-c-shrincs`).
- **Signing** hashes the message (not internal) and so carries `R` and a counter, like the stateless layers.

Described in our own words from `src/uxmss.c` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
