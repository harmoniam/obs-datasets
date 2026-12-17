import sys,html
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import setup,emit

def pdf(path,lines):
    stream='BT /F1 11 Tf 48 760 Td 16 TL '+ ' '.join('('+s.replace('\\','\\\\').replace('(','\\(').replace(')','\\)')+') Tj T*' for s in lines)+' ET'
    objs=[b'<< /Type /Catalog /Pages 2 0 R >>',b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',b'<< /Type /Font /Subtype /Type1 /BaseFont /Courier >>',b'<< /Length '+str(len(stream.encode('ascii'))).encode()+b' >>\nstream\n'+stream.encode('ascii')+b'\nendstream']
    data=bytearray(b'%PDF-1.4\n'); offsets=[0]
    for i,obj in enumerate(objs,1): offsets.append(len(data)); data.extend(f'{i} 0 obj\n'.encode()+obj+b'\nendobj\n')
    start=len(data); data.extend(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode())
    for x in offsets[1:]: data.extend(f'{x:010d} 00000 n \n'.encode())
    data.extend(f'trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n'.encode()); path.write_bytes(data)

def main():
    r,out,p=setup(__file__); rows=[(f'District {i+1}',r.randrange(100,1000),round(r.uniform(1,20),1)) for i in range(p['districts'])]
    lines=[f'SYNTHETIC REPORT {p["year"]}','District        Cases    Rate per 1000']+[f'{a:<16}{b:>5}    {c:>6.1f}' for a,b,c in rows]
    pdf(out/'report.pdf',lines)
    table='<html><head><meta charset="utf-8"><title>Synthetic report</title></head><body><h1>Synthetic report</h1><table><thead><tr><th>District</th><th>Cases</th><th>Rate per 1000</th></tr></thead><tbody>'+''.join(f'<tr><td>{html.escape(a)}</td><td>{b}</td><td>{c:.1f}</td></tr>' for a,b,c in rows)+'</tbody></table></body></html>\n'
    (out/'report.html').write_text(table,encoding='utf-8',newline='\n')
    items=[]
    for i,(a,b,c) in enumerate(rows):
        items.append((f'cases_{i}',f'In report.pdf, extract cases for {a}.','exact',str(b),None))
        items.append((f'rate_{i}',f'In report.html, extract rate per 1000 for {a}.','numeric',c,.001))
    emit(out,items)
if __name__=='__main__': main()
