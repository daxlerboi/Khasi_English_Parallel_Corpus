#!/usr/bin/env python3
import argparse,csv
from common import write_jsonl
def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output',required=True); p.add_argument('--source-type',default='original_contribution'); p.add_argument('--variety',default='standard_khasi'); p.add_argument('--translation-method',default='human'); a=p.parse_args(); rows=[]
 with open(a.input,encoding='utf-8-sig',newline='') as f:
  for i,r in enumerate(csv.DictReader(f),1): rows.append({'id':f'KHEN_{i:06d}','khasi':r['khasi'].strip(),'english':r['english'].strip(),'domain':r['domain'].strip(),'variety':a.variety,'source_id':r['source_id'].strip(),'source_type':a.source_type,'translator_id':r.get('translator_id') or None,'reviewer_id':None,'translation_method':a.translation_method,'verification_status':'pending','license':r.get('license') or None,'notes':r.get('notes','')})
 write_jsonl(a.output,rows); print(f'Created {len(rows)} pending records')
if __name__=='__main__': main()
