from pathlib import Path
import subprocess,sys,json,uuid,shutil
root=Path(__file__).resolve().parents[1]
tmp=root/('verify-'+uuid.uuid4().hex)
tmp.mkdir()
try:
    for d in sorted((root/'datasets').iterdir()):
        if not (d/'generate.py').is_file(): continue
        out=tmp/d.name
        subprocess.run([sys.executable,str(d/'generate.py'),'--seed','12345','--out',str(out)],check=True)
        sample=d/'sample'
        expected={p.relative_to(sample):p.read_bytes() for p in sample.rglob('*') if p.is_file()}
        actual={p.relative_to(out):p.read_bytes() for p in out.rglob('*') if p.is_file()}
        if not expected or expected!=actual: raise SystemExit('Sample mismatch: '+d.name)
        result=subprocess.run([sys.executable,str(d/'scorer.py'),str(out/'answers.jsonl'),str(out/'answers.jsonl')],check=True,capture_output=True,text=True,encoding='utf-8')
        report=json.loads(result.stdout)
        if report['score']!=1.0: raise SystemExit('Scoring mismatch: '+d.name+' '+result.stdout)
        print(d.name+': byte-identical, score 1.0',flush=True)
finally:
    shutil.rmtree(tmp)
