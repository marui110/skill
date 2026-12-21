---
name: google-design-md
description: >-
  Write or validate a DESIGN.md that follows Google's open DESIGN.md format (google-labs-code/design.md, alpha).

metadata:
  author: Google Labs (vendored spec + examples)
  origin: https://github.com/google-labs-code/design.md
  license: Apache-2.0
  vendored: "2026-12-06 (main branch tarball)"
---

# Google DESIGN.md Format

A DESIGN.md is one file: YAML frontmatter carries machine-readable tokens, the body carries the human/agent prose that raw tokens can't express (mood, hierarchy rationale, do/don't). Google's spec makes it a cross-tool standard.

## What lives here

- `references/spec.md` — the full format specification (alpha). Read it before writing a file from scratch.
- `examples/atmospheric-glass/` — complete official example with concrete glass values (blur, opacity, outlines) in DESIGN.md + design_tokens.json + tailwind.config.js.
- `examples/paws-and-paths/`, `examples/totality-festival/` — light-theme and expressive-theme references.

## Workflow

1. Choose token names following the spec's required groups: `colors`, `typography`, `rounded`, `spacing`. Keep naming aligned with the project's `design_tokens.json` / Tailwind theme so lint stays green.
2. Record parameters, not adjectives: every visual claim in the prose (contrast, elevation, blur) must trace to a frontmatter token or an explicit rule.
3. Validate before delivering:
   ```bash
   npx @google/design.md lint DESIGN.md            # human output
   npx @google/design.md lint --format json DESIGN.md
   cat DESIGN.md | npx @google/design.md lint -
   ```
   The linter runs eleven rules and checks WCAG AA contrast for every component background/text pair by default — fix token values, never the assertion.

## Boundaries

- The spec is **alpha**: token set and lint rules may change; re-vendor from upstream before relying on new syntax.
- Do not silently rewrite a project's existing DESIGN.md into this format unless asked — frontmatter renames break Stitch/AI Studio ingestion.
- Prose sections (Overview, Colors rationale, Do/Don't) stay in the body; do not move rationale into frontmatter.

## 何时使用（触发与边界全文）

Use when asked for a machine-readable design system file — colors, typography, rounded, spacing tokens plus p

rose — readable by Stitch, aistudio and coding agents, and checkable with `npx @google/design.md lint`. Prefer this over create-design-md when the project must interop with the DESIGN.md spec or a lintable file is required.
