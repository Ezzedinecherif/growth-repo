# data — stable filenames, protected files

Datasets that scripts read and write. Two rules:

1. **Stable filenames.** Pipelines and humans must always know where outputs live. Rename
   a file here and you silently break every script that reads it.
2. **Never delete without explicit approval.** Treat files here like production data,
   because they are. (This rule is also in `AGENTS.md` — agents follow it.)

Formats: prefer JSONL or CSV with a header row. Every dataset gets a one-line description
in this README when added:

| File | What it is | Written by |
|---|---|---|
| `example-output.jsonl` | Example output of the pipeline template | `pipeline-template.py` |
