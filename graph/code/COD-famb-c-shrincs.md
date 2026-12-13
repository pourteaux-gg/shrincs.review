---
id: "COD-famb-c-shrincs"
type: "code-location"
title: "Family-B C top level: key generation, stateful and stateless signing, verification by length"
summary: "Keys come from a 48-byte seed; the public root hashes the stateful and stateless roots. Stateful signatures prepend the stateless root and use the next UXMSS leaf; stateless ones prepend the stateful root and use PORS+FP plus D XMSS layers. Verification picks the path by signature length."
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
    path: "src/shrincs.c"
    lines: "1-331"
    symbol: "parse_idx, shrincs_key_gen, shrincs_restore, shrincs_sign_stateful, shrincs_sign_stateless, shrincs_verify_stateful, shrincs_verify_stateless, shrincs_verify"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/shrincs.c#L1-L331"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-shrincs-family-b"
  - type: "implements"
    target: "SPC-famb-spec-overview"
  - type: "cites"
    target: "CON-sequential-combiner"
  - type: "depends-on"
    target: "COD-famb-c-uxmss"
  - type: "depends-on"
    target: "COD-famb-c-xmss"
  - type: "depends-on"
    target: "COD-famb-c-pors-fp"
license: "MIT"
---

# Family-B C top level: key generation, stateful and stateless signing, verification by length

- **Keys (L19-80).** The seed is split into `sk_seed`, `sk_prf` and `pk_seed`. The public key is `pk_seed` and
  `H(ROOT address, sf_root, sl_root)`; the secret key keeps both roots. `shrincs_key_gen` draws the seed with
  OpenSSL's `RAND_bytes` and ignores its return value.
- **Stateful signing (L82-113).** Refuses an invalid state or `q > HSF + 1`, signs with leaf `q` and stores the
  incremented counter in memory only. The signature is `sl_root`, the WOTS+C signature and `q` path nodes.
- **Stateless signing (L115-164).** `sf_root`, then the PORS+FP signature, then D XMSS layers. The first layer
  address carries tree and leaf from the XOF bits; each layer signs the root below.
- **Verification dispatch (L321-331).** Lengths up to the largest stateful size go to the stateful verifier;
  anything longer goes to the stateless one.
- **Stateful verification (L166-220).** Rejects lengths that are not a whole number of path nodes, or depths outside
  1 to `HSF`. A depth of `HSF` is tried as both bottom leaves.
- **Stateless verification (L222-319).**
  - Takes no length argument and reads a fixed `SL_SIZE` bytes. So a signature between the largest stateful size
    and `SL_SIZE` is read past its end (3 bytes for sets B and L, 11 for B32), and a longer one verifies with its
    extra bytes ignored.
  - It rejects any non-zero byte in the unused PORS+FP authentication slots.
  - The Rust port checks `len == SL_SIZE` (`PIN-R1-famB-rs`, `src/shrincs.rs`).

Described in our own words from `src/shrincs.c` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
