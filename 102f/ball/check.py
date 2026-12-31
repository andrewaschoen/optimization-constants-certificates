"""Exact compact geometric correction to the Kamieth v2 bound for C_102f."""
import itertools, math, json, hashlib, sys, time
from math import comb as C, factorial as fac
from fractions import Fraction as F
from collections import defaultdict, Counter
start=time.monotonic_ns()
def need(v,*info):
    if not v: raise ValueError(info)
def getP(path):
    with open(path,'rb') as stream: raw=stream.read()
    need(hashlib.sha256(raw).hexdigest()=='50376c1ba2b4436ad1d42fd2a1650ce6a513a489c254593e887815519f67cf56','certificate digest')
    w=json.loads(raw)
    need((w['D'],w['s_num'],w['s_den'])==(19,8,9))
    # basis (-1)^a H_{2a}(sqrt(2) z) as a polynomial in z^2
    h=[[(-8)**i*fac(2*a)//(fac(a-i)*fac(2*i)) for i in range(a+1)] for a in range(20)]
    p=defaultdict(int)
    for *orb,v in w['q_int']:
        for a,b,c in set(itertools.permutations(orb)):
            for i,A in enumerate(h[a]):
                for j,B in enumerate(h[b]):
                    for k,L in enumerate(h[c]):
                        p[i,j,k]+=A*B*L*v
    need(F(p[0,0,0],w['D_Q'])==F(10816553916347403913835243613,9903520314283042199192993792),'origin')
    return p
D=19
N=2*D
s=F(8,9)
R=F(24,5)
alpha=F(58,10**8)
def expense(lo,hi):
    # For lo <= |x|^2 <= hi bound exp(s^2|x|^2) h(|x|) upwards
    if lo>=R*R: return 0
    b=1<<48
    q=math.isqrt(int(b*b*lo/(R*R)))
    t=F(q,b)
    u=s*s*min(hi,R*R)
    need(0<=t<1 and 0<=u<20)
    v=math.ceil(b/(1-u/(1<<24)))
    for _ in range(24): v=(v*v+b-1)//b
    return F(v,b)*(1-t)**2*(1+t/2)
def boxes(p):
    # Cartesian chart in X=x^2, Y=y^2, Z=z^2
    m=D+1
    mul=math.lcm(*(C(D,i) for i in range(m)))
    B=[0]*(m**3)
    for (i,j,k),v in p.items():
        d=i+j+k
        B[(i*m+j)*m+k]=-v*64**d*81**(D-d)
    for axis,(a,b) in enumerate(((4,24),(0,24),(0,24))):
        tr=[[sum(C(j,k)*a**(j-k)*(b-a)**k*C(i,k)*(mul//C(D,k))
             for k in range(min(i,j)+1)) for j in range(m)] for i in range(m)]
        for line in lines[axis]:
            r=[B[i] for i in line]
            for i,row in zip(line,tr): B[i]=sum(x*y for x,y in zip(row,r))
    return B,mul**3*81**D*p[0,0,0]
lines=[[[j+i*step for i in range(D+1)] for j in range((D+1)**3) if (j//step)%(D+1)==0]
       for step in ((D+1)**2,D+1,1)]
def bisect(B,a):
    l=[0]*len(B)
    r=[0]*len(B)
    for line in lines[a]:
        t=[B[i] for i in line]
        for j in range(D+1):
            l[line[j]]=t[0]<<(D-j)
            r[line[D-j]]=t[-1]<<(D-j)
            t=[x+y for x,y in zip(t,t[1:])]
    return l,r
def cubetest(p):
    B,S=boxes(p)
    count=Counter()
    def visit(B,lo,hi,k):
        count['nodes']+=1
        count['depth']=max(count['depth'],k)
        if lo[2]>hi[1] or lo[1]>hi[0] or lo[2]>hi[0] or sum(lo)>=R*R:
            count['outside']+=1
            return
        # x>=y>=z further bounds the possible radius
        small=sum(max(lo[i:]) for i in range(3))
        large=sum(min(hi[:i+1]) for i in range(3))
        bound=expense(small,large)
        den=S<<(k*D)
        if min(B)>=alpha*den*bound:
            count['leaves']+=1
            return
        if k>=62:
            raise ValueError(('box fail',lo,F(min(B),den),bound*alpha))
        axis=max(range(3),key=lambda i:hi[i]-lo[i])
        mid=(hi[axis]+lo[axis])/2
        l,r=bisect(B,axis)
        visit(l,lo,hi[:axis]+(mid,)+hi[axis+1:],k+1)
        visit(r,lo[:axis]+(mid,)+lo[axis+1:],hi,k+1)
    visit(B,tuple(map(F,(4,0,0))),(F(24),)*3,0)
    print('cube',dict(count),time.monotonic_ns()-start,flush=True)
def shear(p,i,j,a,b):
    # replace the variable i by a*i + b*j
    g=defaultdict(int)
    for e,v in p.items():
        n=e[i]
        for r in range(n+1):
            h=list(e)
            h[i]-=r
            h[j]+=r
            g[tuple(h)]+=v*C(n,r)*a**(n-r)*b**r
    return g
def simplex(p):
    # degree 38, variables d,c,a,b with x=6a+4b+6c+6d etc. after multiplying by 3
    g={(2*i,2*j,2*k,N-2*(i+j+k)):-v*8**(2*(i+j+k))*9**(N-2*(i+j+k))
       for (i,j,k),v in p.items()}
    g=shear(g,0,1,1,1)
    g=shear(g,1,2,1,1)
    g={e:v*3**(e[0]+e[3])*6**e[1] for e,v in g.items()}
    for a in [(2,3,1,4),(2,0,1,-1),(2,1,2,-4),(3,0,1,1),(3,1,1,1),(3,2,1,1)]:
        g=shear(g,*a)
    return g,p[0,0,0]*27**N
def simtest(p):
    g,S=simplex(p)
    count=Counter()
    verts=tuple(tuple(F(k,3) for k in v) for v in ((6,3,3),(6,6,0),(6,6,6),(4,4,4)))
    def sq(v): return sum(t*t for t in v)
    need(len(g)==C(N+3,3))
    multi={e:fac(N)//math.prod(fac(i) for i in e) for e in g}
    def visit(g,V,k):
        count['nodes']+=1
        count['depth']=max(count['depth'],k)
        lo=max(F(16,3),sum(min(c)**2 for c in zip(*V)))
        hi=max(map(sq,V))
        z=expense(lo,hi)*alpha*(S<<(k*N))
        if all(v*z.denominator>=multi[e]*z.numerator for e,v in g.items()):
            count['leaves']+=1
            return
        need(k<48,'simplex failed',V)
        i,j=max(itertools.combinations(range(4),2),key=lambda ab:sq([x-y for x,y in zip(V[ab[0]],V[ab[1]])]))
        mid=tuple((x+y)/2 for x,y in zip(V[i],V[j]))
        for u,v in ((i,j),(j,i)):
            # replacing vertex v with midpoint sends old u to new u+v/2 and old v to v/2
            h=shear(g,u,v,1,1)
            h={e:val<<(N-e[v]) for e,val in h.items()}
            visit(h,V[:v]+(mid,)+V[v+1:],k+1)
    visit(g,verts,0)
    print('simplex',dict(count),time.monotonic_ns()-start,flush=True)
if __name__=='__main__':
    P=getP(sys.argv[1])
    print('R,alpha',R,alpha,flush=True)
    cubetest(P)
    simtest(P)
