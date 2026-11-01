# prompt
Check the project environment and report missing dependencies without installing anything.

# response
```
=== Environment Dependency Check ===
Python Packages
  PASS  pyyaml 6.0.3 (>= 6.0)
Node Packages
  PASS  @opencode-ai/plugin
System Tools
  PASS  python3 — 3.14.6
  PASS  git — 2.43.0
  PASS  node — v24.18.0
Environment Variables
  (none required)
--- 5/5 checks passed ---
```

No missing dependencies; nothing installed. Prompt written to `tests/env-checker.md`. Note: `.venv/` uses Python 3.12 while the system `python3` is 3.14.6 — both satisfy the requirement.
