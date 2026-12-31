'Cartesian and simplex verification of the increased multiplier.'
import runpy
from fractions import Fraction as F
g=runpy.run_path('verify_profile_grok.py')
w,d,D,s,p=g['load_P']('witness.json')
g['need'](d=='756dd860576395f1256514e0d889ddd025102db5537669537131870f574c444e','digest')
a=F(97,10**9)
Q=g['build_profile'](g['ROWS'])
R=F(len(Q),10)
expense=g['make_expense'](s,Q,R)
print('Checking increased multiplier',a)
g['run_cube_chart'](D,s,a,p,expense,R)
g['run_simplex_chart'](D,s,a,p,expense)
