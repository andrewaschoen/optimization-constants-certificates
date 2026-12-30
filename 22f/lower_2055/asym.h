#pragma once
#include "tilt.h"
#include "other.h"
#include "prefix.h"
#include "null-prefix.h"
#include "reflect.h"
#include "contact.h"
#include "travel.h"
#include "approach.h"
#include "pair.h"
// ASYMMETRIC and PREFIX. Independent right / left windows.
struct Asym {
   const TentHalf &R,&L;
   const Tdata&A;
   int level;
   NullTable prices;
   static constexpr double lambdas[]={.5,.625,.75,.375,.875,.96875,.25,.9375,.5625,.6875,.4375,.8125,.1875,.125,.0625,1.};
   Asym(const TentHalf&r,const TentHalf&l,int k):R(r),L(l),A(r.A),level(k),prices(r.A,k){}
   bool allow(double w,PairArms*choice=nullptr)const{
      if(w<=0)return true;
      if(w>=A.y.l-1.e-6)return false;
      Prefix P(A,w,level);
      prices.apply(A,w,P);
      double g=P.w;
      // A later supplier at Y>=v has paid P.loss by that point.
      // Keep the actual window before the end of the prefix out of play.
      if(!prefixInside(A,P,g))return false;
      if(choice)choice->g=g;
      if(g<=0)return true;
      if(stagger(L.A,A,g,level))return true;
      const int N=level>=3?16:(level>=2?8:4);
      double t0[16],O[16],O1[16];bool done[16]={};
      double same[11],arc[11],gain[11],left[11];
      Approach Q(R,P,w);
      for(int j=0;j<R.N;j++){
         double m=R.slopes[j];
         same[j]=firstSame(R,w,m,P,level);
         arc[j]=A.support(m,A.G);
         gain[j]=Q.gain(m);
         left[j]=Q.leftSupport(m);
      }
      for(int i=0;i<N;i++){
         double a=lambdas[i],right=max(0.,R.height(g,a)),axis=max(0.,R.height(0.,a));
         double M=paidHeight(A,g,a);
         // Cover the ENTIRE prefix through P.s without any price.
         // M covers later Y>=v with the residual price, and Y<v directly.
         double M1=max(M,(I(P.s)*::g(I(a))-a*(A.y-g)).h);
         I top(max(A.v.h,right)),v(A.v.h),l(A.l.h);
         double top2=Q.height(a);
         bool available[11],paid[11],step[11],travel[11]={};
         bool any=false;
         for(int j=0;j<R.N;j++){
            double m=R.slopes[j];
            I t=mn(top,(v+m*l)/2);
            available[j]=((I(R.support[j])-w-m*t+t*(t-v)/l).l>0||
                          (I(R.basic[j])-g-m*top).l>0);
            paid[j]=M>=0&&(2*I(m)*R.posb).h<=A.K.l&&(
                (I(R.support[j])-w-m*I(M)).l>0||
                (I(R.basic[j])-g-m*I(M1)).l>0);
            bool ordinary=(I(g)+m*top).h<arc[j];
            step[j]=same[j]<=1&&(ordinary||
                (Q.corner>g&&left[j]<arc[j]&&g<arc[j]&&(I(gain[j])+m*I(top2)).h<arc[j]));
            if(available[j]||paid[j]||step[j])any=true;
         }
         if(!any&&level>=2){
            Travel tr(R,P,w);
            tr.check(.09375,a,level,travel);
            if(level>=3){tr.check(.046875,a,level,travel);tr.check(.15625,a,level,travel);}
            for(int j=0;j<R.N;j++)if(travel[j])any=true;
         }
         if(!any)continue;
         for(int k=0;k<N;k++){
            double nu=lambdas[k];
            if(!done[k]){
               done[k]=true;
               t0[k]=L.height(0.,nu);
               O[k]=pastTip(L,max(0.,dn(w-.0625)),nu,t0[k]);
               O1[k]=pastTip(L,g,nu,t0[k]);
            }
            double z0=max(axis,t0[k]),n=0;
            for(double q:{.125,.1875,.25,.3125,.375,.4375,.50,.5625,.625,.6875,.75,.875,1.})
               if(L.A.support(q,A.F)>up(q*z0)){n=q;break;}
            if(n==0||n*a>=1)continue;
            for(int j=0;j<R.N;j++){
               bool split=step[j]&&nu>=same[j];
               if(!split&&!available[j]&&!(travel[j]&&nu>=Travel::nu0)&&
                  (!paid[j]||(nu*A.K).l<R.posb.h))continue;
               double m=R.slopes[j];
               if(!leftRay(A,m,nu,n,z0)||!rightRay(L,A,n,a,m,g,right))continue;
               double s0=(I(g)+m*I(O1[k])).h;
               if(choice&&split&&s0<arc[j]&&
                   ((1-I(m)*nu)*g+m*I(max(0.,t0[k]))).h<A.support(m,A.J))
                  choice->add(j,s0);
               if((I(w)+m*I(O[k])).h<R.support[j]||s0<R.basic[j]||
                  (s0<arc[j]&&firstOther(R,L,w,nu,m,t0[k],s0))||
                  reflected(R,L,g,nu,m,t0[k],O1[k],level))return true;
            }
         }
      }
      return false;
   }
   double range(double w)const{
      if(allow(w))return w;
      double l=0,h=min(w,A.y.l);
      for(int i=0;i<(level==3?12:(level==2?8:5));i++){
         double p=(l+h)/2;
         if(allow(p))l=p;else h=p;
      }
      return l;
   }
};
inline bool asym(const Tdata&A,const Tdata&B,int level){
    I w=(A.h-A.a)/2;
    if(w.h<=0)return false;
    TentHalf R(A,level),L(B,level);
    Asym x(R,L,level),y(L,R,level);
    PairArms P,Q;
    double a=x.range(up(w.h));
    if(a>w.h)return true;
    double b=up(up(w.h-a));
    if((I(a)+b).l<=w.h)return false;
    if(y.allow(b,level>=2?&Q:nullptr))return true;
    b=y.range(up(w.h));
    if(b>w.h)return true;
    a=up(up(w.h-b));
    if((I(a)+b).l<=w.h)return false;
    if(x.allow(a,level>=2?&P:nullptr))return true;
    return level>=2&&pairCheck(A,B,P,Q,up(w.h),level);
}

