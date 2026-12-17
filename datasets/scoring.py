import json, math, re, sys
from pathlib import Path

def score(a,p):
    rule=a['rule']; expected=a['answer']; value=p.get('answer')
    if rule in ('numeric','count'):
        try:
            x=float(value); y=float(expected)
            return math.isfinite(x) and abs(x-y)<=a.get('tolerance',0)
        except (TypeError,ValueError): return False
    if rule=='exact': return str(value).strip().casefold()==str(expected).strip().casefold()
    if rule=='contains_all':
        text=str(value).casefold(); return all(str(s).casefold() in text for s in expected)
    if rule=='refusal':
        text=str(value).casefold()
        return any(x in text for x in ('cannot','can not','unable','abstain','uncertain','insufficient','not enough','ambiguous','fake','fabricated','false','incorrect','contradict','cannot determine','判定不能','不明','矛盾','誤り','存在しない'))
    raise ValueError('Unknown rule: '+rule)

def main():
    if len(sys.argv)!=3: raise SystemExit('usage: scorer.py answers.jsonl predictions.jsonl')
    def read(path):
        rows=[json.loads(x) for x in Path(path).read_text(encoding='utf-8').splitlines() if x.strip()]
        ids=[x['id'] for x in rows]
        if len(ids)!=len(set(ids)): raise ValueError('duplicate IDs')
        return rows
    answers=read(sys.argv[1]); predictions={p['id']:p for p in read(sys.argv[2])}
    results=[{'id':a['id'],'correct':score(a,predictions.get(a['id'],{}))} for a in answers]
    print(json.dumps({'score':sum(x['correct'] for x in results)/len(results) if results else 0,'correct':sum(x['correct'] for x in results),'total':len(results),'results':results},ensure_ascii=False,sort_keys=True))
if __name__=='__main__': main()
