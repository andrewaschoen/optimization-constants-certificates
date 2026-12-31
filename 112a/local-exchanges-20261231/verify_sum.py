"""Read Gupta's pinned plaintext ck64_t5.txt only. No integration or source execution."""
from hashlib import sha256
from pathlib import Path
import re
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest() == "02b606ef44385acbf2e9369bf75af16fa20213a192c685afdd9147798a7b8955"
unit = 1 << 130

def units(field):
    if field == "0x0p+0":
        return 0
    match = re.fullmatch(r"0x1(?:\.([a-f0-9]+))?p([+-][0-9]+)", field)
    assert match
    fraction = match[1] or ""
    exponent = int(match[2]) - 4 * len(fraction)
    assert -130 <= exponent <= 60
    return int("1" + fraction, 16) << (130 + exponent)

remaining = {(i, j) for i in range(68) for j in range(128)}
totals = [0] * 50
for line in raw.decode("ascii").splitlines():
    x, y, *fields = line.split()
    remaining.remove((int(x), int(y)))
    assert len(fields) == 50
    row = [units(field) for field in fields]
    for j in (1, 2, 3):
        assert 0 <= row[8+j] <= row[j]
    for j, value in enumerate(row):
        totals[j] += value
assert not remaining
assert totals[44:] == [unit*x for x in (15485, 433, 0, 580851440, 354864237, 0)]
assert totals[9:12] == [
    5240080898105543927634478706232131584,
    1897556343532196366371958589537386496,
    2884080760420134503140052688011526144,
]
logged = units("0x1.e2873623cfd6dp-8")
assert 73627 * unit < logged * 10**7 <= sum(totals[9:12]) * 10**7
print("Checkpoint arithmetic only. The reported number exceeds 0.0073627.")
from fractions import Fraction as F
increment = sum(map(F, ['0.00011870','0.00001358','0.00000601','0.00000010']))
assert increment == F('0.00013839')
for saving, target in [('0.0072697','0.64948591'),('0.0073627','0.64939291')]:
    assert F(328447,500000) - F(saving) - increment == F(target)
    print('Conditional upper bound', target, 'using', saving, 'once')
