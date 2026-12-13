---
id: "COD-famb-c-wots-c"
type: "code-location"
title: "Family-B C WOTS+C: chains, constant-sum grinding, signing and recovery"
summary: "WOTS+C with a 4-byte grinding counter carried in the signature: the signer hashes the message digest under a grinding address with counters from 0 until the digits sum to SWN, then reveals each chain at its digit; the verifier recomputes the digits, rejects a wrong sum and completes the chains."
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
    path: "src/wots_c.c"
    lines: "1-321"
    symbol: "base_w, chain, wots_pk_gen, wots_grind, wots_digest, wots_sign, wots_pk_from_sig"
    permalink: "https://github.com/BlockstreamResearch/shrincs-c/blob/345b0a64ce8d00c16c35952375dea6d13ec48c85/src/wots_c.c#L1-L321"
links:
  - type: "part-of"
    target: "IMP-famb-c"
  - type: "cites"
    target: "CON-wots-c"
  - type: "depends-on"
    target: "COD-famb-c-address-hash"
license: "MIT"
---

# Family-B C WOTS+C: chains, constant-sum grinding, signing and recovery

- **Digits (`base_w`).** Reads one byte at a time and takes `log2 W` bits per digit, most significant first. Correct
  only when `log2 W` divides 8, which holds for W = 4 and W = 256.
- **Keys.** Each chain secret is a hash of the address (PRF type) and `sk_seed`. Chains apply `F` under hash-type
  addresses with the step as the hash word. The public key hashes all chain tips under the WOTS public-key address.
  Stateful and stateless uses differ only in type values.
- **Signing (L168-241).**
  - `R` from `prf_msg` with `opt_rand` fixed to `pk_seed`, so signing is deterministic; a comment notes randomness
    as the alternative.
  - Digest: `H(address, R, pk_root, message)`, unless the caller passes an internal 16-byte value (a root, on the
    hypertree path).
  - Grinding counter from 0 upward; the signature is `R`, the 4-byte counter, then L chain values.
- **Exhaustion.** `wots_grind` returns 0 if no counter below 2^32 − 1 works, the same value as success at counter 0,
  and leaves the digits unset. A comment marks this as open. Our own count of digit strings gives a success chance per
  counter of about 1 in 748 for set B and about 1 in 6.2 million for set L. Exhaustion is therefore negligible, but
  under set L every WOTS+C signature, including each hypertree layer, costs millions of hashes.
- **Verification (L243-321).** Recomputes the digest and digits at the signed counter, returns 0 if the sum is not
  `SWN`, otherwise completes each chain to `W − 1` and hashes the tips.
- **Internal digests.** The internal path copies `message_len` bytes into a 16-byte buffer, so it relies on callers
  passing 16.

Described in our own words from `src/wots_c.c` in `BlockstreamResearch/shrincs-c` at `345b0a6` (`PIN-R1-famB-c`, family B, separate lane). The repository has no licence, so nothing is copied.
