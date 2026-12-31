import sys,gzip,subprocess,tempfile,shutil
from pathlib import Path
assert __debug__
with gzip.open('certificate.txt.gz','rb') as f:
    raw=f.read()
assert raw.count(b'R -21 20 1 511 15 4 9 14 ')==1
tests={'duplicate branch':raw.replace(b'R -21 20 1 511 15 4 9 14 ', b'R -21 20 1 511 15 4 4 14 ',1),
       'changed determinant':raw.replace(b'R -21 20 1 511 15 4 9 14 ', b'R -21 20 -1 511 15 4 9 14 ',1),
       'missing comparison':raw.replace(b'O 546 0\n',b'O 546 546\n',1),
       'inflated multiplier':raw.replace(b'1156267595941',b'11562675959410000',1)}
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'control.txt'
    for desc,data in tests.items():
        assert raw!=data
        p.write_bytes(data)
        result=subprocess.run([sys.executable,'-IB','check.py',str(p)],capture_output=True,text=True,timeout=20)
        assert result.returncode!=0 and 'AssertionError' in result.stderr
        print('REJECT',desc,result.stderr.splitlines()[-2].strip())
