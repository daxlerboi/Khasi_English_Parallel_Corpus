#!/usr/bin/env python3
import argparse,sys
from common import write_jsonl
from validate import validate
def main():
 p=argparse.ArgumentParser(); p.add_argument('--input',default='data/reviewed/corpus.jsonl'); p.add_argument('--output',default='data/processed/release_candidate.jsonl'); a=p.parse_args(); rows,errors,warnings=validate(a.input,True)
 if errors: print('\n'.join(errors),file=sys.stderr); raise SystemExit(1)
 eligible=[r for r in rows if r.get('verification_status')=='human_reviewed' and r.get('license')]; write_jsonl(a.output,eligible); print(f'Release candidate: {len(eligible)} reviewed, rights-labelled records')
 if warnings: print('\n'.join(warnings))
if __name__=='__main__': main()
