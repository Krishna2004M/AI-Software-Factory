# AI Software Factory — Codex Skill Pack

A repository-level Codex skill system for taking an application idea through research, product definition, architecture, design, implementation, independent quality review, and release preparation.

This package is deliberately **model-agnostic**. It can be used with Codex-supported models and tools. It does not train a model, create true senior engineers, guarantee product success, or make a project production-ready by assertion. It provides a disciplined workflow, reusable instructions, templates, scripts, and quality gates.

## What is included

```text
AGENTS.md
.agents/skills/
  ai-software-factory/       # master workflow, templates, references, scripts
  ai-market-validation/      # market and user research
  ai-product-specification/  # product discovery and PRD
  ai-solution-architecture/  # architecture, data, infrastructure
  ai-product-design/         # UX/UI and design review
  ai-frontend-engineering/   # frontend implementation
  ai-backend-engineering/    # APIs, database and security
  ai-quality-security/      # verification, QA and security
  ai-release-operations/    # release and deployment readiness
```

## Install into a Codex repository

1. Unzip this package at the root of your application repository, merging the `.agents/` directory if one already exists.
2. Keep the `AGENTS.md` guidance or merge the relevant rules into your existing `AGENTS.md` rather than overwriting project-specific instructions.
3. Open the repository in Codex. Repository skills are discovered from `.agents/skills/`.
4. Invoke the master skill explicitly:

   ```text
   $ai-software-factory
   ```

   Then provide the application idea and any constraints.

5. For a small task, invoke a specialist skill directly, for example `$ai-backend-engineering`.

Codex's skill format requires a `SKILL.md` with `name` and `description` frontmatter. Skills support optional scripts, references, and assets. Official guide: https://learn.chatgpt.com/docs/build-skills

## First test: image-storage application

After installation, ask Codex:

> Use `$ai-software-factory` to take this idea through the full gated workflow: a private image-storage application where users can upload, organise, search, view, download, and delete their images. Start with research and discovery. Do not deploy or create paid resources without asking me.

The default pilot assumes a web application. It does **not** assume unlimited free storage. It requires the agents to compare current object-storage providers, calculate storage/bandwidth costs, and recommend a feasible free tier.

## Run the included scripts

These scripts use Python's standard library and do not need third-party packages.

Create a project workspace:

```bash
python .agents/skills/ai-software-factory/scripts/init_project.py \
  --root projects/image-storage-app \
  --name "Image Storage App" \
  --description "Private image storage and organisation for individuals"
```

Check required deliverables for a phase:

```bash
python .agents/skills/ai-software-factory/scripts/validate_project.py \
  --root projects/image-storage-app --phase research
```

Record model usage (use the actual provider-reported token counts and prices):

```bash
python .agents/skills/ai-software-factory/scripts/record_usage.py log \
  --file projects/image-storage-app/08-operations/usage.jsonl \
  --provider provider-name --model model-name --task research \
  --input-tokens 12000 --output-tokens 2500 \
  --input-usd-per-million 0.50 --output-usd-per-million 2.00

python .agents/skills/ai-software-factory/scripts/record_usage.py report \
  --file projects/image-storage-app/08-operations/usage.jsonl --inr-per-usd 93
```

Check local developer tools:

```bash
python .agents/skills/ai-software-factory/scripts/check_environment.py
```

The scripts validate file presence and report usage; they do not certify the quality or security of a deliverable.

## Tool and integration prerequisites

The skills can instruct Codex to use tools, but a skill does not itself install, authenticate, or grant access to them. Configure and test the required integrations separately:

- Web research: a permitted search/browser tool with source citations and access date.
- Design: Penpot or Figma integration/MCP, if available and authorised. Without it, the agent must provide a design specification and local prototype, not claim that it created an editable Penpot/Figma file.
- Database: Supabase MCP or a controlled database CLI. Prefer a disposable development project.
- Code: Git and GitHub access as appropriate.
- Test: local Node/Python toolchain, Playwright, Pytest, and other project-selected test tools.
- Runtime: isolated development environment/container for generated code.

Never paste secrets into prompts, source code, generated reports, or Git. Use environment variables or a secret manager.

## Important operating model

- The master skill orchestrates a sequential, gated workflow.
- Specialist skills define each department's process.
- If actual subagent execution is available, use it for independent reviews; otherwise perform a clearly labelled separate review pass and do not claim it was performed by an independent model.
- Deterministic scripts, compilers, linters, tests, and security scanners provide stronger evidence than an agent's self-report.
- Market research and regulatory information must use current, attributable sources. If browsing is unavailable, mark the finding as unverified.
- High-impact actions (paid resources, production mutations, external messages, submissions, public release) require explicit user approval.
- “Ready for release” means the stated gates passed; it never means that all bugs or edge cases have been proven absent.
