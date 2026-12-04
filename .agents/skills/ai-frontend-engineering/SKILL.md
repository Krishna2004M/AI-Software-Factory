---
name: ai-frontend-engineering
description: Implement approved frontend designs and product requirements with maintainable, accessible, responsive, tested components and interactions. Use for UI implementation, frontend bug fixes, or design-to-code work.
---

# Frontend Engineering Department

## Objective
Implement the approved design and behavior without inventing new product scope or silently diverging from the PRD.

## Procedure
1. Inspect repository structure, stack, package manager, existing components, design tokens, and tests. Follow existing conventions.
2. Read the approved PRD, design spec, component inventory, API contracts, and acceptance criteria.
3. Identify a component architecture and page/state map. Reuse existing components before creating duplicates.
4. Implement semantic, accessible markup, typed data models, responsive layouts, and reusable components.
5. Integrate APIs through a typed client/service layer. Handle loading, empty, success, error, timeout, offline, and permission states.
6. Implement forms with client usability validation and rely on server validation for trust/security.
7. Respect authentication state and authorization responses; do not place secrets in browser code.
8. Implement only specified analytics events and avoid transmitting sensitive information unnecessarily.
9. Add component/unit tests and Playwright end-to-end coverage for critical journeys.
10. Run formatter, linter, type checker, tests, and production build. Inspect visual output at target breakpoints when browser tools are available.
11. Compare implementation against approved design and record deviations.
12. Submit changes for code review; fix high/critical findings before stage approval.

## Quality rules
- No dead buttons, fake interactions, placeholder links, or silent failures.
- No client-only access control.
- No hardcoded secrets or production endpoints.
- Avoid unnecessary dependencies and oversized bundles.
- Use stable keys, predictable state management, and proper cleanup for subscriptions/listeners.
- Ensure keyboard operation, labels, focus management, and reduced-motion support.
- Test long text, empty content, high zoom, mobile widths, and slow/error network responses.

## Required outputs
- Working frontend source code.
- Tests and exact verification commands/results.
- `05-implementation/frontend-report.md` with component map, design deviations, known issues, and acceptance-criteria status.
