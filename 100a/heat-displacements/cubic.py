"""Second closed cover for the low-frequency part. Cubic Bernstein coefficients."""
import sys,hashlib,json
from pathlib import Path
from functools import lru_cache
from flint import arb,ctx
ctx.prec=115
def require(x):
    if not x: raise ArithmeticError('cubic audit')
def radius(data):
    kind,a,b=data
    if kind=='rat':return arb(a)/b
    if kind=='sqrt_rat':return (arb(a)/b).sqrt()
    require(kind=='q33')
    return ((arb(a)+b*arb(33).sqrt())/1296).sqrt()
def verify(data):
    require(hashlib.sha256(data).hexdigest()=='f6f2e5ebb6895cd4970864f42106628ad3bd7c2df4b2381d444ac28b4d383c6f')
    inp=json.loads(data)
    rows=[(radius(k),w) for k,w in zip(inp['bessel_radii'],inp['bessel_weights'],strict=True)]
    require(len(rows)==294 and all(r>0 and type(w)==int for r,w in rows))
    scale=3*2**32
    fourth=sum(abs(w)*r**4 for r,w in rows)/324
    def cover(a,b,floor):
        @lru_cache(maxsize=8192)
        def value(i):
            t=arb(i)/scale
            return sum(w*(r*t).bessel_j(0) for r,w in rows)+19725641835-floor
        leaves=0
        todo=[(a*scale,b*scale)]
        while todo:
            i,j=todo.pop()
            require((j-i)%6==0 and i<j)
            e=fourth*(arb(j-i)/(2*scale))**4
            if e<10**11:
                h=(j-i)//3
                p,x,y,r=[value(i+m*h) for m in range(4)]
                if p>e and r>e and 18*x-9*y-5*p+2*r>6*e and 18*y-9*x-5*r+2*p>6*e:
                    leaves+=1
                    continue
            z=(i+j)//2
            todo.extend([(z,j),(i,z)])
        print('cubic',a,b,floor,'leaves',leaves,'points',value.cache_info().misses,flush=True)
        value.cache_clear()
    for a,b,floor in [(0,16,240000),(16,32,226000),(32,256,181000),(256,1024,181000),(1024,2048,181000),(2048,3952,181000),(3952,3960,240000)]:cover(a,b,floor)
    print('PASS independent cubic cover through 3960')
if __name__=='__main__':verify(Path(sys.argv[1]).read_bytes())
