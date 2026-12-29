"""Tiny direct triangle verifier. Integer arithmetic. Read a tree in preorder.
-2 means split, -1 means empty, otherwise a path ID is given. No producer
rotation, midpoint or rounding choices are used."""
from math import isqrt
from pathlib import Path
import sys
def need(ok):
    if not ok:raise ValueError("triangle certificate rejected")
D,S,U,c=2**24,10**10,2**19,257858
def sq(x,y):return x*x+y*y
def ceilroot(n):return 0 if not n else 1+isqrt(n-1)
paths={}
for l in Path('paths').read_text().splitlines():
    k,n,*v=map(int,l.split())
    p=list(zip(v[::2],v[1::2]))
    need(k>=0 and k not in paths and len(v)==2*n and n>=2)
    need(sum(ceilroot(sq(x-u,y-v))for (x,y),(u,v)in zip(p,p[1:]))<=S)
    paths[k]=p
def rot(p,t,q):
    a,b=U*U-t*t,2*t*U
    for _ in range(q):a,b=-b,a
    return [(a*x-b*y,b*x+a*y)for x,y in p]
def dot(p,n):return p[0]*n[0]+p[1]*n[1]
def normals(x,h,d):
    return [(0,-d),(h,d-x),(-h,x)]
nodes=leaves=pieces=0
# At height H/D the scaled squared support budget is r(H).
def r(H):return 2*c*H*D*(S*S//10**6)
def test(x,y,h,k,p):
    m=isqrt((r(h)+r(k))//2)
    dirs=normals(x+y,h+k,2*D)
    corners=[(normals(X,H,D),m*m+r(H))for X in (x,y)for H in (h,k)]
    def arc(a,b,q):
        global pieces
        t=(a+b)//2
        at=rot(p,t,q)
        sel=[p[max(range(len(p)),key=lambda i:dot(at[i],n))]for n in dirs]
        for f in (a,b):
            w=rot(sel,f,q)
            if any(2*m*sum(dot(z,n)for z,n in zip(w,A))<=(U*U+f*f)*R for A,R in corners):
                need(a<t<b)
                arc(a,t,q);arc(t,b,q)
                return
        pieces+=1
    for q in range(4):arc(0,U,q)
tree=iter(map(int,Path(sys.argv[1]).read_text().split()))
def visit(x,y,h,k):
    global nodes,leaves
    nodes+=1
    j=next(tree)
    if j==-1:
        need(sq(D-y,h)>D*D or 10**6*h>2*c*D)
    elif j==-2:
        if y-x>k-h:
            z=(x+y)//2;need(x<z<y)
            visit(x,z,h,k);visit(z,y,h,k)
        else:
            z=(h+k)//2;need(h<z<k)
            visit(x,y,h,z);visit(x,y,z,k)
    else:
        leaves+=1
        test(x,y,h,k,paths[j])
visit(0,D//2,D//3,9*D//16)
need(next(tree,None) is None)
print('TRIANGLE ACCEPTED',c,'millionths',nodes,'nodes',leaves,'angular leaves',pieces,'pieces')
