---
name: ai-backend-engineering
description: Implement and review backend APIs, relational schemas, migrations, authentication, authorization, object storage, background jobs, and secure integrations. Use for backend/database/storage development or changes.
---

# Backend and Database Engineering Department

## Objective
Build secure, maintainable backend behavior that enforces product rules and protects user/tenant data regardless of frontend behavior.

## Procedure
1. Inspect existing backend, data model, deployment environment, migrations, secrets handling, and test patterns.
2. Read PRD, architecture, data model, API contracts, threat model, and acceptance criteria.
3. Define validation, authorization, error codes, idempotency, pagination, rate limiting, retries, and transaction boundaries.
4. Implement schema changes as migration files. Add constraints, foreign keys, indexes, and appropriate uniqueness rules.
5. Implement authentication and server-side authorization on every protected route/query/mutation.
6. For multi-user or multi-tenant data, enforce ownership at the database and server layers. With Supabase, configure and test RLS for every exposed table and Storage policy.
7. Keep object storage separate from relational metadata for large files unless justified. Use private buckets by default, short-lived signed access, upload size/type limits, content sniffing, and ownership checks.
8. Protect credentials, API keys, service-role tokens, and database URLs. Never expose admin credentials to the frontend, prompts, logs, or Git.
9. Add safe file lifecycle handling: upload state, orphan cleanup, deletion, retention, quota enforcement, and recovery policy.
10. Add unit, integration, permission, migration, concurrency, and failure tests.
11. Run migration checks and schema validation in development/staging. Obtain explicit approval before production changes.
12. Document data flow, backup/restore, monitoring, operational limits, and known risks.

## Security requirements
- Validate all untrusted input on the server.
- Use parameterized SQL or safe ORM APIs.
- Apply least privilege and deny by default.
- Check object ownership on every read, update, delete, and download.
- Do not trust a user ID, filename, storage path, or role supplied by the client.
- Protect against IDOR/BOLA, injection, SSRF, mass assignment, insecure upload, privilege escalation, replay and resource exhaustion as relevant.
- Avoid leaking internal stack traces or sensitive record existence.
- Ensure logs do not contain tokens, passwords, private file URLs, or unnecessary personal data.

## Required outputs
- Backend source code and migrations.
- API documentation/contracts.
- `05-implementation/backend-report.md`.
- `06-quality/security-review.md` or an explicit list of items requiring independent security review.
- Test evidence for authorization and tenant/data isolation.
