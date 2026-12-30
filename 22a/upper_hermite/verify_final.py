"""Small independent rational check of the last step. Assumes the moment intervals."""
from pathlib import Path
import json, re, math, hashlib
from fractions import Fraction as Q
root=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('use Python without -O')

def volume():
    raw=(root/'moments/mini-input/upper.json').read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='de334930c799755f93e9aa3247b85ad242c94810b7b2de0b22b8f7c4763af935'
    data=json.loads(raw)
    # T_k(1-2v^2) = Re[(sqrt(1-v^2) + iv)^(2k)]. Integrate
    # v^(2a)(1-v^2)^b from 0 to 1 by repeated integration by parts.
    def I(a,b):
        return Q(math.prod(range(2,2*b+1,2)),math.prod(range(2*a+1,2*a+2*b+2,2)))
    return Q(8,data['D'])*sum(u*(-1)**j*math.comb(2*k,2*j)*I(j+1,k-j+1)
                           for k,u in enumerate(data['f_int']) for j in range(k+1))

def coefficients(nodes):
    # Newton coefficients by confluent divided differences in u. Each node occurs twice.
    assert 1<=len(nodes)<=6 and all(type(x) is int and x>0 for x in nodes)
    assert len(set(nodes))==len(nodes)
    s=[Q(t,10**12) for t in sorted(nodes) for i in range(2)]
    x=[t*t-1 for t in s]
    a=[1/t for t in s]
    for j in range(1,len(a)):
        for i in range(len(a)-1,j-1,-1):
            if x[i]==x[i-j]:
                assert j==1
                a[i]=-1/(2*s[i]**3)
            else:
                a[i]=(a[i]-a[i-1])/(x[i]-x[i-j])
    p=[a[-1]]
    for i in reversed(range(len(a)-1)):
        p=[b-x[i]*c for b,c in zip([a[i]]+p,p+[0],strict=True)]
    for i in range(0,len(x),2):
        val=der=0
        for c in reversed(p):
            der,val=val+x[i]*der,c+x[i]*val
        assert val*s[i]==1 and 2*der*s[i]**3==-1
    return p

def lower(nodes,mom):
    p=coefficients(nodes)
    assert len(mom)==12 and all(type(a)==type(b)==int and a<=b for a,b in mom)
    # Work with midpoints minus the absolute error bound.
    return sum((a+b)*c-(b-a)*abs(c) for (a,b),c in zip(mom,p))/(2**181)

def inspect(data,log):
    assert data['B']==2**180 and data['grid']==[6014,3217]
    parts=data['parts']
    assert len(parts)==7 and all(len(r)==4 for r in parts)
    used=set()
    h=0
    for line in log.splitlines():
        match=re.fullmatch(r'(\d+) (\d+) (-?\d+) (\[.*\])',line)
        if not match:continue
        i,j,k=map(int,match.groups()[:3])
        assert (i,j) not in used and i<7 and j<4
        used.add((i,j))
        estimate=lower(json.loads(match[4]),parts[i][j])
        assert k<=estimate*10**35<k+1
        h+=k
    assert len(used)==28 and h==15004751439691638066047069036272331
    return Q(h,10**35)

def main():
    data=json.loads((root/'partition/results/moments.json').read_text())
    log=(root/'partition/bound.log').read_text()
    h=inspect(data,log)
    v=volume()
    assert 0<h<v and v*10**18//1==833701133067159242
    def arccot(n,m):return sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(m))
    lo=16*arccot(5,24)-4*arccot(239,11)
    hi=16*arccot(5,25)-4*arccot(239,10)
    c=Q(856883079851632845,10**17)
    assert (c-Q(1,10**17))**4*h**3<12*lo*v**4<12*hi*v**4<c**4*h**3
    print('28 parts, Newton values and slopes, interval arithmetic, independent volume, pi and fourth powers passed.')
    print('Strict ceiling using the supplied enclosures and field reduction: 8.56883079851632845')
    bad=json.loads(json.dumps(data))
    bad['parts'][0][0][0]=[0,0]
    controls=[(bad,log),(data,log+log),(data,re.sub(r'(?m)^6 3 .*$', '',log))]
    for inp,lines in controls:
        try:inspect(inp,lines)
        except AssertionError:continue
        raise RuntimeError('negative control passed unexpectedly')
    print('Rejected corrupt moment, duplicate record and missing record.')
if __name__=='__main__':main()
