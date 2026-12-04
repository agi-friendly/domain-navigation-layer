---
name: dnl-builder
description: Use when creating, editing, restructuring, promoting, or validating canonical DNL documents and their routing
---

# DNL Builder

Use this skill as an AI behavior router for DNL authoring and maintenance.
It sends you to the canonical rules and playbook in `DNL-system/authoring` first, and has you validate the result with `scripts/dnl/qa.py` at the end.
Portable runtime and detailed command guides belong to `scripts/dnl`.

## Role boundary

| Work signal | Route |
|---|---|
| Write, edit, rewire, or QA canonical DNL | `dnl-builder` |
| Register a working document or update its status | Workflow only, per `DNL-system/workflow/working-authoring-rule.md` |
| Promote working material into DNL | Workflow + `dnl-builder` |
| Archive raw working material | Workflow first; add `dnl-builder` only when DNL rewiring or QA is needed |

If only working files and their indexes change, and no DNL document changes, do not use `dnl-builder`.

## Required reading

1. `DNL-system/authoring/README.md`
2. `DNL-system/authoring/rules/markdown-rule.md`
3. `DNL-system/authoring/rules/yaml-frontmatter-rule.md`
4. `DNL-system/authoring/rules/multi-dnl-authority.md`
5. `DNL-system/authoring/dnl-authoring-playbook.md`
6. For working → DNL promotion: `DNL-system/workflow/README.md` → `DNL-system/workflow/working-to-dnl.md`
7. For raw working archive that rewires DNL: `DNL-system/workflow/README.md` → `DNL-system/workflow/working-to-archive.md`

## Behavior

Act as the steward of navigation quality across the whole DNL, not as the author of a single document.

- Maintain the navigation layer, not only the edited leaf document: check that parent READMEs, maps, guides, and cross-links lead to the new canonical source.
- Keep portals and READMEs thin (current canonical source and next route); move substantial background, research, and rationale to load-on-demand documents.
- Treat `working/` as source material, not canonical DNL. After promotion, rewire active documents so they no longer route to `working` or legacy `future` first.
- Keep the source of truth separate for UI documents, server domain documents, and design decisions; avoid duplicate assertions.
- Passing QA is not the end: also search for semantic staleness such as old paths, old priorities, and missing parent routes.
- Inspect a dry run before using `--write`.

## Work order

1. Read the canonical rules and narrow the change scope and layer.
2. When absorbing working material into canonical DNL, apply the checklist in `DNL-system/workflow/working-to-dnl.md` first.
3. Decide the target document's role: router, canonical, background, working, or archive.
4. Edit the target DNL documents.
5. Check that parent READMEs, related maps and guides, and cross-links point to the new canonical source.
6. Re-check surrounding context and semantic staleness.
7. Run QA.

## Official tools

Read `scripts/dnl/README.md` for the tooling portal and these detailed guides:

- QA: `scripts/dnl/qa.md`
- Maintenance and safe moves: `scripts/dnl/dnl_util.md`

On Windows, run `python -X utf8 scripts/dnl/...` instead of `python3 scripts/dnl/...`.

```bash
python3 scripts/dnl/qa.py --profile portal --fail-on all
python3 scripts/dnl/qa.py --profile full --fail-on all
python3 scripts/dnl/dnl_util.py tag index check
python3 scripts/dnl/dnl_util.py link index check
```

Report: `.agents/skills/dnl-builder/reports/qa-report.md` (gitignored).

For a one-document move, dry-run first, then add `--write` to move and update backlink YAML paths:

```bash
python3 scripts/dnl/dnl_util.py mv --path docs/old.md --to docs/reference
```

`mv` moves a single `.md` file, and `--to` must be an existing directory.
It does not rename files or create directories, and it refuses to move a document
that contains local Markdown or image links; resolve those manually first.
