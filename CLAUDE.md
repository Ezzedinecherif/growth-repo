# CLAUDE.md

Read [AGENTS.md](AGENTS.md) first — it is the rulebook for working in this repo.

Guardrail skills in `.claude/skills/` load automatically:

- `confirm-before-acting` — name the tool and wait for a yes before any external action
- `validate-with-analytics` — no plan ships without data behind it
- `protect-the-website` — `landing/` ships via branch → preview → approval → merge, never straight to main
