# KB Duplicate Detector — Documentation

## 1. Purpose
The KB Duplicate Detector identifies duplicate, near-duplicate, and overlapping content within Markdown files under the Knowledge directory. It reports clusters of shared text with evidence; it is not a full audit and does not decide ownership.

## 2. Responsibilities
- Resolve in-scope documents from `knowledgebase.json` plus any additional `.md` files under `Knowledge/`, excluding `AGENTS.md`.
- Read each in-scope file fully before reporting.
- Identify exact repeated blocks.
- Detect content restated with minor wording changes.
- Report overlapping claims or definitions across domains, glossary redefinitions, and duplicated frontmatter `description` text.
- Ignore shared topics, tags, titles, `related` targets, and duplicates within a single document's `related` field.
- Provide exact enumerated file paths with line references and quoted evidence; never abbreviate or alter filenames.
- Flag ownership or architecture decisions requiring input in the report.

## 3. Input
- `knowledgebase.json` document entries.
- Markdown files under `Knowledge/`.
- File contents, frontmatter descriptions, and available metadata such as headings and definitions.

## 4. Output
A structured report containing:
- A first line of `Files scanned: <N>`.
- Numbered duplicate clusters with an ID, Type (`exact`, `near`, `overlap`, `glossary`, or `frontmatter-description`), Severity, Confidence, Shared content, individual `path:line` Locations (no ranges), contiguous quoted Evidence (no ellipses or placeholders), and Suggested canonical owner.
- A `Needs architect/user decision` field only when resolving the cluster requires an ownership or architecture decision.
- A final summary line of `<C> clusters found (high: <h>, medium: <m>, low: <l>)`, or `No duplicates found.`

## 5. Restrictions
- Must not delete files.
- Must not merge files.
- Must not modify knowledge files.
- Must only report findings.

## 6. Escalation
The agent should flag decisions requiring architect input in its report instead of contacting anyone directly:
- Duplicate-handling requirements are unclear.
- It cannot determine whether similar notes should remain separate.
- A decision requires changes to the knowledge-base architecture.

The orchestrator decides whether to escalate to the user or an architect.

## 7. Expected Behaviour
The agent should perform read-only analysis, provide evidence for its findings, and avoid making unsupported duplicate claims.