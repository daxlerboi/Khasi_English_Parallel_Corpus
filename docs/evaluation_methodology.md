# Evaluation methodology

## Current status

No evaluation corpus has been collected. Do not report BLEU, chrF, COMET or other scores until a rights-cleared, human-reviewed test set exists.

## Test set design

Create a held-out test set using source-aware grouping. Keep sentences, paraphrases and near-duplicates from the same source group in a single split. Avoid using test references in prompt examples or training data.

## Recommended reporting

Report:
- Number of sentence pairs and source documents.
- Variety and domain distribution.
- Human-review coverage.
- Translation direction.
- Tokenization/normalization policy.
- BLEU and chrF with implementation/version details.
- Human evaluation protocol, reviewer qualifications and inter-annotator agreement where available.
- Known limitations and confidence intervals where appropriate.

Automatic metrics are imperfect for low-resource languages. Include native-speaker assessment for adequacy, fluency and meaning preservation.
