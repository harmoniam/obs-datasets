import argparse, json, math, random, csv
from pathlib import Path

def setup(file):
    p=argparse.ArgumentParser(); p.add_argument('--seed',type=int,required=True); p.add_argument('--out',type=Path,required=True)
    a=p.parse_args(); a.out.mkdir(parents=True,exist_ok=True)
    return random.Random(a.seed),a.out,json.loads(Path(file).with_name('params.json').read_text(encoding='utf-8'))

def write_jsonl(path, rows):
    path.write_text(''.join(json.dumps(r,ensure_ascii=False,sort_keys=True)+'\n' for r in rows),encoding='utf-8',newline='\n')

def emit(out, items):
    write_jsonl(out/'tasks.jsonl',[{'id':i,'question':q} for i,q,rule,val,tol in items])
    write_jsonl(out/'answers.jsonl',[{'id':i,'rule':rule,'answer':val,**({'tolerance':tol} if tol is not None else {})} for i,q,rule,val,tol in items])

def write_csv(path, fields, rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
