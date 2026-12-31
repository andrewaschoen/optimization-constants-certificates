"""Second arithmetic route for the compact radial correction. Exact integers and fractions."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import permutations, product, combinations
from math import isqrt, factorial, comb, ceil, lcm
from functools import cache
import sys, hashlib, json

def require(ok, msg):
    if not ok:
        raise ArithmeticError(msg)

def coefficients(path):
    with open(path,'rb') as stream: raw=stream.read()
    require(hashlib.sha256(raw).hexdigest()=='50376c1ba2b4436ad1d42fd2a1650ce6a513a489c254593e887815519f67cf56','digest')
    # H_{2n+2}(sqrt(2)x) = (8x^2-8n-2)H_{2n} - 8n(2n-1)H_{2n-2}
    H=[[1],[-2,8]]
    for n in range(1,19):
        new=[-(8*n+2)*b for b in H[n]]+[0]
        for j,b in enumerate(H[n]): new[j+1]+=8*b
        for j,b in enumerate(H[n-1]): new[j]-=8*n*(2*n-1)*b
        H.append(new)
    K=defaultdict(int)
    Q0=0
    for a,b,c,v in json.loads(raw)['q_int']:
        for i,j,k in set(permutations([a,b,c])):
            Q0+=H[i][0]*H[j][0]*H[k][0]*v
            for (u,A),(z,B),(w,C) in product(enumerate(H[i]),enumerate(H[j]),enumerate(H[k])):
                K[u,z,w]+=(-1)**(1+i+j+k)*A*B*C*v
    p0=-K[0,0,0]
    require(p0>0 and Q0>0,'origins')
    # pi^(3/2)>5.56832799683
    pi=F(314159265358979,10**14)
    lower=F(556832799683,10**11)
    require(lower**2<pi**3 and F(4096*p0,2187*Q0)/lower < F(367354766,10**9),'normalization')
    return K,p0

@cache
def exponential(k):
    y=F(k,1024)
    require(y<64,'exponent')
    z=F(2)
    # Tail bounded by twice the first omitted term for y<=64.
    for i in range(128,0,-1):
        z=1+z*y/i
    return F(ceil(z*(1<<48)),1<<48)

def ball(a,b):
    t=F(isqrt(int(a*25*10**18/576)),10**9)
    return (1-t)**2*(1+t/2)*F(29,50000000) if t<1 else F(0)

def threshold(a,b):
    return ceil(model(a,b)*exponential(ceil(1024*b*64/81))*10**26)

# Integer midpoint bisection. Divide row n by 2^n to average.
# The output integer is rounded down, giving a lower bound.
def divide(data,axis):
    L,R={},{}
    for j,k in product(range(20),repeat=2):
        ids=[(i,j,k) if axis==0 else (j,i,k) if axis==1 else (j,k,i) for i in range(20)]
        col=[data[key] for key in ids]
        for n in range(20):
            L[ids[n]]=col[0]>>n
            R[ids[19-n]]=col[-1]>>n
            col=[col[i]+col[i+1] for i in range(len(col)-1)]
    return L,R

def outer(K,p0):
    # X=x^2, Y=(y/x)^2, Z=(z/y)^2. X=4+48u.
    m=lcm(*(comb(19,k) for k in range(20)))
    D=p0*81**19*m**3
    c=defaultdict(int)
    for (i,j,k),v in K.items():
        n=i+j+k
        t=v*64**n*81**(19-n)
        for d in range(n+1):
            c[d,j+k,k]+=t*comb(n,d)*4**(n-d)*48**d
    for ax in range(3):
        v=defaultdict(int)
        for a,val in c.items():
            i=a[ax]
            for j in range(i,20):
                v[a[:ax]+(j,)+a[ax+1:]]+=val*comb(j,i)*(m//comb(19,i))
        c=v
    require(len(c)==8000,'incomplete basis')
    B={key:(val*10**26)//D for key,val in c.items()}
    def rad(v):
        x,y,z=v
        return x*(1+y*(1+z))
    def check(T,l,h,d):
        require(d<82,('box depth',l,h))
        if rad(l)>=cutoff**2: return 0,1
        if min(T.values())>=threshold(rad(l),min(cutoff**2,rad(h))): return 1,0
        j=max(range(3),key=lambda i:(h[i]-l[i])*(1,h[0],h[0]*h[1])[i])
        mid=(h[j]+l[j])/2
        a,b=divide(T,j)
        u,v=check(a,l,h[:j]+(mid,)+h[j+1:],d+1)
        w,x=check(b,l[:j]+(mid,)+l[j+1:],h,d+1)
        return u+w,v+x
    print('ordered tensor',check(B,(F(4),F(0),F(0)),(F(52),F(1),F(1)),0),flush=True)

def inner(K,p0):
    # Horner substitution with q0=1-q1-q2-q3, coefficients encoded at strides 1,40,1600.
    # x=(6-2q1)/3, y=(6-2q1-3q3)/3, z=(6-2q1-6q2-3q3)/3.
    def times(A,axis):
        R=defaultdict(int)
        for e,v in A.items():
            R[e]+=6*v
            R[e+1]-=2*v
            if axis>=1: R[e+1600]-=3*v
            if axis>=2: R[e+40]-=6*v
        return R
    def build(a,d):
        if len(a)==3:
            power=2*sum(a)
            return {0:K[tuple(a)]*8**power*27**(38-power)}
        u=defaultdict(int)
        for j in range(d,-1,-1):
            if j<d: u=times(times(u,len(a)),len(a))
            for e,v in build(a+[j],d-j).items(): u[e]+=v
        return u
    A=build([],19)
    # Degree elevation in independent coordinates q1,q2,q3.
    parts=[{} for _ in range(39)]
    for e,v in A.items():
        deg=e%40+e//40%40+e//1600
        parts[deg][e]=v
    P=defaultdict(int)
    for d in range(39):
        B=defaultdict(int)
        for e,v in P.items():
            for shift in (0,1,40,1600): B[e+shift]+=v
        for e,v in parts[d].items(): B[e]+=v
        P=B
    # Downward rounded Bernstein control net. Indices are standard 4-tuples.
    E=[]
    U=[]
    for e,v in P.items():
        i,j,k=e%40,e//40%40,e//1600
        key=38-i-j-k,i,j,k
        E.append(key)
        U.append((v*10**26*factorial(key[0])*factorial(i)*factorial(j)*factorial(k))//(p0*27**38*factorial(38)))
    require(len(U)==10660,'simplex size')
    @cache
    def strings(i,j):
        groups=defaultdict(list)
        for n,a in enumerate(E):
            groups[tuple(a[k] for k in range(4) if k!=i and k!=j)].append((a[i],n))
        return [[n for _,n in sorted(g)] for g in groups.values()]
    def cut(T,i,j):
        x,y=[0]*len(T),[0]*len(T)
        for line in strings(i,j):
            r=[T[k] for k in line]
            for t in range(len(line)):
                x[line[t]]=r[0]>>t
                y[line[-1-t]]=r[-1]>>t
                r=[u+v for u,v in zip(r,r[1:])]
        return x,y
    def sq(v):
        return sum(e**2 for e in v)
    def check(T,V,d):
        require(d<78,'simplex depth')
        center=tuple(sum(col)/4 for col in zip(*V))
        a=max(F(16,3),2*min(sum(u*v for u,v in zip(center,z)) for z in V)-sq(center))
        if min(T)>=threshold(a,max(map(sq,V))): return 1
        i,j=max(combinations(range(4),2),key=lambda ij:sq([u-v for u,v in zip(V[ij[0]],V[ij[1]])]))
        mid=tuple((x+y)/2 for x,y in zip(V[i],V[j]))
        A,B=cut(T,i,j)
        return check(A,V[:i]+(mid,)+V[i+1:],d+1)+check(B,V[:j]+(mid,)+V[j+1:],d+1)
    V=tuple(tuple(F(t,3) for t in z) for z in ((6,6,6),(4,4,4),(6,6,0),(6,3,3)))
    print('triangular chart',check(U,V,0),flush=True)

if __name__=='__main__':
    K,p0=coefficients(sys.argv[1])
    cutoff=F(24,5)
    model=ball
    inner(K,p0)
    outer(K,p0)
    vol=F(314159,100000)*cutoff**3/6
    delta=F(367354766,10**9)*(1-F(29,50000000)*(14-F(56*196,27)/vol))
    print('ball ceiling 1e12',ceil(delta*10**12))
    require(F(18,49)<delta<F(36735328,10**8),'final check')
