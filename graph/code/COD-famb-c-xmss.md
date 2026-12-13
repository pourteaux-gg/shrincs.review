---
id: "COD-famb-c-xmss"
type: "code-location"
title: "Family-B C XMSS: tree hashing, authentication path, signing and root recovery"
summary: "Stateless hypertree layers of height HSL/D over WOTS+C leaves: xmss_treehash computes a subtree recursively, xmss_auth_path takes the sibling subtree at each height, xmss_sign signs a 16-byte root with internal WOTS+C, and xmss_pk_from_sig climbs back to the layer root."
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
    path: "src/xmss.c"
    lines: "1-75"
    symbol: "xmss_treehash, xmss_root, xmss_auth_path, xmss_pk_from_sig, xmss_sign"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/xmss.c#L1-L75"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-merkle-tree"
  - type: "cites"
    target: "CON-hypertree"
  - type: "depends-on"
    target: "COD-famb-c-wots-c"
license: "MIT"
---

# Family-B C XMSS: tree hashing, authentication path, signing and root recovery

- **Leaves are WOTS+C.** SLH-DSA and the BIP use WOTS-TW in the hypertree. Family B instead signs each layer's root
  with WOTS+C in its stateless type values, so each layer signature carries a 32-byte `R` and a 4-byte counter on top
  of the chains. On this internal path the digest is the 16-byte root itself, and `R` is computed and written but not
  used by signer or verifier.
- **Internal messages.** Layers sign the 16-byte value from below directly, without the message hash.
- **Tree hashing.** Recursive, with the node address carrying the height and the index of its leftmost leaf shifted
  by the height. An authentication path recomputes each sibling subtree from scratch.
- **Recovery.** The low index bit chooses the side at each height. There are no length checks here; the caller
  passes fixed-size slices.

Described in our own words from `src/xmss.c` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
