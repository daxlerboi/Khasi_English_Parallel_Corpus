#!/usr/bin/env python3
"""Structural validation only; does not certify linguistic translation quality."""
import argparse,json,sys
from pathlib import Path
from collections import Counter
from common import DOMAINS,ID_RE,REQUIRED,ROOT,STATUSES,VARIETIES,load_source_ids,norm,read_jsonl

def validate(path,require_source=True):
    rows=read_jsonl(path); errors=[]; warnings=[]; ids=set(); pairs=Counter(); sources=load_source_ids()
    for i,r in enumerate(rows,1):
        p=f"record {i}"; missing=REQUIRED-set(r)
        if missing: errors.append(f"{p}: missing fields {sorted(missing)}")
        rid=r.get("id","")
        if not isinstance(rid,str) or not ID_RE.fullmatch(rid): errors.append(f"{p}: invalid ID {rid!r}")
        elif rid in ids: errors.append(f"{p}: duplicate ID {rid}")
        ids.add(rid)
        for field in ("khasi","english"):
            v=r.get(field)
            if not isinstance(v,str) or not norm(v): errors.append(f"{p}: {field} must be non-empty")
            elif v!=norm(v): warnings.append(f"{p}: {field} needs NFC/trim normalization")
        if r.get("domain") not in DOMAINS: errors.append(f"{p}: invalid domain")
        if r.get("variety") not in VARIETIES: errors.append(f"{p}: invalid variety")
        if r.get("verification_status") not in STATUSES: errors.append(f"{p}: invalid verification_status")
        if r.get("verification_status")=="human_reviewed" and not r.get("reviewer_id"): errors.append(f"{p}: human_reviewed requires reviewer_id")
        sid=r.get("source_id")
        if require_source and (not sid or sid not in sources): errors.append(f"{p}: source_id {sid!r} is not registered")
        if r.get("license") and not sid: errors.append(f"{p}: license without source_id")
        pairs[(norm(str(r.get("khasi",""))).casefold(),norm(str(r.get("english",""))).casefold())]+=1
    for pair,count in pairs.items():
        if count>1: warnings.append(f"duplicate aligned pair appears {count} times: {pair!r}")
    return rows,errors,warnings

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",default=str(ROOT/"data/processed/corpus.jsonl")); ap.add_argument("--allow-unregistered-sources",action="store_true"); ap.add_argument("--report",default=str(ROOT/"metadata/quality_report.json")); a=ap.parse_args()
    rows,errors,warnings=validate(a.input,not a.allow_unregistered_sources)
    report={"status":"failed" if errors else ("passed_with_warnings" if warnings else "passed"),"records_checked":len(rows),"errors":errors,"warnings":warnings}
    Path(a.report).parent.mkdir(parents=True,exist_ok=True); Path(a.report).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2)); return 1 if errors else 0
if __name__=="__main__": sys.exit(main())
