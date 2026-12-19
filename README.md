---
language:
  - kha
  - en
license: other
task_categories:
  - translation
  - text-generation
pretty_name: Khasi-English Parallel Corpus
---

# Khasi-English Parallel Corpus

A provenance-first project to build a reusable Khasi–English parallel corpus for machine translation, low-resource NLP, linguistic research, and language preservation.

**Created and maintained by:** Iakitbok Nongrum (daxler boi).

**Current status: infrastructure initialized; no verified parallel sentence pairs have yet been deposited.** The repository intentionally does not contain fabricated examples or claim a dataset size that has not been collected.

## Project creator

**Iakitbok Nongrum**, known as **daxler boi**, is the creator of this project. The project is an independent effort focused on building carefully sourced Khasi–English language data for research, language technology, and preservation.

## Principles

- Accuracy and traceability take priority over corpus size.
- Standard written Khasi is the initial target variety.
- Pnar, War, Lyngngam and other varieties must be separately labelled and must not be silently mixed into standard Khasi.
- Original source material is retained separately from normalized or reviewed data.
- Public accessibility does not imply permission to redistribute.
- AI-assisted translations are never represented as human-verified.
- Dataset licensing is not assigned until the rights for every included source are established.

## Repository layout

- `data/raw/`: immutable source extracts or original submissions, subject to rights.
- `data/processed/`: normalized and aligned records.
- `data/reviewed/`: records that have completed the human review workflow.
- `data/samples/`: small, clearly labelled examples for schema/testing only.
- `splits/`: source-aware train, validation and test files.
- `metadata/`: source, contributor and quality metadata.
- `scripts/`: reproducible validation and preparation utilities.
- `docs/`: collection, annotation, rights and evaluation policies.

## Record schema

Each JSONL record is one aligned sentence pair. Required fields:

| Field | Meaning |
|---|---|
| id | Stable unique identifier, e.g. KHEN_000001 |
| khasi | Khasi sentence, preserved in Unicode |
| english | Aligned English translation |
| domain | Topic/domain label |
| variety | Language variety; initially standard_khasi |
| source_id | Identifier in metadata/sources.csv |
| source_type | Original contribution, licensed publication, etc. |
| translator_id | Contributor identifier, if known and consented |
| reviewer_id | Human reviewer identifier, if review occurred |
| translation_method | human, ai_assisted, or other documented method |
| verification_status | pending, ai_assisted, human_reviewed, rejected |
| license | Rights applicable to this record/source; blank if unresolved |
| notes | Context or review notes |

See [collection guidelines](docs/collection_guidelines.md), [annotation guidelines](docs/annotation_guidelines.md), and [data schema](docs/data_schema.md).

## Getting started

Requires Python 3.10+.

```bash
python -m pip install -r requirements.txt
python scripts/validate.py --input data/processed/corpus.jsonl
python -m unittest discover -s tests -v
```

The repository currently contains no corpus pairs, so validation of an empty corpus reports zero records. Add records only when provenance and reuse permissions are documented.

## Prepare a release candidate

After reviewed, rights-cleared records have been added to `data/reviewed/corpus.jsonl`, run:

```bash
python scripts/run_pipeline.py
```

The pipeline validates the reviewed records, selects only human-reviewed and rights-labelled pairs, creates source-separated train/validation/test splits, checks leakage, refreshes statistics, and writes a release manifest. At least three independent source IDs are required for three-way evaluation splits. See [release workflow](docs/release_workflow.md).

This command does not scrape, translate, invent data, or publish to Hugging Face. Publishing remains a separate, human-approved step.

## Hugging Face Datasets

After a reviewed release has been prepared, JSONL files can be loaded with:

```python
from datasets import load_dataset

dataset = load_dataset(
    "json",
    data_files="splits/train.jsonl",
    split="train",
)
```

Do not publish a dataset card claiming a distributable license until source-level rights have been reviewed. The `license: other` metadata above is deliberately non-permissive and does not grant reuse rights.

## Contribution workflow

1. Register the source in `metadata/sources.csv`.
2. Confirm the source's owner, URL, license/permission and permitted redistribution.
3. Assign a unique source ID.
4. Add sentence pairs to the appropriate raw/processed file.
5. Set verification status honestly; new entries should be `pending`.
6. Have a fluent Khasi reviewer assess spelling, grammar, naturalness and translation equivalence.
7. Run validation and duplicate detection.
8. Keep test data source-separated from training data.

Do not submit personal data or identifiable information without informed consent.

## Current corpus status

See [dataset statistics](metadata/dataset_statistics.json) and [quality report](metadata/quality_report.json). Counts are generated from repository data; they are not estimates. External candidate datasets are not imported unless their provenance and redistribution rights are verified.

## Citation

A formal citation will be added after a stable dataset release with documented contributors, source rights, version and release date. Until then, cite the repository as a project infrastructure repository, not as a completed corpus.

## License and rights

No blanket data license is granted by this repository at this stage. Individual sources may have different terms. See [source policy](docs/source_policy.md). Code and documentation licensing should be decided separately from the rights to corpus text.
