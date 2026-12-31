"""Confirm the complete set of budget-dependent outputs, including the replacement test."""
import re,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'results')
def check(key,parts):
 s=(p/(key+'.log')).read_text()
 if key=='inside782':
    assert s.splitlines()==['visited 20000 boxes (failure stage 7)','Q in 7822 34635 boxes PASS']
    s=s.splitlines()[-1]
 assert not re.search(r'UNCERTIFIED|Traceback|unresolved|arithmetic range failure|FAIL',s,re.I),key
 for line in parts:assert s.splitlines().count(line)==1,(key,line)
 print('Verified',key)
check('rt782',['CHECK '+x for x in ('620 4660','635 4645','650 4630','660 4620','670 4610','680 4600','690 4590','700 4580')]+['PASS'])
check('post782',['near a 3113 boxes PASS','post 82361 boxes PASS','f782 common PASS'])
check('locations',['focused box excluded','near a, positions 357177 boxes PASS','Locations PASS 782200'])
check('pre782',['pre 7822 412089 boxes PASS (0)'])
check('s782',[x+' boxes PASS' for x in ('acute 3323','obtuse 5259','s 57','Q out 0 5419','Q out 1 3495','Q out 2 3453')]+['s782 Python branches PASS'])
check('pb-out',['PB out 7822 3007 boxes PASS'])
check('pb-in',['PB in 7822 2151 boxes PASS'])
check('inside782',['Q in 7822 34635 boxes PASS'])
check('smark',['nodes 692031 inner 3824671 pass','nodes 32171 inner 140947 pass'])
print('All nine outputs match the strengthened cutoff.')
