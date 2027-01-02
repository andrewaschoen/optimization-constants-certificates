from pathlib import Path
import re, tempfile, shutil
if not __debug__:raise RuntimeError("Assertions required")
root=Path(__file__).resolve().parent
"""Exact scalar checks for item 3 of Proof.md."""
from fractions import Fraction as F
from math import factorial,isqrt
def rt(x):
    d=10**24
    return F(isqrt(d*d*x.numerator//x.denominator),d)
def trig(x,n):
    return sum((-1)**(i//2)*x**i/factorial(i) for i in range(n%2,n+1,2))
w=F('1.275')
v=F('1.25')
a=F('1.34')
assert (w*w+v)*trig(a,14)>(rt(2-v*v)+F('1e-24'))*trig(a,13)
for b,r in [(w*w+2*v,F('.90')),(w*w-1,F('.12'))]:
    t=rt(b)-r
    assert 0<t<F('1.5')
    assert trig(t,15)>(rt(b)+F('1e-24'))*trig(t,16)
assert a+F('1.02')+F('1.57')>F('3.92')

def inspect(receipt, n=784000):
    saved=receipt/'saved'
    run=(receipt/'run.log').read_text()
    assert run.endswith('Complete cutoff '+str(n/100000)+' PASS\n')
    lines=(saved/'inside.log').read_text().splitlines()
    cases={}
    for L in lines:
        if L.startswith('path '):
            p=tuple(map(int,L.split()[1:]))
            assert p not in cases
        elif L.startswith('visited '):
            assert re.fullmatch(r"visited \d+ boxes \(failure stage \d+\)",L)
        else:
            m=re.fullmatch('Q in '+str(n)+r' (\d+) boxes PASS',L)
            assert m and int(m[1])>0
            cases[p]=int(m[1])
    todo=[()]
    while todo:
        word=todo.pop()
        if word in cases:continue
        assert len(word)<6
        todo.extend(word+(i,) for i in range(16 if word else 8))
    assert len(cases)==83 and f'83 leaves, {sum(cases.values())} boxes PASS' in run
    trees=[{},{}]
    lines=(saved/'transverse.log').read_text().splitlines()
    for line in lines:
        if line.startswith('part '):
            _,p,_,word=line.split()
            tr=trees[int(p)]
        elif line.startswith('Checkpoint '):continue
        elif line.startswith('used '): used=int(line.split()[1])
        else:
            m=re.fullmatch(r'nodes (\d+) inner \d+ pass',line)
            assert m and used<=len(word)
            cnt=int(m[1])-used
            assert cnt>0 and (used==len(word) or cnt==1)
            a=word[:used]
            assert tr.setdefault(a,cnt)==cnt
    totals=[]
    for tr in trees:
        # Each terminal subtree is at its true used depth, all descendants disjoint.
        d=max(map(len,tr))
        assert sum(1<<(d-len(x)) for x in tr)==1<<d
        assert not any(x[:j] in tr for x in tr for j in range(len(x)))
        totals.append(sum(tr.values())+len(tr)-1)
    assert f'Transverse nodes {totals[0]} and {totals[1]} PASS' in run
    assert sum(cases.values())==46125 and totals==[3374679,51995]
    print(n,len(cases),'inside leaves',totals,'prefix coverage PASS',flush=True)

inspect(root)
with tempfile.TemporaryDirectory() as tmp:
    dest=Path(tmp)
    shutil.copytree(root/'saved', dest/'saved')
    shutil.copyfile(root/'run.log', dest/'run.log')
    p=dest/'saved'/'inside.log'
    p.write_text(p.read_text().rsplit('path ',1)[0])
    try: inspect(dest)
    except AssertionError: print('Missing inside leaf rejected as expected')
    else: raise RuntimeError('Negative control accepted')
print('Endpoint and coverage checks PASS')
