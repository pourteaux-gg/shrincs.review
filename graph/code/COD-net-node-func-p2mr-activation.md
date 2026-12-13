---
id: "COD-net-node-func-p2mr-activation"
type: "code-location"
title: "P2MR functional test: behaviour before activation and the depth-zero rule (bitcoin-dev)"
summary: "Before activation a witness v2 output is anyone-can-spend in blocks but refused by the mempool. After it, a one-leaf tree is still spendable by anyone in a block, signed or not, and refused only by policy; witnesses of fewer than two elements are invalid."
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
    lines: "484-498"
    symbol: "test_before_activation"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L484-L498"
  - pin: "PIN-R1-net-node"
    path: "test/functional/feature_p2mr.py"
    blob: "3e9387acd9aec9119c7053ecd25b466d0b985882"
    lines: "540-558"
    symbol: "test_depth_zero"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L540-L558"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-script-errors"
  - type: "cites"
    target: "SPC-net-node-p2mr-standardness"
  - type: "depends-on"
    target: "COD-net-node-func-p2mr-tree"
license: "MIT"
---

# P2MR functional test: behaviour before activation and the depth-zero rule (bitcoin-dev)

- **Before activation (height < 120).** `getdeploymentinfo` shows the buried deployment as inactive on node 0 and
  absent on node 2, and the Tripwire as inactive. `decodescript` reports `witness_v2_p2mr` with a `bcrt1z` address. A
  spend with a garbage witness is refused by the mempool as an upgradable witness version, but a block containing it
  is valid.
- **Depth zero.** The one-leaf tree's control block is a single byte (version with the low bit set). Both a correctly
  signed spend and one with an empty stack are refused by the mempool with the depth-zero reason, and both are valid
  in a block. So at consensus a one-leaf P2MR output is anyone-can-spend, kept for a future soft fork.
- **Short witnesses.** An empty witness, a control block alone, and an empty script with a control block are each
  invalid in blocks, with the empty-witness or hash-mismatch errors.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
