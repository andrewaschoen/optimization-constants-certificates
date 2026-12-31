#pragma once
#include "windows.h"

// TILT sections 3-5. All search heuristics lead to a verified
// candidate normalized contribution w, which may be zero.
struct Tilt {
  const TentHalf &R,&L;
  const Tdata &A;
  double best=0;
  int level;
  Tilt(const TentHalf& R0,const TentHalf& L0,int k):
    R(R0),L(L0),A(R.A),level(k){}

  bool trial(double lambda,double z0,double w,int lim)const{
     if(w<=0||w>=A.y.l)return false;
     for(double r:{.125,.25,.0625,.1875,.3125,.375,0.,.5}){
        if(lim==1&&r==.0625)break;
        // q is exact for these dyadics, g is inflated upwards.
        double q=1+r*r,g=up(q*w);
        if(g>=A.y.l-1e-7||lambda*r>=1)continue;
        double Z=max(z0,R.height(g,lambda));
        bool opp=false;
        for(double n:{.5,.625,.375,.75,.25,.875,1.,.5625,.6875}){
           if(L.A.support(n,A.F)>up(n*z0)&&L.rays(n,lambda,g,Z)){
              opp=true;break;
           }
        }
        if(!opp)continue;
        // At c=g this check always succeeds. Any smaller c must
        // revalidate c+r*(T-z0)>=g using the interval expression.
        auto testCap=[&](double c,double gamma,double T){
           T=max(z0,T);
           if(c<0||c>g||T<0||gamma<0)return false;
           if(c<g&&(I(c)+r*(I(T)-z0)).l<g)return false;
           for(int j=0;j<R.N;j++){
              double m=R.slopes[j];
              if(m<r)continue;
              double delta=(I(q)-2*(I(m)-r)*gamma).l;
              if(delta<0)continue;
              // TILT-AUDIT (I): the whole clipped credit is retained.
              double s=R.support[j];
              // Equivalent right side of TILT (9).
              if(s>(I(g)+r*I(z0)+(I(m)-r)*T).h&&R.rays(m,lambda,0,Z))return true;
           }
           return false;
        };
        auto attempt=[&](bool paid){
           double gamma=paid?(R.posb/A.K).h:0.;
           double c=g;
           for(int i=0;i<(r==0?1:(lim>1?3:2));i++){
              if(!(c>0&&c<=g))break;
              double t=paid?paidHeight(A,c,lambda):R.height(c,lambda);
              if(paid&&t<0.)break;
              if(testCap(c,gamma,t))return true;
              if(t<=z0)break;
              double y=g-r*(t-z0);
              // Choose a proposal only. No inference from failed checks.
              c=(i==0?max(.00001,y+.0005):min(g,y+.00002));
           }
           return false;
        };
        if(attempt(true)||attempt(false))return true;
     }
     return false;
  }
  void run(double maxGoal){
     for(double lambda:{.625,.5,.75,.375,.875,.25,.5625,.6875,.4375}){
        if(level==1&&lambda==.375)break;
        double z0=max({0.,L.height(0,lambda),R.height(0,lambda)});
        if(trial(lambda,z0,maxGoal,level)){best=maxGoal;break;}
        double lo=best,hi=min(maxGoal,A.y.l);
        for(int i=0;i<(level==1?5:(level==2?7:10));i++){
           if(hi-lo<.00002)break;
           double mid=.5*(lo+hi);
           if(trial(lambda,z0,mid,level))lo=mid;else hi=mid;
        }
        best=lo;
     }
  }
};
inline bool tilt(const Tdata&A,const Tdata&B,int level){
    I w=(A.h-A.a)/2;
    if(w.h<=0)return false;
    TentHalf R(A,level),L(B,level);
    Tilt x(R,L,level),y(L,R,level);
    x.run(up(w.h));
    if(x.best>w.h)return true;
    y.run(up(up(w.h-x.best)));
    return (I(x.best)+y.best).l>w.h;
}
