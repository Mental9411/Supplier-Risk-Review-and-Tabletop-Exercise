#!/usr/bin/env python3
"""Reproducible supplier risk review engine for the synthetic Task 6 kit."""
import argparse,csv,json,math,random,statistics
from pathlib import Path
Z=1.6448536269514722
def read(p):
 with open(p,newline='',encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def simulate(risks,years=100000,seed=20261130,reductions=None):
 rng=random.Random(seed); totals=[]; reductions=reductions or {}
 params=[]
 for r in risks:
  lo=float(r['loss_low_inr']); hi=float(r['loss_high_inr']); sig=(math.log(hi)-math.log(lo))/(2*Z); mu=(math.log(lo)+math.log(hi))/2
  params.append((float(r['chance_in_a_year'])*reductions.get(r['id'],1),mu,sig))
 for _ in range(years):
  total=0
  for p,mu,sig in params:
   if rng.random()<p: total+=rng.lognormvariate(mu,sig)
  totals.append(total)
 totals.sort(); return {'years':years,'mean':statistics.fmean(totals),'p95':totals[int(.95*(years-1))],'p99':totals[int(.99*(years-1))]}
def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--data',default='.'); ap.add_argument('--out',default='out'); ap.add_argument('--years',type=int,default=100000); a=ap.parse_args(); d=Path(a.data); o=Path(a.out); o.mkdir(parents=True,exist_ok=True)
 risks=read(d/'risks.csv'); res=simulate(risks,a.years); (o/'simulation_cli.json').write_text(json.dumps(res,indent=2)); print(f"Simulated {res['years']} years"); print(f"Mean annual loss: INR {res['mean']:,.0f}"); print(f"95th percentile: INR {res['p95']:,.0f}"); print(f"99th percentile: INR {res['p99']:,.0f}")
if __name__=='__main__':main()
