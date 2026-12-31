"""Strengthen the inner comparison and audit the Cartesian slack (no tensor reconstruction)."""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from runpy import run_path

def need(test,*args):
    if not test:
        raise ArithmeticError(args)

for entry in Path('PINNED').read_text().splitlines():
    digest,name=entry.split()
    need(sha256(Path(name).read_bytes()).hexdigest()==digest,name)
original=Path('verify_profile_grok.py').read_text()
old='all(v * zd >= multi[e] * zn for e, v in g_cur.items())'
new='all(g_cur.get(e, 0) * zd >= m * zn for e, m in multi.items())'
need(original.count(old)==1 and original.replace(old,new)==Path('guarded.py').read_text(),'guard')
g=run_path('guarded.py')
o=run_path('ordered.py')
_,_,D,s,p=g['load_P']('witness.json')
a=F(97,10**9)
a2=F(9704,10**11)
need(s==F(8,9) and D==21 and a2>a,'inputs')
Q=g['build_profile'](g['ROWS'])
_,P=o['radial_system'](o['rows'],F(97,100))
need(len(P)==len(Q)==72 and all(q==tuple(4*t for t in r) for q,r in zip(Q,P)),'radial')
d=F(13,5)
def h(x): return (1-x/d)**2*(1+x/(2*d))
def H(x): return x**3*h(x)
z=F(3036,1000)
ell=F(305,100000)
beta=F(120,10**11)
need(ell<F(50,16384),'width')
lo,hi=z,F(7,2)
c=200*10**10
for k in range(20,26):
    A,B,C=P[k]
    b=(F(A,c), F(2*A+B,2*c), F(A+B+C,c))
    print(k,[str(q*c) for q in b])
    need(min(b)>=lo and max(b)<=F(15,4),'positive')
    if k<=21: need(max(b)<=hi and C>=0,'first bins')
# Each interval receives a *prefix* derivative bound.
bands=[('2','2.12','0.1'),('2.12','2.16','0.047'),
       ('2.16','2.181','0.016'),('2.181','2.19','0.0028'),('2.19','2.6','0')]
last=F(2)
for l,r,t in bands:
    l,r,t=F(l),F(r),F(t)
    need(l==last and r>l,'partition')
    last=r
    if t:
        for j in (20,21):
            A,B,C=P[j]
            end=min(F(1),10*r-j)
            need(10*(B+2*C*end)<=-2*r*t*hi*c,'derivative',j,r)
    target=a*lo*ell*(F(1,2)+l*l*t)/H(l)
    print('square',l,r,'lower beta in 1e-15',int(target*10**15))
    need(target>=beta,'square',l)
need(last==d and s*s>F(1,8)+F(1,10),'comparison')
need((a2-a)*lo/d>=beta*h(F(2309,1000)) and 3*2309**2<16*10**6,'simplex')
M=F(27,196)*F(314159,100000)*d**3/6
gain=F(422,1000)
need(2-2/M>gain,'balls')
cap=F(367351483369992338,10**18)-beta*gain*F(367,1000)
print('conditional ceiling in 1e-18',cap*10**18)
need(cap<F(3673514832,10**10),'ceiling')
print('checking guarded simplex at',a2,flush=True)
expense=g['make_expense'](s,Q,F(36,5))
g['run_simplex_chart'](D,s,a2,p,expense)
print('passed',flush=True)
