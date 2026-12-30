#include "dual.h"
#include "polar.h"
#include "step.h"
#include "fast.h"
#include "tent.h"
#include "local.h"
#include "windows.h"
#include "asym.h"
#include "disk.h"
#include "orbit.h"
#include "single.h"
#include "doubleh.h"
#include <cstdlib>
using namespace std;
int test(const Tdata&A,const Tdata&B,int level){
  if(incompatible(A,level)||incompatible(B,level))return 13;
  if(variation(A,B,.5625,.5625,0)||variation(A,B,.75,.6875,0))return 1;
  if(variation(A,B,.625,.5,1)||variation(A,B,.875,.625,1))return 2;
  if(findpolar(A,B,0))return 3;
  bool tightened=false;
  if(double_horizontal::test(A,B,level,true,&tightened))return tightened?22:21;
  if(bent(A,B,.5)||bent(A,B,.625)||step(A,B,.5,.75))return 4;
  if(slant(A,B,up(((A.h-A.a)/2).h),level)||slant(B,A,up(((A.h-A.a)/2).h),level))return 16;
  if(diskTest(A,B,level)||diskTest(B,A,level))return 18;
  if(stagger(A,B,up(((A.h-A.a)/2).h),level)||stagger(B,A,up(((A.h-A.a)/2).h),level))return 15;
  if(level<1)return 0;
  if(tent(A,B,level))return 8;
  if(Fast(A,B,level).solve(level))return 5;
  if(findpolar(A,B,2))return 6;
  if(asym(A,B,level))return 17;
  if(tryOrbit(A,B,level)||tryOrbit(B,A,level))return 19;
  if(single_gate::test(A,B,level)||single_gate::test(B,A,level))return 20;
  if(level<2)return 0;
  if(local(A,B,level))return 14;
  if(windows(A,B,level))return 15;
  // Tilted diagnostics are not used in this sweep.
  for(double n:{.375,.50,.625,.75,.875}){
    if(bent(A,B,n)||step(A,B,n,n+.125)||step(A,B,n,n+.5))return 7;
  }
  if(findpolar(A,B,6))return 9;
  if(level<3)return 0;
  if(findpolar(A,B,18))return 11;
  return 0;
}
void sample(int N){
  mt19937_64 rng(3456);
  auto u=[&](){return generate_canonical<double,53>(rng);};
  int passed[23]={},bad=0,legal=0;
  for(int i=0;i<N;i++){
    double L=target/1000.,T=(L*L-1)/(2*L),t0=(5-L*L)/(2*L),t=t0+(T-t0)*u()*(u()<.65?.57:1.),a=gd(t),p=(L+t)/2,
       d=(2*u()-1)*.134,b=(2*u()-1)*(u()<.85?.18:.46),v=u()<.75?0:.08*u(),H=gd(b)+v;
    double xm=min({sqd(p+d)-H*H,1+sqd(p-d-t)-H*H,sqd(p-d-t-b)-v*v}),
        ym=min({sqd(p-d)-H*H,1+sqd(p+d-t)-H*H,sqd(p+d-t+b)-v*v});
    if(xm<=0||ym<=0||sqrt(xm)+sqrt(ym)<a)continue;
    double o=a/2-sqrt(ym)+u()*(sqrt(xm)+sqrt(ym)-a);
    Box z; z.X[0]=t;z.X[1]=(L+t)*d-a*o;z.X[2]=(L-t)*d+a*o;z.X[3]=b;z.X[4]=v;
    Tdata A;
    if(!A.set(z))continue;
    legal++;
    int c=test(A,A.flip(),3);passed[c]++;
    if(!c&&bad++<8){cout<<"bad "<<t<<' '<<d<<' '<<o<<' '<<b<<' '<<v<<" F,G,J ";A.F.show();A.G.show();A.J.show();cout<<endl;}
  }
  cout<<"end N "<<N<<" legal "<<legal<<" bad "<<bad<<" test counts";
  for(auto n:passed)cout<<' '<<n;cout<<endl;
}
#include "tree.h"
int main(int argc,char** argv){
 assert(fegetround()==FE_TONEAREST);
 cout<<setprecision(17);
 if(argc>2){target=atoi(argv[1]);argc--;argv++;cout<<"Target "<<target<<"/1000"<<endl;}
 if(argc>1&&string(argv[1])=="tree")return cover(argc,argv);
 sample(argc>1?atoi(argv[1]):20000);
 cout<<"cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
}
