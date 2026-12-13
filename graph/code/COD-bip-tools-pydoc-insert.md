---
id: "COD-bip-tools-pydoc-insert"
type: "code-location"
title: "Spec templating at R1: pseudocode and constants in SHRINCS.md generated from the implementation"
summary: "tools/pydoc_insert.py rewrites SHRINCS.md from impl/shrincs.py: each DOC marker gets that function's docstring and code (sha256 shows only its signature), the ADDRESS TYPES marker gets the 13 address classes in order, and each CONST marker gets the value of that name in impl.meta."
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
  - pin: "PIN-R1-bip"
    path: "tools/pydoc_insert.py"
    blob: "78fdf4d698f7ee45ad49d9829e5e59ee345be67c"
    lines: "1-173"
    symbol: "SpecFunction, address_types_code, __main__"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/tools/pydoc_insert.py#L1-L173"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "cites"
    target: "SPC-shrincs-md"
    note: "the document it regenerates"
  - type: "depends-on"
    target: "COD-bip-impl-meta-spec-constants"
  - type: "cites"
    target: "SPC-adrs"
    note: "the address block it fills"
license: "MIT"
---

# Spec templating at R1: pseudocode and constants in SHRINCS.md generated from the implementation

- **Parsing.** Reads `impl/shrincs.py` with `ast` and indexes its top-level functions by name. The extent of a
  definition comes from its node and `inspect.getblock`, extended over trailing comment lines up to the next blank
  line.
- **Markers.**
  - DOC markers: replaced by the docstring followed by the signature and the body without the docstring. `sha256`
    is listed as a library wrapper and shows only its signature.
  - ADDRESS TYPES: replaced by the source of `Address` and its twelve subclasses. The script refuses to run if any
    is missing or out of order.
  - CONST markers: each value is looked up in `impl.meta`, and a mismatched closing name is an error.
- **Output.** Writes `SHRINCS.new.md`, then replaces `SHRINCS.md` unless `--dry-run`.
- **State at R1.** We checked the 47 DOC blocks and the address block of SHRINCS.md (blob `1fb1f2a8`) line by line
  against `impl/shrincs.py` (blob `414ed01c`). Every code line is present, the only exception being the intended
  `sha256` signature without its colon. So at R1 the spec's pseudocode is the reference implementation, and a review
  of one covers the other. Six helpers (`ceildiv`, `replicate`, `zeros`, `concat`, `to_bytes`, `from_bytes`) have
  no DOC block.

Described in our own words from `tools/pydoc_insert.py` at R1 (`PIN-R1-bip`, commit `4a01ad5`); no code is copied.
