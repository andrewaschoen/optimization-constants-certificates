"""A sharper angular correction. Run with Python 3.10+ using -I -B -S."""
from pathlib import Path
import runpy
from fractions import Fraction as Q
from bisect import bisect_left
Dct=runpy.run_path(str(Path(__file__).with_name('check_local.py')))
pi,iv,I,D,norm,psi,sine,excess=(Dct[k] for k in ('pi','iv','I','D','norm','psi_lower','sin_small','circle_excess'))
def couple(N=8192,J=512):
    step=pi/N
    t=[i*step for i in range(N+1)]
    p=[psi(v).lo for v in t]
    s=[sine(v/2) for v in t]
    c=s[::-1]
    # d_{max} <= h - ell + 2sin(ell/2), ell=floor(j*(i+1)/J)*pi/N.
    # monotonicity in h and angle fraction.
    target=[2*s[j]-t[j] for j in range(N+1)]
    lower=[u.lo for u in t]
    acc=iv(0)
    weighted=iv(0)
    for i in range(N):
        least=None
        for j in range(J):
            h=t[i+1].hi + target[j*(i+1)//J].hi
            k=min(i+1,bisect_left(lower,h))
            l=(i*(j+1)+J-1)//J
            z=p[k]*c[l].lo//c[i].hi
            if least is None or z<least: least=z
        weighted=weighted+I(least,least)*4*(s[i+1]**2-s[i]**2)*2*s[i+1]/t[i+1]
        acc=acc+I(least,least)*4*(s[i+1]**2-s[i]**2)
    cf=acc-norm*iv(Q(442281,50000))*excess()
    cw=weighted-norm*iv(Q(442281,50000))*excess()
    print("Weighted raw and net coefficients",weighted,cw)
    print("Coupled raw and net coefficients",acc,cf)
    return cf,cw
if __name__=='__main__':
    couple()
