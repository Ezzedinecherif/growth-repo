# Wiring your tools — MCP setup order

MCP (Model Context Protocol) is what lets an AI agent actually work *inside* your tools
instead of just chatting about them. Most major tools now ship an official MCP server or
connector; check your agent's connector directory (e.g. Claude's) for each one.

**The order matters.** Hands come after context — connect in this sequence:

## 1. Comms first — so the agent can report

| Tool | What the agent does with it |
|---|---|
| Slack (or Teams) | Posts progress to the growth channel, escalates when stuck |

An agent that can't report its work invisibly drifts. Wire comms first and add the rule:
summarise after meaningful work.

## 2. Work OS — so work is visible

| Tool | What the agent does with it |
|---|---|
| Linear / Jira / Asana | Reads the project before acting, updates status after |
| Notion / Docs | Pulls call repos, win notes, internal docs |

Then adopt the pattern: **one board project per motion, and every project description ends
with its canonical repo path.** The board maps the work; the repo holds it.

## 3. Analytics — so plans get validated

| Tool | What the agent does with it |
|---|---|
| PostHog / Amplitude / GA | Checks funnels and conversion before proposing anything |
| Read-only prod DB (optional) | Answers questions with real SELECTs — read-only by contract |

Pair with the `validate-with-analytics` skill: no plan ships without a query behind it.

## 4. CRM + the rest — the hands

| Tool | What the agent does with it |
|---|---|
| Attio / HubSpot / Salesforce | Looks up and enriches contacts (writes only with confirmation) |
| Email + Calendar | Drafts outreach, books calls |
| Publishing tools | Drafts and schedules content |
| Design/video tools | Produces creative for review |

## The safety net

Before granting anything write-capable, make sure the guardrail skills are in place
(`.claude/skills/`): confirm-before-acting, validate-with-analytics, protect-the-website.
And keep every script credential in `.env` — never in chat, never committed.

## No MCP? No problem

For tools without an MCP server: browser-control and computer-use let the agent drive the
UI like a human, and a scheduler covers recurring runs. Treat those with the same
confirm-first rule.
