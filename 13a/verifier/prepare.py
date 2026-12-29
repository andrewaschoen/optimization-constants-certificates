"""Untrusted path hints. check.cpp determines admissibility of every test."""
from pathlib import Path
import re,sys,hashlib
from compression import zstd
def rows(p):return [l.split()for l in Path(p).read_text().splitlines()if l.strip()]
def lib():
    w=[]
    for s in Path('xp.h').read_text().splitlines():
        if not s.startswith('{{'):continue
        v=list(map(int,re.findall(r'-?\d+',s.split('//')[0])))
        w.append([len(v)//2]+v)
    if len(w)!=128:raise ValueError(len(w))
    w.extend([list(map(int,row)) for row in rows('p5')])
    return w
def choose(k,more=0):
    w=lib();order=[]
    for key,i,pr,q,a,b,jj in rows('jobs'):
        if key==k and jj!='-':order.extend(map(int,jj.split(',')))
    order.extend([141,100,83,86,102,89,205,97,206,85,82,67,5,30,36,52,38,76,3,41,8,178,90,77,139,138,84,147])
    if more:order.extend(range(len(w)))
    chosen=[w[i] for i in dict.fromkeys(order)]
    for p in sorted(Path('.').glob(k+'_*.paths')):
        for line in rows(p)[80:]:
            t=list(map(int,line))
            if t not in chosen:chosen.append(t)
    return ''.join(' '.join(map(str,v))+'\n' for v in chosen)
if __name__=='__main__':
    k=sys.argv[1];parts=Path(k+'.zst').read_bytes()
    print('Compressed hash',hashlib.sha256(parts).hexdigest())
    Path('tree').write_bytes(zstd.decompress(parts))
    Path('challenges').write_text(choose(k))
    for key,a,b,l,r,x,y,_,turn in rows('grid'):
        if key==k:Path('args').write_text(' '.join([a,b,l,r,x,y,turn]))
