"""Edge-normal test and normalization for the extra five-link path."""
from math import isqrt
if not __debug__:raise RuntimeError('Enable assertions')
S=10**10
W=4384384000
broad=[(0,0),(-1636465094,-1256237458),(-3417397813,-3571786209),(-926512696,-4296634293),(-310911645,-4384384302),(1488799635,-4384384302)]
assert sum(isqrt((u-x)**2+(v-y)**2)+1 for (x,y),(u,v) in zip(broad,broad[1:]))<=S
for (x,y),(u,v) in zip(broad,broad[1:]+broad[:1]):
 d,e=u-x,v-y
 values=[d*(j-y)-e*(i-x) for i,j in broad]
 assert min(values)==0 and max(values)**2>W*W*(d*d+e*e)
print('Width check passed.')
