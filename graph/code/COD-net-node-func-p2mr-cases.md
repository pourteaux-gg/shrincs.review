---
id: "COD-net-node-func-p2mr-cases"
type: "code-location"
title: "P2MR functional test: 153 spend cases checked in the mempool and in blocks, dumped as vectors (bitcoin-dev)"
summary: "make_cases defines 153 spends of the tree, each with its expected consensus error and policy refusal; test_cases checks every one against node 0's mempool and in a block, mines the valid ones, and with TEST_DUMP_DIR set writes them as the p2mr_script_vectors.json unit-test input."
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
    lines: "113-137"
    symbol: "Case, Signer"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L113-L137"
  - pin: "PIN-R1-net-node"
    path: "test/functional/feature_p2mr.py"
    blob: "3e9387acd9aec9119c7053ecd25b466d0b985882"
    lines: "268-538"
    symbol: "make_cases, test_cases"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/test/functional/feature_p2mr.py#L268-L538"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-script-vectors"
  - type: "cites"
    target: "COD-net-node-p2mr-script-errors"
  - type: "cites"
    target: "COD-net-node-p2mr-sighash"
  - type: "depends-on"
    target: "COD-net-node-func-p2mr-tree"
license: "MIT"
---

# P2MR functional test: 153 spend cases checked in the mempool and in blocks, dumped as vectors (bitcoin-dev)

- **Case record.** Name, leaf, a function from a signer to the witness stack, the consensus error (or none), a
  separate policy refusal, optional changes to the control block and the revealed script, an annex, and whether the
  Tripwire disables it.
- **Signer helper.** Computes the BIP 342-style signature message for the spend, with the key type as `key_version`.
- **Coverage.** Most cases go through the PQC leaf version, the rest through the ECC version and the two other
  versions. They cover:
  - each key type valid and with each hash type;
  - corrupted parts of each hybrid signature;
  - signatures one byte short or long;
  - wrong key versions in the signature message;
  - control-block and script changes;
  - annexes;
  - stateful and stateless SHRINCS signatures.
- **Two checks per spend.** Invalid spends are refused by the mempool and in a block. Valid ones are accepted by
  `testmempoolaccept`, or refused with their policy reason, and then all mined together.
- **Vectors.** Each case becomes a JSON record: transaction, spent output, error, standardness error, ECC flag. The
  unit test (`COD-net-node-p2mr-script-tests`) replays that file against the consensus code.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
