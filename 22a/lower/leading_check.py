"""Second choice of tensor test functions, for the leading coefficient only."""
import runpy
from pathlib import Path
from fractions import Fraction as F
base=Path(__file__).parent
J=runpy.run_path(str(base/'joint.py'))
A=runpy.run_path(str(base/'angular.py'))
p=runpy.run_path(str(base/'leading.py'))['pkg']
def leading():
    q=J['pkg'].copy()
    for k in ['a1','a2','c1','c2']:q[k]=p[k]
    A['checks'](q,F('.034'),F('.053'))
    m,_=J['radial'](q)
    J['req'](m.r<J['val'](F('1.635719964')).l,'leading value')
if __name__=='__main__':leading()
