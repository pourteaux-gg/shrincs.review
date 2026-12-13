---
id: "COD-net-node-p2mr-tripwire-key-option"
type: "code-location"
title: "The -testp2mrtripwirekey option: a test-only Tripwire key (bitcoin-dev)"
summary: "A command-line option that replaces the default Tripwire P-521 key, which nobody holds a secret key for, with a 66-byte key given in hex. It is parsed into the chain options next to -testactivationheight, and anything other than 66 bytes of hex aborts start-up."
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
    path: "src/chainparams.cpp"
    blob: "bd45bd37a4cd259f6d081c286c6cfaf9fe4b66a7"
    lines: "26-54"
    symbol: "HandleDeploymentArgs"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/chainparams.cpp#L26-L54"
  - pin: "PIN-R1-net-node"
    path: "src/kernel/chainparams.h"
    blob: "24bb3c4ec82831d50fa5b907d42c1a1469ae45f8"
    lines: "142-143"
    symbol: "p2mr_tripwire_key"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/kernel/chainparams.h#L142-L143"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-deployment-options"
  - type: "cites"
    target: "COD-net-node-p2mr-tripwire-tests"
  - type: "cites"
    target: "CON-p2mr-tripwire"
license: "MIT"
---

# The -testp2mrtripwirekey option: a test-only Tripwire key (bitcoin-dev)

- **Field.** `p2mr_tripwire_key` is an optional byte vector in the chain options. Its comment says it is the P-521
  public key of the Tripwire, used in place of the one nobody has a secret key for.
- **Parsing.** Hex-decoded; anything that does not decode to exactly 66 bytes throws an error naming the option.
  The point is not checked to be on the curve here.
- **Use.** The functional test starts two nodes with a key whose secret it knows, so it can trip the Tripwire, and a
  third node without it, which keeps the default script (`COD-net-node-func-p2mr-tripwire`).
- **Scope.** `HandleDeploymentArgs` runs for every network, mainnet included, and `ApplyDeploymentOptions` then
  builds the Tripwire script from this key or from the default key. Unlike `-testactivationheight` and `-vbparams`,
  `init.cpp` does not refuse this option on mainnet. It changes nothing there while P2MR cannot be activated on
  mainnet. The help text marks it test-only and debug-only.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
