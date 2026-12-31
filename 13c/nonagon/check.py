"""Exact E(2) cover certificate checker. Python 3.10+. See README.md."""
from fractions import Fraction as F
from functools import cache
from itertools import combinations, pairwise
from math import lcm
from pathlib import Path
from collections import Counter
import sys, gzip

if not __debug__:
    raise RuntimeError("This proof uses assertions. Run without -O or -OO.")

def cross(u, v):
    return u[0]*v[1] - u[1]*v[0]

def vertices(planes):
    # No angle unwrapping. All feasible pair intersections are enumerated.
    V = set()
    for a, b in combinations(planes, 2):
        d = cross(a,b)
        assert d
        x, y = F(a[2]*b[1]-a[1]*b[2],100*d), F(a[0]*b[2]-a[2]*b[0],100*d)
        if all(100*(i*x+j*y)<=h for i,j,h in planes):
            V.add((x,y))
    assert len(V)==len(planes)>=3
    # A strictly positive relation on three pairwise independent normals
    # makes every recession direction zero.
    assert any(min(w)>0 or max(w)<0 for a,b,c in combinations(planes,3)
               for w in [(cross(b,c),cross(c,a),cross(a,b))])
    return V

base = Path('shape.txt').read_text().splitlines()
n = int(base[0])
Q = tuple(tuple(map(int,r.split())) for r in base[1:])
assert len(Q)==n==9
verts=vertices(Q)
assert any((x-X)**2+(y-Y)**2>1 for (x,y),(X,Y) in combinations(verts,2))
# Exact triangulation from an interior point, one triangle per side.
A = tuple(sum(v[j] for v in verts)/n for j in (0,1))
area=F(0)
for a,b,h in Q:
    p,q = [(x-A[0],y-A[1]) for x,y in verts if 100*(a*x+b*y)==h]
    area += abs(cross(p,q))/2
assert area < F(243711744844,10**12)
print("area",area,flush=True)
counts=Counter()
trials=[]
orders=[]
# Label -> (raw normal x, raw normal y, positive denominator)
normal={0:(0,-1,1),1:(0,-1,1),2:(0,1,1)}

@cache
def family(mask):
    assert 0<mask<1<<n
    corners=[j for j in range(n) if mask>>j & 1]
    sides=[i*n+j for i,j in pairwise(corners+corners[:1])]
    V=vertices([chord[k] for k in sides])
    for x,y in V:
        assert all(100*(a*x+b*y)<=h for a,b,h in Q)
    triples=[]
    for ids in combinations(sides,3):
        a,b,c=[chord[j] for j in ids]
        w=(cross(b,c),cross(c,a),cross(a,b))
        if min(w)>0 or max(w)<0:
            triples.append((ids,tuple(map(abs,w))))
    assert triples
    return triples

def cuts(left,right):
    # left runs from the top to the left bottom, right from right bottom to top.
    for side,flip in ((left,False),(right,True)):
        for i in range(len(side)):
            for j in range(i+1,len(side)+1):
                yield side[i:j],flip
    for i in range(len(left)+1):
        yield left[i:]+[0],False
    for j in range(len(right)+1):
        yield [1]+right[:j],True

def leaf(used,rows):
    assert used<=set(range(len(trials)))
    labels={0,1,2}
    for e in used:
        labels.update(trials[e][0][trials[e][1]][0])
    for a,b in orders:
        labels.update((a,b))
    # Sort directions exactly, identifying support ties by the same label.
    right=[];left=[]
    for i in labels-{0,1,2}:
        x,y,_=normal[i]
        assert x
        (right if x>0 else left).append(i)
    for side in (left,right):
        side.sort(key=lambda k:F(normal[k][1],normal[k][0]))
        assert all(cross(normal[a],normal[b])>0 for a,b in pairwise(side))
    # Each item (m,d,h,terms) means sum m/d * (x*p.x + y*p.y) >= m/d*h.
    rowsum=[]
    strict=False
    for kind,i,j,u,v,w,m in rows:
        assert m>0
        if kind==0:
            x,y,d=normal[i]
            # The scale of a nonnegative support inequality is free.
            rowsum.append((m,d,0,[(i,x,y),(j,-x,-y)]))
        elif kind==1:
            rowsum.append((m,1,0,[(1,1,0),(0,-1,0)]))
        else:
            assert kind in (2,3) and 0<=i<len(trials)
            table,chosen,earlier=trials[i]
            if kind==2:
                strict=True
                coords,weights,h,d=table[chosen]
                targets=coords
            else:
                assert j in earlier
                coords,weights,h,d=table[j]
                targets=(u,v,w)
                m=-m
            terms=[]
            for k,l,weight in zip(coords,targets,weights):
                x,y,den=normal[k]
                assert den*100*weights[-1]==d
                terms.append((l,100*x*weight,100*y*weight))
            rowsum.append((m,d,h,terms))
    assert strict
    common=lcm(*(r[1] for r in rowsum))
    g={k:[0,0] for k in labels}
    rhs=0
    for m,d,h,terms in rowsum:
        scale=m*(common//d)
        rhs+=scale*h
        for k,x,y in terms:
            g[k][0]+=scale*x
            g[k][1]+=scale*y
    assert rhs>0 and sum(x for x,y in g.values())==sum(y for x,y in g.values())==0
    for subset,flip in cuts(left,right):
        if any(((b in subset)^flip) and not ((a in subset)^flip) for a,b in orders):
            continue
        x=sum(g[k][0] for k in subset)
        y=sum(g[k][1] for k in subset)
        assert x*x+y*y<rhs*rhs
        counts['cuts']+=1
    counts['leaves']+=1
    if counts['leaves']%50000==0: print('checked',counts['leaves'],flush=True)

def node(f):
    tag,*vals=next(f).split()
    nums=list(map(int,vals))
    if tag==b'L':
        nused,*tail=nums
        assert nused>=0 and len(tail)==nused+1 and tail[-1]>0
        leaf(set(tail[:-1]),(map(int,next(f).split()) for _ in range(tail[-1])))
    elif tag==b'O':
        a,b=nums
        assert a in normal and b in normal and a!=b
        counts['order']+=1
        for rel in ((a,b),(b,a)):
            orders.append(rel)
            node(f)
            orders.pop()
    else:
        assert tag==b'R'
        a,b,ref,mask,nb,*perm=nums
        assert b>0 and ref in (-1,1)
        counts['reflected' if ref<0 else 'direct']+=1
        C,S,D=b*b-a*a,2*a*b,a*a+b*b
        assert C*C+S*S==D*D
        table=[]
        base=3+512*len(trials)
        active=set()
        for ids,weights in family(mask):
            h=0
            for k,w in zip(ids,weights):
                x,y,t=chord[k]
                h+=w*t
                normal[base+k]=(C*x-ref*S*y,S*x+ref*C*y,10000*D)
                active.add(base+k)
            assert h>0
            table.append((tuple(base+k for k in ids),weights,h*D,1000000*D*weights[-1]))
        assert len(table)==nb and sorted(perm)==list(range(nb))
        seen=set()
        for choice in perm:
            trials.append((table,choice,seen))
            node(f)
            trials.pop()
            seen.add(choice)
        for k in active:
            del normal[k]

cert=sys.argv[1] if len(sys.argv)>1 else 'certificate.txt.gz'
with (gzip.open if cert.endswith('.gz') else open)(cert,'rb') as f:
    assert next(f).split()==[b'E2CERT',b'1',b'9']
    assert tuple(tuple(map(int,next(f).split())) for _ in range(n))==Q
    assert next(f).split()==[b'CHORDS',b'81']
    chord=[tuple(map(int,next(f).split())) for _ in range(n*n)]
    assert all(chord[i*n+(i+1)%n]==Q[i] for i in range(n))
    node(f)
    assert not f.read().strip()
assert counts['leaves']==299150 and counts['order']==8159
assert counts['reflected']==20895 and counts['direct']==23138
assert family.cache_info().currsize==48
print('PASS',dict(counts),'families',family.cache_info().currsize)
