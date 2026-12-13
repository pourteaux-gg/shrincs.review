---
id: "COD-bip-tools-mypy-plugin"
type: "code-location"
title: "mypy plugin at R1: value annotations checked as plain types, bounds left as metadata"
summary: "tools/mypy_plugin.py makes mypy read Bytes[...] as bytes and Array[T, n] as list[T], failing only on the wrong number of arguments. Static checking therefore confirms base types; the length and width bounds the annotations carry are not checked by it."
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
    path: "tools/mypy_plugin.py"
    blob: "bbc0751dadd704691991dee5763ea4df6b4a056d"
    lines: "1-41"
    symbol: "analyze_bytes, analyze_array, ValueTypesPlugin"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/tools/mypy_plugin.py#L1-L41"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "cites"
    target: "SPC-value-types"
license: "MIT"
---

# mypy plugin at R1: value annotations checked as plain types, bounds left as metadata

- **Hooks.** For `Bytes` and `Array` under both module paths (`shrincs.` for scripts, `impl.shrincs.` for the spec
  tooling), the plugin replaces the annotation with `bytes` or `list[element]`. It reports an error only when
  `Bytes` has other than one argument or `Array` other than two.
- **What this means for the "checked mechanically" wording.** SHRINCS.md line 485 says the notation is written as
  `typing.Annotated` metadata so it can be checked mechanically. With this plugin, mypy checks the base types and the
  argument count. The sizes and ranges stay metadata: here, only the implementation's `assert` statements and the
  explicit length checks in `shrincs_verify` act on them.

Described in our own words from `tools/mypy_plugin.py` at R1 (`PIN-R1-bip`, commit `4a01ad5`); no code is copied.
