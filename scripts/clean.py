#!/usr/bin/env python3
import argparse
from common import norm,read_jsonl,write_jsonl
def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',required=True); p.add_argument('--output',required=True); a=p.parse_args(); rows=read_jsonl(a.input)
 for r in rows:
  for k in ('khasi','english'):
   if isinstance(r.get(k),str): r[k]=norm(r[k])
 write_jsonl(a.output,rows); print(f'Wrote {len(rows)} records')
if __name__=='__main__': main()
