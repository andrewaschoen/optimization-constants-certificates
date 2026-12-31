from constants import F,T,A,p,P,R,h,a,b,cs,sn,low,check
def g(x):return max([0]+[x*u-w for u,w in lines])
lines=[(sn(F(i,10)),F(i,10)*R) for i in (4,6,8,9,10,11)]
angles=[(F(i,50),sn(F(i,50))) for i in range(1,79)]+[(P/2,10)]
def upper(r):
    return next(v for v,u in angles if u>=r)
def f(m):
    t=1-m
    return low(2+t*t)*cs(max(F(0),(T*(3+t)+F('.066')-p)/2))
# At d0>=1.4 use the uniform g(d0)+D >= 0.37.
cuts=[h]+list(map(F,['1','1.15','1.2','1.25','1.3','1.35','1.4']))
extra=list(map(F,['1.08','.87','.78','.68','.56','.42','.19','0']))
for x,d in zip(cuts[1:],extra):
    assert a*cs(d/a)>=x
best=10
for d,D in zip(cuts,extra):
    for i in range(76):
        m=F(i,50)
        u=F('1.502')-m-g(d)
        if u<0:continue
        s=max(f(m),h+d-u)
        t=max(0,1-m-F('.02'),m-1)
        th=upper(u/(h+d))
        val=s+g(s)+max(F('.37'),D+g(d))+F('.72')*t*t-R*th
        if val<best:
            best=val
            info=[float(x) for x in (d,D,m,s,u,t,th,val)]
print('worst lower bound',info)
assert best>F('1.564')
print('PASS bd, all m and d')
