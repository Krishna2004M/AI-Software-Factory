# Cost and token control

## Principles
- Separate model/API usage from infrastructure, paid SaaS, data licensing, human labour, and end-user application costs.
- Use actual provider usage records wherever possible. Do not infer exact tokens from approximate word counts when provider data exists.
- Record provider, model, task/stage, timestamp, input tokens, output tokens, cached tokens if available, tool calls, units, price version, currency, and exchange rate used.
- Prices change. Verify current official provider pricing before budgeting or quoting.

## Token-saving practices
1. Keep skill metadata short; load only the active skill.
2. Put long checklists, domain policy, schemas and examples in references and load them selectively.
3. Use scripts for formatting, file inventory, schema checks, test orchestration, report aggregation and cost calculation.
4. Reuse project artefacts rather than repeating whole PRD/architecture text in each prompt.
5. Use targeted file reads, Git diff, ripgrep and test failures rather than repeated full-repository dumps.
6. Use concise structured handoffs between departments.
7. Avoid asking the same model to narrate a review and then rewrite the entire codebase.
8. Cache stable prompts or use provider batch/caching features only when supported and cost-effective.
9. Cap tool calls, agent steps, retries, and output length per stage.
10. Escalate only high-risk or complex decisions to more capable/expensive models when a measured quality gain justifies it.

## Suggested usage log schema

JSON Lines, one record per API operation:

```json
{"timestamp":"2026-12-04T10:00:00+05:30","provider":"provider","model":"model","stage":"architecture","task":"schema-review","input_tokens":12000,"output_tokens":1500,"cached_input_tokens":3000,"tool_calls":2,"input_usd_per_million":0.5,"cached_input_usd_per_million":0.05,"output_usd_per_million":2.0,"currency":"USD"}
```

Do not store API keys, prompts containing private information, or raw customer data in this log.
