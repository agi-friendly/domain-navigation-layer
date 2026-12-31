---
name: "PATHS.json Guide"
status: "draft"
tags: ["guide-dnl", "reference-dnl"]
description:
  - "Define explicit machine-local bindings for DNL path tokens."
paths:
  "@local-context.md": "{@DNL-system}/ai/local-context/README.md"
---

# PATHS.json Guide

Keep machine-specific locations in the gitignored UTF-8 `PATHS.json` at the
DNL root. Shared `dnl-config.toml` declares logical external tokens and may
give an expected repository remote identity.

A document-only task does not need a path map. When source access is needed,
ask for the exact selected checkout, not every repository. Do not guess a
missing path, choose another worktree, or create the local file without
permission.

## JSON structure

```json
{
  "sample-project": "/home/example/work/sample-project",
  "sample-project-review": "C:/Users/example/work/sample-project-review",
  "sample-notes": null
}
```

This is a single object with token names as keys, and absolute directory
paths or null as values. Use forward slashes on Windows, or escape
backslashes for JSON. Bindings must use the current operating system's
absolute format when resolved. UNC (including mixed leading separators)
and device-namespace paths are not supported; incompatible OS syntax is
rejected before probing the directory. Duplicate keys, relative paths, parent traversal, empty strings,
non-string values other than null and invalid JSON are rejected. A null
or absent value is unconfigured. Convenience tokens are allowed, but
internal DNL tokens cannot be overridden through local bindings.

On a version change, keep any older local path-map file as a private
backup. Create the new JSON explicitly after reviewing each binding.
Do not automatically rewrite, delete or copy old local state.

## Resolve one selected path

With Python 3.9 or newer:

```sh
python3 scripts/dnl/paths.py '{@sample-project}/src'
```

If an official external token declares a `remote_url`, the resolver requires
the selected directory to be an exact Git checkout root and its single local
origin to match that repository identity. This uses local metadata only,
without contacting a Git remote or automatically discovering worktrees. A
user-selected mapped drive or mounted filesystem may still involve operating
system network I/O; the resolver does not guarantee physical locality.
A different origin with a matching local `upstream` suggests a possible
fork and still fails verification. Confirm the intended repository. If the
fork itself is a supported target, declare its own identity and select its
own binding. Do not edit the official token or rewrite remotes to force a match.

Several worktrees can share the same origin. Confirm the selected root,
branch or detached state, HEAD and relevant local changes separately. A
resolved path identifies a location. It does not prove that the checkout
matches an evidence revision or that its behavior was tested.

The resolver checks that the requested child stays inside the bound
directory and exists. A failed check does not authorize a fallback.
Ordinary DNL query, tree and QA remain usable without any local map;
their logical indexes do not include machine-specific paths.

See `@local-context.md` for wider local-context rules.
