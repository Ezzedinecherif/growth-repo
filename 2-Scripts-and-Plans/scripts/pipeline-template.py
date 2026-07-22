"""Pipeline template — the shape every growth script here follows.

WHAT IT DOES: <one sentence>
INPUTS:       <source(s) it reads>
OUTPUTS:      3-Deliverables/data/<stable-filename>
COST/RUN:     <approx API cost — write it down, future you will thank you>
RUN:          python 2-Scripts-and-Plans/scripts/<name>.py

Design rules (see folder README):
- idempotent: dedupe against existing output before writing
- incremental: persist each item as it completes, not one batch at the end
- keys from .env, never hardcoded
"""

import json
import os
import pathlib

OUTPUT = pathlib.Path("3-Deliverables/data/example-output.jsonl")


def load_existing_keys() -> set:
    """Idempotency: know what's already done before doing anything."""
    if not OUTPUT.exists():
        return set()
    return {json.loads(line)["id"] for line in OUTPUT.open()}


def fetch_items():
    """Replace with the real source: an API, a scraper, a CSV."""
    yield {"id": "example-1", "name": "Example"}


def process(item: dict) -> dict:
    """Replace with the real work: score, enrich, transform."""
    return {**item, "processed": True}


def main() -> None:
    api_key = os.environ.get("ENRICHMENT_API_KEY")  # from .env
    done = load_existing_keys()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT.open("a") as out:
        for item in fetch_items():
            if item["id"] in done:
                continue  # idempotent: skip what's already saved
            result = process(item)
            out.write(json.dumps(result) + "\n")  # incremental: save immediately
            out.flush()


if __name__ == "__main__":
    main()
