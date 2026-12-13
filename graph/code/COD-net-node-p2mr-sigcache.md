---
id: "COD-net-node-p2mr-sigcache"
type: "code-location"
title: "Signature cache entries for SHRINCS and P-521 (bitcoin-dev)"
summary: "The signature cache gets two more salted hashers, padded with 'Q' (SHRINCS) and 'P' (P-521 Schnorr) so their entries cannot collide with ECDSA ('E') or BIP 340 ('S') ones. An entry hashes the public key, the message length, the message and the signature, and the caching checker wraps both verifiers."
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
  - pin: "PIN-R1-net-node"
    path: "src/script/sigcache.cpp"
    blob: "6319a2b97e14b7704b5197384759b321e2e286c3"
    lines: "34-74"
    symbol: "SignatureCache::SignatureCache, ComputeEntryShrincs, ComputeEntryP521"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/sigcache.cpp#L34-L74"
  - pin: "PIN-R1-net-node"
    path: "src/script/sigcache.cpp"
    blob: "6319a2b97e14b7704b5197384759b321e2e286c3"
    lines: "112-130"
    symbol: "CachingTransactionSignatureChecker::VerifyShrincsSignature, VerifyP521SchnorrSignature"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/sigcache.cpp#L112-L130"
  - pin: "PIN-R1-net-node"
    path: "src/script/sigcache.h"
    blob: "b45be26e5ddefb1063838c561bd8d9a2b269cbbe"
    lines: "45-83"
    symbol: "SignatureCache, CachingTransactionSignatureChecker"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/sigcache.h#L45-L83"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-checksig"
  - type: "cites"
    target: "COD-net-node-shrincs-verify"
  - type: "cites"
    target: "COD-net-node-p521-schnorr"
license: "MIT"
---

# Signature cache entries for SHRINCS and P-521 (bitcoin-dev)

- **Domain separation.** The cache keys every entry with a per-node random nonce. The two new hashers absorb the
  nonce and a 32-byte block starting with `Q` or `P`, so the four signature kinds use separate key spaces.
- **Entry content.** The public key comes first without a length, which the comment justifies by its fixed size.
  Then the message length as an 8-byte little-endian number, the message, and the signature. Unlike Schnorr entries,
  which hash a 32-byte sighash, these take the full message, because a hybrid signature's message includes the
  weaker signatures before it.
- **Behaviour.** A hit returns success without verifying (optionally erasing the entry); a miss verifies, and only
  stores the entry if the caller asks. Failed verifications are never cached.
- **Why it matters.** Stateless SHRINCS verification costs up to a few thousand compressions
  (`SPC-performance`), so block validation relies on mempool acceptance having cached it.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
