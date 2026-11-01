# prompt 
Scan the knowledge base for duplicate or overlapping content and report your findings.

# response
Scan complete — 24 docs reviewed, **14 duplicate/overlap clusters** (0 exact, 2 high, 6 medium, 6 low). No files modified.

## High severity
1. **HTTP status-code tables repeated in 3 API docs, with conflicting labels** — `api/api-overview.md:47-54`, `api/design-standards.md:110-120`, `api/request-response.md:85-92`. Same codes, different wording (400 "Bad Request" vs "Invalid request"; 401 "Unauthorized" vs "Not authenticated"; 404 "Resource Not Found" vs "Not found"). Canonical owner: `design-standards.md`.
2. **DB naming / primary-key conventions duplicated and contradictory** — `database/technology.md:92-95,109,121` vs `database/schema-conventions.md:18-22,55-58,68-76`. Contradiction: singular table names vs plural (`technology.md:94` vs `schema-conventions.md:20-21`). Canonical owner: `schema-conventions.md`.

## Medium severity
3. HTTP-method purpose tables — `api/api-overview.md:24-29` vs `api/design-standards.md:49-55` (overview omits PATCH).
4. `.env`/secrets rule — `backend/technologies.md:152-156` vs `backend/security.md:23-26`.
5. Python/SQLite stack descriptions across domains — `api/technologies.md:19-31` vs `backend/technologies.md:19-30`; `api/technologies.md:50-54` vs `database/technology.md:22-26`.
6. Transaction-usage lists — `database/technology.md:166-176` vs `database/query-patterns.md:58-66`.
7. Caching guidance — `api/performance.md:50-56` vs `database/query-patterns.md:69-78`.
8. Parameterized-SQL rule — `database/technology.md:150-151`, `database/query-patterns.md:22`, `backend/security.md:18`.

## Low severity
9. Query-efficiency rules — `database/technology.md:195-198`, `database/query-patterns.md:18-23`, `api/performance.md:26-29`.
10. Pagination guidance — `api/performance.md:60-70`, `api/design-standards.md:157-167`, `frontend/data-fetching.md:79-90`, `database/query-patterns.md:27-46`.
11. Validate-data/meaningful-errors bullets — `api/api-overview.md:62-63`, `api/design-standards.md:177-179`, `api/request-response.md:100-102`.
12. Glossary "API" definition restated — `knowledge/glossary.md:24` vs `api/api-overview.md:14`.
13. Endpoint catalog repeats five user endpoints — `api/endpoint-catalog.md:42-75` and `:83-87`.
14. "Test model before switching" — `ai/model-notes.md:47-50` vs `ai/versioning.md:28-34`.

**Main driver:** `database/technology.md` and `api/technologies.md` restate rules with canonical homes elsewhere; converting them to cross-links would clear most medium/low items. No files were changed — want me to open an audit-mode fix pass for these clusters?
