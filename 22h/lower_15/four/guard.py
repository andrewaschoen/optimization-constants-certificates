from sphere import Q, H, pi, angle, tab, down, up
from bisect import bisect_left
from math import isqrt
# L(.98) = asin(.5/.98)+alpha/2-C(.98)
R=3*Q//4
u=98*Q//100
U=u*u//Q
def low_angle(c): # upper cosine implies lower angle
    # First cos upper <= c+2 certifies grid step minus one via a lower bound on cosine.
    return max(0,bisect_left(tab,-(c+2))-1)
alpha0=low_angle(Q//3+1)
v=low_angle(up(Q-(Q**3//(4*u*u))))
w=angle(R,U,Q)
assert 2*v+alpha0-2*w>2*110
assert 5*12310+2*620<2*pi
print('loss guard in double angle units',2*v+alpha0-2*w)
# If s<=1.3, the simultaneous slide to an endpoint of distance <=1.5 is safe.
# t<=1/2 gives <=1.4, then (1.3+.2t)^2<2+(2t-1)^2
assert (4*100+2*13*2)**2 < 4*(400-4)*(300-169)
print('universal simultaneous slide <=1.3')
