# 2-Scripts-and-Plans — how work gets done

The rule: **anything you'd do twice becomes a script with a README.** List building,
enrichment, competitor-ad scraping, creator discovery, export tooling — work that used to
be an agency retainer becomes a file you own and re-run.

## Conventions that keep pipelines agent-friendly

- **Idempotent.** Safe to re-run: dedupe against what already exists before writing.
- **Incremental.** Save each result as you go, not in one batch at the end — timeouts
  shouldn't cost you the run.
- **Documented.** Each script starts with a comment block: what it does, inputs, outputs,
  cost per run, how to run it.
- **Stable outputs.** Write to `3-Deliverables/data/` with stable filenames.
- **Keys from `.env`.** Never hardcode credentials.

See [`scripts/pipeline-template.py`](scripts/pipeline-template.py) for the skeleton.

Plans live here too: one markdown file per plan, linked from your work board.
