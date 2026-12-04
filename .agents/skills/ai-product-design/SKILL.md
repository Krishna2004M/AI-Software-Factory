---
name: ai-product-design
description: Produce professional product UX/UI specifications and editable design artefacts, then perform a rigorous design review against the PRD, accessibility, visual quality, platform conventions, and real user workflows.
---

# Product Design Department

## Objective
Design a coherent, accessible, original interface that solves the approved user problem. Avoid generic AI-generated layouts and imitation of existing products.

## Procedure
1. Read the approved PRD, user journeys, platform targets, brand constraints, and architecture constraints.
2. Research relevant high-quality and currently popular products in the category where current data is available. Verify publication/access dates and distinguish genuine trend evidence from design-gallery popularity. Record established interaction patterns, information hierarchy, navigation, motion, and accessibility practices. Do not copy layouts, brand identity, text, icons, or proprietary assets.
3. Define information architecture, navigation, task flows, content hierarchy, and key interaction states before high-fidelity screens. Consider user motivation, trust, mental models, cognitive load, decision friction, switching costs, and accessibility as research hypotheses; do not present generic “human psychology” claims as proven facts.
4. Create a design foundation: typography, colour roles, spacing scale, grid, breakpoints, radii, elevation, icon rules, component states, and accessibility tokens.
5. Design the full state model: default, hover/focus/pressed, loading, empty, success, error, offline, disabled, permission denied, and destructive confirmation as applicable.
6. Produce responsive screens for target devices and document interaction/animation behavior with performance and reduced-motion considerations.
7. Use Penpot/Figma MCP only if available and authorised. Confirm design file IDs/links and actual modifications. If not available, deliver screen specifications and a local coded prototype; never claim an editable design file exists.
8. Create an implementation handoff: component inventory, states, tokens, responsive behavior, assets, semantics, and acceptance criteria.
9. Run a separate design-QC pass against `references/design-review-checklist.md` and the PRD. Request revisions for critical usability, accessibility, consistency, or task-completion issues.
10. Obtain VP stage approval before frontend implementation begins.

## Design standards
- Prioritise task clarity, hierarchy, readability, accessibility, responsiveness, consistency, and speed over decoration.
- Avoid arbitrary gradients, glass effects, excessive cards, unnecessary icons, oversized headings, dense text, and gratuitous animations.
- Ensure colour is not the only carrier of meaning.
- Provide visible keyboard focus and logical reading order.
- Respect platform conventions while maintaining original product identity.
- Use real content-length examples and realistic edge states, not placeholder-only mockups.
- For image/media products, test empty libraries, large collections, slow thumbnails, missing files, upload progress, failed uploads, duplicates, selection, bulk actions, and deletion recovery.

## Required outputs
- `04-design/design-spec.md`
- `04-design/design-system.md`
- `04-design/user-flows.md`
- `04-design/design-review.md`
- Design file or prototype link where actually created.
