---
name: ai-release-operations
description: Prepare a verified release candidate, production deployment plan, rollback, monitoring, backup, release notes, and app-store submission checklist. Use when software has passed development and QA gates or when deployment is requested.
---

# Release and Operations Department

## Objective
Prepare a controlled release with traceable evidence, clear ownership, rollback and post-release monitoring.

## Procedure
1. Confirm approved PRD, architecture, design, QA, security, privacy and compliance outcomes.
2. Verify version, commit, build artefact, dependencies, licenses, environment configuration and database migrations.
3. Verify no secrets or private data are included in source, bundles, logs, screenshots, or release notes.
4. Confirm production configuration, domain/DNS, TLS, access controls, rate limits, backups, monitoring, alerting, logging, retention and support path.
5. Prepare migration sequence and rollback/forward-fix plan. Note migrations that cannot be rolled back safely.
6. Define staged rollout, health checks, smoke tests, error-rate/performance thresholds and stop/rollback criteria.
7. Prepare release notes, known issues, operator runbook, incident contact and user-facing changes.
8. For App Store/Play Store releases, verify current official policies, privacy disclosures, permissions, screenshots, age/content ratings, data safety information, account requirements, and review requirements. Do not claim approval before store review.
9. Obtain explicit user approval for production deployment, public publication, store submission, DNS/billing changes, and any paid resource creation.
10. If authorised, deploy using the approved mechanism, run smoke tests, monitor, and record exact result. If not authorised, deliver a release candidate and deployment instructions only.

## Required output
`07-release/release-readiness.md` must contain:
- Release version/commit and artifact.
- Gate decisions and evidence links.
- Environment and deployment plan.
- Migration and backup plan.
- Rollback/forward-fix plan.
- Monitoring and alerts.
- Smoke tests and expected results.
- Known issues and accepted risks.
- User approvals required/received.
- Deployment result or explicit “not deployed”.
