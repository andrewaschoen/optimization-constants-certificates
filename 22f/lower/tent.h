#pragma once
#include "dual.h"
// PAID-HEIGHT (1)-(2). Negative return means unavailable.
inline double paidHeight(const Tdata&A,double w,double lambda){
   if(w<0||w>=A.y.l-1.e-6)return -1;
   I b=pos(A.b),C=A.F/(4*(A.a+A.t)),U=A.J/2;
   if((I(lambda)*A.K).l<b.h)return -1;
   double c=w;
   if(U.l>1.e-6)c=max(w,(A.y-C/U).l);
   auto R=[&](double v){return b*v+sq(pos(b-v))/2;};
   I E=mn(U,C/(A.y-w))+R(w);
   I G=U+R(c)-lambda*A.K*(I(c)-w);
   return (A.v+mx(G,E)/A.K).h;
}
struct TentHalf {
 const Tdata&A;
 double maxZ,corner,top;
 I f,posb;
 static constexpr double slopes[]={.625,.75,.875,.5,1.,.375,.6875,.8125,.9375,.5625,.4375};
 double support[11],basic[11];
 // TENT-REVIEW (E), only under the single uniform condition
 // eliminating the first endpoint. Valid on the entire trial range.
 double strong(double w)const{
    I d=A.y-w;
    I temp=(sq(A.l)-sq(A.y)-sq(A.v)+2*A.y*w)/(2*A.l);
    I qt=A.l-temp,den=4*(A.a*d+A.t*qt);
    if(den.l<1.e-6)return 1.e6;
    return max(A.v.h,(A.v+(A.F/den+A.b*temp)/(A.K+A.b*A.v/A.l)).h);
 }
 double sharpCorner=0,sharpTop=1.e6;
 void setupSharp(){
   if(A.b.l<0||A.r.l<.01||A.l.l<.01||A.y.l<.01)return;
   double lo=0,hi=A.y.l-1.e-5;
   // Scalar search only. Revalidate the chosen abscissa.
   for(int i=0;i<10;i++){
     double x=(lo+hi)/2;
     double l=A.l.h,y=A.y.l,X=(l*l-y*y-A.v.l*A.v.l+2*y*x)/(2*l);
     double V=A.v.h+(A.F.h/(4*(A.a.l*(y-x)+A.t.l*(l-X)))+A.b.h*X)/A.K.l;
     if(V<maxZ)lo=x;else hi=x;
   }
   if(lo<=0||lo>=A.y.l-1.e-6||
         (A.r*(A.a+A.t)*(A.y-lo)-A.t*A.J/2).l<0)return;
   sharpCorner=lo;
   sharpTop=max(maxZ,strong(lo));
 }
 // TENT-REVIEW (B), price for the right-hand cap and the other half
 double charge(double w,double m,double T,double other,double paid=-1)const{
     assert(w>=.0625&&A.l.h>0);
     I v(A.v.h),l(A.l.h),upper(max(A.v.h,T));
     I t=mn(upper,(v+m*l)/2);
     double bound=(m*t-t*(t-v)/l).h;
     if(paid>=0&&(2*I(m)*posb).h<=A.K.l)
          bound=min(bound,(m*(I(paid)+posb/(8*A.K))).h);
     return max({up(m*other),(m*upper-(I(w)-.0625)).h,bound});
 }
 int N;
 // Corner is only a trial abscissa. Use global height if unavailable.
 double cap(double w)const{
    return (A.v+(f/(A.y-w)+posb*(A.l-A.y+w))/A.K).h;
 }
 TentHalf(const Tdata&a,int level): A(a),maxZ(shortHeight(a)),corner(0),top(maxZ),
      f(a.F/(4*(a.a+a.t))),posb(pos(a.b)),N(level>=2?11:6){
    double p=posb.h,D=(maxZ-A.v.h)*A.K.l-p*A.l.h;
    double den=D+sqrt(D*D+4*f.h*p);
    if(den>1e-8){
       double z=A.y.l-2*f.h/den;
       if(z>0&&z<A.y.l-1e-6){corner=z;top=max(maxZ,cap(corner));}
    }
    setupSharp();
    for(int j=0;j<N;j++){
       double m=slopes[j];
       Cut c(A,m);
       c.bound(level>=2?12:9);
       basic[j]=((A.y+m*A.H-c.base)/2).l;
       support[j]=((A.y+m*A.H-c.low(level>=2?18:7,.125))/2).l;
    }
 }
 double height(double w,double lambda)const{
    double z=maxZ;
    if(w<corner)z=min(z,max(cap(w),(I(top)-lambda*(I(corner)-w)).h));
    if(w<sharpCorner)z=min(z,max(strong(w),(I(sharpTop)-lambda*(I(sharpCorner)-w)).h));
    return z;
 }
 // Check trial rays on the opposite upper arc.
 bool rays(double m,double lambda,double w0,double Z)const{
    if(m*lambda>=1||2*Z>A.H.l)return false;
    I d=(1-I(lambda)*m)/(I(lambda)+m);
    I D=A.x*(A.H-Z)-A.H*w0,T=-A.x*w0-I(Z)*(A.H-Z);
    if((A.H+d*A.x-2*d*w0).l>0)T=T+sq(I(w0));
    return ((1+sq(d))*A.F).h<(4*d*(D+d*T)).l;
 }
 // For fixed widths on both sides use (1) and (3).
 bool verify(double w,double other,double lambda,double Z,double all,double opp)const{
    if(w<.0625||w>=A.y.l||Z<0||all<Z)return false;
    double paid=paidHeight(A,w,lambda);
    for(int j=0;j<N;j++){
       double m=slopes[j];
       if((support[j]>(I(w)+m*I(Z)).h||support[j]>(I(w)+charge(w,m,Z,opp,paid)).h)&&rays(m,lambda,other,all))return true;
    }
    return false;
 }
 // Heuristic to choose a width in the allocation.
 double score(double w,double lambda,double opposite)const{
    double z=max(height(w,lambda),opposite),s=-10;
    double paid=paidHeight(A,w,lambda);
    if(paid>=0)z=min(z,max(opposite,paid+.0625*posb.h));
    for(int j=0;j<N;j++){
       double m=slopes[j];
       if(m*lambda<1)s=max(s,support[j]-m*z-w);
    }
    return s;
 }
};
inline bool tent(const Tdata&A,const Tdata&B,int level){
 double w=up(((A.h-A.a)/2).h);
 if(w<.125)return false;
 TentHalf R(A,level),L(B,level);
 for(double lambda:{.625,.875,.5,.375,.75,.25}){
    double r0=max(0.,R.height(0,lambda)),l0=max(0.,L.height(0,lambda));
    double lo=.0625,hi=w-.0625;
    for(int i=0;i<8;i++){
       double m=(lo+hi)/2;
       if(R.score(m,lambda,l0)>L.score(w-m,lambda,r0))lo=m;else hi=m;
    }
    double wr=(lo+hi)/2,wl=up(w-wr);
    if((I(wl)+wr).l<=((A.h-A.a)/2).h)continue;
    double ZR=max(l0,R.height(wr,lambda)),ZL=max(r0,L.height(wl,lambda));
    double Z=max(ZL,ZR);
    if(R.verify(wr,wl,lambda,ZR,Z,l0)&&L.verify(wl,wr,lambda,ZL,Z,r0))return true;
    if(level==1&&lambda==.5)break;
 }
 return false;
}
