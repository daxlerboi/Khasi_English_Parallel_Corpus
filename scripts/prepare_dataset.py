#!/usr/bin/env python3
"""Prepare only human-reviewed records from explicitly rights-approved sources."""
import argparse
import sys

from common import load_approved_source_ids, write_jsonl
from validate import validate


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/reviewed/corpus.jsonl")
    parser.add_argument("--output", default="data/processed/release_candidate.jsonl")
    args = parser.parse_args()

    rows, errors, warnings = validate(args.input, True)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        raise SystemExit(1)

    approved_sources = load_approved_source_ids()
    eligible = [
        row for row in rows
        if row.get("verification_status") == "human_reviewed"
        and row.get("reviewer_id")
        and row.get("license")
        and row.get("source_id") in approved_sources
    ]
    write_jsonl(args.output, eligible)
    print(
        f"Release candidate: {len(eligible)} records; "
        f"excluded {len(rows) - len(eligible)} pending, unreviewed, or rights-unapproved records."
    )
    if warnings:
        print("\n".join(warnings))


if __name__ == "__main__":
    main()
