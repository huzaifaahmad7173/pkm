# Review Remediation Log

- **Scope:** `.opencode/` agents, skills, and related pipeline/docs
- **Status:** CRITICAL, MAJOR, and MINOR findings fixed and verified.
- **Basis:** verified working-tree diff. The original reviewer output is not saved in the repository, so issue descriptions are derived from the implemented changes.

## Summary

| Severity | Findings | Status |
|----------|----------|--------|
| CRITICAL | 2 | Fixed |
| MAJOR | 9 | Fixed |
| MINOR | 18 | Fixed in 6 batches (some fixes cover multiple findings) |
## Critical

| ID | Issue | Fix | References |
|----|-------|-----|------------|
| C1 | `frontmatter-validation` auto-fixed files and prompted users, violating the report-only contract and the rule that all writing is delegated to `general-task`. | Removed the auto-fix procedure, prompts, and auto-fix tables; the skill now validates and reports only. Updated the skill invocation rules. | `.opencode/skills/frontmatter-validation/SKILL.md:23,50`; `references/frontmatter-guide.md:103`; `references/common-errors.md:379`; `.opencode/AGENTS.md:20` |
| C2 | `env-checker` allowed `python3 -c *` (arbitrary code execution), broad reads including `.env`, and unscoped skill use. | Replaced inline Python with a fixed script; added `.env`/`.env.*` read denies; scoped `skill` to `env-dependency-checker`; denied `list` and `doom_loop`; retained `echo *`. | `.opencode/agents/env-checker.md:5-8,12,15-17,22,26`; `.opencode/skills/env-dependency-checker/scripts/pymal_version.py:1-8` |

## Major

| ID | Issue | Fix | References |
|----|-------|-----|------------|
| M1 | `kb-editor` had no permission block, so the read-only reviewer inherited unrestricted tool access. | Added explicit permissions: read allow with `.env` denies; edit deny; glob/grep allow; list/bash/task/skill/question/todowrite/webfetch/websearch/lsp deny. | `.opencode/agents/kb-editor.md:4-21` |
| M2 | `general-task` had no permission block, so the writing agent could use bash, network, and other tools beyond its role. | Added least-privilege permissions: read allow; edit allow; glob/grep allow; all other tools denied. | `.opencode/agents/general-task.md:4-23` |
| M3 | `general-task` applied the template schema to Knowledge docs, and `kb-editor` checked Knowledge docs against `Templates/`; the schemas differ. | Documented dual schemas: drafts follow their source template; Knowledge docs follow `title`, `description`, `tags`, `status`, `related`. Fixed the citation example to include `Knowledge/`. | `.opencode/agents/general-task.md:34-35,45`; `.opencode/agents/kb-editor.md:33` |
| M4 | `git-change-reviewer` was instructed to use `git diff <base>...HEAD`, but its allowlist did not permit it; broadening the allowlist would be unsafe. | Added a read-only `review_branch.py` wrapper that validates the base ref and runs `git --no-pager diff <base>...HEAD` (optional `--stat`); added the allow rule and updated the docs. | `.opencode/agents/git-change-reviewer.md:28,56`; `.opencode/skills/git-commit-assistant/scripts/review_branch.py:1-41`; `.opencode/skills/git-commit-assistant/SKILL.md:31,33` |
| M5 | Required frontmatter fields were inconsistent across docs: the skill/docs treated `tags` and `status` as required while the schema required only `title` and `description`. | Aligned the skill, examples, `Knowledge/knowledge/AGENTS.md`, and audit pipeline: `title` and `description` required; `tags`, `status`, `related` optional. | `.opencode/skills/frontmatter-validation/SKILL.md:33-34`; `Knowledge/knowledge/AGENTS.md:35`; `.opencode/PIPELINE.md:70` |
| M6 | The validator scanned the whole repository even though the skill and schema described a Knowledge-only scope. | The script now reads `scope.directories`, `file_pattern`, and `exclude` from `schema.yaml` and scans `Knowledge/` only; docs updated. | `.opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py:43,163-177`; `schema.yaml:1-6`; `SKILL.md:36,46`; `references/frontmatter-guide.md:96` |
| M7 | `file-summary` listed "Files outside `Knowledge/`" under "When to Invoke" instead of "When Not to Invoke." | Moved the bullet to "When Not to Invoke." | `.opencode/skills/file-summary/SKILL.md:16-18` |
| M8 | `env-checker` used inline `python3 -c` to read the pyyaml version, requiring an arbitrary-code allow rule. | Added the fixed `pymal_version.py` and updated the skill command. | `.opencode/skills/env-dependency-checker/SKILL.md:29`; `.opencode/skills/env-dependency-checker/scripts/pymal_version.py:1-8` |
| M9 | `.opencode/package.json` and `package-lock.json` were untracked/ignored, so the plugin dependency was not reproducible. | Tracked both package files and added `.opencode/node_modules/` to the root `.gitignore`. | `.opencode/package.json:1-5`; `.opencode/package-lock.json:1`; `.gitignore:4` |

## Minor

### Batch A — `env-checker` hardening and accuracy

- Handle missing pyyaml with a friendly message and exit 1: `scripts/pymal_version.py:4-8`.
- Deny `list` and `doom_loop`: `.opencode/agents/env-checker.md:12,22`.
- Scope `skill` to `env-dependency-checker`: `.opencode/agents/env-checker.md:15-17`.
- Add trigger conditions to the skill description: `.opencode/skills/env-dependency-checker/SKILL.md:3`.
- Replace hardcoded output versions with placeholders: `.opencode/skills/env-dependency-checker/SKILL.md:68,74-76`.
- Label environment-variable guidance as generic: `.opencode/skills/env-dependency-checker/SKILL.md:56`; `references/troubleshooting.md:71`.
- Use cwd-safe npm commands: `references/troubleshooting.md:40,47-48`.

### Batch B — `frontmatter-validation` correctness

- Require `related` items to be strings ending in `.md` and reject `/`, `\`, `..`, and leading dots: `scripts/validate_frontmatter.py:135-147`.
- Align validator and SKILL wording for unexpected fields, title case, tags, and valid output: `scripts/validate_frontmatter.py:98,105,117,157`; `SKILL.md:102-105`.
- Update the guide scope to Knowledge-only: `references/frontmatter-guide.md:96`.

### Batch C — `file-summary` consistency

- Remove `title`/`description` fallbacks; missing fields render as `—`: `schema.yaml:17-24`; `SKILL.md:31`.
- Remove unused `word_count`/`line_count` fields: `schema.yaml:45-48` (file now ends at `related_files`).
- Clarify "default values" vs "missing fields": `SKILL.md:27,31`.
- Use frontmatter `related` only for related files; inline links are context only: `SKILL.md:43`.

### Batch D — `kb-duplicate-detector` scope

- Correct the read pattern from `*Knowledge/**` to `Knowledge/**`: `.opencode/agents/kb-duplicate-detector.md:7`.
- Reduce redundant exclusions to `AGENTS.md`; keep `grep` denied: `.opencode/agents/kb-duplicate-detector.md:46`.

### Batch E — `git-change-reviewer` least privilege/output

- Deny `webfetch`, `websearch`, `list`, `lsp`, and `doom_loop`: `.opencode/agents/git-change-reviewer.md:17-21`.
- Include `@kb-tech-lead` in the style-deferral list: `.opencode/agents/git-change-reviewer.md:65`.
- Add the required "Suggested commit messages" section to the APPROVE example: `.opencode/agents/git-change-reviewer.md:87`.

### Batch F — Documentation consistency

- Replace "Skills are invoked automatically" with "Load the matching skill when a task matches": `.opencode/AGENTS.md:3`.
- Add `@env-checker` and clarify the question tool: `AGENTS.md:13,27`.
- Distinguish required and optional frontmatter fields: `Knowledge/knowledge/AGENTS.md:35`.
- Use "one task per reviewer": `.opencode/PIPELINE.md:36`.
- Delegate finalization to `general-task`: `.opencode/PIPELINE.md:59`.
- Align audit frontmatter requirements: `.opencode/PIPELINE.md:70`.

## Verification

| Check | Command | Result |
|-------|---------|--------|
| Script syntax | `python3 -m py_compile .opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py .opencode/skills/git-commit-assistant/scripts/review_branch.py .opencode/skills/env-dependency-checker/scripts/pymal_version.py` | PASS |
| pyyaml version | `python3 .opencode/skills/env-dependency-checker/scripts/pymal_version.py` | `6.0.3`, exit 0 |
| Frontmatter validator | `python3 .opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py` | 32 files checked; all VALID; exit 0 |
| Plugin dependency | `test -f .opencode/node_modules/@opencode-ai/plugin/package.json && echo "plugin PASS" || echo "plugin FAIL"` | PASS |
| Python | `python3 --version` | Python 3.14.6 |
| Git | `git --version` | git version 2.43.0 |
| Node | `node --version` | v24.18.0 |
| Wrapper (valid) | `python3 .opencode/skills/git-commit-assistant/scripts/review_branch.py HEAD~1 --stat >/dev/null` | OK |
| Wrapper (invalid) | `python3 .opencode/skills/git-commit-assistant/scripts/review_branch.py --output=/tmp/x` | Rejected, exit 2 |
| Whitespace | `git diff --check` and `git diff --cached --check` | PASS |
| Agent permissions | `opencode debug agent env-checker`; `opencode debug agent git-change-reviewer`; `opencode debug agent kb-duplicate-detector` | Confirmed denies/scopes |
| Skills | `opencode debug skill` | All four project skills discovered |

---

## Second Pass

- **Scope:** Re-review of `.opencode/` agents, skills, and pipeline docs after the first remediation.
- **Status:** CRITICAL and MAJOR findings fixed and verified; one MEDIUM validator bug fixed. Remaining MEDIUM/LOW findings were not addressed in this pass.

### Findings fixed

| Severity | Issue | Fix | References |
|----------|-------|-----|------------|
| CRITICAL | `env-checker` retained a wildcard bash rule (`echo *`), so command chaining and redirection could bypass `edit: deny`. | Replaced the wildcard with five exact commands and added a rule forbidding shell operators, pipes, substitution, and redirection. | `.opencode/agents/env-checker.md:24-30,78-79` |
| MAJOR | `general-task` had an unscoped `edit` allow, so the writing agent could modify any file. | Scoped `edit` to `Knowledge/**`, `Projects/**`, `Ideas/**`, and `Research/**`; all other paths are denied. | `.opencode/agents/general-task.md:9-14` |
| MAJOR | The audit pipeline did not gate reviewer sign-off on frontmatter validation. | Added a "Validate frontmatter" step before review and required the validator result in every reviewer prompt. | `.opencode/PIPELINE.md:102-107` |
| MAJOR | Template/destination mapping was ambiguous, and `Templates/knowledge.md` conflicted with the Knowledge schema. | Documented the artifact-to-template/destination mapping and subtask section format; clarified that Knowledge docs use the Knowledge schema, not `Templates/knowledge.md`. | `.opencode/PIPELINE.md:61-85`; `.opencode/agents/general-task.md:39-41` |
| MEDIUM | `_quote_colons` double-quoted already-quoted values and crashed on valid YAML containing a colon. | Parse raw YAML first; fall back to colon normalization; report `[INVALID YAML]` on failure; skip already-quoted values during normalization. | `.opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py:60-72,85-102` |

Supporting documentation updates:

- Skill description and invocation guidance now identify the orchestrator as the audit gate: `.opencode/skills/frontmatter-validation/SKILL.md:3,12-15,23,50`.
- Skill table entry updated: `.opencode/AGENTS.md:13`.

### Verification

| Check | Command | Result |
|-------|---------|--------|
| Effective edit rules | `opencode debug agent general-task` | `*` deny; `Knowledge/**`, `Projects/**`, `Ideas/**`, `Research/**` allow |
| Allowed write | `opencode debug agent general-task --tool write --params '{"filePath":"Projects/.perm-probe.md","content":"probe"}'` | Wrote successfully; probe removed |
| Denied write | Same probe with `filePath` set to `.opencode/.perm-probe.md` | Blocked; no file created |
| Frontmatter validator | `python3 .opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py` | 32/32 VALID; exit 0 |
| Quoted-colon regression | Temporary `Knowledge/` doc with `description: "A guide: with colon."` | VALID |
| Invalid-YAML regression | Temporary `Knowledge/` doc with an unterminated quote | `[INVALID YAML]`; no crash |
| Script syntax | `python3 -m py_compile .opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py .opencode/skills/env-dependency-checker/scripts/pymal_version.py .opencode/skills/git-commit-assistant/scripts/review_branch.py` | PASS |
| Whitespace | `git diff --check` | PASS |
| Skill discovery | `opencode debug skill` | `frontmatter-validation` loads with the updated description |
| Effective bash rules | `opencode debug agent env-checker` | `*` deny plus five exact commands |

---

## Third Pass

- **Scope:** `@env-checker`, `@git-change-reviewer`, and `@kb-duplicate-detector` vs `agents-documentations/`.
- **Status:** MAJOR and MINOR compliance gaps fixed. One environment issue remains by decision (plugin version mismatch reported, not changed).

### Findings fixed

| Severity | Issue | Fix | References |
|----------|-------|-----|------------|
| MAJOR | `env-checker` only checked plugin presence, so it missed the installed-vs-manifest version mismatch. | Added `node_package_version.py`; updated the skill, agent checks, and troubleshooting. | `.opencode/skills/env-dependency-checker/scripts/node_package_version.py:1-29`; `.opencode/skills/env-dependency-checker/SKILL.md:35-45`; `.opencode/agents/env-checker.md:27,58` |
| MINOR | `git-change-reviewer` could not consult commit history, did not call out deletion checks, and lacked explicit `@kb-architect` escalation. | Added read-only `git log`/`git show` permissions, a history step, deletion coverage, and an architecture-escalation rule. | `.opencode/agents/git-change-reviewer.md:28-29,48-49,70,126` |
| MINOR | `kb-duplicate-detector` output omitted confidence levels and an escalation flag. | Added a per-cluster Confidence field and a Needs-architect/user-decision field. | `.opencode/agents/kb-duplicate-detector.md:86,91-92,102` |

### Open environment issue

- `@opencode-ai/plugin` is installed at `1.18.34` but `.opencode/package.json:3` pins `1.18.23`. Per decision, the manifests were **not** changed; `env-checker` now reports FAIL and the environment is not ready. Fix options are in `.opencode/skills/env-dependency-checker/references/troubleshooting.md`.

### Verification

| Check | Command | Result |
|-------|---------|--------|
| Script syntax | `python3 -m py_compile .opencode/skills/env-dependency-checker/scripts/node_package_version.py` | PASS |
| Version check | `python3 .opencode/skills/env-dependency-checker/scripts/node_package_version.py` | `FAIL version mismatch` (1.18.34 vs 1.18.23), exit 1 |
| pyyaml version | `python3 .opencode/skills/env-dependency-checker/scripts/pymal_version.py` | `6.0.3`, exit 0 |
| System tools | `python3 --version`, `git --version`, `node --version` | 3.14.6 / 2.43.0 / v24.18.0 |

---

## Fourth Pass

- **Scope:** `@env-checker`, `@git-change-reviewer`, and `@kb-duplicate-detector` vs `agents-documentations/`, followed by remediation and fresh agent runs.
- **Status:** 1 CRITICAL, 2 MAJOR, and 6 MINOR findings fixed; all three diagnostic reports regenerated from live agent runs.

### Findings fixed

| Severity | Issue | Fix | References |
|----------|-------|-----|------------|
| CRITICAL | `env-checker` had `grep: allow` and broad `read: "*"`, so secret contents could be surfaced despite the `.env` read denies. | Scoped `read` to the skill directory, denied `grep`, and added a never-read/print-secrets rule. | `.opencode/agents/env-checker.md:5-12,77-78` |
| MAJOR | `git-change-reviewer` diagnostic report omitted the mandated `## Review` and `## Suggested commit messages` sections. | Regenerated from a live agent run in the required two-section format. | `test/diagnostic-tests/git-change-reviewer.md` |
| MAJOR | The same report was a dated snapshot, so current behavior was unverified. | Re-ran the agent post-remediation and removed the snapshot status. | `test/diagnostic-tests/git-change-reviewer.md:8` |
| MINOR | Missing-dependencies output bucket was absent. | Added the `Missing Dependencies` section and reporting rule to the skill. | `.opencode/skills/env-dependency-checker/SKILL.md:64,77-78` |
| MINOR | Commit-message outputs and default scope were undocumented. | Added verdict/commit-message outputs and the staged-vs-working-tree default to the reviewer documentation. | `agents-documentations/git-change-reviewer.md:14,23,29` |
| MINOR | `kb-duplicate-detector` output lacked the required files-scanned count. | Added `Files scanned: <N>` as the first output line. | `.opencode/agents/kb-duplicate-detector.md:80` |
| MINOR | Detector report included out-of-scope observations and omitted `Shared content` and the summary line. | Regenerated under strict scope; the high-severity naming contradiction was preserved after a targeted follow-up run. | `.opencode/agents/kb-duplicate-detector.md:89,96`; `test/diagnostic-tests/kb-duplicate-detector.md` |

### Verification

| Check | Command | Result |
|-------|---------|--------|
| Effective env-checker permissions | `opencode debug agent env-checker` | `grep` denied; `read` scoped to skill dir; no-secret rule present |
| Script syntax | `python3 -m py_compile ...` | PASS |
| Whitespace | `git diff --check` | PASS |
| Fresh agent runs | `@env-checker`, `@git-change-reviewer`, `@kb-duplicate-detector` | All returned reports; saved under `test/diagnostic-tests/` |
| Citation spot-checks | sampled `path:line` references from all three reports | PASS |

### Open item

- `@opencode-ai/plugin` remains at `1.18.34` against a `1.18.23` pin; `@env-checker` reports FAIL and the manifests were not changed by decision.
