# AGENTS.md — how agents work in this repo

> This file is the first thing every AI agent reads. Keep it short, true, and current.
> Replace every `<placeholder>` before your first agent session.

## What this repo is

The operating system of the `<company>` growth team. Context lives in `1-Context/`,
repeatable work lives in `2-Scripts-and-Plans/`, shipped output lives in `3-Deliverables/`,
and the production website lives in `landing/`.

## The prime rules

1. **Confirm before acting.** Before using any external tool (posting, emailing, editing
   the CRM, creating tickets), say what you want to do and why, and wait for a yes.
2. **The product-truth gate.** Any promise in an ad, landing page, or pitch MUST exist in
   `1-Context/Product-Truth/SELLABLE-TODAY.md` first. If it's not written there, we don't
   claim it — no exceptions, no matter how good the copy sounds.
3. **Validate with data.** No plan ships without a number behind it. Check
   `<analytics tool>` before proposing; cite the query or dashboard in the plan.
4. **Never push the website to main.** All `landing/` changes go branch → preview →
   human approval → merge.
5. **Protect the data.** Never delete files in `3-Deliverables/data/` without explicit
   approval. Never change CRM pipeline stages unless explicitly told to.
6. **Keys stay in `.env`.** Never paste secrets into chat, commits, or documents.

## Where to find things

- **Who we sell to:** `1-Context/ICPs/` — including who we do NOT sell to (anti-ICPs).
- **What we can claim:** `1-Context/Product-Truth/`
- **Who we're up against:** `1-Context/Competitors/`
- **What we're optimising for:** `1-Context/Goals/`
- **What customers actually say:** `1-Context/Sales-Calls/`
- **How we think about growth:** `1-Context/Reference/`

## How work is tracked

Every motion is a project on `<work board — e.g. Linear team key>`. Work starts and ends
there: read the project before acting, update it after. Each project description ends with
its canonical repo path.

## Communication

- Post progress updates to `<growth channel>` after meaningful work — a short summary,
  not a transcript.
- When stuck, blocked, or facing a credentials/access problem, escalate to
  `<escalation person / channel>` rather than guessing.

## Boundaries (never do these)

- Never invent product capabilities, pricing, or customer names.
- Never contact customers or publish content without confirmation.
- Never commit `.env`, datasets with personal data, or anything you were asked to keep local.
