---
id: "COD-net-node-p2mr-deployment"
type: "code-location"
title: "P2MR buried deployment and Tripwire script in the consensus parameters (bitcoin-dev)"
summary: "P2MR is a buried deployment named p2mr whose height defaults to the maximum integer, so it is active on no network unless -testactivationheight=p2mr@<height> sets one. The consensus parameters also carry the Tripwire scriptPubKey, and validation.h declares the query for whether it was tripped."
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
    path: "src/consensus/params.h"
    blob: "2ef4a7cfca90de08e21ca1e8d2de9c5583b8f07a"
    lines: "36-38"
    symbol: "BuriedDeployment, ValidDeployment"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/consensus/params.h#L36-L38"
  - pin: "PIN-R1-net-node"
    path: "src/consensus/params.h"
    blob: "2ef4a7cfca90de08e21ca1e8d2de9c5583b8f07a"
    lines: "113-120"
    symbol: "P2MRHeight, p2mr_tripwire_script"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/consensus/params.h#L113-L120"
  - pin: "PIN-R1-net-node"
    path: "src/consensus/params.h"
    blob: "2ef4a7cfca90de08e21ca1e8d2de9c5583b8f07a"
    lines: "166-167"
    symbol: "DeploymentHeight"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/consensus/params.h#L166-L167"
  - pin: "PIN-R1-net-node"
    path: "src/deploymentinfo.cpp"
    blob: "d2680c06cd3265fb99ee9a7aebaaacbebc4b6c15"
    lines: "32-51"
    symbol: "DeploymentName, GetBuriedDeployment"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/deploymentinfo.cpp#L32-L51"
  - pin: "PIN-R1-net-node"
    path: "src/validation.h"
    blob: "9ea4b0da4d371ae797e88b19bd3b7d0bb3bca246"
    lines: "1425-1426"
    symbol: "IsP2MRTripwireTripped"
    permalink: "https://github.com/shrincsnet/bitcoin-dev/blob/d8b78453361927175ce9c3c4465bd9294659f26a/src/validation.h#L1425-L1426"
links:
  - type: "part-of"
    target: "IMP-net-node"
  - type: "cites"
    target: "COD-net-node-p2mr-deployment-options"
  - type: "cites"
    target: "COD-net-node-rpc-deployment"
  - type: "cites"
    target: "COD-net-node-tripwire-marker"
  - type: "cites"
    target: "SPC-net-node-p2mr-signet"
license: "MIT"
---

# P2MR buried deployment and Tripwire script in the consensus parameters (bitcoin-dev)

- **Deployment.** `DEPLOYMENT_P2MR` is appended after the existing buried deployments, and `ValidDeployment` now
  ends at it. Its height is `P2MRHeight`, the maximum integer by default. The comment says it is deployed nowhere by
  default and is meant to be set on a custom signet.
- **Name.** `deploymentinfo.cpp` maps it to and from the string `p2mr`, which is what `-testactivationheight` and
  `getdeploymentinfo` use.
- **Tripwire.** `p2mr_tripwire_script` holds the output script whose spending, once P2MR is active, disables the ECC
  leaf version in every later block (`CON-p2mr-tripwire`). Where it is filled in, and from which key, is in
  `COD-net-node-p2mr-deployment-options`.
- **Query.** `IsP2MRTripwireTripped` takes a coins view and reports whether a block of that chain tripped it.
  `COD-net-node-tripwire-marker` describes the marker it reads.

Described in our own words from `shrincsnet/bitcoin-dev` at `d8b7845` (`PIN-R1-net-node`); the repository is MIT-licensed, and nothing beyond identifiers is reproduced.
