---
name: ".agents/skills/dnl-builder"
status: "draft"
tags: ["portal-dnl"]
paths:
  "@tooling.md": "{@dnl-root}/scripts/dnl/README.md"
  "@qa.md": "{@dnl-root}/scripts/dnl/qa.md"
  "@dnl-util.md": "{@dnl-root}/scripts/dnl/dnl_util.md"
---

# .agents/skills/dnl-builder

This directory is a thin AI behavior surface.

- Canonical authoring rules: `DNL-system/authoring/README.md`
- Canonical lifecycle rules: `DNL-system/workflow/README.md`
- Official tooling portal: `scripts/dnl/README.md`
- QA guide: `scripts/dnl/qa.md`
- Maintenance and move guide: `scripts/dnl/dnl_util.md`

Run DNL commands directly from `scripts/dnl`; this skill provides authoring
guidance and routes to the executable tools.

Generated QA reports remain under
`.agents/skills/dnl-builder/reports/qa-report.md` as ignored runtime state.
