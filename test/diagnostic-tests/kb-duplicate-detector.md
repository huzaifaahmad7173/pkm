# Diagnostic Test Report: `kb-duplicate-detector`

- **Date:** 2026-11-27
- **Test type:** Read-only duplicate and overlap detection
- **Agent:** `@kb-duplicate-detector`
- **Target:** Markdown files under `Knowledge/`
- **Constraints:** No file was modified, deleted, or merged. `AGENTS.md` files were excluded from scope.

Files scanned: 32

1. **ID:** DUP-01
   **Type:** near
   **Severity:** high
   **Confidence:** high
   **Shared content:** Three HTTP status-code tables enumerating the same codes (200, 201, 400, 401, 404, 500) with meanings, each presented as the API's authoritative code reference. The tables have drifted: `design-standards.md` adds 204/403/409 while the other two omit them.
   **Locations:** `Knowledge/api/api-overview.md:45`, `Knowledge/api/api-overview.md:49`, `Knowledge/api/api-overview.md:51`, `Knowledge/api/api-overview.md:54`, `Knowledge/api/request-response.md:81`, `Knowledge/api/request-response.md:87`, `Knowledge/api/request-response.md:89`, `Knowledge/api/request-response.md:92`, `Knowledge/api/design-standards.md:106`, `Knowledge/api/design-standards.md:112`, `Knowledge/api/design-standards.md:115`, `Knowledge/api/design-standards.md:120`
   **Evidence:**
   - `Knowledge/api/api-overview.md:45` — `# Status Codes`; :49 — `| 200 | Success |`; :51 — `| 400 | Bad Request |`; :54 — `| 500 | Internal Server Error |`
   - `Knowledge/api/request-response.md:81` — `# Status Codes`; :87 — `| 200 | Request successful |`; :89 — `| 400 | Invalid request |`; :92 — `| 500 | Internal server error |`
   - `Knowledge/api/design-standards.md:106` — `# Status Codes`; :112 — `| 200 | Success |`; :115 — `| 400 | Invalid request |`; :120 — `| 500 | Server error |`
   **Suggested canonical owner:** `Knowledge/api/design-standards.md` (the dedicated standards doc).

2. **ID:** DUP-02
   **Type:** near
   **Severity:** medium
   **Confidence:** high
   **Shared content:** HTTP method → purpose tables mapping GET/POST/PUT/DELETE to CRUD actions.
   **Locations:** `Knowledge/api/api-overview.md:22`, `Knowledge/api/api-overview.md:24`, `Knowledge/api/api-overview.md:26`, `Knowledge/api/api-overview.md:29`, `Knowledge/api/design-standards.md:45`, `Knowledge/api/design-standards.md:49`, `Knowledge/api/design-standards.md:51`, `Knowledge/api/design-standards.md:55`
   **Evidence:**
   - `Knowledge/api/api-overview.md:22` — `**Common HTTP Methods**`; :24 — `| Method | Purpose |`; :26 — `| GET | Retrieve data |`; :27 — `| POST | Create new data |`; :28 — `| PUT | Update existing data |`; :29 — `| DELETE | Remove data |`
   - `Knowledge/api/design-standards.md:45` — `# HTTP Methods`; :49 — `| Method | Purpose |`; :51 — `| GET | Get data |`; :52 — `| POST | Create data |`; :53 — `| PUT | Replace data |`; :55 — `| DELETE | Delete data |`
   **Suggested canonical owner:** `Knowledge/api/design-standards.md`.

3. **ID:** DUP-03
   **Type:** near
   **Severity:** medium
   **Confidence:** high
   **Shared content:** Near-identical API "Best Practices" bullet lists, including the exact repeated bullet `- Validate incoming data.` and restatements of "use HTTP methods correctly," "return meaningful error messages," and "use appropriate status codes."
   **Locations:** `Knowledge/api/api-overview.md:58`, `Knowledge/api/api-overview.md:60`, `Knowledge/api/api-overview.md:62`, `Knowledge/api/api-overview.md:63`, `Knowledge/api/design-standards.md:171`, `Knowledge/api/design-standards.md:174`, `Knowledge/api/design-standards.md:177`, `Knowledge/api/design-standards.md:179`, `Knowledge/api/request-response.md:96`, `Knowledge/api/request-response.md:100`, `Knowledge/api/request-response.md:101`, `Knowledge/api/request-response.md:102`
   **Evidence:**
   - `Knowledge/api/api-overview.md:62` — `- Validate incoming data.`; :60 — `- Use the correct HTTP method.`; :63 — `- Return meaningful error messages.`
   - `Knowledge/api/design-standards.md:177` — `- Validate incoming data.`; :174 — `- Use HTTP methods correctly.`; :179 — `- Return clear error messages.`
   - `Knowledge/api/request-response.md:102` — `- Validate request data before processing.`; :100 — `- Include meaningful error messages.`; :101 — `- Use appropriate HTTP status codes.`
   **Suggested canonical owner:** `Knowledge/api/design-standards.md`.

4. **ID:** DUP-04
   **Type:** overlap
   **Severity:** low
   **Confidence:** medium
   **Shared content:** The rule that protected/sensitive API endpoints require authentication and that the user's identity must be verified before access.
   **Locations:** `Knowledge/api/api-overview.md:35`, `Knowledge/api/api-overview.md:39`, `Knowledge/api/api-overview.md:40`, `Knowledge/api/api-overview.md:64`, `Knowledge/api/design-standards.md:145`, `Knowledge/api/design-standards.md:153`, `Knowledge/api/design-standards.md:178`
   **Evidence:**
   - `Knowledge/api/api-overview.md:35` — `Some endpoints require users to log in before they can access them.`; :39 — `- Protect sensitive endpoints.`; :40 — `- Verify the user's identity before allowing access.`; :64 — `- Protect private endpoints with authentication.`
   - `Knowledge/api/design-standards.md:145` — `Protected endpoints should require authentication.`; :153 — `Authentication requirements should be documented for every protected endpoint.`; :178 — `- Protect authenticated endpoints.`
   **Suggested canonical owner:** `Knowledge/api/design-standards.md`.

5. **ID:** DUP-05
   **Type:** near
   **Severity:** medium
   **Confidence:** medium
   **Shared content:** AI model lifecycle guidance repeated across three docs: keep the model name/config in one place, test before switching, and record/document model changes. Includes the exact duplicated config snippet `LLM_MODEL=llama3.2`.
   **Locations:** `Knowledge/ai/versioning.md:18`, `Knowledge/ai/versioning.md:21`, `Knowledge/ai/versioning.md:52`, `Knowledge/ai/versioning.md:53`, `Knowledge/ai/versioning.md:54`, `Knowledge/ai/model-notes.md:47`, `Knowledge/ai/model-notes.md:49`, `Knowledge/ai/model-notes.md:50`, `Knowledge/ai/llm-configuration.md:52`, `Knowledge/ai/llm-configuration.md:86`, `Knowledge/ai/llm-configuration.md:88`
   **Evidence:**
   - `Knowledge/ai/versioning.md:18` — `Keep the model name in one configuration file or environment variable.`; :21 — `LLM_MODEL=llama3.2`; :52 — `- Keep model configuration in one place.`; :53 — `- Test models before changing them.`; :54 — `- Record model changes.`
   - `Knowledge/ai/model-notes.md:47` — `- Test models using the project's evaluation set.`; :49 — `- Document why a model was selected.`; :50 — `- Avoid changing models without testing.`
   - `Knowledge/ai/llm-configuration.md:52` — `LLM_MODEL=llama3.2`; :86 — `- Keep model configuration centralized.`; :88 — `- Use the appropriate model for each task.`
   **Suggested canonical owner:** `Knowledge/ai/versioning.md`.
   **Needs architect/user decision:** Yes. The overlapping claims span three docs with distinct scopes — `versioning.md` (config/change tracking/rollback), `model-notes.md` (selection criteria), and `llm-configuration.md` (provider/config settings). Deciding whether the "test before switching / record the change" rule is owned by versioning or by model selection requires an ownership decision; consolidating into one doc removes drift but loses the topic-specific framing of the other two.

6. **ID:** DUP-06
   **Type:** overlap
   **Severity:** medium
   **Confidence:** high
   **Shared content:** Secrets/`.env` handling rules: never commit `.env` files, keep secrets out of source code, use environment variables/secret managers, maintain `.env.example`, and never place API keys in source code.
   **Locations:** `Knowledge/backend/security.md:21`, `Knowledge/backend/security.md:23`, `Knowledge/backend/security.md:24`, `Knowledge/backend/security.md:25`, `Knowledge/backend/technologies.md:154`, `Knowledge/backend/technologies.md:155`, `Knowledge/backend/technologies.md:156`, `Knowledge/ai/llm-configuration.md:55`, `Knowledge/ai/llm-configuration.md:87`, `Knowledge/ai/llm-configuration.md:97`
   **Evidence:**
   - `Knowledge/backend/security.md:23` — `- No secrets in code, config files committed to git, or logs.`; :24 — `- Environment variables or a secret manager; rotate on compromise.`; :25 — `- \`.env\` files are never committed; keep a \`.env.example\` instead.`
   - `Knowledge/backend/technologies.md:154` — `- Never commit \`.env\` files.`; :155 — `- Keep secrets outside source code.`; :156 — `- Maintain a \`.env.example\` file.`
   - `Knowledge/ai/llm-configuration.md:55` — `Never place API keys directly in source code.`; :87 — `- Store secrets in environment variables.`; :97 — `- Keep API keys out of source code.`
   **Suggested canonical owner:** `Knowledge/backend/security.md` (general policy), with `Knowledge/ai/llm-configuration.md` retaining only the provider-specific API-key framing.

7. **ID:** DUP-07
   **Type:** glossary
   **Severity:** medium
   **Confidence:** high
   **Shared content:** The glossary definition of "API" — that the API is what allows the frontend and backend to communicate — is restated verbatim in the API overview.
   **Locations:** `Knowledge/knowledge/glossary.md:24`, `Knowledge/api/api-overview.md:14`
   **Evidence:**
   - `Knowledge/knowledge/glossary.md:24` — `| API | A service that allows the frontend and backend to communicate. |`
   - `Knowledge/api/api-overview.md:14` — `The API (Application Programming Interface) allows the frontend and backend to communicate. The frontend sends requests to the backend, which processes the request and returns the appropriate data or result.`
   **Suggested canonical owner:** `Knowledge/knowledge/glossary.md` for the shared definition; `Knowledge/api/api-overview.md` for the expanded explanation.

8. **ID:** DUP-08
   **Type:** near
   **Severity:** medium
   **Confidence:** medium
   **Shared content:** Frontend guidance to use descriptive/purpose-based names rather than vague ones, with overlapping example name lists (`UserCard`, etc.) and the rule to build small reusable components with a single responsibility.
   **Locations:** `Knowledge/frontend/conventions.md:24`, `Knowledge/frontend/conventions.md:29`, `Knowledge/frontend/conventions.md:35`, `Knowledge/frontend/conventions.md:73`, `Knowledge/frontend/structure.md:49`, `Knowledge/frontend/structure.md:53`, `Knowledge/frontend/structure.md:59`, `Knowledge/frontend/frontend-technologies.md:31`, `Knowledge/frontend/frontend-technologies.md:33`
   **Evidence:**
   - `Knowledge/frontend/conventions.md:24` — `Use descriptive names that reflect the component's purpose rather than its appearance.`; :29 — `UserCard`; :35 — `Avoid vague names like \`Box\`, \`Item\`, or \`Component\`.`; :73 — `Prefer building complex interfaces from smaller reusable components instead of creating large, monolithic ones.`
   - `Knowledge/frontend/structure.md:49` — `Use descriptive names for files and folders.`; :53 — `UserCard.vue`; :59 — `Avoid names like:`
   - `Knowledge/frontend/frontend-technologies.md:31` — `- Build reusable components.`; :33 — `- Keep components focused on a single responsibility.`
   **Suggested canonical owner:** `Knowledge/frontend/conventions.md`.
   **Needs architect/user decision:** Yes. `structure.md` owns file/folder naming while `conventions.md` owns component naming; whether the shared "descriptive naming" rule lives in one doc or stays split by subject requires an ownership decision — merging removes duplication but blurs the docs' current division by artifact type.

9. **ID:** DUP-09
   **Type:** overlap
   **Severity:** low
   **Confidence:** medium
   **Shared content:** Three domains restate the same performance rules: avoid duplicate requests/queries, cache frequently requested/rarely changing data, and paginate large datasets.
   **Locations:** `Knowledge/api/performance.md:29`, `Knowledge/api/performance.md:42`, `Knowledge/api/performance.md:53`, `Knowledge/api/performance.md:54`, `Knowledge/frontend/data-fetching.md:75`, `Knowledge/frontend/data-fetching.md:102`, `Knowledge/frontend/data-fetching.md:113`, `Knowledge/database/query-patterns.md:23`, `Knowledge/database/query-patterns.md:76`, `Knowledge/database/query-patterns.md:78`
   **Evidence:**
   - `Knowledge/api/performance.md:29` — `- Avoiding duplicate requests.`; :42 — `- Use pagination for large datasets.`; :53 — `- Frequently requested data.`; :54 — `- Data that does not change often.`
   - `Knowledge/frontend/data-fetching.md:75` — `- Avoid requesting the same data repeatedly.`; :102 — `- Avoid duplicate requests.`; :113 — `- Paginate large datasets.`
   - `Knowledge/database/query-patterns.md:23` — `- Avoid duplicate queries.`; :76 — `- Frequently read data`; :78 — `Avoid caching frequently changing data unless invalidation is well understood.`
   **Suggested canonical owner:** No single owner — each domain doc (`api/performance.md`, `frontend/data-fetching.md`, `database/query-patterns.md`) currently frames the same rule for its own layer.
   **Needs architect/user decision:** Yes. Consolidating these cross-domain rules requires deciding whether a shared canonical statement should exist and which doc owns it; each domain currently adds layer-specific context that would be lost by a single merged rule.

10. **ID:** DUP-10
    **Type:** overlap
    **Severity:** medium
    **Confidence:** medium
    **Shared content:** Database schema/query conventions embedded in `technology.md` repeat rules that have dedicated docs: every table has an `id` primary key, foreign keys such as `user_id`, parameterized queries, and indexing/selecting only required columns.
    **Locations:** `Knowledge/database/technology.md:109`, `Knowledge/database/technology.md:114`, `Knowledge/database/technology.md:121`, `Knowledge/database/technology.md:150`, `Knowledge/database/technology.md:151`, `Knowledge/database/technology.md:195`, `Knowledge/database/technology.md:197`, `Knowledge/database/schema-conventions.md:55`, `Knowledge/database/schema-conventions.md:57`, `Knowledge/database/schema-conventions.md:61`, `Knowledge/database/schema-conventions.md:72`, `Knowledge/database/query-patterns.md:18`, `Knowledge/database/query-patterns.md:20`, `Knowledge/database/query-patterns.md:22`
    **Evidence:**
    - `Knowledge/database/technology.md:109` — `Every table should define a primary key.`; :114 — `id INTEGER PRIMARY KEY AUTOINCREMENT`; :121 — `Use foreign keys to maintain relationships between tables.`; :150 — `- Use parameterized queries.`; :151 — `- Never concatenate user input into SQL.`; :195 — `- Create indexes on frequently queried columns.`; :197 — `- Retrieve only required columns.`
    - `Knowledge/database/schema-conventions.md:55` — `Every table should have`; :57 — `id`; :61 — `- UUID`; :72 — `user_id`
    - `Knowledge/database/query-patterns.md:18` — `- Select only required columns.`; :20 — `- Use indexes.`; :22 — `- Parameterize queries.`
    **Suggested canonical owner:** `Knowledge/database/schema-conventions.md` for schema rules and `Knowledge/database/query-patterns.md` for query rules; `Knowledge/database/technology.md` for the technology overview only.

11. **ID:** DUP-11
    **Type:** overlap
    **Severity:** high
    **Confidence:** high
    **Shared content:** Two in-scope database docs give directly contradictory normative rules for the same thing — table naming. `technology.md` says to prefer singular table names; `schema-conventions.md` says tables are plural. Both are stated as conventions, so following one doc violates the other.
    **Locations:** `Knowledge/database/technology.md:94`, `Knowledge/database/schema-conventions.md:20`, `Knowledge/database/schema-conventions.md:21`
    **Evidence:**
    - `Knowledge/database/technology.md:94` — `- Prefer singular table names unless the project standard differs.`
    - `Knowledge/database/schema-conventions.md:20` — `- plural`; :21 — `- snake_case`
    **Suggested canonical owner:** `Knowledge/database/schema-conventions.md` (the dedicated schema naming-rules doc).
    **Needs architect/user decision:** Yes. Resolving this requires deciding which naming rule is authoritative, not merely choosing a doc to keep: singular (`technology.md:94`) vs plural (`schema-conventions.md:20`). Because both lines are normative, consolidating them changes the prescribed table names for every schema; the tradeoff is between the general technology-overview context of `technology.md` and the dedicated naming authority of `schema-conventions.md`.

11 clusters found (high: 2, medium: 7, low: 2)
