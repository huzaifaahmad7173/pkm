I'll scan the Knowledge/ directory for duplicated or overlapping content.
Scanned all 28 docs across 6 domains. **20 confirmed duplicate clusters, 6 borderline.** No files modified.

**HIGH severity**
1. **HTTP status-code table triplicated** — `api/api-overview.md:49-54`, `api/design-standards.md:112-120`, `api/request-response.md:87-92`. Same 6 rows reworded, and they *conflict* (401 = "Unauthorized" vs "Not authenticated"; only one lists 204/403/409).
2. **`database/technology.md:88-208`** — the `# Conventions` block (~120 lines) re-implements `schema-conventions.md` (primary keys, foreign keys, constraints) and `query-patterns.md` (parameterized queries, transactions, indexes) inside a doc that claims to be a SQLite product overview.
3. **Two conflicting backend catalogs** — `api/technologies.md:11-138` (FastAPI/Pydantic/SQLAlchemy/SQLite) vs `backend/technologies.md:11-166` (NumPy/OpenCV/MediaPipe/TensorFlow/Pandas). The ML/CV stack appears nowhere else in the vault and looks stale from a different project.

**MEDIUM (13)** — HTTP method tables (#2); Authentication sections (#3); Best Practices/Key Takeaways (#4); `api/endpoint-catalog.md:79-93` duplicates its own list from `:42-75` (#6); AI error taxonomy (#7); model config env-var block (#8); test-before-switching (#9); dotenv/secrets (#11); CSS conventions — one bullet is word-for-word identical (#12); caching rules (#13); pagination across 4 domains with conflicting param styles `?limit&offset` vs `?page&limit` (#14); glossary vs api-overview (#15); folder/naming (#16); DB security rules (#17).

**Low (3)** — rate limiting (#18), model-selection criteria (#19), backup rules (#20).

**Clear false positives to ignore:** `api/versioning.md` vs `ai/versioning.md` (different subjects, same word); the near-identical `## Overview` boilerplate across docs.

Highest-leverage fixes are #2, #3, #1, #7, #6. Want me to run the full review pipeline (kb-editor → kb-tech-lead → kb-architect, delegated to `general-task`) to resolve these, and should I open with the HIGH-severity clusters or all 20?
