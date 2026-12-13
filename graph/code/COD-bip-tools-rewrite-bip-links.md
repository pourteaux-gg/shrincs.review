---
id: "COD-bip-tools-rewrite-bip-links"
type: "code-location"
title: "BIP packaging at R1: relative links rewritten into bip-XXXX/"
summary: "tools/rewrite_bip_links.py rewrites relative links in bips/bip-XXXX.md that point into img/, impl/ or docs/ (markdown targets and src or href attributes) so they resolve under bip-XXXX/. Applied to R1 it accounts for all ten lines where the PR 2407 render differs from SHRINCS.md."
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
    path: "tools/rewrite_bip_links.py"
    blob: "b60635e24ca089dab3efda3c599b843be2beac35"
    lines: "1-29"
    symbol: "rewire"
    permalink: "https://github.com/SHRINCS/shrincs-bip/blob/4a01ad55578d83931ffa4b29f6a8931691725a12/tools/rewrite_bip_links.py#L1-L29"
links:
  - type: "part-of"
    target: "IMP-bip-impl"
  - type: "cites"
    target: "SPC-bip-pr-render"
  - type: "cites"
    target: "SPC-shrincs-md"
license: "MIT"
---

# BIP packaging at R1: relative links rewritten into bip-XXXX/

- **Pattern.** A markdown link opener or a `src=` / `href=` attribute, an optional `./`, then `img/`, `impl/` or
  `docs/`. The directory is prefixed with `bip-XXXX/`; absolute URLs are left alone.
- **Effect at R1.** Comparing SHRINCS.md at `4a01ad5` with `bip-XXXX.md` at `7bfbd444`, both 3,447 lines, the ten
  differing lines are eight image sources, the link to `docs/state.md` and the link to `impl/shrincs.py`. That is
  exactly this rewrite.

Described in our own words from `tools/rewrite_bip_links.py` at R1 (`PIN-R1-bip`, commit `4a01ad5`); no code is copied.
