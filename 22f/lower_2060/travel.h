#pragma once
#include "tent.h"
#include "prefix.h"
// BOTH-SIDES secs 1-3. nu >= 3/16. Test high/low total D separately.
// All intermediate abscissae are proposals, accepted only after interval tests.
struct Travel {
 const TentHalf&R;
 const Tdata&A;
 const Prefix&P;
 double w;
 static constexpr double nu0=.1875;
 Travel(const TentHalf&r,const Prefix&p,double width):R(r),A(r.A),P(p),w(width){}
 void check(double D,double lambda,int level,bool ok[])const{
   if(A.t.l<.15||P.w>=A.y.l-1.e-6||P.w<=0||D<=0)return;
   I e(max(0.,(A.l-A.y-D).l)),b=R.posb,H=A.a+A.t;
   auto price=[&](double X){
       I d=A.y-X,q=A.t+e/2;
       I V=A.F/(4*((H+e)*d+e*q));
       I k=(d+q)*V/(H*d);
       return (A.v+(V+b*X+sq(pos(k+b-X))/2)/A.K).h;
   };
   double G=P.w, g0=max(0.,(I(w)-I(max(P.loss,D))/2).h);
   double Z=g0==0?0.:max(0.,R.height(g0,lambda));
   bool any=false;
   for(int j=0;j<R.N;j++)if(!ok[j]&&(2*I(R.slopes[j])*b).h<=A.K.l&&
          (g0==0||(I(g0)+R.slopes[j]*I(Z)).h<R.basic[j]))any=true;
   if(!any)return;
   double xl=min(0.,((A.y-A.l)/2).l);
   double M=max({A.v.h,(I(price(xl))+nu0*I(xl)).h,price(0.),price(G)});
   double rest=R.maxZ;
   // Select a corner by locating the switch with the constant cap.
   double lo=G,hi=A.y.l-1.e-5;
   for(int i=0;i<(level>=2?8:5);i++){
      if(hi<=lo)break;
      double c=(lo+hi)/2;
      if(price(c)<R.maxZ)lo=c;else hi=c;
   }
   for(double c:{lo,hi})if(c>G&&c<A.y.l-1.e-6){
      rest=min(rest,(I(max(price(c),R.maxZ))-lambda*(I(c)-G)).h);
   }
   M=max(M,rest);
   for(int j=0;j<R.N;j++){
      if(ok[j])continue;
      double m=R.slopes[j];
      if((2*I(m)*b).h>A.K.l)continue;
      if(g0>0&&(I(g0)+m*I(Z)).h>=R.basic[j])continue;
      if((I(w)+m*I(M)-(.5-m*b/A.K)*P.loss).h<R.basic[j])ok[j]=true;
   }
 }
};
