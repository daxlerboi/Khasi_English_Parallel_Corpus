"""Shared schema and I/O helpers for the Khasi-English corpus."""
import csv
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"pending", "ai_assisted", "human_reviewed", "rejected"}
VARIETIES = {"standard_khasi", "pnar", "war", "lyngngam", "other"}
DOMAINS = {
    "conversation", "greetings", "family", "education", "culture",
    "geography", "nature", "agriculture", "health", "technology",
    "government", "history", "news", "grammar", "general"
}
REQUIRED = {
    "id", "khasi", "english", "domain", "variety", "source_id",
    "source_type", "translator_id", "reviewer_id", "translation_method",
    "verification_status", "license", "notes"
}
ID_RE = re.compile(r"^KHEN_[0-9]{6,}$")


def read_jsonl(path):
    records = []
    with Path(path).open("r", encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"{path}:{line_no}: invalid JSON: {exc}") from exc
    return records


def write_jsonl(path, records):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")


def load_source_ids(path=None):
    path = path or ROOT / "metadata" / "sources.csv"
    if not Path(path).exists():
        return set()
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        return {row.get("source_id", "").strip() for row in csv.DictReader(handle) if row.get("source_id", "").strip()}


def load_approved_source_ids(path=None):
    """Only source rows explicitly marked approved_for_redistribution are eligible."""
    path = path or ROOT / "metadata" / "sources.csv"
    if not Path(path).exists():
        return set()
    with Path(path).open("r", encoding="utf-8-sig", newline="") as handle:
        return {
            row.get("source_id", "").strip()
            for row in csv.DictReader(handle)
            if row.get("source_id", "").strip()
            and row.get("rights_status", "").strip() == "approved_for_redistribution"
            and row.get("permission_evidence", "").strip()
            and row.get("license", "").strip()
        }


def norm(text):
    return unicodedata.normalize("NFC", text).strip()


def pair_key(record):
    return (norm(record.get("khasi", "")).casefold(), norm(record.get("english", "")).casefold())
