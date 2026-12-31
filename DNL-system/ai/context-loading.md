---
name: "Context loading rules"
status: "draft"
tags: ["rule-dnl"]
paths:
  "@config": "{@dnl-root}/dnl-config.toml"
  "@entry.md": "{@dnl-root}/AGENTS.md"
  "@system.md": "{@DNL-system}/README.md"
  "@selection.md": "{@DNL-system}/ai/doc-selection-rules.md"
  "@local.md": "{@DNL-system}/ai/local-context/README.md"
  "@evidence.md": "{@DNL-system}/ai/source-evidence.md"
  "@authority.md": "{@DNL-system}/authoring/rules/multi-dnl-authority.md"
---

# Context loading rules

## Find the smallest useful route

1. Start at `@entry.md` and `@system.md`. Respect the workspace's named
   entry points, access requirements and the instructions for the selected
   source project. Use only the layers present in this installation.
2. Use `@selection.md` to identify the object and action. Follow the
   relevant portal to the decision, rule, exception or procedure. A link
   is a choice of next step, not a request to read every sibling.
3. For a plan, identify the user goal, scope, constraints, reasons,
   acceptance checks and remaining unknowns. Stop when the route answers
   the question. Avoid loading the full writing guide for routine product work.
4. For claims about implementation, changes or test results, follow
   `@evidence.md`. Consult `@local.md` only for local bindings or handoff.
   Keep a documented expectation distinct from what the selected source
   and the executed checks actually show.

## Resolve the next hop

Find the alias in the current document's YAML `paths`. Look up the
logical root in `@config`. For `[paths.internal]`, start at the DNL
repository root and append the mapped path and requested suffix. No
machine binding is needed. For `[paths.external]`, keep the reference
logical until the task requires source access. Only then consult `@local.md`
and confirm the selected checkout.

## When a route fails

- If a link is absent or stale, check the nearest portal, then a scoped
  index query or tree. Report the gap. Do not invent a path or silently
  switch checkouts. Ask a focused question if the choice affects the work.
- Resolve competing policies with `@authority.md`. If implementation
  differs from intent, keep both observations and identify the discrepancy.
- Cite the documents used by layer and name the evidence behind the
  conclusion. Mention checks that still need a different environment.
