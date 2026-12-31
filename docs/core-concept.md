# Core Concept

A Domain Navigation Layer (DNL) preserves the knowledge a teammate needs to understand and plan a
change. Code can show that an exporter writes an empty column. The team
may also know that another system depends on its position. The
[CSV decision](../DNL-example/decisions/csv-column.md) connects that reason
to a concrete check.

Record the intended behavior, its rationale and exceptions, where to
inspect the implementation and how to verify it. When making a change,
check the selected revision. When reporting an outcome, say what ran,
where it ran and what happened.

## The Job

A DNL document should answer one of these questions:

- Where should the agent start?
- What does this domain mean?
- Why does the rule exist, and what would justify changing it?
- Which project or module owns this topic?
- Which source files or repositories matter?
- Which runbook should be used for this failure?
- Where should rough working notes live before they become reusable?
- When should rough working notes be promoted after they become reusable?

DNL works best when each page has one job and points to the next useful page.

## The Building Blocks

DNL can use a few simple pieces:

- Markdown files for human-readable context
- folders for coarse structure
- local links for public reader documentation
- YAML path tokens for agent-oriented DNL documents
- `PATHS.json` for local repository path mapping
- `working/` for active investigation and design source material
- `.working-archive/` for completed raw bundles
- authoring rules to keep the layer coherent over time

You do not need all of these on day one.

## The Important Boundary

DNL does not prescribe your hierarchy.

A large organization might use company, product, and project layers. A small open-source project might only need one `DNL/README.md`, a code map, and two runbooks.

The pattern is:

```text
short entrypoint
-> focused router
-> domain or module page
-> source path, runbook, or working note
```

`working/` is intentionally not canonical DNL.
It gives people and agents a simple place for active source material while keeping promoted DNL documents cleaner.

## AI-first, Human-readable

DNL is AI-first because the structure is designed for agents that must choose what to read next.

It is still human-readable because the content is plain Markdown, versioned with Git, and visible in normal editors.

## Read Next

- [How DNL Works](how-dnl-works.md)
- [Getting started](getting-started.md)
- [Repository layout](repository-layout.md)
