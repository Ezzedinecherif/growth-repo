# The Growth Repo

**Your growth team is a git repo.**

This is the folder structure the CodeWords growth team runs on — one repository that holds
everything the department knows, does, and ships, built so **AI agents can do real work
inside it**. We shared it on LinkedIn; this is the promised template. Fork it, fill it in,
and run your growth team like engineers ship software.

> A software engineer has the system.
> A marketer has the story.
> A growth engineer has both.

## Why a repo?

Plain text in git is the only "stack" an AI agent can read end-to-end. No SaaS tab lets an
agent absorb your whole company in one pass — a repository does. That gives you four things
a normal marketing setup can't:

1. **Context compounds.** Every call note, competitor teardown and retro lands in a folder,
   forever. Nothing leaves when a person does.
2. **Playbooks become executable.** A playbook in a slide deck is a suggestion. A playbook
   in a repo is a file an agent reads and acts on.
3. **Onboarding takes seconds.** A new agent (or human) reads `AGENTS.md` and starts.
4. **Safety is code, not vibes.** Agent guardrails live in `.claude/skills/` — versioned,
   reviewable, always on.

## The structure

```
growth-repo/
├── AGENTS.md               # how agents behave here — write this first
├── .env                    # every key, local only, never committed
├── 1-Context/              # WHAT THE COMPANY KNOWS
│   ├── Product-Truth/      # what you're allowed to promise
│   ├── ICPs/               # who you sell to — and anti-ICPs
│   ├── Competitors/        # teardowns, ads, positioning
│   ├── Goals/              # targets the agents optimise for
│   ├── Sales-Calls/        # transcripts in, insight out
│   └── Reference/          # your playbook corpus
├── 2-Scripts-and-Plans/    # HOW WORK GETS DONE — pipelines + plans
├── 3-Deliverables/         # WHAT SHIPS — assets, data, channels
├── landing/                # your website, in the same repo
└── .claude/skills/         # GUARDRAILS AS CODE
    ├── confirm-before-acting
    ├── validate-with-analytics
    └── protect-the-website
```

The numbered folders are an assembly line: **what we know → how we work → what we ship.**
The directory listing *is* the process.

## Quickstart — the build order matters

1. **Write [`AGENTS.md`](AGENTS.md) before anything else.** It's the job description for
   every agent that ever joins: what you do, what agents must never touch, who to escalate to.
2. **Fill [`1-Context/Product-Truth/`](1-Context/Product-Truth/) before running one ad.**
   Agents can only promise what's written there. This single folder is the difference
   between scaling content and hallucinating claims.
3. **Connect your tools over MCP — in order.** Comms first (so agents can report), then
   your work board (so work is visible), then analytics (so plans get validated), then CRM.
   Hands come after context. See [`docs/mcp-setup.md`](docs/mcp-setup.md).
4. **Index the work: one board project per motion.** End every project description with
   its canonical repo path. The board maps the work; the repo holds it.
5. **Add the guardrail skills before giving agents write access.**
   [`confirm-before-acting`](.claude/skills/confirm-before-acting/SKILL.md) is the
   difference between a teammate and an incident.

Then start the loop: work in [Claude Code](https://claude.com/claude-code) (or any agent
that reads `AGENTS.md`), point it at this repo, and let context do the work.

## What goes where

| Folder | One rule |
|---|---|
| `1-Context/` | Every call, teardown and retro lands here — context compounds instead of evaporating. |
| `2-Scripts-and-Plans/` | Anything you'd do twice becomes a script with a README. |
| `3-Deliverables/` | Stable filenames — pipelines and humans always know where outputs live. |
| `landing/` | Ship through branch → preview → approval → merge. Never straight to main. |
| `.claude/skills/` | The culture, written down. Agents load these automatically. |

## Who made this

The growth team at [CodeWords](https://codewords.ai) — we run 3,000+ files of company
context, 16 tools connected over MCP, and agents that read everything before they act.
Questions, improvements, or war stories: open an issue or find us on LinkedIn.

*If building growth like this excites you more than making slide decks — we're hiring.*
