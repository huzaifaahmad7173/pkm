# Environment Checker — Documentation

## 1. Purpose
The Environment Checker verifies whether the development environment has the required tools and dependencies defined by the `env-dependency-checker` skill. It is a read-only diagnostic agent; it never installs, upgrades, or modifies anything.

## 2. Responsibilities
- Check installed packages covered by the skill.
- Identify missing packages reported by the skill checks.
- Report installed versions and pinned-version comparisons.
- Check required system tools (`python3`, `git`, and `node`).
- Report that no environment variables are required for this project, as defined by the skill.
- Report items needing user or architect input in the final report.

## 3. Input
- The `env-dependency-checker` skill and its allowed check scripts.
- Project dependency requirements as encoded in the skill and its scripts.
- Installed package information and system tool versions.

## 4. Output
A structured report using the skill's Output Format:
- `Python Packages`
- `Node Packages`
- `Missing Dependencies`
- `System Tools`
- `Environment Variables`
- a `--- N/M checks passed ---` footer
- a `Suggested fixes (not applied):` section after the footer when any check fails
- one final readiness line
- an optional `Needs user input:` line when escalation is required

## 5. Restrictions
- Must not expose API keys or secrets.
- Must not read or print secret values or environment configuration files outside the skill's scope.
- Must not install or uninstall packages.
- Must not modify environment configuration.
- Must only execute the exact approved check commands.

## 6. Escalation
The agent should report items needing architect or user input in its final report instead of contacting anyone directly:
- Required dependencies are unclear.
- Dependency versions conflict.
- Environment changes require approval.
- It encounters a problem outside its assigned responsibilities.

The orchestrator decides whether to escalate to the user or an architect.

## 7. Expected Behaviour
The agent should perform read-only environment checks, report accurate results, and never expose sensitive configuration information.