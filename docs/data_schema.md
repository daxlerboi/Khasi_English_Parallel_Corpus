# Data schema

The canonical record format is UTF-8 JSON Lines: one JSON object per aligned sentence pair. The complete required field list and semantics are in the repository README and validation code.

Example below is a **schema illustration only**, not a corpus record. Do not copy it into release data or count it as an observation.

```json
{
  "id": "KHEN_000001",
  "khasi": "Khasi sentence supplied by a contributor",
  "english": "Its reviewed English translation",
  "domain": "conversation",
  "variety": "standard_khasi",
  "source_id": "SRC_0001",
  "source_type": "original_contribution",
  "translator_id": null,
  "reviewer_id": null,
  "translation_method": "human",
  "verification_status": "pending",
  "license": null,
  "notes": ""
}
```

The source ID must exist in `metadata/sources.csv`. The contributor and reviewer identifiers must refer to consented records in `metadata/contributors.csv`, where applicable. A pending record is not eligible for a release candidate.

## Controlled values

Domains: `conversation`, `greetings`, `family`, `education`, `culture`, `geography`, `nature`, `agriculture`, `health`, `technology`, `government`, `history`, `news`, `grammar`, `general`.

Varieties: `standard_khasi`, `pnar`, `war`, `lyngngam`, `other`. Use the exact variety label and never treat the related varieties as interchangeable.

Verification status: `pending`, `ai_assisted`, `human_reviewed`, `rejected`.
