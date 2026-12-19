#!/usr/bin/env python3
import argparse,random
from collections import defaultdict
from common import read_jsonl,write_jsonl
def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--seed',type=int,default=42); p.add_argument('--train',type=float,default=.8); p.add_argument('--validation',type=float,default=.1); a=p.parse_args()
 if not 0<a.train<1 or not 0<=a.validation<1 or a.train+a.validation>=1: p.error('invalid proportions')
 groups=defaultdict(list)
 for r in read_jsonl(a.input):
  if r.get('verification_status')=='human_reviewed' and r.get('license'): groups[r['source_id']].append(r)
 keys=sorted(groups); random.Random(a.seed).shuffle(keys); n=sum(map(len,groups.values())); nt=round(n*a.train); nv=round(n*a.validation); tr=[]; va=[]; te=[]
 for k in keys:
  g=groups[k]
  if len(tr)<nt: tr.extend(g)
  elif len(va)<nv: va.extend(g)
  else: te.extend(g)
 write_jsonl('splits/train.jsonl',tr); write_jsonl('splits/validation.jsonl',va); write_jsonl('splits/test.jsonl',te); print(f'Eligible={n}; train={len(tr)}; validation={len(va)}; test={len(te)}; sources={len(keys)}')
if __name__=='__main__': main()
