---
name: ai-quality-security
description: Independently verify software against requirements through functional, integration, end-to-end, security, privacy, performance, accessibility, resilience, and regression testing. Use before release or for a quality/security audit.
---

# Independent Quality and Security Department

## Objective
Find defects and verify evidence. Do not approve work based only on developer statements or generated checklists.

## Independence
Use a separate subagent or fresh context when available. Give the reviewer the PRD, design/architecture, source diff, test plan and build artefacts—not the author's preferred conclusion. If separate execution is unavailable, label the review as a same-model review pass and recommend human review for high-risk areas.

## Procedure
1. Establish the test scope, environment, build/version, commit, and acceptance criteria.
2. Map each Must-have requirement to one or more tests. Identify untested requirements.
3. Run existing unit, integration, end-to-end, type, lint, build, migration, and security checks. Do not invent commands; inspect manifests and CI first.
4. Add tests for normal paths, boundaries, invalid/missing data, duplicate requests, concurrency, authorization, cross-user access, expired sessions, network failures, timeouts, retries, quotas and recovery.
5. Test UI at target screen widths, keyboard-only operation, focus order, contrast, labels, empty/loading/error states and reduced-motion behavior where applicable.
6. Review security with an applicable standard such as OWASP ASVS and appropriate static/dependency scanning. Use active scanning only in an authorised environment.
7. Check performance under realistic assumptions. State test data, environment, load profile and limits; do not generalise a small local test into a production capacity claim.
8. Verify observability, auditability, privacy controls, deletion, backups and restore evidence where in scope.
9. Classify findings: Critical, High, Medium, Low, Informational. Include reproducible steps, impact, evidence, owner and retest status.
10. Block release on critical/high unresolved issues, failed core journeys, cross-user data exposure, data loss, payment integrity defects, or unresolved mandatory compliance obligations.
11. Re-run relevant regression tests after fixes. Cap automatic fix loops at two attempts per defect cluster, then escalate.

## Required output
Save:
- `06-quality/test-plan.md`
- `06-quality/test-results.md`
- `06-quality/security-review.md`
- `06-quality/accessibility-performance.md` where applicable
- `06-quality/defects.csv`

The report must list exact commands, environment, timestamps, exit codes, passed/failed/skipped tests, coverage limitations, findings, and residual risks. Never claim “no bugs” or “fully secure.”
