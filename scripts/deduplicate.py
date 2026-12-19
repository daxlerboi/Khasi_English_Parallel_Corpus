#!/usr/bin/env python3
import argparse,json
from pathlib import Path
from common import pair_key,read_jsonl,write_jsonl
def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output',required=True); p.add_argument('--report',default='metadata/duplicates.json'); a=p.parse_args(); rows=read_jsonl(a.input); seen={}; kept=[]; dup=[]
 for r in rows:
  k=pair_key(r)
  if k in seen: dup.append({'kept_id':seen[k],'duplicate_id':r.get('id')})
  else: seen[k]=r.get('id'); kept.append(r)
 write_jsonl(a.output,kept); Path(a.report).parent.mkdir(parents=True,exist_ok=True); Path(a.report).write_text(json.dumps({'duplicate_pairs':dup},ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); print(f'Kept {len(kept)}; flagged {len(dup)}')
if __name__=='__main__': main()
