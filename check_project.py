#!/usr/bin/env python3
import csv,json,sys
from pathlib import Path
root=Path(__file__).resolve().parent; out=root/'out'; checks=[]
def ck(name,ok): checks.append((name,bool(ok)))
try:
 s=json.loads((out/'summary.json').read_text()); ck('summary exists',True)
except Exception: s={}; ck('summary exists',False)
for f in ['supplier_levels.csv','answers_checked.csv','risk_parameters.csv','measures_compared.csv','plan_12_months.csv','evidence_register.csv']:
 ck(f+' exists',(out/f).exists())
if s:
 ck('10 suppliers',s.get('supplier_count')==10); ck('80 questionnaire rows',s.get('questionnaire_rows')==80); ck('seven contradicted/stale yes answers',s.get('wrong_answers')==7); ck('simulation at least 10k',s.get('simulation_years',0)>=10000); ck('portfolio within budget',s.get('portfolio_cost_inr',10**20)<=s.get('budget_inr',0))
 ck('12-month plan',(out/'plan_12_months.csv').exists())
print(f'{sum(ok for _,ok in checks)}/{len(checks)} checks passed')
for n,ok in checks: print(('PASS' if ok else 'FAIL')+' '+n)
sys.exit(0 if all(ok for _,ok in checks) else 1)
