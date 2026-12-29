"""Verification of the corrected 22a estimate by importing the pinned
Varlamov–Klotz verifier. Place verify_ropelength_6004_6141.py from
https://github.com/ArseniyVarlamov/ropelength-crossing-number/tree/b8f1030f30f5ea655072159dec45ab8982e30bdc/vk2026-6004-6141
in this directory. Use python3 -I -B -S verify_lower.py.
The package data are the rational input parameters from Tiruviluamala v2
https://github.com/theslyprofessor/opt-certs-2026-12/tree/059163751e408b5b9ebebb0ce750ddda023480d0/C_22a_v2
The original VK Legendre coefficients are used throughout.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q

vkpath = Path(__file__).with_name('verify_ropelength_6004_6141.py')
data = vkpath.read_bytes()
if sha256(data).hexdigest() != '708758148205d9252508dd7022bde0b52488dc9a39dd05c7cfe918eaf7b21049':
    raise ValueError("VK source mismatch")
# Shift the analytic tail to s >= 18. No new terms in the expansion.
source = data.decode().replace("S_tail_q = Q(10, 1) if", "S_tail_q = Q(18, 1) if")
scope = dict(__name__='verified_vk')
exec(compile(source,str(vkpath),'exec'), scope)
Iv, PI, require = (scope[k] for k in ('Iv', 'PI', 'require'))
pkg = {
    "name": "Tiruviluamala v2, corrected VK transform",
    "in_riesz_k2": True,
    "Ms": Q(928,100),
    "a": Q(992,1000),
    "s2": Q(796,10000),
    "alpha_th": Q(703,1000),
    "c1_sub": Q(941,1000),
    "c2_sub": Q(1019,1000),
    "R_min": Q(21,10),
    "a1": [Q(1,32), Q(1,20), Q(1,12), Q(1,7), Q(1,4), Q(2,5), Q(2,3), Q(1,1), Q(3,2), Q(5,2), Q(4,1), Q(6,1), Q(10,1), Q(16,1)],
    "a2": [Q(1,30), Q(1,12), Q(1,5)],
    "c1": [Q(1975,1000000), Q(-3310,1000000), Q(6429,1000000), Q(-6615,1000000), Q(15902,1000000), Q(-29131,1000000), Q(100431,1000000), Q(-153841,1000000), Q(98220,1000000), Q(-28151,1000000), Q(3789,1000000), Q(1541,1000000), Q(-1001,1000000), Q(274,1000000)],
    "c2": [Q(340,1000000), Q(233,1000000), Q(1534,1000000)],
}

def check():
    scope["certify_sherman_morrison"](pkg)
    fm = scope["certify_fary_milnor_self_tube"]((Q(8),Q(38,5),pkg['Ms']))
    cf = fm["c_fm"][pkg['Ms']]
    print("corrected C_FM", cf.to_str(10), flush=True)
    res = scope["certify_package"](pkg)
    M, a, s, alpha, c1, c2, R0 = map(Iv.rat, (pkg[k] for k in ('Ms','a','s2','alpha_th','c1_sub','c2_sub','R_min')))
    require((3*PI-R0**3).lo>0 and (2*R0-a).lo>0, 'short length')
    h = 8*PI*a*c1/3
    p = 16/(9*PI.sq())
    m = Iv(res['m00'].hi)
    b = p*(M-h-c2)
    t = p*(h*9*a/32 + 3*c2/(2*(PI*s).sqrt())) + 32*PI*res['n2']/45 + 16*PI*res['hess2']/63 + alpha*Iv(res['ex_ball_k2'].hi)
    e = p*c2/(4*PI.sqrt()*s*s.sqrt())
    d = 4*PI*cf + p*h*(a**3)/128 + e
    print("m,b,t,d,e,s", [z.to_str(12) for z in (m,b,t,d,e,s)], flush=True)
    require(min(z.lo for z in (m,b,t,d,e,s))>0,'coefficient sign')
    N = 16384
    hi = 0
    for i in range(N):
        lo = Iv.rat(Q(i,2*N))
        u = Iv.rat(Q(i+1,2*N))
        upper = m+b*u+t*u.sq()-d*(lo**4)+e*(u**4)*scope['exp_neg'](4*s/u.sq())
        hi = max(hi, upper.hi)
    bound = (Iv.rat(Q(4,3))**4 * ((4*PI/Iv(hi))**3)).sqrt().sqrt()
    print("ratio lower bound",bound.to_str(10),flush=True)
    require(bound.lo>Iv.rat(Q(6026,1000)).hi,"final inequality")
    print("PASS")
if __name__ == "__main__":
    check()
