# Workflow stages and quality gates

## Stage map

| ID | Stage | Required artefacts | Exit gate |
|---|---|---|---|
| G0 | Intake | idea brief, assumptions, constraints, risk classification | scope understood; blockers and permissions identified |
| G1 | Research | market research, sources, feasibility, validation plan | evidence traceable; no fabricated demand; VP decision recorded |
| G2 | Product | PRD, requirement traceability, acceptance criteria | MVP scope testable; non-goals and edge cases clear |
| G3 | Architecture | architecture, data model, API contracts, security and cost design | requirements traceable; risks and cost assumptions documented |
| G4 | Design | user flows, system/tokens, screen specs/prototype | core journeys and states covered; design QC passed |
| G5 | Implementation | source, migrations, integration docs, developer reports | build/lint/type/test checks pass or failures documented; no unapproved production mutation |
| G6 | Verification | test plan/results, security findings, accessibility/performance, defects | no release-blocking finding unresolved; coverage gaps disclosed |
| G7 | Release | release readiness, runbook, rollback, approval | explicit owner approval; deployment status truthful |

A gate decision does not need to be “pass” for all projects. A documented pivot, stop, or re-scope can be the correct outcome.

## Required gate decision schema

Use this structure in `08-operations/decision-log.md`:

```yaml
id: G3-ARCH-001
stage: architecture
status: REVISE # PASS | PASS_WITH_RISKS | REVISE | BLOCK | PIVOT | STOP
reviewer: "VP reviewer; state if same model or separate subagent"
date: YYYY-MM-DD
inputs:
  - 02-product/PRD.md
evidence:
  - "Architecture diagram: ..."
findings:
  - severity: high
    description: "..."
    required_action: "..."
assumptions:
  - "..."
risks:
  - "..."
owner: "..."
next_action: "..."
```

## Severity and release rules

- **Critical:** active exploit, cross-tenant data exposure, credential compromise, destructive data loss, unsafe transaction/payment behavior, or equivalent. Block release.
- **High:** serious security/privacy failure, core journey broken, major integrity or compliance gap. Block release unless a qualified accountable owner explicitly documents an exceptional risk acceptance and applicable policy permits it; never waive legal obligations.
- **Medium:** material defect with workaround or limited scope. Fix or document owner, impact, timeline, and acceptance before release.
- **Low:** cosmetic/minor issue. Track and disclose where user-visible.

## Revision limits

Default to two automated revise-and-retest attempts per issue cluster. After that, stop, report evidence and request a human decision. Do not loop endlessly or spend tokens repeating the same failed fix.

## Traceability

At minimum:

- PRD requirement → design screen/component → API/data entity → code module → test ID → result.
- Risk → mitigation/control → test/evidence → residual risk owner.
- VP decision → supporting sources/artifacts → follow-up action.
