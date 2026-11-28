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

`@opencode-ai/plugin` must be installed and match the version pinned in
`.opencode/package.json`:

```
python3 .opencode/skills/env-dependency-checker/scripts/node_package_version.py
```

- PASS if the installed version equals the version declared in `.opencode/package.json`.
- FAIL if the command errors (not installed) or the installed version differs from the declared version.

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

On any FAIL, suggest the appropriate fix command. See [`references/troubleshooting.md`](references/troubleshooting.md) for fixes per failure type. Keep the Output Format block verbatim; append fixes after the `--- N/M checks passed ---` footer under `Suggested fixes (not applied):`. Never insert fix text into the formatted sections. List any package whose check failed because it is not installed under `Missing Dependencies`; write `(none)` if none. A version mismatch is not a missing dependency — report it as FAIL in its own category.

## Output Format

```
=== Environment Dependency Check ===

Python Packages
  PASS  pyyaml <version>

Node Packages
  PASS  @opencode-ai/plugin <installed> (matches .opencode/package.json)

Missing Dependencies
  (none)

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
