"""Verify all 26 entries of qtable 'large' using exact op2(l(600), l(c), u(v)) from cutoff/locations.py."""
from fastangles import *
if not __debug__: raise RuntimeError('enable assertions')
def l(x): return L(x, 1000)
def u(x): return U(x, 1000)
sinl = lru_cache(None)(sinl)
cosl = lru_cache(None)(cosl)
cosu = lru_cache(None)(cosu)
def at(a, b):
    if b <= 0: return pl // 2
    return al(L(a, b)) if a <= b else pl // 2 - au(U(b, a))
def co(a): return cosl(a) if a <= 2*N else -cosu(max(0, pl - a))
def Co(a): return cosu(a) if a <= 2*N else -cosl(pu - a)
def sn(a): return max(0, sinl(a) if a <= 2*N else sinl(max(0, pl - a)))
def Sn(a): return N if pl // 2 <= a <= up(pu, 2) else sn(a) + (pu - pl) + 32
def join(x, z, d):
    X = ru(max(0, su(x) - N)); Z = ru(max(0, su(z) - N))
    if X <= d: a = E(x) + E(min(z, rl(N + sl(d - X))))
    else: a = E(rl(N + sl(d)))
    if Z <= d: b = E(z) + E(min(x, rl(N + sl(d - Z))))
    else: b = E(rl(N + sl(d)))
    return max(a, b)
def op2(K, C, V):
    def check(B, T, W):
        a, b = B; x, y = T; w, h = W
        low = ml(w if co(b) >= 0 else h, co(b))
        top = mu(h if Co(a) >= 0 else w, Co(a))
        y0 = ml(w, min(sn(a), sn(b)))
        y1 = mu(h, Sn(b) if b <= pl // 2 else Sn(a) if a >= up(pu, 2) else N)
        r = rl(sl(max(0, x - top, low - y)) + sl(y0))
        if su(max(y - low, top - x)) + su(y1) < N: return True
        r = max(N, r)
        at0 = at(y0, y - low) if y >= low else pl // 2 + at(low - y, y1)
        g = a + at0
        m0 = min(C, pl // 4)
        bk = 2*C + 2*m0 + co(2*m0) + 2*E(x)
        if max(bk, g + E(x) + E(w) + E(r)) > V: return True
        z = max(N, N + C + low)
        dr = rl(sl(N + C + x) + sl(K))
        dw = rl(sl(N + C) + sl(K))
        if g + E(x) + join(r, z, dr) + join(w, z, dw) > V: return True
        return False
    assert 2*C + 2*min(C, pl // 4) + co(2*min(C, pl // 4)) + 2*E(l(1650)) > V
    return box("double " + str(C) + " " + str(V), [(l(650), pu), (N, u(1650)), (N, 5*N)], check, 30000, N // 10000)

large = [
    (560,2990),(570,3005),(580,3020),(590,3035),(600,3050),(605,3058),
    (610,3065),(615,3073),(620,3082),(625,3090),(630,3100),(635,3107),(640,3115),
    (645,3122),(650,3130),(655,3137),(660,3145),(665,3152),(670,3160),(690,3180),
    (710,3200),(730,3220),(750,3250),(780,3280),(830,3320),(900,3390)
]
for c, v in large:
    assert op2(l(600), l(c), u(v))
print("op2_verify PASS:", len(large), "entries")
