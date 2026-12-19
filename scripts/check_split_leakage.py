#!/usr/bin/env python3
"""Check that source IDs and exact sentence pairs do not cross dataset splits."""
import argparse
from common import pair_key, read_jsonl

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--train",default="splits/train.jsonl")
    p.add_argument("--validation",default="splits/validation.jsonl")
    p.add_argument("--test",default="splits/test.jsonl")
    a=p.parse_args()
    files={"train":a.train,"validation":a.validation,"test":a.test}
    source_sets={}; pair_sets={}
    for name,path in files.items():
        rows=read_jsonl(path)
        source_sets[name]={r.get("source_id") for r in rows if r.get("source_id")}
        pair_sets[name]={pair_key(r) for r in rows}
    errors=[]
    names=list(files)
    for i,left in enumerate(names):
        for right in names[i+1:]:
            overlap=source_sets[left]&source_sets[right]
            if overlap: errors.append(f"source leakage {left}/{right}: {sorted(overlap)}")
            pairs=pair_sets[left]&pair_sets[right]
            if pairs: errors.append(f"exact pair leakage {left}/{right}: {len(pairs)} pairs")
    if errors:
        print("\n".join(errors)); raise SystemExit(1)
    print("No source-ID or exact aligned-pair leakage detected.")
if __name__=="__main__": main()
