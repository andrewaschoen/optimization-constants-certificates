"""Check 348 integer interval containments and the 28 floors using the independent data."""
import json,hashlib,runpy
from pathlib import Path
root=Path(__file__).resolve().parent
a=json.loads((root/'partition/results/moments.json').read_text())
raw=(root/'partition/independent_moments.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='e5aeceb3f3543ba288c546139659a88aec45326dd69456eac1f4a3c2b4c04316'
b=json.loads(raw)
assert a['grid']==[6014,3217] and b['grid']==[6017,3220]
assert a['B']==1<<180 and b['B_bits']==192
def flatten(rec):
    assert len(rec['parts'])==7 and all(len(row)==4 for row in rec['parts'])
    arrays=[rec['moments']]+[group for row in rec['parts'] for group in row]
    assert all(len(array)==12 for array in arrays)
    return [pair for array in arrays for pair in array]
pairs=list(zip(flatten(a),flatten(b),strict=True))
assert len(pairs)==348
assert all(l*4096<L<=H<h*4096 for (l,h),(L,H) in pairs)
print('All 348 independent enclosures are strictly inside the original enclosures.')
# Coarsen the disjoint-grid bounds outward to the 180-bit unit used by verify_final.
for p in flatten(b):
    p[:]=[p[0]//4096,-(-p[1]//4096)]
b['B']=1<<180
b['grid_original']=b['grid']
# verify_final checks the grid field as well. Recompute each part directly.
lower=runpy.run_path(str(root/'verify_final.py'))['lower']
tot=0
for i in range(7):
    for j in range(4):
        line,=[s for s in (root/'partition/bound.log').read_text().splitlines() if s.startswith(f'{i} {j} ')]
        _,_,expected,si=line.split(' ',3)
        units=lower(json.loads(si),b['parts'][i][j])*10**35//1
        assert units==int(expected)
        tot+=units
assert tot==15004751439691638066047069036272331
print('All 28 floored bounds agree even after additional outward rounding. Total in 10^-35 units',tot)
