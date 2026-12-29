"""Generate the independent adaptive verifier from the smaller independent
checker. Run only in this source directory. The emitted check.cpp and its
local includes are sufficient for verification."""
from pathlib import Path
import shutil
s=Path('../strict/mini-input/strict.cpp').read_text()
s="""// Alternative placement proof, starting from our smaller strict.cpp.
#include <string>
#include <utility>
#include <ctime>
#include <cstring>
#include <numeric>
#include <algorithm>
"""+s[s.index('#include <algorithm>')+len('#include <algorithm>\n'):]
s=s.replace('const Z num=9749,den=20000;', 'static Z num; const Z den=1000000;')
s=s.replace('top(y.dot(y))+120','top(y.dot(y))+132').replace('I(120)*(S+h+f)','I(132)*(S+h+f)')
s=s[:s.index('struct Row ')] + '''struct Row { Z c=0,g[15]{},credit=0; };
struct Cycle{int n=0; unsigned char index[31]{};};
using Seeds=vector<Cycle>;
Cycle load_cycle(int u,int m){
    Cycle r;
    do{need(u>0&&u<=m&&r.n<31);r.index[r.n++]=u-1;u=byte1();}while(u);
    need(r.n>=3);return r;
}
bool linearize(const Space& b,Chart& h,Row& row,const Cycle& r){
    Point* a[32];int n=r.n;
    need(n>=3&&n<=31);
    for(int i=0;i<n;i++){need(r.index[i]<b.count);a[i]=&h.w[r.index[i]];}
    a[n]=a[0];lists++;
''' +s[s.index('    if(!monotone(a,n))'):]
s=s.replace('    row.c=floorS(c);','''    row.c=floorS(c);
    if(n<=4){
        Z d=n==3?257858:253500;
        row.credit=small(I(num)*(2*d-num)*S/(2*I(den)*d));
        row.c+=row.credit;
    }''')
s=s.replace('if(linearize(b,ch,rows[a],k))a++;','if(linearize(b,ch,rows[a],load_cycle(k,b.count)))a++;')
s=s.replace('void exclude(const Space& b){','''#include "adaptive.h"
void exclude(Space b){
    leaves++;
    Seeds hints;''')
s=s.replace('Row r;bool valid=linearize(b,ch,r,k);','Cycle t=load_cycle(k,b.count);Row r;bool valid=linearize(b,ch,r,t);hints.push_back(t);')
s=s.replace('    need(sum>0&&c>0&&c*den>num*I(S)*sum);\n    leaves++;','''    if(sum>0&&c>(I(num)*S*sum)/den)return;
    // Intersection with the proved angle domain (the endpoints stay closed).
    auto& u=b.x[0];Z l=max(Z(0),u.c-u.r),h=min(15*S/64,u.c+u.r);
    if(l>h)return;
    u.c=(l+h)/2;u.r=max(h-u.c,u.c-l);
    test_leaf(b,hints);
''')
s=s.replace('    need(argc==8);','    need(argc==9);num=2*atoi(argv[8]);need(488900<=num&&num<=491200);begin_proof();')
s=s.replace('    printf("PASS %lld leaves','    finish_proof();\n    printf("PASS %lld leaves')
assert 'test_leaf(b,hints);' in s
Path('check.cpp').write_text(s)
# This primitive proposes multipliers only. No validity claim uses its accuracy.
shutil.copyfile('../a5/mini-input/vsolve.h','simplex.h')
