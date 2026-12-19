# Quality standards

## Minimum record requirements

- Unique non-empty ID.
- Non-empty Khasi and English text.
- Valid domain and variety labels.
- Valid source ID registered in sources.csv.
- Explicit source type, translation method and verification status.
- No fabricated contributor, reviewer, source or license information.

## Linguistic review

Human review should cover orthography, grammar, naturalness, meaning, context and variety. Automated scripts can check structure and duplication, not certify linguistic correctness.

## Duplicates and leakage

Exact normalized duplicate pairs should be investigated. Do not discard meaningful repeated phrases without considering context. Split data by source group so material from one source does not leak across train, validation and test.

## Release thresholds

Do not describe the corpus as research-ready solely because scripts pass. Report actual counts by status, variety, domain and source. A test split should contain only rights-cleared and reviewed records suitable for evaluation.

## Known limitations

At initialization there are zero corpus pairs. No translation quality, coverage or model performance claims can yet be made.
