---
language:
  - kha
  - en
license: other
task_categories:
  - translation
pretty_name: Khasi–English Parallel Corpus
configs:
  - config_name: tatoeba_candidates
    data_files:
      - split: candidates
        path: data/processed/tatoeba_candidates.jsonl
---

# Khasi–English Parallel Corpus

A provenance-first Khasi–English parallel data resource for machine translation research, low-resource NLP, language technology and language preservation.

**Creator and maintainer:** Iakitbok Nongrum (daxler boi).

## Current release status

**Candidate release — not human-verified.**

This repository now contains **2,481 Tatoeba-linked Khasi–English candidate sentence pairs** in:

data/processed/tatoeba_candidates.jsonl

These pairs are genuine records joined through Tatoeba translation-link IDs. They are not AI-generated. All records remain marked pending; no pair is represented as independently human-reviewed by this project.

## Dataset snapshot

| Measure | Count |
|---|---:|
| Candidate Khasi–English pairs written | 2,481 |
| Tatoeba translation links processed | 2,490 |
| Distinct linked Khasi sentence IDs matched | 2,435 |
| Distinct linked English sentence IDs matched | 1,679 |
| Links with missing Khasi sentence records | 0 |
| Links with missing English sentence records | 9 |
| Exact duplicate text pairs skipped by importer | 0 |
| Human-reviewed records in this project | 0 |

The counts describe the import run, not translation accuracy or linguistic quality. A single sentence can participate in more than one translation link.

## Files and loading

The candidate file is JSON Lines (one UTF-8 JSON object per line).

Python loading example:

    from datasets import load_dataset

    dataset = load_dataset(
        "json",
        data_files={"candidates": "data/processed/tatoeba_candidates.jsonl"},
        split="candidates",
    )
    print(dataset[0])

Each record includes a stable corpus ID, Khasi and English text, Tatoeba sentence IDs and URLs, original contributor usernames for both sides, source ID, source type, translation method, pending verification status and provenance notes.

The translator_id and reviewer_id fields are not used to claim that Tatoeba contributors joined this project. Contributor usernames are preserved in separate attribution fields.

## Source and attribution

The current candidate set was assembled from Tatoeba's per-language sentence exports and Khasi–English translation links.

- Tatoeba: https://tatoeba.org/
- Downloads: https://tatoeba.org/en/downloads
- Terms of use: https://tatoeba.org/en/terms_of_use
- Attribution FAQ: https://en.wiki.tatoeba.org/articles/show/faq

Tatoeba's text exports are generally distributed under CC BY 2.0 FR, while some sentences may be available under CC0 1.0. The imported detailed exports used here do not establish a separately verified licence for every sentence. Therefore, source-level rights reconciliation remains pending. Individual usernames and sentence URLs are retained; do not assume this repository grants a single blanket licence over all records.

See docs/tatoeba_attribution_and_licensing.md and metadata/sources.csv.

## Quality and limitations

- Translation links indicate a community-provided relationship; they do not guarantee that the Khasi wording is natural, current, dialectally appropriate or semantically exact.
- No independent Khasi linguistic review has yet been completed.
- The initial importer labels variety as other rather than assuming all entries are standard Khasi.
- Nine English sentence IDs referenced by the link export were not found in the English detailed export and were excluded.
- The present candidate set comes from one source family. It must not be treated as an independent multi-source evaluation benchmark.
- No train/validation/test splits are published at this stage.

## Verification workflow

1. Resolve sentence-level rights and attribution.
2. Have fluent Khasi reviewers check spelling, grammar, naturalness and meaning.
3. Record reviewer identity only with consent and document review decisions.
4. Deduplicate and validate records.
5. Create source-aware evaluation splits only when enough independent sources and reviewed examples exist.

Until then, all Tatoeba records remain candidates, not approved training or benchmark data.

## Reproducibility

The initial pair-generation script is maintained in the companion repository:
https://github.com/daxlerboi/Khasi-Tatoeba-Data

The raw exports and research notes are maintained separately:
https://github.com/daxlerboi/Khasi-Tatoeba-Research

## Citation

Please cite the repository and identify Tatoeba as the upstream source. A versioned citation is provided in CITATION.cff.

## Licensing

Hugging Face metadata uses license: other because the candidate set has not yet completed sentence-level licence reconciliation. This is not a grant of a new blanket licence. See docs/tatoeba_attribution_and_licensing.md.
