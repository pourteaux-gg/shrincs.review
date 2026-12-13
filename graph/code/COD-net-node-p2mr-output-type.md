---
id: "COD-net-node-p2mr-output-type"
type: "code-location"
title: "Witness v2 P2MR as an output type: solver, address, signing and RPC plumbing (bitcoin-dev)"
summary: "The solver gains WITNESS_V2_P2MR. Its address is the generic bech32m encoding of a version-2 witness program, the node's own signer refuses it, decodescript does not offer P2SH or P2WSH wrapping, and a unit test checks only version 2 maps to the new type."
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
    path: "src/script/solver.h"
    blob: "38304cd3c5561f79411cb240a9c4ef17b3a3e4d3"
    lines: "34-34"
    symbol: "TxoutType::WITNESS_V2_P2MR"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/solver.h#L34-L34"
  - pin: "PIN-R1-net-node"
    path: "src/addresstype.cpp"
    blob: "e5bec305fcb0850a8423d3eccf5629d5b63882e7"
    lines: "94-99"
    symbol: "ExtractDestination"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/addresstype.cpp#L94-L99"
  - pin: "PIN-R1-net-node"
    path: "src/script/sign.cpp"
    blob: "defaf4c9c3bc2d2e78ba837cfd02c62e4cea8685"
    lines: "658-660"
    symbol: "SignStep"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/script/sign.cpp#L658-L660"
  - pin: "PIN-R1-net-node"
    path: "src/rpc/rawtransaction.cpp"
    blob: "ef643ba153c1d7722846b81e52fcc898bb943d78"
    lines: "530-545"
    symbol: "decodescript wrapping"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/rpc/rawtransaction.cpp#L530-L545"
  - pin: "PIN-R1-net-node"
    path: "src/rpc/rawtransaction.cpp"
    blob: "ef643ba153c1d7722846b81e52fcc898bb943d78"
    lines: "575-590"
    symbol: "decodescript segwit wrapping"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/rpc/rawtransaction.cpp#L575-L590"
  - pin: "PIN-R1-net-node"
    path: "src/test/transaction_tests.cpp"
    blob: "95c09c65e77876e811fead8877e0f140eeaaa24d"
    lines: "1375-1379"
    symbol: "witness version solver test"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/test/transaction_tests.cpp#L1375-L1379"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-output-policy"
  - type: "cites"
    target: "SPC-net-node-p2mr-overview"
license: "MIT"
---

# Witness v2 P2MR as an output type: solver, address, signing and RPC plumbing (bitcoin-dev)

- **Type.** `WITNESS_V2_P2MR`, described as Pay-to-Merkle-Root per BIP 360. The solver (`COD-net-node-p2mr-output-policy`)
  returns it for a 32-byte version-2 program.
- **Address.** No destination type of its own: `ExtractDestination` returns a `WitnessUnknown` with version 2 and the
  program, so the address is the plain bech32m encoding (`bcrt1z…` on regtest).
- **Signing.** `SignStep` returns false for it, with the comment that P2MR signing is not implemented. Wallet signing
  is in bdk-dev instead (`IMP-net-wallet`).
- **RPC.** Both wrapping checks in `decodescript` list it among the types that must not be wrapped.
- **Test.** The transaction test builds outputs with witness versions 2 and above and checks that only version 2
  solves to P2MR; others stay `WITNESS_UNKNOWN`.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
