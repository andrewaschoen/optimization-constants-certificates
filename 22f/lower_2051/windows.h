#pragma once
#include "local.h"
#include "step.h"
// ANNULAR (2)-(3), with 25/16 as a lower bound for pi/2.
inline bool annular(const Tdata&A,const Tdata&B,double w,double zl,double need,int level){
   if(need<0)return true;
   if(level==0)return false;
   double m=.5;
   // The caller already certified the m=.5 support.
   for(double v:{.015625,.03125,.0625,.125,.1875,.25,.375})
      if(A.support(v,A.G)>up(v*zl)){m=v;break;}
   double d=(I(need)/(1.5625-2*m)).h;
   auto test=[&](double n){
      double S=(I(w)+n*I(zl)+g(I(n))*d).h;
      if(S>=A.x.h||S>=(n*A.H).h)return false;
      return actual(A,B,n,S);
   };
   for(double n:{.875,.75,1.,.625,1.125,.5,1.25,.9375,.8125,.6875,1.375})
      if(test(n))return true;
   if(level>=3)for(int i=14;i<50;i++)if(test(i/32.))return true;
   return false;
}
// One-sided windows, WINDOWS 2 and 4.
inline bool stagger(const Tdata&A,const Tdata&B,double w,int level){
   if(w<=0)return true;
   if(w>=A.x.l)return false;
   double zl=shortHeight(B),Z=max(zl,shortHeight(A));
   double dr=(A.G/(2*(rt(sq(A.H)+A.G)+A.H))).h;
   if(!(A.support(.5,A.G)>up(.5*zl)))return false;
   if(!(A.support(.5,A.G)>(.5*(I(Z)+dr)).h))return false;
   if((zl/A.H+w/A.x).h>=1)return false;
   double need=(A.p-len(A.x-w,zl)-len(w,A.H-zl)).h;
   if(!annular(A,B,w,zl,need,level))return false;
   auto check=[&](double n){
      I an=(n*A.v-A.y+rt(sq(A.y+n*A.v)+(1+sq(I(n)))*(sq(A.l)-sq(A.y)-sq(A.v))))/2;
      double C=max({(I(w)+n*I(zl)).h,min(an.h,cornerSupport(A,w,n)),(n*(I(Z)+dr)).h});
      if(B.support(n,B.J)<=C)return false;
      return actual(A,B,n,C);
   };
   for(double n:{.75,.625,.875,.5,1.,.375,.6875,.8125})if(check(n))return true;
   if(level>=2)for(int i=28;i<=80;i++)if(check(i/64.))return true;
   return false;
}
inline bool oneTent(const TentHalf&R,const TentHalf&L,double w,int level){
   auto& A=R.A;
   auto& B=L.A;
   if(w<=0)return true;
   if(w>=A.y.l)return false;
   for(double lambda:{.5,.625,.375,.75,.25,.875}){
      double ZL=max(0.,min(L.height(0,lambda),shortHeight(B)));
      double Z0=max(ZL,min(R.height(0,lambda),shortHeight(A)));
      double Z=max(ZL,min(R.height(w,lambda),shortHeight(A)));
      bool opp=false;
      for(double n:{.5,.625,.375,.75,.25,.875,1.}){
         if(B.support(n,A.F)>up(n*Z0)&&L.rays(n,lambda,w,Z)){opp=true;break;}
      }
      if(!opp)continue;
      for(int j=0;j<R.N;j++){
         double m=R.slopes[j];
         if(!R.rays(m,lambda,0,Z))continue;
         if(w>=.0625&&R.support[j]>(I(w)+R.charge(w,m,Z,ZL,paidHeight(A,w,lambda))).h)return true;
         if(localSupport(A,m,w,lambda,Z0,Z,level==3?8:4))return true;
      }
   }
   return false;
}
inline bool windows(const Tdata&A,const Tdata&B,int level){
  double w=up(((A.h-A.a)/2).h);
  if(w<=.01)return false;
  if(stagger(A,B,w,level)||stagger(B,A,w,level))return true;
  TentHalf R(A,level),L(B,level);
  auto window=[&](const TentHalf& R,const TentHalf& L,double wr){
     double wl=up(w-wr);
     if(wl<=0||wr<=0||wl>=R.A.x.l||wr>=R.A.y.l||(I(wl)+wr).l<=((A.h-A.a)/2).h)return false;
     return (stagger(R.A,L.A,wl,level)||oneTent(L,R,wl,level))&&
            (stagger(L.A,R.A,wr,level)||oneTent(R,L,wr,level));
  };
  auto run=[&](const TentHalf& R,const TentHalf& L){
     double lo=0,hi=w;
     for(int i=0;i<(level==3?10:6);i++){
        double left=(lo+hi)*.5;
        if(stagger(R.A,L.A,left,level))lo=left;else hi=left;
     }
     if(lo>0&&window(R,L,up(w-lo)))return true;
     if(level>=2)for(double f:{.25,.50,.375,.125,.625,.75})if(window(R,L,w*f))return true;
     return false;
  };
  if(A.F.mid()>A.G.mid())return run(R,L)||run(L,R);
  return run(L,R)||run(R,L);
}
