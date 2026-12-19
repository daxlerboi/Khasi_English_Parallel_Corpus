# Data Acquisition and Rights Checklist

For every candidate source, before importing any text:

1. Save the exact source URL, repository/version/commit, retrieval date and publisher/creator.
2. Read the full license and access terms, not only the search result or a badge.
3. Determine whether the license applies to all contents and whether upstream texts have separate rights.
4. Record whether redistribution, modification, commercial use and sublicensing are allowed.
5. Record attribution requirements and any share-alike obligations.
6. For gated datasets, accept only after reviewing what personal information/access terms are required.
7. For oral/audio/speaker data, verify informed consent, intended use, contributor recognition and withdrawal policy.
8. Preserve raw source text separately from normalized/cleaned text.
9. Preserve sentence IDs and contributor attribution where required.
10. Mark synthetic, machine-translated, back-translated, OCR-derived and human-reviewed data explicitly.
11. Exclude any source with unclear rights from the public release until permission is obtained.
12. Keep a source-level and record-level audit trail.

## Import decision values
- `approved_open`
- `approved_noncommercial`
- `approved_restricted`
- `permission_pending`
- `reference_only`
- `rejected`

## Do not
- infer permission from public accessibility;
- remove attribution or contributor metadata;
- mix restricted and open records into one downloadable file;
- describe machine-generated translations as human translations;
- call OCR text verified before human proofreading;
- use a test set for training or tuning.
