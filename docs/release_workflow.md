# Release preparation workflow

The repository separates collection, review, and publication. A record is not
publishable merely because it is syntactically valid.

## Eligibility

A release candidate includes only records that:
- pass the canonical JSONL schema checks;
- reference a registered source in `metadata/sources.csv`;
- are marked `human_reviewed`;
- have a non-empty rights/license value documenting redistribution permission.

Pending, AI-assisted-only, rejected, and rights-unresolved records are excluded.
Do not infer permission from public availability or a source's presence in the
research inventory.

## Run the pipeline

From the repository root:

```bash
python scripts/run_pipeline.py
```

Optional reproducible split seed:

```bash
python scripts/run_pipeline.py --seed 42
```

The pipeline validates reviewed data, prepares
`data/processed/release_candidate.jsonl`, creates source-grouped splits,
checks for source and exact-pair leakage, refreshes statistics, and writes
`metadata/release_manifest.json`.

At least three independent source IDs are required for train/validation/test
splits. Every record from one source stays in exactly one split. This may
produce proportions that differ from 80/10/10, especially with a small corpus;
source independence takes priority over exact split sizes.

## Before publishing

1. Inspect the source register and verify every license/permission claim.
2. Review the release candidate and all three split files.
3. Inspect the quality report, statistics, and release manifest.
4. Run the unit tests: `python -m unittest discover -s tests -v`.
5. Publish only after a human maintainer approves the release.

The pipeline does not download, scrape, translate, or fabricate corpus rows.
It does not publish to Hugging Face automatically.
