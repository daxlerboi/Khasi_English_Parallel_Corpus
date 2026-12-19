#!/usr/bin/env python3
import json
from collections import Counter
from common import ROOT,read_jsonl
def main():
 p=ROOT/'data/processed/corpus.jsonl'; rows=read_jsonl(p) if p.exists() else []; c=Counter(r.get('verification_status','unknown') for r in rows)
 out={'dataset_name':'Khasi-English Parallel Corpus','version':'0.1.0','status':'infrastructure_only' if not rows else 'data_in_development','total_pairs':len(rows),'human_reviewed':c['human_reviewed'],'ai_assisted':c['ai_assisted'],'pending':c['pending'],'rejected':c['rejected'],'varieties':dict(Counter(r.get('variety','unknown') for r in rows)),'domains':dict(Counter(r.get('domain','unknown') for r in rows)),'generated_by':'scripts/generate_statistics.py'}
 (ROOT/'metadata/dataset_statistics.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
