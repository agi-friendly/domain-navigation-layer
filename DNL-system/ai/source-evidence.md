---
name: "Source paths and verification evidence"
status: "draft"
tags: ["guide-dnl", "reference-dnl"]
paths:
  "@bindings.md": "{@DNL-system}/ai/local-context/paths-json.md"
  "@aliases.md": "{@DNL-system}/authoring/rules/yaml-frontmatter-rule.md"
  "@boundaries.md": "{@DNL-system}/boundaries/forbidden-actions.md"
---

# Source paths and verification evidence

Use DNL to explain the task, the decision behind it and how to check it.
Choose evidence according to the claim.

| Claim | Minimum useful evidence |
| --- | --- |
| Intended behavior | Owning decision, scope, reason and exceptions. Mark proposals and unresolved choices. |
| Implemented behavior | Selected repository and revision, relevant local changes, path and symbol or guard inspected. State the applicable platform, role or configuration. |
| Observed behavior | The above plus environment, command or user action, expected and actual outcome, and checks skipped. Distinguish a fixture from a real session. |

A passing link check tells us a route is well formed. A test definition
shows what the test would check. Neither establishes a runtime result.
When evidence disagrees, record the mismatch and the smallest check that
would settle it. Preserve the original decision until its owner changes it.

## Make a source reference reusable

Declare the repository token in shared configuration. Use logical YAML
paths and the alias rules in `@aliases.md`. For example, in a workspace
that has declared a fictional external token named `sample-project`:

```yaml
paths:
  "@src": "{@sample-project}/src"
  "@checks": "{@sample-project}/tests"
```

```markdown
Inspect `@src/export.py` at the recorded revision. Verify cancellation
with `@checks/test_export.py` in the selected checkout.
```

Keep a stable revision with the evidence. A file alias follows the
selected checkout, so compare its revision before relying on the old
observation. Use `@bindings.md` for local resolution. A remote URL
identifies a repository and a historic permalink can document a snapshot.
Neither selects a working directory.

If source access is unavailable, describe the documented expectation and
the open check. Respect local prerequisites for changes. Keep machine
paths, private source and restricted links out of public records under
`@boundaries.md`.
