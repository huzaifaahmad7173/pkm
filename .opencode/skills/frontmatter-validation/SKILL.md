---
name: frontmatter-validation
description: Validates YAML frontmatter in Knowledge/ Markdown docs against the canonical schema. Checks required fields, field names, value formats, and returns VALID or INVALID. Use when the orchestrator gates an audit, before committing Knowledge/ docs, or when frontmatter must be verified. Don't use for files outside Knowledge/, non-Markdown files, or domain AGENTS.md files.
---

# Frontmatter Validation

Validates the YAML frontmatter of Knowledge Markdown files against the project's canonical schema.

## When to Invoke

- Audit pipeline — verifying frontmatter on existing docs.
- After `general-task` creates or revises a Knowledge document.
- Before reviewer sign-off — the orchestrator runs it in audit mode.
- When a `Knowledge/` doc was migrated from `Ideas/`, `Research/`, or `Projects/`.

## When Not to Invoke

- Non-Markdown files (JSON, images, `.gitkeep`).
- Domain `AGENTS.md` files (no frontmatter by convention).
- Files under `.opencode/` (config, not content).
- Files under `Templates/` (separate template schema, not validated by this skill).
- When the user expects automatic fixes — this skill only reports.

## Schema

Reference: `schema.yaml` in this skill directory.

For a human-readable quick reference with writing tips and examples, see [`references/frontmatter-guide.md`](references/frontmatter-guide.md). For troubleshooting validation failures, see [`references/common-errors.md`](references/common-errors.md).

Read the YAML file for the full field definitions, types, and allowed values. The schema defines:

- **Required fields:** `title`, `description`
- **Optional fields:** `tags`, `status`, `related`
- **Allowed status values:** `Draft`, `active`, `fleeting`, `seed`, `planning`
- **Scope:** All `*.md` files under `Knowledge/`, excluding `AGENTS.md`

Any field name not in `required_fields` or `optional_fields` is an error.

## Procedure

1. **Run the validation script.** Execute:
   ```
   python3 .opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py
   ```
   The script reads `schema.yaml`, scans all `*.md` files under `Knowledge/` (excluding `AGENTS.md`), and outputs `VALID` or `INVALID` with numbered findings per file.

2. **Review the output.** The script prints per-file results and a summary line.

3. **Report the findings.** Return the validation results. This skill is validation-only; do not modify files. Fixes are manual or delegated through the review pipeline.

## Output Format

**Valid:**
```
VALID  — <file-path>
  All required fields present. No unexpected fields. Values conform to schema.
```

**Invalid:**
```
INVALID — <file-path>
  1. [MISSING] Required field `<field>` not found
  2. [UNEXPECTED] Field `<name>` is not in the allowed schema
  3. [INVALID VALUE] `<field>` = `<value>` — <reason>
```

Number each finding. Use the tag in brackets: `[MISSING]`, `[UNEXPECTED]`, `[INVALID VALUE]`.

## Examples

**Valid — `Knowledge/overview.md`:**

```yaml
---
title: Project Overview
description: High-level summary of the project structure and goals.
tags: [overview, architecture]
status: active
---
```

Output:
```
VALID  — Knowledge/overview.md
  All required fields present. No unexpected fields. Values conform to schema.
```

**Invalid — `Knowledge/setup.md`:**

```yaml
---
title: setup guide
tags: []
category: getting-started
---
```

Output:
```
INVALID — Knowledge/setup.md
  1. [MISSING] Required field `description` not found
  2. [UNEXPECTED] Field `category` is not in the allowed schema
  3. [INVALID VALUE] `title` = `setup guide` is not Title Case
  4. [INVALID VALUE] `tags` must be a non-empty list
```

## Scope

- Only validates frontmatter content. Does not check whether `related` files actually exist on disk.
- Processes all `.md` files under `Knowledge/`. Skips `AGENTS.md`.
- Only processes `.md` files. Skips all other file types.
