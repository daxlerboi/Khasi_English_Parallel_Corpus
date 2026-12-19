#!/usr/bin/env python3
"""Run the complete, rights-aware corpus release preparation pipeline.

This script never invents or translates data. It only prepares records already
present in data/reviewed/corpus.jsonl and marked human_reviewed with a license.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(label, command):
    print(f"\n== {label} ==", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="data/reviewed/corpus.jsonl")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--allow-small-source-count", action="store_true",
                        help="Allow fewer than three source groups (not recommended for research evaluation).")
    args = parser.parse_args()

    # Validate the reviewed source before producing any release artifacts.
    run("Validate reviewed corpus", [
        sys.executable, "scripts/validate.py", "--input", args.input
    ])

    # Prepare only human-reviewed, rights-labelled records.
    run("Prepare release candidate", [
        sys.executable, "scripts/prepare_dataset.py",
        "--input", args.input,
        "--output", "data/processed/release_candidate.jsonl",
    ])

    candidate = ROOT / "data/processed/release_candidate.jsonl"
    rows = [json.loads(line) for line in candidate.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not rows:
        raise SystemExit(
            "STOP: no eligible release records. Add genuinely human-reviewed records "
            "with registered sources and documented redistribution rights first."
        )

    source_ids = {row["source_id"] for row in rows}
    if len(source_ids) < 3 and not args.allow_small_source_count:
        raise SystemExit(
            f"STOP: release candidate has {len(rows)} eligible pairs from {len(source_ids)} "
            "source group(s). At least 3 independent source groups are required for "
            "train/validation/test separation. Use --allow-small-source-count only "
            "for a clearly labelled provisional release."
        )

    run("Create source-separated splits", [
        sys.executable, "scripts/split_dataset.py",
        "--input", str(candidate.relative_to(ROOT)),
        "--seed", str(args.seed),
    ])
    run("Check split leakage", [sys.executable, "scripts/check_split_leakage.py"])
    run("Refresh corpus statistics", [sys.executable, "scripts/generate_statistics.py"])

    manifest = {
        "dataset_name": "Khasi-English Parallel Corpus",
        "release_status": "provisional" if len(source_ids) < 3 else "candidate",
        "input": args.input,
        "eligible_pairs": len(rows),
        "source_groups": len(source_ids),
        "split_files": {
            name: f"splits/{name}.jsonl"
            for name in ("train", "validation", "test")
        },
        "split_counts": {
            name: sum(1 for line in (ROOT / "splits" / f"{name}.jsonl").read_text(encoding="utf-8").splitlines() if line.strip())
            for name in ("train", "validation", "test")
        },
        "seed": args.seed,
        "policy": "Only human_reviewed records with registered sources and non-empty rights labels are eligible.",
    }
    (ROOT / "metadata" / "release_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("\nPipeline completed. Review metadata/release_manifest.json before publishing.")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
