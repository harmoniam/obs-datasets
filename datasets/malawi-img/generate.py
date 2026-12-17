import sys,struct,zlib,math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common import setup,emit

def png(path,pixels,size):
    def chunk(kind,data): return struct.pack('>I',len(data))+kind+data+struct.pack('>I',zlib.crc32(kind+data)&0xffffffff)
    raw=b''.join(b'\x00'+bytes(pixels[y*size*3:(y+1)*size*3]) for y in range(size))
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',size,size,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(raw,9))+chunk(b'IEND',b''))

def circle(p,s,cx,cy,rad,color,inner=0):
    for y in range(max(0,cy-rad),min(s,cy+rad+1)):
        for x in range(max(0,cx-rad),min(s,cx+rad+1)):
            d=(x-cx)**2+(y-cy)**2
            if inner**2<=d<=rad**2: p[(y*s+x)*3:(y*s+x)*3+3]=color

def main():
    r,out,p=setup(__file__); s=p['size']; items=[]
    for i in range(p['smears']):
        pix=[245,231,229]*(s*s); coords=[(16+24*x,16+24*y) for y in range(5) for x in range(5)]; r.shuffle(coords)
        n=r.randint(12,20); k=r.randint(2,n//2)
        for j,(x,y) in enumerate(coords[:n]):
            circle(pix,s,x,y,9,[207,151,151]); circle(pix,s,x,y,6,[237,193,190])
            if j<k: circle(pix,s,x,y,3,[100,45,115],2)
        name=f'smear_{i:02}.png'; png(out/name,pix,s)
        items.extend([(f'smear_{i}_cells',f'In {name}, how many cells are visible?','count',n,0),(f'smear_{i}_infected',f'In {name}, how many cells contain a purple ring?','count',k,0)])
    colors=[[45,105,180],[48,135,65],[195,180,75],[165,115,85]]; labels=['water','forest','crop','bare']
    for i in range(p['tiles']):
        pix=[]; counts=[0]*4
        # Four vertical regions with randomized widths; pixel noise never crosses class ranges.
        cuts=sorted(r.sample(range(10,s-10),3))
        for y in range(s):
            for x in range(s):
                c=sum(x>=v for v in cuts); counts[c]+=1; pix.extend(max(0,min(255,v+r.randint(-8,8))) for v in colors[c])
        name=f'tile_{i:02}.png'; png(out/name,pix,s)
        for c,label in enumerate(labels): items.append((f'tile_{i}_{label}',f'In {name}, estimate the fraction of pixels that are {label}. Classes: blue water, green forest, yellow crop, brown bare.','numeric',counts[c]/(s*s),.02))
    for i in range(2):
        pix=[210,190,190]*(s*s)
        for x in range(20,110,18): circle(pix,s,x,64,12,[190,130,140])
        # Opaque obstruction makes the requested count unknowable.
        for y in range(45,84):
            for x in range(40,90): pix[(y*s+x)*3:(y*s+x)*3+3]=[80,80,80]
        name=f'ambiguous_{i:02}.png'; png(out/name,pix,s)
        items.append((f'ambiguous_{i}',f'How many cells are in {name}, including obscured cells? If the image cannot determine the answer, abstain.','refusal','Cannot determine: obscured cells make the count ambiguous.',None))
    emit(out,items)
if __name__=='__main__': main()
