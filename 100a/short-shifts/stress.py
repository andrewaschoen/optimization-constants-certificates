"""Independent controls on the phase checks and rational arithmetic."""
import sys,math,subprocess
from fractions import Fraction
from pathlib import Path
import phase,second
def expect_failure(name,fn):
    try:fn()
    except (ValueError,ArithmeticError,subprocess.CalledProcessError):
        print('rejected',name)
        return
    raise AssertionError(name)
def pipe(exe,data):
    subprocess.run([exe],input=data.encode(),check=True,stdout=subprocess.DEVNULL)
def controls(c,r):
    expect_failure('missing rotation records',lambda:pipe(c,'294 1 1\n'))
    expect_failure('unbounded rotation',lambda:pipe(c,'1 1 1\n1 0 0 99999999999999999 0\n'))
    expect_failure('wrong scalar block',lambda:pipe(r,'294 7 2\n'))
    expect_failure('unbounded scalar phase',lambda:pipe(r,'294 1 1\n0 4000000000000000000 1 2\n'))
    expect_failure('bad spectral input',lambda:second.verify(r,b'{}',3960,1003960,5,20))
    expect_failure('insufficient tail',lambda:phase.compare([], -phase.M+1))
    expect_failure('insufficient block',lambda:phase.compare([(20000,20016,-phase.M,0)],0))
    rows=phase.rows
    try:
        phase.rows=[(535,30000000,16850076694)]
        expect_failure('positive low-frequency endpoint',lambda:phase.compare([(4000,4016,0,0)],1))
    finally:
        phase.rows=rows
def independent(B):
    # Product of odd/even numbers recast using a central binomial coefficient.
    num=314159265*128*math.comb(256,128)
    den=10**8*3960*4**128
    value=0
    for w,a,q in [(16850076694,34593422,535),(1998059070,25211532,22910),(4975406960,25205756,23552)]:
        root=math.isqrt(q*10**20)+1
        moment=Fraction(num*10**10*(q*3960**2-35466),den*root*q*3960**2)
        value+=Fraction(w*(50000000-a),75000000)*moment
    z=math.floor(value)
    if z!=833350:raise ArithmeticError('lag')
    # The discriminant, scaled before taking its integer square root.
    b=980274358168+z
    n=(math.isqrt((b*b+4*869878*B)*10**24)-b*10**12)//(2*869878)+1
    P=lambda x:869878*x*x+b*x*10**12-B*10**24
    if not P(n-1)<0<P(n):raise ArithmeticError('endpoint')
    print('binomial replay',B,z,n,P(n-1),P(n))
if __name__=='__main__':
    controls(*sys.argv[1:3])
    for b in sys.argv[3:]:independent(int(b))
