# Repository-wide engineering rules

These instructions apply to work in this repository. More specific nested `AGENTS.md` files may add rules but must not weaken security or approval requirements.

## Working method
- Read the existing repository structure and current instructions before changing files. Preserve existing work; do not overwrite or delete user files without explicit approval.
- State assumptions and inspect the actual stack before choosing libraries. Do not force a preferred framework when the repository already has a sound architecture.
- Make small, reviewable changes. Prefer incremental edits over replacing whole files.
- Use the project's existing package manager, formatter, linter, test runner, and conventions.
- Do not claim a command, test, migration, deployment, integration, or security review succeeded unless you actually ran it and inspected the result.

## Engineering quality
- Define acceptance criteria before implementation for non-trivial features.
- Validate inputs on the server. Treat client-side validation as a usability aid, not a security boundary.
- Enforce authorization on every protected operation and query. Never rely on hidden UI controls for access control.
- Use parameterized queries/ORM-safe methods; never concatenate untrusted input into SQL or shell commands.
- Keep secrets out of code, logs, screenshots, reports, and version control.
- Use least-privilege credentials and separate development, staging, and production environments.
- Add tests for normal paths, boundaries, invalid input, authorization, failures, and regressions.
- Use migrations for schema changes. Review destructive migrations and require approval before production execution.
- Add observability for errors and important operations without logging sensitive data.

## Evidence and approvals
- Cite current primary sources for changing facts such as provider pricing, platform rules, APIs, and regulations.
- Mark assumptions, estimates, unknowns, and evidence gaps explicitly.
- Do not fabricate test results, user research, market size, compliance status, or design-tool operations.
- Require explicit user approval before paid resource creation, production database changes, sending external communications, app-store submission, or public deployment.
- A critical security, privacy, data-loss, payment, or compliance defect blocks release.
