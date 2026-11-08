---
name: env-dependency-checker
description: Checks that all project dependencies are installed and system tools are available. Use after cloning, before starting a work session, or when dependencies seem broken.
---

# Environment Dependency Checker

Verifies the project's runtime environment.

## When to Invoke

- After cloning or setting up a new machine.
- When things break mysteriously.
- Before starting a work session.

## When Not to Invoke

- When the user wants to install or manage dependencies.

## Procedure

Run each command below and record PASS or FAIL. Do not modify the environment — this skill only reports.

### Python Packages

`pyyaml` must be installed and version `>= 6.0`:

```
python3 .opencode/skills/env-dependency-checker/scripts/pymal_version.py
```

- PASS if the printed version is `>= 6.0`.
- FAIL if the command errors (not installed) or the version is below `6.0`.

### Node Packages

`@opencode-ai/plugin` must be installed:

```
test -f .opencode/node_modules/@opencode-ai/plugin/package.json
```

- PASS if the command exits `0`.
- FAIL if the command exits non-zero (file missing).

### System Tools

```
python3 --version
git --version
node --version
```

- PASS if each command prints a version.
- FAIL if a command is not found.

### Environment Variables

None required for this project. The env-var troubleshooting note is generic reference only.

### Reporting

On any FAIL, suggest the appropriate fix command. See [`references/troubleshooting.md`](references/troubleshooting.md) for fixes per failure type.

## Output Format

```
=== Environment Dependency Check ===

Python Packages
  PASS  pyyaml <version>

Node Packages
  PASS  @opencode-ai/plugin

System Tools
  PASS  python3 — Python <version>
  PASS  git — git version <version>
  PASS  node — <version>

Environment Variables
  (none required)

--- 5/5 checks passed ---
```

## Scope

- Only checks the items listed in this skill.
- Report-only. Never modify the environment.
