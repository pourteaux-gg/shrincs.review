---
id: "COD-famb-c-address-hash"
type: "code-location"
title: "Family-B C addresses, hash context and PRF_msg"
summary: "A 32-byte SLH-DSA-style address (4-byte layer, 12-byte tree, type, three words). Hashes reuse a SHA-256 context primed with pk_seed and 48 zero bytes. prf_msg is SHA-256 over sk_prf, pk_seed, opt_rand, an optional counter and the message, extended with a 4-byte block index; it is not HMAC."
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
    path: "src/address.c"
    lines: "1-53"
    symbol: "setLayerAddress … setTreeIndex"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/address.c#L1-L53"
  - pin: "PIN-R1-famB-c"
    path: "src/hash.c"
    lines: "1-54"
    symbol: "sha256_add_to_ctx, SHA256_Finalize, prf_msg"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/hash.c#L1-L54"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-adrs"
  - type: "cites"
    target: "CON-tweakable-hash"
  - type: "depends-on"
    target: "COD-famb-c-params"
license: "MIT"
---

# Family-B C addresses, hash context and PRF_msg

- **Address.** 32 bytes like FIPS 205's full ADRS, not the 22-byte compressed form the BIP uses: layer at 0, tree
  at 4 (a 4-byte and an 8-byte part), type at 16, then keypair, chain or height, and hash or index at 20, 24 and 28.
  All big-endian. Setting a type clears the 12 bytes after it.
- **Hashing.** Callers copy a context that has absorbed `pk_seed` and 48 zero bytes (one SHA-256 block, built in
  `shrincs.c`), then add the address and inputs. Most outputs are cut to 16 bytes.
- **`prf_msg`.**
  - Input: `sk_prf`, `pk_seed`, `opt_rand`, optionally a 4-byte grinding counter, then the message. Each 32-byte
    output block appends a 4-byte big-endian block index.
  - The family-B specification defines `PRF_msg` and `PRF_msg_ctr` as HMAC-SHA-256 keyed with `SK.prf`
    (`shrincs_spec/content/5-functions-and-addresses.tex`). This is a plain hash with the key as prefix instead.
  - The grinding counter is copied in host byte order, while the block index is converted to big-endian. The Rust
    port (`PIN-R1-famB-rs`, `src/hash.rs`) writes the counter big-endian, so on little-endian machines the two
    derive different `R` values for the same key and message. Both results verify, because the verifier only reads
    `R`.

Described in our own words from `src/address.c` and `src/hash.c` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
