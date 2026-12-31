"""Read plain integer data from the 138 untrusted rounded files. No Lean code is executed."""
from pathlib import Path
import re,gzip,math
if not __debug__:raise RuntimeError('run without -O')
K=10**30
def matrix(text):
    n=int(re.search(r'DenseBlock := ⟨(\d+),',text).group(1))
    rows=re.findall(r'_r(\d+) : List QE := \[(.*?)\]',text)
    assert 0<n<=1040 and len(rows)==n,(n,len(rows))
    mat=[]
    for i,(idx,line) in enumerate(rows):
        assert int(idx)==i
        row=[]
        for x,y in re.findall('⟨(-?[0-9]+), ([0-9]+)⟩',line):
            q,r=divmod(int(x)*K,int(y))
            assert not r
            row.append(q)
        assert len(row)==n-i
        mat.append(row)
    return mat
def read(p):
    return gzip.open(p,'rt').read()
def files(key):return sorted(Path('data').glob(key+'_*.lean.gz'))
def expt(es):
    assert all(e>=0 for e in es) and sum(es)<=20 and len(es)<=6
    return sum(e<<(5*i) for i,e in enumerate(es))
def deg(w):return sum((w>>(5*i))&31 for i in range(6))
def terms(s):
    r=[]
    for a,b,e in re.findall(r'⟨(-?\d+), (\d+)⟩, \[([\d, ]*)\]',s):
        r.append((expt(list(map(int,e.split(', '))) if e else []),int(a),int(b)))
    assert len(r)==s.count('⟨')
    return r
def polynomials(s,n):
    tab={}
    for i,t,v in re.findall(r'_t(\d+)_(pre|v\d+) : SPoly := (.*)',s):
        target=tab.setdefault(int(i),{})
        assert t not in target
        target[t]=terms(v)
    assert tab
    for i in range(len(tab)):
        assert len(tab[i])==n+1
        yield tab[i]['pre'],[tab[i]['v'+str(j)] for j in range(n)]
def integer(rows):
    scale=math.lcm(*(d for v in rows for e,c,d in v))
    assert scale>0
    return scale,[[(e,c*(scale//d)) for e,c,d in v] for v in rows]
