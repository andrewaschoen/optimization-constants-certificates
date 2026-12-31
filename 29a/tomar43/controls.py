"""Controls on a feature projection, the positivity test, a multiplier and the residual test."""
import os,subprocess,sys,math,gzip,json
from pathlib import Path
from sos import check_pre
if not __debug__:raise RuntimeError('assertions required')
def reject(code,tag,where):
    p=subprocess.run([sys.executable,'-IB','-c',code],capture_output=True,text=True,timeout=30)
    assert p.returncode==1 and 'AssertionError' in p.stderr and where in p.stderr,p.stderr[-550:]
    print('REJECT',tag)
src=Path('features.py').read_text()
assert src.count('(R,None,None,10)')==1
reject(src.replace('(R,None,None,10)','(R,None,None,12)'),'wrong Laplacian dimension','harmonic')
src=Path('pd.py').read_text().split('from parse import')[0]
reject(src+'\nassert positive([[100,0],[101,100]])[0]','indefinite symmetric matrix','line')
try:check_pre(2,{0:-1,1:1,2:2})
except RuntimeError:print('REJECT negated pair multiplier')
else:raise AssertionError
src=Path('residual.py').read_text()
assert src.count('total=base')==1
reject(src.replace("total=base","U['4']['0']+=S\ntotal=base"),'unit error in the fourth polynomial','line')
