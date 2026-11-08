# Epic → Subtask Review Pipeline

Authoritative process for taking any epic from idea to an approved epic draft with approved subtask drafts. Follow this for every epic and every subtask. No exceptions.

## Pipeline diagram

```
Epic Draft
  └─▶ Review Cycle (epic stage, max 10 cycles)
        ├─ @kb-editor / @kb-tech-lead / @kb-architect   (fresh, read sources)
        ├─ all APPROVE ──────────────▶ Epic APPROVED
        └─ any CHANGES REQUIRED ──▶ revise → next cycle
               └─ conflict / recurring / adjudication
                     └─▶ AskQuestion → user decision → apply → next cycle

Epic APPROVED
  └─▶ Subtask Draft(s)
        └─▶ Review Cycle (subtask stage, max 10 cycles)
              ├─ @kb-editor / @kb-tech-lead / @kb-architect   (fresh, read sources)
              ├─ all APPROVE ──────────────▶ FINALIZE
              └─ any CHANGES REQUIRED ──▶ revise → next cycle
                     └─ conflict / recurring / adjudication
                           └─▶ AskQuestion → user decision → apply → next cycle
```

## Rules (non-negotiable)

1. **I never write.** All writing and revising is delegated to the `general-task` agent. The orchestrator (main agent) only: drafts the prompt, runs reviews, collects verdicts, escalates, and finalizes.
2. **Fresh reviews every cycle.** Each cycle, `@kb-editor`, `@kb-tech-lead`, and `@kb-architect` each re-review the latest revision from scratch. No carry-over of prior conclusions; a prior APPROVE does not bind the next cycle.
3. **Max 10 cycles per stage.** Each stage (epic, then subtasks) allows up to 10 cycles. After 10 cycles in a stage the current draft is submitted to the user for a final accept/reject decision — never silently approved.
4. **Escalate to the user** (AskQuestion) when any of these occur:
   - Reviewers **conflict** (one APPROVE, another CHANGES REQUIRED) on the same item.
   - An issue **reoccurs** across two or more consecutive cycles.
   - The orchestrator needs **adjudication** on any ambiguous scope, priority, or trade-off.
   The user's decision is applied in the next revision; the decision is binding.
5. **Parallelism.** Reviews run in parallel via the Task tool (one task per reviewer or direct subagent launch), then verdicts are collected before any revision.

## Grounding & anti-hallucination (non-negotiable)

These rules exist so drafts and verdicts are grounded in the vault, never in memory or plausibility. They apply only to content produced by this pipeline (epic and subtask drafts, reviewer verdicts) — not to the model's general behavior.

1. **Drafts must cite every claim.** Every factual or convention claim in a draft carries its source as `path:line`. Un-cited claims are defects. Anything not in the vault is written as an explicit **ASSUMPTION**, never as fact.
2. **Writers must read before writing.** `general-task` reads the source material (idea/research input, relevant domain docs, `knowledgebase.json`, `Templates/`) before drafting or revising. It reports which files it read.
3. **Reviewers must read before judging.** Each reviewer verifies the draft's claims and citations against the actual vault files (Read/Glob/Grep). A verdict that does not reference the files read is invalid.
4. **Verify citations.** Reviewers confirm each `path:line` citation exists and says what the draft claims. Missing, fabricated, or mismatched citations are CHANGES REQUIRED.
5. **No unverifiable approvals.** No reviewer APPROVEs content it cannot confirm from the vault. Unverifiable claims are CHANGES REQUIRED with the exact citation the writer must supply.
6. **Recurring grounding defects escalate.** If fabricated citations, unsourced claims, or assumptions presented as facts recur across cycles, escalate to the user via AskQuestion.

## Cycle flow (detailed)

1. **Draft** — Orchestrator launches `general-task` to produce the Epic Draft from the idea (source: `Ideas/`, `Research/`). The agent reads source material and returns the draft with citations.
2. **Subtasks** — Only after the epic draft is approved does the orchestrator launch `general-task` to decompose the approved epic into Subtask Drafts (sections within the epic file), same grounding requirements.
3. **Cycle start** — Orchestrator launches all three reviewers in parallel against the latest draft (the epic during the epic stage; the subtask drafts during the subtask stage). Each reviewer reads the referenced vault files before judging.
4. **Collect verdicts** — Each reviewer returns APPROVE or CHANGES REQUIRED with findings, referencing the files/lines they read.
5. **Decide**
   - All APPROVE → during the epic stage this approves the epic and starts the subtask stage; during the subtask stage this finalizes.
   - Any CHANGES REQUIRED → if conflict/recurrence/adjudication present → AskQuestion; then launch `general-task` with the feedback to produce the revision → increment cycle → loop.
   - Cycle count ≥ 10 in a stage → present the current draft to the user for a final decision.
6. **Finalize** — Launch `general-task` to write approved drafts to their destination (default: `Projects/` for epics, nested subtasks under the epic's file). Confirm with the user before final writing if location was not pre-agreed.

## Template and destination mapping

| Artifact | Template / schema | Destination |
|---|---|---|
| Epic draft | `Templates/projects.md` | `Projects/<slug>.md` |
| Subtask | section within the epic file | same epic file |
| Idea | `Templates/ideas.md` | `Ideas/` |
| Research | `Templates/research.md` | `Research/` |
| Knowledge doc | Knowledge schema: `title`, `description`, `tags`, `status`, `related` | `Knowledge/<domain>/` |

Subtask sections use this format:

```markdown
### Subtask: <title>
- **Objective:** ...
- **Acceptance criteria:** ...
- **Dependencies:** ...
- **Definition of done:** ...
- **Status:** ...
```

Objective and Status follow `Templates/projects.md` (`:16`, `:7`). Acceptance criteria and
definition of done are required by `@kb-editor` (`kb-editor.md:34`); dependencies are required
by `@kb-tech-lead` (`kb-tech-lead.md:33`). Knowledge docs follow the Knowledge schema
(`Knowledge/knowledge/AGENTS.md:35`); `Templates/knowledge.md` is not used for Knowledge docs.

## Audit mode (existing knowledge docs)

Audits verify the vault's **existing** documentation in `Knowledge/` (all 6 domains) — not drafts produced by this pipeline. All non-negotiable rules above still apply: every fix is delegated to `general-task`, reviews are fresh each cycle, max 10 cycles per pass, and reviewer conflict / issue recurrence / adjudication escalates to the user via AskQuestion.

### What is verified

Per document:

1. **Link/citation integrity** — every `related:` frontmatter entry and every referenced file path exists and matches its actual target.
2. **Frontmatter conventions** — `title` and `description` required; `tags`, `status`, and `related` optional and consistent with `Knowledge/knowledge/AGENTS.md`.
3. **Domain guide consistency** — the doc does not contradict its domain's `Knowledge/<domain>/AGENTS.md`.
4. **Cross-doc consistency** — no contradictions between docs within or across domains.

### Audit cycle flow

1. **Scope** — confirm the domain(s)/files in scope with the user (default: all of `Knowledge/`).
2. **Validate frontmatter** — the orchestrator runs:
   ```
   python3 .opencode/skills/frontmatter-validation/scripts/validate_frontmatter.py
   ```
   Include the result in every reviewer prompt. Any `INVALID` result is in scope for the cycle.
3. **Review** — launch `@kb-editor`, `@kb-tech-lead`, and `@kb-architect` in parallel. Each reads the actual files (Read/Glob/Grep) and returns APPROVE or CHANGES REQUIRED with findings cited as `path:line`.
4. **Decide**
   - All APPROVE → audit passed for that scope.
   - Any CHANGES REQUIRED → if conflict/recurrence/adjudication present → AskQuestion; otherwise launch `general-task` with the findings to apply fixes → increment cycle → re-review.
   - Cycle count ≥ 10 → report remaining findings to the user for a final decision.
5. **Report** — summarize verified items and fixed defects to the user. Nothing is rewritten silently.

### Audit rules

- Every finding must cite `path:line`; an uncited finding is invalid.
- Reviewers read files before judging; a verdict that references no files is invalid.
- Fixes change only what findings justify; unrelated content stays untouched.
- Existing docs are never edited directly by the orchestrator — only via `general-task`.

---

## Verdict format

Reviewers return `APPROVE` or `CHANGES REQUIRED` plus a numbered list of findings, each referencing section/line and the exact change. Findings on citations must name the correct `path:line` to use.

## Artifacts

- Epic and subtask drafts live under `Projects/` (or as agreed per epic).
- Raw material stays in `Ideas/` and `Research/`.
- Templates and conventions: `Templates/`, `knowledgebase.json`, `Knowledge/<domain>/AGENTS.md`.