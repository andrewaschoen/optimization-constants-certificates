#pragma once
#include "tent.h"
// LOCAL-COST 1-3. On each side Z0 is the height for u=0 on the two halves,
// Z1 is the height bound for moving u over [0,w].
inline bool localRange(const Cut&c,double w,double lambda,double Z0,double Z1,
                 double M,double left,double right,int depth){
    auto b=c.bounds(left,right);
    if(!b.ok)return true;
    const auto& A=c.A;
    if(b.Q>=1.e9)return false;
    double m=c.m,e=b.e,s0=max(0.,b.s0),s1=b.s1;
    if(s1<0)return true;
    // Use positive scalar denominators for the two prefix/suffix gains.
    double d1=0,d2=0;
    if(s1>1.e-6)d1=max(0.,(sq(pos(-I(b.Yu)))/(2*I(s1))).l);
    I rest=A.l-s0;
    if(rest.h>1.e-6)d2=max(0.,(sq(pos(A.v-b.Yu))/(2*I(rest.h))).l);
    double D=max({d1,d2,(I(d1)+d2).l,(sq(A.v+2*pos(-I(b.Yu)))/(2*A.l)).l});
    double loss=min(right,c.dg);
    if(D>=2*w||(I(loss)-D+2*I(m)*Z1).h<M)return true;
    if((2*I(m)*pos(A.b)).h<=A.K.l && (I(lambda)*A.K).l>=pos(A.b).h){
        I R=pos(A.b)*w+sq(pos(A.b-w))/2;
        I post=A.v+(b.V+pos(A.b)*(I(D)-d1)+R)/A.K;
        I before=mn((I(s1)+b.Yu)/2,(c.R*s1-e)/(2*I(m)))-lambda*pos(A.y-s1-w);
        I z=mx(mx(post,before),Z0);
        if((I(loss)-D+2*I(m)*z).h<M)return true;
    }
    if(depth<=0)return false;
    double mid=(left+right)/2;
    return localRange(c,w,lambda,Z0,Z1,M,mid,right,depth-1)&&
           localRange(c,w,lambda,Z0,Z1,M,left,mid,depth-1);
}
inline bool localSupport(const Tdata&A,double m,double w,double lambda,double Z0,double Z1,int bits){
   if(m*lambda>=1||w<=0||w>=A.y.l)return false;
   Cut c(A,m);
   double M=(A.y+m*A.H-2*I(w)).l;
   double Zp=Z1;
   if((2*I(m)*pos(A.b)).h<=A.K.l){
      double Q=paidHeight(A,w,lambda);
      if(Q>=0)Zp=min(Zp,max(Z0,Q));
   }
   if((I(c.ar)+2*I(m)*Zp).h>=M)return false;
   c.bound(12);
   if((I(c.base)+2*I(m)*Z1).h<M)return true;
   if((I(c.base)+2*I(m)*Z0).h>=(A.y+m*A.H).l)return false;
   if((I(c.base)+2*I(m)*Zp).h<M)return true;
   if(!c.ready)return false;
   double left=max(c.ar,(I(M)-2*I(m)*Zp).l);
   if(left>c.top)return true;
   return localRange(c,w,lambda,Z0,Z1,M,left,c.top,bits);
}
inline bool local(const Tdata&A,const Tdata&B,int level){
    double w=up(((A.h-A.a)/2).h);
    if(w<1.e-5||w>A.a.h)return false;
    TentHalf R(A,level),L(B,level);
    for(double lambda:{.625,.5,.375,.75,.25,.875}){
      double r0=max(0.,R.height(0,lambda)),l0=max(0.,L.height(0,lambda)),Z0=max(r0,l0);
      auto support=[&](const TentHalf&G,double u,double z0,int bits){
         double Z=max(z0,G.height(u,lambda));
         for(int j=0;j<G.N;j++){
            double m=G.slopes[j];
            if(u>=.0625&&G.support[j]>(I(u)+I(m)*Z).h&&m*lambda<1)return m;
            if(localSupport(G.A,m,u,lambda,Z0,Z,bits))return m;
         }
         return 0.;
      };
      // quick predictions for slider allocation. All checks rerun.
      double lo=.00001,hi=w-.00001;
      for(int i=0;i<9;i++){
         double u=(lo+hi)/2;
         if(R.score(u,lambda,l0)>L.score(w-u,lambda,r0))lo=u;else hi=u;
      }
      double predict=(lo+hi)/2;
      auto verify=[&](double wr){
         double wl=up(w-wr);
         if(wr<=0||wl<=0||wr>=A.y.l||wl>=A.x.l||(I(wl)+wr).l<=((A.h-A.a)/2).h)return false;
         double ZR=max(l0,R.height(wr,lambda)),ZL=max(r0,L.height(wl,lambda)),Z=max(ZL,ZR);
         auto good=[&](const TentHalf&G,double u,double other,double z){
             for(int j=0;j<G.N;j++){
                double m=G.slopes[j];
                if(!G.rays(m,lambda,other,Z))continue;
                if(u>=.0625&&G.support[j]>(I(u)+G.charge(u,m,z,Z0)).h)return true;
                if(localSupport(G.A,m,u,lambda,Z0,z,level==3?8:4))return true;
             }
             return false;
         };
         return good(R,wr,wl,ZR)&&good(L,wl,wr,ZL);
      };
      if(verify(predict))return true;
      if(level==3){
          lo=max(.00001,predict-.14);hi=min(w-.00001,predict+.14);
          for(int j=0;j<10;j++){
             double u=(lo+hi)/2;
             if(support(R,u,l0,6)>0)lo=u;else hi=u;
          }
          if(verify(lo))return true;
          for(int j=-7;j<=7;j++)if(j&&verify(predict+.0125*j))return true;
      }
      if(level==1&&lambda==.50)break;
    }
    return false;
}
