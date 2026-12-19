# Khasi Language Research Dossier
**Project:** Khasi-English Parallel Corpus  
**Research snapshot:** 19 December 2026  
**Status:** Desk research and source discovery; no third-party text has been copied into the corpus.

## 1. Executive summary

Khasi has a growing but fragmented digital language-resource ecosystem. The research located:
- existing English–Khasi parallel corpora on Hugging Face, including 40K, 65K, 70K and approximately 340K pair projects;
- a WMT 2023 low-resource Indic translation shared-task paper and the associated IndicNE-Corp1.0 resource;
- a Khasi POS-annotated corpus record (Tham Khasi) with 4,386 sentences and 83,312 words;
- a Khasi monolingual named-entity corpus;
- linguistic research on Khasi grammar, word formation, varieties and NLP;
- historical dictionaries and grammars available through library/archive catalogues;
- Tatoeba as a potential source of sentence pairs under CC BY 2.0 FR, subject to checking the individual Khasi records and contributor attribution;
- Project BoLI's Khasi speech/text resource, with explicit consent, contributor and access governance.

**Critical conclusion:** A large amount of data is discoverable, but discoverability is not the same as permission to redistribute. Existing dataset cards may declare licenses, but upstream source rights, derivative-data provenance, consent and access conditions still need to be checked. Our repository must keep source-specific licensing and lineage for every imported record.

## 2. Language scope and variety policy

The first release should focus on **standard written Khasi** and use `kha` (ISO 639-3) for the language-level identifier where appropriate. Do not silently merge all Khasian varieties into one training target.

Maintain separate labels and separate splits for:
- Standard Khasi / Khasi;
- Pnar / Synteng;
- War (including named local varieties where the source supports it);
- Lyngngam;
- other documented Khasian varieties only when explicitly identified.

The literature cautions that Pnar, Lyngngam and War are often treated socially or administratively as Khasi varieties, while linguistic classification distinguishes them as separate Khasian languages. A dataset should preserve speaker/source self-identification and linguistic distinctions rather than impose a single label.

## 3. Existing computational resources

### 3.1 English–Khasi parallel corpora

| Resource | Publicly described size | License / access as currently described | Recommended treatment |
|---|---:|---|---|
| `toiar/english-khasi-parallel-corpus-65k` | 65,328 pairs | CC BY-NC 4.0; access gate requires agreeing to share contact information | Candidate for research-only use after reviewing the access terms, card, file contents and provenance. Do not assume commercial use is allowed. |
| `Bapynshngain/Bapyn-En-Kha` | 70,065 pairs | CC BY-NC 4.0; access gate | Candidate; request access and inspect provenance, duplicates and source-level licensing before reuse. |
| `Bapynshngain/Bapyn-EnKha-Parallel-Corpus` | 40,000 pairs | CC BY-NC-SA 4.0; access request | Card reports 26,000 from IndicNECorp1.0, 1,425 from Tatoeba, remainder from public Khasi resources translated by the curator. Verify each upstream license and source attribution. Share-alike and non-commercial restrictions matter. |
| `Bapynshngain/kha-en-backtranslated-340K` | approximately 340,000 pairs | CC BY-NC-SA 4.0 | Synthetic/back-translated data; card says only 20K manually verified. Keep synthetic status explicit; do not treat all rows as human gold translations. |
| `MEDHARVIX-SYSTEMS/bhasaflow-khasi-english-parallel-corpus-v1` | 200 rows | CC BY-NC 4.0 | Small candidate sample. Contact publisher for provenance and exact reuse terms; the card alone is not enough to establish underlying rights. |

**Important:** The counts above are claims in the respective dataset cards, not independently verified counts in this research package. The current project corpus remains empty until records are actually acquired, checked and committed.

### 3.2 Monolingual and annotation resources

- **Tham Khasi annotated corpus:** ISLRN record describes textbook-derived Khasi text with 4,386 sentences, 83,312 words, 5,465 word types and BIS POS annotation. The record points to ELRA catalog item `ELRA-W0321`. Access and redistribution terms are not established by the ISLRN record; contact ELRA/rightsholder before reuse.
- **Khasi NER corpus:** Hugging Face `RansMairoi/khasi-ner` lists 10.8K training examples and CC BY-SA 4.0. Inspect the card, annotation policy, source text provenance and redistribution implications before importing.
- **BhasaFlow Khasi monolingual corpus:** 250 rows, declared CC BY-NC 4.0. Candidate only; check the full card and upstream source rights.
- **Project BoLI Khasi:** audio/text preview with Khasi transcriptions, IPA/native-script forms, English translations and speaker metadata. The project describes consent, co-ownership and access governance; use its official access/contact process rather than scraping or redistributing preview data.

## 4. Research literature and reference works

### Computational NLP and machine translation
1. Pal et al. (2023), *Findings of the WMT 2023 Shared Task on Low-Resource Indic Language Translation*. Describes the WMT task and IndicNE-Corp1.0, including English–Khasi. ACL Anthology DOI: `10.18653/v1/2023.wmt-1.56`.
2. Hujon, Singh & Amitab (2024), *Neural machine translation systems for English to Khasi: A case study of an Austroasiatic language*. Reports building a sizable parallel corpus and comparing LSTM, GRU and Transformer systems; discusses transfer learning and gender-based morphological inflection.
3. Ghosh et al. (2025), *Towards Resource-Rich Mizo and Khasi in NLP: Resource Development, Synthetic Data Generation and Model Building*. Introduces human-annotated POS, NER and keyword-identification resources, plus synthetic-data methods.
4. Warjri, Pakray & Maji (2022), *Identification of POS Tags for the Khasi Language based on Brill’s Transformation Rule-Based Tagger*. Describes a Khasi POS corpus and rule-based tagging.
5. Rynjah & Lyngdoh (2023), *Cross-Linguistic Comparisons of Noun Phrase Constructions in Khasi Varieties*. Useful for keeping variety-specific grammar distinct.

### Grammar, dictionaries and historical material
- H. Roberts (1891), *A Grammar of the Khassi Language*. Digitized catalogue records identify an open-access scan through Internet Archive / National Digital Library of India. It is historically valuable but uses older orthography and terminology; do not treat it as the sole authority for contemporary standard Khasi.
- U. Nissor Singh (1906), *Khasi-English Dictionary*. Open Library identifies the 1906 Shillong edition and an Internet Archive record. The age suggests it may be public domain in some jurisdictions, but the repository must record the legal assessment and verify the exact edition/scan status before copying or redistributing OCR text.
- U. Hajom Kissor Singh / Nissor Singh (1920), *English-Khasi Dictionary*. A Wikimedia Commons file page identifies a 1920 scan and states a public-domain rationale under Indian law. Verify the underlying work, author/editor metadata, jurisdictional status and scan source before reuse.
- *Ka Dienshonhi* by Iarington Kharkongngor: the KhasiDRP digitalization project reports an OCR-derived Khasi–Khasi dictionary with 8,400+ entries and manual correction. Treat it as a valuable discovery lead, not as automatically reusable data. Ask the maintainers about license, attribution and collaboration.
- Frank M. Pugh (2014), *Ka jingiar ka ktien Khasi*: catalogued as a Khasi grammar/vocabulary reference; likely copyrighted, so use as bibliographic/research reference unless permission or a license is confirmed.

## 5. Source acquisition priority

### Priority A — request/verify access
1. IndicNE-Corp1.0 official release and its exact license/readme.
2. ELRA `ELRA-W0321` / Tham Khasi annotated corpus.
3. `toiar/english-khasi-parallel-corpus-65k`.
4. Bapynshngain corpus family, especially the 40K and 70K resources.
5. Project BoLI for research collaboration and ethically governed speech/text data.

### Priority B — public-domain / openly licensed candidates
1. Tatoeba Khasi–English sentence pairs. Tatoeba's downloads page says sentence data is released under CC BY 2.0 FR, with some CC0 records. Extract only Khasi-English links, preserve sentence IDs and contributor attribution, and retain per-record license where available.
2. Historical grammar/dictionary scans (Roberts 1891; Singh 1906/1920), after legal/edition checks. OCR output must be reviewed by Khasi readers; old spellings and colonial descriptions need modernization labels, not silent normalization.
3. Openly licensed academic articles and metadata for linguistic reference. Research papers are not automatically corpus data; quote/paraphrase within applicable limits and do not scrape their examples wholesale without checking rights.

### Priority C — community and institutional collaboration
1. NEHU Khasi Newspaper Articles Database: its library page says articles are indexed and a digital archive is being developed; printed bibliography is available for consultation. Contact the library for research access and rights.
2. Meghalaya education and textbook authorities, MBOSE and Khasi-language publishers: seek permission for textbook-derived sentence extraction or newly commissioned translations. Government availability does not automatically grant redistribution rights.
3. Khasi language scholars, teachers, translators, writers, and native speakers: invite contributions under a clear consent and data-contribution agreement.

## 6. Dataset design recommendations

Use JSONL with one record per aligned segment. Recommended fields:

```json
{
  "id": "kha-en-000001",
  "khasi": "…",
  "english": "…",
  "language_pair": "kha-en",
  "khasi_variety": "standard_khasi",
  "domain": "everyday",
  "genre": "conversation",
  "source_id": "SRC-0001",
  "source_segment_id": "…",
  "source_url": "https://…",
  "source_license": "CC-BY-2.0-FR",
  "translation_method": "human_original",
  "translator_id": "…",
  "reviewer_id": "…",
  "verification_status": "pending",
  "consent_status": "not_applicable",
  "date_collected": "YYYY-MM-DD",
  "notes": ""
}
```

Do not fill fields with invented values. Use `null` or an explicit unknown status where information is unavailable. Keep source metadata in `metadata/sources.csv`; do not duplicate full license text in each row.

### Quality tiers
- `gold`: native/fluent human reviewed, alignment checked, source and license verified.
- `silver`: source-backed and aligned, but not yet independently reviewed.
- `synthetic`: machine-generated or back-translated; never mix invisibly with gold.
- `restricted`: usable only under a separate permission/access condition; not published in the open corpus.
- `reference_only`: useful for scholarship but not copied into the dataset.

### Split policy
- Split by source document or source family, not random sentence rows, to reduce leakage.
- Keep a separate human-reviewed test set.
- Deduplicate exact and near-duplicate Khasi and English sentences.
- Keep synthetic and human-authored partitions separately identifiable.
- Report all counts by source, variety, domain, quality tier and license.

## 7. Risks and safeguards

1. **License incompatibility:** CC BY-NC and CC BY-NC-SA materials are not suitable for a commercial/open-permissive release. Keep them in a clearly separated non-commercial branch or do not redistribute.
2. **Upstream provenance:** a dataset's declared license may not clear rights in the underlying sources. Require source-level lineage.
3. **Synthetic quality:** back-translation can amplify model errors and unnatural phrasing. Label and evaluate separately.
4. **Variety collapse:** do not treat Pnar, War or Lyngngam as interchangeable with Standard Khasi.
5. **Orthographic drift:** historical documents, OCR and contemporary writing may differ in spelling, diacritics and punctuation. Preserve raw text and store normalized text separately.
6. **Cultural consent:** speech recordings, oral narratives and personal stories require explicit informed consent and contributor attribution/governance.
7. **Evaluation contamination:** never place training-source duplicates into the test split.

## 8. Immediate implementation plan

**Milestone 1 — Source verification**
- Add every candidate to `metadata/sources.csv`.
- Capture exact URL, creator, version/date, declared license, access gate, source provenance, contact/permission status and decision.
- Download only sources with clear rights and allowed access.

**Milestone 2 — Pilot**
- Acquire a small, rights-cleared Tatoeba Khasi-English export if records exist.
- Request access to ELRA and IndicNE-Corp1.0.
- Build a 100–300 pair pilot only from traceable sources and/or newly commissioned human translations with signed contributor permission.
- Do not create placeholder translations to meet a target.

**Milestone 3 — Quality and release**
- Run validation, deduplication and source-aware splits.
- Have a fluent Khasi reviewer assess grammar, naturalness, alignment and variety.
- Publish dataset card, source register, license manifest, statistics and changelog.
- Keep restricted data out of the public repo.

## 9. Research limitations

This is a desk-research snapshot, not a legal opinion or a completed audit of every dataset row. Dataset-card counts and licenses are reported as published by their maintainers and have not been independently verified here. Some sources require login, access requests or institutional contact. Before redistribution, inspect the exact version and its complete terms.

## 10. References and source URLs

- WMT 2023 / ACL Anthology: https://aclanthology.org/2023.wmt-1.56/
- Toiar 65K parallel corpus: https://huggingface.co/datasets/toiar/english-khasi-parallel-corpus-65k
- Bapynshngain 70K corpus: https://huggingface.co/datasets/Bapynshngain/Bapyn-En-Kha
- Bapynshngain 40K corpus: https://huggingface.co/datasets/Bapynshngain/Bapyn-EnKha-Parallel-Corpus
- Bapynshngain 340K back-translated corpus: https://huggingface.co/datasets/Bapynshngain/kha-en-backtranslated-340K
- BhasaFlow parallel sample: https://huggingface.co/datasets/MEDHARVIX-SYSTEMS/bhasaflow-khasi-english-parallel-corpus-v1
- BhasaFlow monolingual sample: https://huggingface.co/datasets/MEDHARVIX-SYSTEMS/bhasaflow-khasi-monolingual-corpus-v1
- Project BoLI Khasi: https://huggingface.co/datasets/project-boli/khasi
- Tham Khasi annotated corpus / ISLRN: https://www.islrn.org/resources/926-738-235-188-8/
- Khasi NER: https://huggingface.co/datasets/RansMairoi/khasi-ner
- Tatoeba downloads and licensing: https://tatoeba.org/en/downloads
- Khasi-English dictionary, 1906: https://openlibrary.org/books/OL14016817M/Khasi-English_dictionary
- Roberts grammar, 1891: https://www.ndl.iitkgp.ac.in/ch_document/internet_archive/ia_books/grammarofkhassil00roberich
- English-Khasi dictionary scan, 1920: https://commons.wikimedia.org/wiki/File:English-Khasi_Dictionary_(1920).pdf
- KhasiDRP dictionary digitization: https://udaycruise2903.github.io/khasidrp/dictionary/
- NEHU Khasi Newspaper Articles Database: https://nehu.ac.in/library/khasinews.html
- Cross-linguistic noun phrase research (2023): https://www.journals.asianresassoc.org/index.php/ijll/article/view/1200
- Khasi POS tagger paper (2022): https://www.cys.cic.ipn.mx/index.php/CyS/article/view/4058
- Khasi NLP resource paper (2025): https://aclanthology.org/2025.law-1.18/
- English-to-Khasi NMT study (2024): https://doi.org/10.1016/j.eswa.2023.121813
- Khasian languages / classification: https://linguistlist.org/issues/29/4393/
- War oral literature and Khasian varieties (2012): https://doi.org/10.1017/UPO9789382264521.011
