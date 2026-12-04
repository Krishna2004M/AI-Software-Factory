---
name: ai-solution-architecture
description: Design and review application architecture, data models, APIs, storage, infrastructure, security boundaries, reliability, scalability, and cost based on an approved PRD. Use before implementation or when architecture/database changes are requested.
---

# Solution Architecture Department

## Objective
Produce the simplest architecture that satisfies the approved requirements, operational constraints, security needs, and realistic growth assumptions.

## Procedure
1. Read the approved PRD, constraints, data classification, geography, and expected scale.
2. Inspect the existing codebase and infrastructure before proposing changes.
3. Compare at least two viable options for major decisions (frontend/backend stack, database, object storage, authentication, hosting) when the trade-off is material.
4. Select technologies based on requirements, team capability, ecosystem maturity, operational cost, portability, licensing, and lock-in—not popularity alone.
5. Draw a system context and container/component diagram. Document request/data flows and trust boundaries.
6. Define services, API contracts, authentication, authorization, asynchronous jobs, retry behavior, idempotency, rate limits, observability, and error semantics.
7. Design relational data with keys, foreign keys, constraints, indexes, tenancy/ownership, lifecycle, retention, and migration strategy.
8. Store large binary media in object storage by default; store metadata and object references in the relational database unless the requirements justify a different design.
9. Define backups, restore objectives, disaster recovery, environment separation, secret handling, and deployment/rollback.
10. Estimate monthly fixed and variable costs with dated provider pricing and explicit usage assumptions. Include egress, requests, storage, backups, logs, model usage and operational overhead.
11. Threat-model the architecture and define security controls.
12. Submit for independent review and VP approval before implementation.

## Required outputs
- `03-architecture/architecture.md`
- `03-architecture/data-model.md`
- `03-architecture/database-schema.sql` (when applicable)
- `03-architecture/api-contracts.md`
- `03-architecture/security-architecture.md`
- `03-architecture/infrastructure-and-cost.md`

## Database and security rules
- Use least privilege and server-side authorization.
- Never trust a client-supplied user ID as proof of ownership.
- Enforce ownership/tenant constraints in the database and server layer.
- For Supabase, use RLS for exposed tables and Storage policies; test both allowed and denied access.
- Keep service-role/administrator keys on trusted servers only.
- Use signed URLs or authenticated downloads for private files.
- Define deletion and retention behavior across database rows, object storage, caches, logs, and backups.
- Use migrations, review rollback implications, and never apply destructive production migrations without explicit approval.

## Cost discipline
Research current vendor pricing. Do not treat a free tier as permanent or as a production guarantee. Calculate at least low/base/high usage and state what is excluded. Recommend a free-tier design only if limits and operational risks are acceptable.
