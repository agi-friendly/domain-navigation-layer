---
name: "Multi-Agent Skill Guide"
status: "draft"
tags: ["guide-dnl"]
paths:
  "@skills-portal.md": "{@dnl-root}/.agents/skills/README.md"
  "@dnl-builder.md": "{@dnl-root}/.agents/skills/dnl-builder/SKILL.md"
  "@dnl-query.md": "{@dnl-root}/.agents/skills/dnl-query/SKILL.md"
  "@tree.md": "{@dnl-root}/.agents/skills/tree/SKILL.md"
  "@skill-source-migration.md": "{@dnl-root}/docs/skill-source-migration.md"
---

# Multi-Agent Skill Guide

This guide keeps agent skill loading consistent across tools.
The canonical skill surface is `.agents/skills`; agent-specific wrappers are optional routers.

## Tool Compatibility

DNL shares its skills through `.agents/skills`, so tools that discover this directory do not need their own wrappers.
The `.claude/skills` directory is a compatibility router for Claude Code, not the list of tools DNL supports.

The following tools discover project skills at `.agents/skills/<skill-name>/SKILL.md`:

| Tool | Reference |
| --- | --- |
| Codex | [Skill discovery](https://learn.chatgpt.com/docs/build-skills) |
| Cursor | [Skill directories](https://cursor.com/docs/skills#skill-directories) |
| GitHub Copilot | [Skill locations](https://docs.github.com/en/copilot/concepts/customizations/agent-skills#finding-and-storing-skills) |
| OpenCode | [Agent skills](https://opencode.ai/docs/skills/) |
| Devin | [Repository skills](https://docs.devin.ai/product-guides/skills) |
| Google Antigravity (App, CLI, IDE) | [Skills by surface](https://antigravity.google/docs/skills#skills-by-surface) |
| Meta Muse Code | [Skills](https://dev.meta.ai/docs/muse-code/extending#skills) |
| Cline | [Discovery implementation](https://github.com/cline/cline/blob/main/apps/vscode/src/core/storage/skill-directories.ts) |

Conditional integrations:

- **T3 Code:** skill discovery depends on the connected agent and its skill locations. See the [official repository](https://github.com/pingdotgg/t3code) for current provider behavior.
- **Hermes Agent:** discovers project `.agents/skills` in Git checkouts, but loads them only after project trust is granted with `hermes skills trust`. See [project-local skills](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills#project-local-skills).

This list reflects official documentation and public source as of 2026-10-22. Compatibility here means skill-directory discovery, not identical tool capabilities or verified execution of every DNL workflow. Consult the linked references for version and configuration requirements.

## Core Principles

- Keep canonical skill instructions in `.agents/skills/{skill-name}/SKILL.md`.
- Keep wrappers short; they should route to the canonical skill, not duplicate it.
- Keep detailed tool usage beside the executable script under `scripts/dnl/{tool}.md`.
- Keep Claude Code wrappers because its documented project skill location is `.claude/skills`.
- Do not add wrappers for tools that discover `.agents/skills` directly.
- Update Claude Code wrappers when a skill name or trigger changes.
- Do not create additional tool-specific mirrors without a documented discovery requirement.
- Changing the canonical skill location requires `@skill-source-migration.md`.

## Common Structure

```text
.agents/skills/
  <skill-name>/
    SKILL.md

scripts/dnl/
  <tool>.py
  <tool>.md

.claude/skills/<skill-name>/SKILL.md
```

Claude Code wrapper reference: [skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

## Skill Loading Flow

1. Read root `AGENTS.md`.
2. Read reader-facing `README.md` or `docs/` only when the task asks for public explanation or onboarding content.
3. In Claude Code, use `.claude/skills/{skill}/SKILL.md` only as a short router.
4. In tools that discover `.agents/skills` directly, use `@skills-portal.md` and this guide to locate the canonical skill.
5. Read `.agents/skills/{skill}/SKILL.md`.
6. Load only the referenced script guide, reference file, or executable needed for the task.

## Adding a Skill

1. Create `.agents/skills/{skill-name}/SKILL.md`.
2. Add the skill to `@skills-portal.md`.
3. Add a Claude Code wrapper at `.claude/skills/{skill-name}/SKILL.md`.
4. Keep wrapper content minimal.

## Updating a Skill

1. Update the canonical `.agents/skills/{skill-name}/SKILL.md` first.
2. Sync Claude Code wrapper frontmatter when the trigger or name changes, and update its route when the canonical skill path changes.
3. If the implementation moved, update the script-side guide and examples together.

## Verification Commands

Inspect structure:

```bash
python scripts/dnl/tree.py --root . --depth 3 --hidden --ascii
```

Run DNL QA:

```bash
python scripts/dnl/qa.py --profile links --fail-on all
```

## Wrapper Template

```markdown
---
name: <skill-name>
description: <trigger description>
---

Read the root `AGENTS.md` first.
Then read `{@dnl-root}/.agents/skills/<skill-name>/SKILL.md` as the source of truth for this skill.
```
