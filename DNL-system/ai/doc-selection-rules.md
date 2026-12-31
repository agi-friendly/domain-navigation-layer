---
name: "Document selection by task"
status: "draft"
tags: ["rule-dnl"]
paths:
  "@authoring.md": "{@DNL-system}/authoring/README.md"
  "@workflow.md": "{@DNL-system}/workflow/README.md"
  "@register.md": "{@DNL-system}/workflow/working-authoring-rule.md"
  "@promote.md": "{@DNL-system}/workflow/working-to-dnl.md"
  "@archive.md": "{@DNL-system}/workflow/working-to-archive.md"
  "@readers.md": "{@dnl-root}/docs/index.md"
  "@entry.md": "{@dnl-root}/AGENTS.md"
  "@evidence.md": "{@DNL-system}/ai/source-evidence.md"
---

# Document selection by task

Read the repository entry and system portal first. Identify **what the
user wants to change or understand** before choosing a route. The words
*history*, *working*, *workflow* and *archive* alone do not select a DNL
lifecycle operation.

| Requested outcome | Next route |
| --- | --- |
| Understand a product, feature, screen, defect or design decision | Use the real domain entry in `@entry.md`. Follow its project map for implementation and `@evidence.md` for source or runtime questions. |
| Explain or edit the starter's public onboarding | Reader documentation at `@readers.md`. A project's own README belongs to that project. |
| Write, reorganize or validate canonical DNL | `@authoring.md`, its writing and authority rules, then the affected routes. |
| Create or edit a working bundle or its status | `@workflow.md` then `@register.md`. A manual working review uses the report route in the workflow portal. |
| Promote claims from working material | `@workflow.md` then `@promote.md` and `@authoring.md`. Keep unreviewed claims in the bundle. |
| Archive raw material or record DNL repository history | `@workflow.md`, then `@archive.md` for a move or the repository history guide for a narrative. |

## Check the distinction

- “Where does Work History read recorded attempts?” and “Why are working
  tree changes missing?” concern a product. Start with its feature map.
- “Why does the archive download fail?” and “Explain this CI workflow”
  concern a feature or build. Neither asks to move DNL material.
- “Register the investigation in `working/`” is a lifecycle request.
  “Investigate the export and record the findings” has two steps. Trace
  the feature, then apply the bundle rules before recording findings.

Prefer a named product, path or screen over a coincidental keyword. When
two targets remain plausible after checking the entry, ask which one the
user means. Keep archives and working notes out of default knowledge routes.
