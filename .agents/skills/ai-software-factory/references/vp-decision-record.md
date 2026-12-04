# VP decision and challenge protocol

## Purpose
The VP review exists to challenge assumptions, protect product focus, and prevent a weak or unsafe proposal from advancing because an agent produced a polished document.

## Questions the VP must answer

1. Is the user problem evidenced and important enough to solve?
2. Is the target user specific enough to design for?
3. What is the best alternative users already have?
4. What evidence would disprove the proposal?
5. Is the proposed MVP materially differentiated, or merely a feature copy?
6. Can the team build and operate it within the stated budget and skills?
7. Are data, security, privacy, accessibility, and regulatory implications understood?
8. Are requirements testable and linked to user outcomes?
9. Does the design solve actual user tasks and states?
10. Do test results demonstrate the critical journeys and controls?
11. What remains uncertain and who owns it?

## Decision record template

```markdown
# VP Decision: [decision title]
- Project:
- Stage:
- Date:
- Reviewer mode: separate subagent / same-model review pass / human reviewer
- Decision: APPROVE / APPROVE_WITH_RISKS / REVISE / PIVOT / STOP

## Decision question

## Recommendation

## Evidence reviewed
| Claim | Source/artifact | Date | Reliability | What it supports |
|---|---|---|---|---|

## Strongest counterargument

## Alternatives considered

## Rejected options and reasons

## Assumptions and uncertainty

## Risks and mitigations

## Required actions, owners, deadlines

## Confidence and why

## Conditions for reconsideration
```

## Rules

- Challenge the strongest version of the proposal, not a strawman.
- Cite evidence and distinguish evidence from inference.
- Do not claim psychological or behavioural certainty from generic personas.
- Avoid false precision in market sizing and financial forecasts.
- A user can choose a risky business direction, but the system must clearly state the risks and must not falsify evidence.
- The VP is not a substitute for a qualified lawyer, security auditor, clinician, or regulator.
