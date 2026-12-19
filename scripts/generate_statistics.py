#!/usr/bin/env python3
"""Generate stage-aware counts without treating candidates as released data."""
import json
from collections import Counter

from common import ROOT, read_jsonl


def load(path):
    return read_jsonl(path) if path.exists() else []


def main():
    processed = load(ROOT / "data/processed/corpus.jsonl")
    reviewed = load(ROOT / "data/reviewed/corpus.jsonl")
    candidate = load(ROOT / "data/processed/release_candidate.jsonl")
    status_counts = Counter(row.get("verification_status", "unknown") for row in processed)
    reviewed_status_counts = Counter(row.get("verification_status", "unknown") for row in reviewed)

    out = {
        "dataset_name": "Khasi-English Parallel Corpus",
        "version": "0.1.0",
        "status": "infrastructure_only" if not processed and not reviewed else "data_in_development",
        "processed_pairs": len(processed),
        "reviewed_stage_pairs": len(reviewed),
        "release_candidate_pairs": len(candidate),
        "human_reviewed_in_processed": status_counts["human_reviewed"],
        "human_reviewed_in_reviewed_stage": reviewed_status_counts["human_reviewed"],
        "ai_assisted_in_processed": status_counts["ai_assisted"],
        "pending_in_processed": status_counts["pending"],
        "rejected_in_processed": status_counts["rejected"],
        "varieties_in_processed": dict(Counter(row.get("variety", "unknown") for row in processed)),
        "domains_in_processed": dict(Counter(row.get("domain", "unknown") for row in processed)),
        "source_groups_in_release_candidate": len({row.get("source_id") for row in candidate if row.get("source_id")}),
        "generated_by": "scripts/generate_statistics.py",
        "note": "Release candidate counts are not published-example counts; publication requires a reviewed release.",
    }
    target = ROOT / "metadata/dataset_statistics.json"
    target.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
