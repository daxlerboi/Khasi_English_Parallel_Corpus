# Source rights approval

A license string alone is not proof that the project may redistribute a source.
Every source row in `metadata/sources.csv` has a `rights_status` field.

Allowed values:
- `pending_review`: provenance or permission is incomplete; not eligible.
- `approved_for_redistribution`: a maintainer has checked the source's underlying provenance and documented permission evidence for this project's intended release.
- `rejected`: redistribution is not permitted or the source is unsuitable.

The release-preparation script includes records only when their source is
explicitly `approved_for_redistribution`, has non-empty permission evidence and
license metadata, and the record itself is human-reviewed.

A dataset card's license declaration is not automatically proof that every
underlying text was licensed by its copyright holder. In particular, the
BhasaFlow candidate remains `pending_review`; do not import it into a public
release unless its underlying provenance and redistribution rights are verified.

For original contributor submissions, retain a consent reference and document
the exact license/permission granted. Do not store private contact details in
the public source register.
