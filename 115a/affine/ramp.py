"""Exact affine-rate simultaneous inversion by integer interpolation and forward replay."""
from itertools import product
from pathlib import Path
from runpy import run_path
from math import prod,factorial
import sys
tables=run_path(str(Path(__file__).with_name('branch.py')))['tables']
def coefficients(v):
    n=len(v)
    out=[0]*n
    f=[1]
    for j in range(n):
        c,d=divmod(v[0],factorial(j))
        assert d==0
        for i,a in enumerate(f):out[i]+=a*c
        v=[b-a for a,b in zip(v,v[1:])]
        f=[x-j*y for x,y in zip([0]+f,f+[0])]
    return out
def enabled(w):return w[2] in (0,2,3) and w[3] in (0,2,3) and 3 in w[2:]
def target(w,i):
    q=list(w)
    q[2+i]=1 if q[2+i] in (0,1) else 4
    return tuple(q)
def strong(w,i):return int(w[i]==1 or w[2+i] in (1,2,4))
def calc(p,r,t0=330,end=(288,316,316,347)):
    assert t0>0 and len(end)==4 and end[0]<=min(end[1:3])<=max(end[1:3])<=end[3]
    z=tables(p,r)
    assert len(z)==100
    values={w:[] for w in z}
    for k in range(16):
        d=1000*(1+k)
        Q=[t0*k+e for e in end]
        N=prod((d-q)**2 for q in Q)
        data={w:sum(x*k**i for i,x in enumerate(m)) for w,m in z.items()}
        y={w:N*m for w,m in data.items()}
        def div(a,b):
            q,e=divmod(a,b)
            assert e==0
            return q
        for i in (0,1):
            h=y.copy()
            for w,a in y.items():
                t=target(w,i)
                if t==w:continue
                q=Q[strong(w,i)]
                delta=div(a*q,d-q)
                h[w]+=delta
                h[t]-=delta
            y=h
        g=y.copy()
        for w,a in y.items():
            if not enabled(w):continue
            dx=[]
            for i in (0,1):
                j=strong(w,i)
                dx.append((Q[2+j]-Q[j],d-Q[2+j]))
            (l,b),(m,c)=dx
            g[w]=div(a*(b+l)*(c+m),b*c)
            g[target(w,0)]-=div(a*l,b)
            g[target(w,1)]-=div(a*m,c)
            g[target(target(w,0),1)]-=div(a*l*m,b*c)
        assert sum(g.values())==N*sum(data.values())
        # Replay all four simultaneous choices on each input with the original flags.
        out=dict.fromkeys(data,0)
        for w,a in g.items():
            values[w].append(a)
            rate=[Q[strong(w,i)+2*enabled(w)] for i in (0,1)]
            for bits in product((0,1),repeat=2):
                v=w;mass=a
                for i,q in enumerate(rate):
                    if bits[i]:
                        v=target(v,i)
                        mass*=q
                    else:mass*=d-q
                out[v]+=mass
        assert out=={w:N*d*d*a for w,a in data.items()}
    minimum=None
    for w,array in values.items():
        poly=coefficients(array)
        assert poly[-1]==0
        for i,x in enumerate(poly[:-1]):
            if minimum is None or x<minimum[0]:minimum=(x,w,i)
    print('ramp',p,r,t0,end,'positive',minimum[0]>0,'worst',minimum[1:])
    return minimum[0]>0
if __name__=='__main__':
    for v in sys.argv[1:]:
        p,r=map(int,v.split(':'))
        assert calc(p,r)
