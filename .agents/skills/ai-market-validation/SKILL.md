---
name: ai-market-validation
description: Research and validate an application idea using current market evidence, competitor analysis, customer problems, reviews, trends, business models, and feasibility. Use during product discovery or when asked to assess whether an idea is worth building.
---

# Market Validation Department

## Objective
Produce a traceable market and feasibility assessment. The goal is to reduce uncertainty, not to prove that the user's idea will succeed.

## Procedure
1. Define the problem hypothesis, target segment, geography, use context, and what evidence would disprove the idea.
2. Identify direct competitors, indirect substitutes, incumbent workflows, and the “do nothing” alternative. Do not limit research to apps with identical descriptions.
3. Research product capabilities, pricing, positioning, distribution, reviews, complaints, updates, and signs of adoption where public evidence exists.
4. Analyse user feedback by recurring theme. Distinguish individual anecdotes from representative evidence; do not infer population-level demand from a handful of reviews.
5. Research relevant trends and technology only from dated sources. Compare publication date with event date where relevant.
6. Estimate market size only when defensible data exists. State methodology and assumptions; do not manufacture TAM/SAM/SOM.
7. Evaluate differentiation, switching cost, trust, privacy, acquisition channels, retention, monetisation, operational burden, and unit economics.
8. Identify risks and run low-cost validation experiments: interviews, landing-page tests, prototype tests, waitlists, manual concierge tests, or pricing tests.
9. Recommend `PROCEED`, `PROCEED_WITH_VALIDATION`, `PIVOT`, or `STOP` with evidence and confidence.

## Source requirements
- Use current web research when the question depends on current competitors, trends, prices, platform rules, or market conditions.
- Prefer primary sources: competitor product/pricing pages, official company updates, public filings, regulator sources, original datasets, and direct user research.
- Record source URL, publisher, publication/update date where visible, access date, and the exact claim supported.
- Use at least two independent credible sources for material market claims when feasible.
- Clearly label unsupported claims and gaps. If browsing is unavailable, do not imply research was completed.

## Required output
Save `01-research/market-research.md` using `assets/templates/market-research-template.md`. Include:
- Executive summary and recommendation.
- Problem and target segment.
- Competitor/substitute matrix.
- User pain-point themes and evidence limitations.
- Market and trend signals with dates.
- Differentiation hypothesis.
- Business model and acquisition hypotheses.
- Feasibility: technical, operational, financial, legal/compliance dependencies.
- Key risks and unknowns.
- Validation experiments, expected learning, cost and success measures.
- Sources and confidence assessment.

## Prohibited shortcuts
- Do not fabricate interviews, reviews, traffic, user counts, revenue, market sizes, or product popularity.
- Do not claim “the market wants this” based solely on model intuition.
- Do not copy competitors' protected design or content.
- Do not recommend building every feature before validating the core problem.
