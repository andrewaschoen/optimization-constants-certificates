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
    require(hashlib.sha256(raw).hexdigest()=='756dd860576395f1256514e0d889ddd025102db5537669537131870f574c444e','digest')
    # H_{2n+2}(sqrt(2)x) = (8x^2-8n-2)H_{2n} - 8n(2n-1)H_{2n-2}
    H=[[1],[-2,8]]
    for n in range(1,21):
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
    require(F(4096*p0,2187*Q0)**2 < F(367352766152,10**12)**2*F(3141592653589793238,10**18)**3,'normalization')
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

rows=[
    [-32964,-90218,-123485,-117101,-98740,-107382,-111634,-100483,-71087,-32907,-15070,-46904,-92107,-138337,-164993,-146128,-69469,20147,99936,149663,125469,41800,-45086,-119745,-161906,-161590,-141153,-129825,-123365,-98200,-38155,56328,159667,241501,277534,263054],
    [6446,20265,35714,53674,72430,85126,88203,77152,51460,14988,-26164,-65414,-96666,-121988,-145239,-168573,-188012,-199653,-197541,-177729,-142920,-102225,-64331,-37375,-20615,-7903,7024,27860,53879,78323,92249,90152,73629,50307,30069,21270],
    [11871,36573,63872,96055,123204,134822,142592,152344,165775,178523,179072,156171,120517,79060,42473,22599,24033,31850,37027,32125,4496,-37373,-72420,-93595,-96809,-83827,-67458,-60646,-62597,-61884,-48278,-18027,21130,56808,77008,76275],
    [9215,23476,27024,15223,-8813,-34586,-55077,-63289,-56869,-40738,-21360,-5798,79,-1629,-5546,-9122,-13021,-19122,-32507,-56257,-84700,-107596,-116847,-106852,-82547,-56883,-41635,-44977,-65673,-94129,-116377,-122028,-107892,-80680,-50537,-31290],
]
def radial_system(rows,scale):
    n=len(rows[0])
    W=100000
    odd=[[-u for u in w[::-1]]+w for w in rows]
    c=[sum(u*v for row in odd for u,v in zip(row,row[k:])) for k in range(2*n+1)]
    P=[]
    s=0
    for i in range(2*n):
        P.append((s,2*c[i],c[i+1]-c[i]))
        s+=c[i]+c[i+1]
    require(s==0,'autocorrelation tail')
    def corr(a,b):
        k=10**7
        l=isqrt((a*100*k*k).__floor__())
        h=isqrt((b*100*k*k).__floor__())+1
        require(l>0,'radius')
        high=0
        for i in range(l//k,min(len(P),h//k+1)):
            A,B,C=P[i]
            f=lambda t:A*k*k+B*k*t+C*t*t
            u=max(0,l-k*i)
            v=min(k,h-k*i)
            high=max(high,f(u),f(v))
            if C<0 and B*k+2*C*u>0 and B*k+2*C*v<0:
                high=max(high,ceil((A-F(B*B,4*C))*k*k))
        return F(high,20*l*W**2*k)*scale/10**7
    return corr,P

def threshold(a,b):
    return ceil(model(a,b)*exponential(ceil(1024*b*64/81))*10**26)

# Integer midpoint bisection. Divide row n by 2^n to average.
# The output integer is rounded down, giving a lower bound.
def divide(data,axis):
    L,R={},{}
    for j,k in product(range(22),repeat=2):
        ids=[(i,j,k) if axis==0 else (j,i,k) if axis==1 else (j,k,i) for i in range(22)]
        col=[data[key] for key in ids]
        for n in range(22):
            L[ids[n]]=col[0]>>n
            R[ids[21-n]]=col[-1]>>n
            col=[col[i]+col[i+1] for i in range(len(col)-1)]
    return L,R

def outer(K,p0):
    # X=x^2, Y=(y/x)^2, Z=(z/y)^2. X=4+48u.
    m=lcm(*(comb(21,k) for k in range(22)))
    D=p0*81**21*m**3
    c=defaultdict(int)
    for (i,j,k),v in K.items():
        n=i+j+k
        t=v*64**n*81**(21-n)
        for d in range(n+1):
            c[d,j+k,k]+=t*comb(n,d)*4**(n-d)*48**d
    for ax in range(3):
        v=defaultdict(int)
        for a,val in c.items():
            i=a[ax]
            for j in range(i,22):
                v[a[:ax]+(j,)+a[ax+1:]]+=val*comb(j,i)*(m//comb(21,i))
        c=v
    require(len(c)==10648,'incomplete basis')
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
    # Horner substitution with q0=1-q1-q2-q3, coefficients encoded at strides 1,44,1936.
    # x=(6-2q1)/3, y=(6-2q1-3q3)/3, z=(6-2q1-6q2-3q3)/3.
    def times(A,axis):
        R=defaultdict(int)
        for e,v in A.items():
            R[e]+=6*v
            R[e+1]-=2*v
            if axis>=1: R[e+1936]-=3*v
            if axis>=2: R[e+44]-=6*v
        return R
    def build(a,d):
        if len(a)==3:
            power=2*sum(a)
            return {0:K[tuple(a)]*8**power*27**(42-power)}
        u=defaultdict(int)
        for j in range(d,-1,-1):
            if j<d: u=times(times(u,len(a)),len(a))
            for e,v in build(a+[j],d-j).items(): u[e]+=v
        return u
    A=build([],21)
    # Degree elevation in independent coordinates q1,q2,q3.
    parts=[{} for _ in range(43)]
    for e,v in A.items():
        deg=e%44+e//44%44+e//1936
        parts[deg][e]=v
    P=defaultdict(int)
    for d in range(43):
        B=defaultdict(int)
        for e,v in P.items():
            for shift in (0,1,44,1936): B[e+shift]+=v
        for e,v in parts[d].items(): B[e]+=v
        P=B
    # Downward rounded Bernstein control net. Indices are standard 4-tuples.
    E=[]
    U=[]
    for e,v in P.items():
        i,j,k=e%44,e//44%44,e//1936
        key=42-i-j-k,i,j,k
        E.append(key)
        U.append((v*10**26*factorial(key[0])*factorial(i)*factorial(j)*factorial(k))//(p0*27**42*factorial(42)))
    require(len(U)==14190,'simplex size')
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
    cutoff=F(len(rows[0]),5)
    scale=F(97,100)
    model,pieces=radial_system(rows,scale)
    require(cutoff**2<=52,'outer coverage')
    require(len(K)==2024 and len(pieces)==72,'counts')
    outer(K,p0)
    inner(K,p0)
