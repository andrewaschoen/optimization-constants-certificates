"""Select rational interpolation nodes on each part; certify by exact Hermite identities."""
from pathlib import Path
from fractions import Fraction as Q
import math,sys,json,runpy
if not __debug__:raise RuntimeError('assertions required')
folder=Path(__file__).resolve().parent
maths=runpy.run_path(str(folder.parent/'moments/certify.py'))
hermite,ceiling,times,sub=[maths[n] for n in ('hermite','ceiling','times','sub')]
def propose(M):
    # Roots of monic orthogonal polynomials, interlaced with the previous degree.
    # This heuristic selects nodes only. No root enclosure enters the proof.
    def inte(p):return sum(x*y for x,y in zip(p,M))
    ortho=[[Q(1)]]; roots=[]
    for n in range(1,len(M)//2+1):
        p=[Q(0)]*n+[Q(1)]
        for q in ortho:
            den=inte(times(q,q))
            if den<=0:return
            p=sub(p,times(q,[inte(times(p,q))/den]))
        ortho.append(p)
        # Sign tests using fixed-point candidates with denominator L.
        L=1<<100
        denom=math.lcm(*(x.denominator for x in p))
        ip=[int(denom*x)*L**i for i,x in enumerate(reversed(p))]
        def val(x):
            t=0
            for c in ip:t=t*x+c
            return t
        right=max([L]+[x+L for x in roots])
        while val(right)<=0:right*=2
        edges=[-L]+roots+[right]
        roots=[]
        for l,r in zip(edges,edges[1:]):
            neg=val(l)<0
            if neg==(val(r)<0):return
            while r-l>1:
                z=(l+r)//2
                if (val(z)<0)==neg:l=z
                else:r=z
            roots.append(r)
        si=[math.isqrt((L+r)*10**24//L) for r in roots]
        if min(si)>0 and len(set(si))==n:yield si

def best(pairs,scale):
    assert all(a<=b for a,b in pairs)
    M=[Q(a+b,2*scale) for a,b in pairs]
    def lower(si):
        p=hermite([Q(u,10**12) for u in si]);assert len(p)<=len(M)
        return sum(c*Q(l if c>=0 else u,scale) for c,(l,u) in zip(p,pairs))
    return max((lower(si),si) for si in [[10**12],*propose(M)])

def overlap(lo,hi,scale,a,b,bscale):
    assert lo*bscale<=b*scale and hi*bscale>=a*scale
def main(inp,prev):
    rec=json.loads(Path(inp).read_text());older=json.loads(Path(prev).read_text())
    assert rec['grid']==[6014,3217] and rec['B']==1<<180
    assert older['grid']==[3650,1449] and older['B']==1<<148
    scale=rec['B']
    parts=rec['parts'];assert len(parts)==7 and all(len(y)==4 for y in parts)
    cells=[p for r in parts for p in r]
    assert all(len(p)==12 for p in cells)
    assert len(rec['moments'])==12 and len(older['moments'])==8
    for j,(lo,hi) in enumerate(rec['moments']):
        l,u=[sum(p[j][k] for p in cells) for k in (0,1)]
        overlap(lo,hi,scale,l,u,scale)
        if j<8:overlap(lo,hi,scale,*older['moments'][j],older['B'])
    print('All 12 part sums and all 8 cross-grid moments overlap.')
    base,nodes=best(rec['moments'],scale)
    print('Global',nodes,ceiling(base))
    h=Q(0);F=10**35
    for i,pairs in enumerate(cells):
        bound,si=best(pairs,scale)
        units=bound*F//1
        h+=Q(units,F)
        print(i//4,i%4,units,si,flush=True)
    print('Partition lower for H/pi (units of 10^-35)',int(h*F))
    print('Strict ceiling:',ceiling(h))
    chosen=max(h,base)
    assert chosen>Q('0.15004751431512166607574625979')-Q(1,10**25)
    print('Best',ceiling(chosen,15))
if __name__=='__main__':main(sys.argv[1],sys.argv[2])
