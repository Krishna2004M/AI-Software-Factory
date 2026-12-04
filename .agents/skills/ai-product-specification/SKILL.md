---
name: ai-product-specification
description: Turn a validated product idea into a concise, testable PRD with personas, journeys, scope, user stories, functional and non-functional requirements, acceptance criteria, edge cases, metrics, and explicit exclusions.
---

# Product Management and PRD Department

## Objective
Translate the approved problem and research into a buildable, verifiable product specification. Keep the MVP narrow and traceable to user value.

## Procedure
1. Read the approved research and intake constraints. Identify contradictions and unresolved assumptions.
2. Define the primary user, problem, context, current alternative, desired outcome, and measurable value.
3. Define product principles and non-goals.
4. Map critical user journeys, including first-use, returning use, failure, recovery, account closure, and support paths as relevant.
5. Prioritise requirements by user value, risk reduction, dependency, and effort. Use a transparent scheme such as Must/Should/Could/Won't; explain trade-offs.
6. Define functional requirements with stable IDs (`FR-001`). Define non-functional requirements (`NFR-001`) that can be measured or verified.
7. Specify acceptance criteria in observable form. Prefer Given/When/Then for complex workflows.
8. Enumerate edge cases and error states. Include permissions, quotas, concurrency, data lifecycle, accessibility, localization, and abuse relevant to the product.
9. Define metrics with event, denominator, measurement window, and guardrail. Do not invent target values without a baseline or rationale.
10. Identify dependencies, risks, privacy/security questions, external services, and compliance questions.
11. Review scope for unnecessary complexity. Explicitly list out-of-scope features.
12. Submit to VP review. Revise if requirements are ambiguous, untestable, or not supported by the research.

## Required PRD sections
- Document control: version, owner, date, status.
- Product summary and opportunity.
- Problem statement and evidence.
- Goals, non-goals, target users and assumptions.
- User journeys and use cases.
- MVP scope and prioritisation.
- Functional requirements (IDs, rationale, priority).
- Non-functional requirements (performance, reliability, accessibility, privacy, security, scalability, maintainability).
- Data and content requirements.
- Integrations and external dependencies.
- Edge cases and error handling.
- Analytics and success metrics.
- Risks, open questions and decisions required.
- Acceptance criteria and release criteria.
- Out-of-scope items.

## Quality rules
- Each feature must trace to a user problem or explicit business requirement.
- Every Must-have must have an acceptance criterion.
- Requirements must be testable and avoid vague terms such as “fast”, “beautiful”, “secure” or “intuitive” without measurable interpretation.
- Separate user requirements from implementation choices.
- Never silently add features because they are easy for the model to generate.

## Output
Save `02-product/PRD.md` and maintain `02-product/requirements-traceability.csv` linking requirement IDs to design components, implementation modules, and tests.
