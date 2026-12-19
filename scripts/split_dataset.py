#!/usr/bin/env python3
"""Create deterministic, source-grouped train/validation/test splits."""
import argparse
import random
from collections import defaultdict
from pathlib import Path

from common import read_jsonl, write_jsonl


def assign_groups(groups, ratios, seed):
    rng = random.Random(seed)
    items = list(groups.items())
    rng.shuffle(items)
    # Largest groups first; randomization above gives deterministic tie-breaking.
    items.sort(key=lambda item: len(item[1]), reverse=True)
    names = ("train", "validation", "test")
    targets = {name: ratios[i] for i, name in enumerate(names)}
    assigned = {name: [] for name in names}
    counts = {name: 0 for name in names}
    total = sum(len(rows) for _, rows in items)

    # Seed each split with a different source group so no split is silently empty.
    for name, (source_id, rows) in zip(names, items):
        assigned[name].extend(rows)
        counts[name] += len(rows)

    for source_id, rows in items[3:]:
        # Place the whole source group into the split furthest below its target.
        name = max(names, key=lambda key: (targets[key] * total - counts[key]) / max(targets[key], 1e-9))
        assigned[name].extend(rows)
        counts[name] += len(rows)
    return assigned


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--train", type=float, default=0.8)
    parser.add_argument("--validation", type=float, default=0.1)
    args = parser.parse_args()

    if not 0 < args.train < 1 or not 0 < args.validation < 1 or args.train + args.validation >= 1:
        parser.error("train and validation must be > 0 and their sum must be < 1")

    groups = defaultdict(list)
    for row in read_jsonl(args.input):
        if row.get("verification_status") == "human_reviewed" and row.get("license"):
            source_id = row.get("source_id")
            if not source_id:
                raise SystemExit("Cannot split a release record without source_id.")
            groups[source_id].append(row)

    if len(groups) < 3:
        raise SystemExit(
            f"Need at least 3 independent source groups for three-way splits; found {len(groups)}."
        )

    ratios = (args.train, args.validation, 1 - args.train - args.validation)
    result = assign_groups(groups, ratios, args.seed)
    for name, rows in result.items():
        write_jsonl(Path("splits") / f"{name}.jsonl", rows)

    total = sum(map(len, result.values()))
    print(
        f"Eligible={total}; train={len(result['train'])}; "
        f"validation={len(result['validation'])}; test={len(result['test'])}; "
        f"sources={len(groups)}"
    )


if __name__ == "__main__":
    main()
