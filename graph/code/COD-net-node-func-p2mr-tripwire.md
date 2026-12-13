---
id: "COD-net-node-func-p2mr-tripwire"
type: "code-location"
title: "P2MR functional test: tripping the Tripwire, its effects, restart and reorganization (bitcoin-dev)"
summary: "The test spends the Tripwire output with its known key: in that block ECC spends are still valid, afterwards they are evicted and invalid whatever their key, PQC spends are unaffected, the state survives a restart, invalidating the block undoes it, and a non-enforcing node follows the chain."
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
    path: "test/functional/feature_p2mr.py"
    blob: "3e9387acd9aec9119c7053ecd25b466d0b985882"
    lines: "560-649"
    symbol: "test_tripwire, fund_ecc_spends_for_tripwire"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L560-L649"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-tripwire-eviction"
  - type: "cites"
    target: "COD-net-node-tripwire-marker"
  - type: "cites"
    target: "COD-net-node-rpc-tripwire"
  - type: "cites"
    target: "CON-p2mr-tripwire"
  - type: "depends-on"
    target: "COD-net-node-func-p2mr-tree"
license: "MIT"
---

# P2MR functional test: tripping the Tripwire, its effects, restart and reorganization (bitcoin-dev)

- **Setup.** `getp2mrtripwireinfo` reports the active, untripped Tripwire with its script and address. Node 2,
  without the test key, reports a different script and P2MR inactive. The Tripwire script is a two-leaf ECC tree
  with the same P-521 `CHECKSIG` in both leaves.
- **Spending.** A signature by another key is invalid. A block containing both an ECC spend and the Tripwire spend
  is valid. After it, both enforcing nodes report the trip height, and the UTXO count shows one extra entry, the
  marker.
- **Effects.**
  - An ECC spend waiting in the mempool is evicted, while a PQC spend stays.
  - Later blocks with ECC spends, through P-521 or P-521 + secp256k1 keys, are refused.
  - A second Tripwire output can no longer be spent.
  - PQC spends, the type-0x07 hybrid included, are still mined.
- **Persistence.** After a restart, the trip height and the refusal remain.
- **Reorganization.** Invalidating the tripping block restores the untripped state and the UTXO count, and
  re-allows the ECC spend; reconsidering the block trips it again.
- **Compatibility.** Node 2 syncs to the same tip.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
