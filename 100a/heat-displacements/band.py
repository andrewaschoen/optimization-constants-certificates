"""Quadratic Bernstein check on [0,4096], adapted from the finite radial verifier."""
import sys, json, hashlib
from flint import arb, ctx
from functools import lru_cache
ctx.prec=90
PIN = 'f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f'
BASE = -19725641835
def rad(key):
    k,a,b=key
    if k=='q33':return (a+b*arb(33).sqrt()).sqrt()/36
    if k=='rat':return arb(a)/b
    if k=='sqrt_rat':return (arb(a)/b).sqrt()
    raise ValueError(key)

def radial(cert):
    rows=[(rad(key),w) for key,w in zip(cert['bessel_radii'],cert['bessel_weights'],strict=True)]
    if not all(r>0 for r,w in rows):raise ValueError('radius')
    # Sorting is only a speed heuristic. All bounds below use Arb.
    rows.sort(key=lambda rw:float(abs(rw[1])/rw[0].sqrt()),reverse=True)
    c=(2/arb.pi()).sqrt()
    mass=[c*abs(w)/r.sqrt() for r,w in rows]
    hits=0
    calls=0
    a=0
    for b in [8,16,32,64,128,256,512,1024,2048,3952,4096]:
        extra=240000 if b<=16 or a>=3952 else (226000 if b<=32 else 181000)
        FLOOR=BASE+extra
        # Drop the smallest terms only when a direct absolute bound suffices.
        cuts=[len(rows)] if not a else [4,12,32,64,128,len(rows)]
        def prep(n):
            active=rows[:n]
            loss=sum(mass[n:],arb(0))/arb(a).sqrt() if a else arb(0)
            M=arb(0)
            for r,w in active:
                x=a*r
                # |J0'''| <= 1 by the integral, or <= (5/2)*sqrt(2/(pi*x)) for x>5.
                fac=arb(1)
                if x>5:fac=5*c/(2*x.sqrt())
                M+=abs(w)*r**3*fac
            return M/15, loss
        bounds=[prep(n) for n in cuts]
        @lru_cache(maxsize=16384)
        def part(t,k):
            nonlocal calls
            lo=cuts[k-1] if k else 0
            calls+=cuts[k]-lo
            return sum((w*(r*t/(1<<32)).bessel_j(0) for r,w in rows[lo:cuts[k]]),arb(0))
        def cover(u,v,level=0):
            nonlocal hits
            if level>48:raise ValueError(('uncertified',u,v))
            # u,v are integers in units 2^-32 and every bisection is exact.
            m=(u+v)//2
            if m*2!=u+v:raise ValueError('depth')
            h=arb(v-u)/(1<<33)
            y=[arb(-FLOOR) for _ in range(3)]
            for k,(R,e) in enumerate(bounds):
                cost=e+R*h**3
                if R*h**3>=-FLOOR*3:break
                for j,t in enumerate((u,m,v)):
                    y[j]+=part(t,k)
                if y[0]>cost and y[2]>cost and 2*y[1]-(y[0]+y[2])/2>cost:
                    hits+=1
                    return
            cover(u,m,level+1)
            cover(m,v,level+1)
        cover(a<<32,b<<32)
        print('covered',a,b,'bonus',extra,'total leaves',hits,'evaluations',calls,flush=True)
        part.cache_clear()
        a=b
    print('PASS piecewise lower bounds through 4096 only')
if __name__=='__main__':
    source=open(sys.argv[1] if len(sys.argv)>1 else 'certificate.json','rb').read()
    if hashlib.sha256(source).hexdigest()!=PIN:raise ValueError('Tir v4 hash mismatch')
    radial(json.loads(source))
