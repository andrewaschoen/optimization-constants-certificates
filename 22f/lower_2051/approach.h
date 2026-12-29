#pragma once
#include "tent.h"
#include "prefix.h"
// PROPAGATION (3)-(4). Price the unavoidable excess horizontal travel
// after the right-hand maximizer. Cut the increasing cap at a trial c.
struct Approach {
 const TentHalf&R;
 const Tdata&A;
 double g,w;
 double corner=0,val=0,tail=0;
 I chi,b;
 Approach(const TentHalf&r,const Prefix&P,double width):R(r),A(r.A),g(P.w),w(width){
   chi=I((A.l-A.y-2*I(w)).l);
   b=I(pos(-A.b).l);
   double f=R.f.h,u=A.J.h/2,p=R.posb.h;
   double den=u+sqrt(u*u+4*f*p);
   double c=den>1.e-8?A.y.l-2*f/den:0.;
   if(!(c>g&&c<A.y.l-1.e-6))return;
   corner=c;
   val=R.cap(g);
   tail=max(R.cap(c),(A.v+(A.J/2+R.posb*A.l)/A.K).h);
 }
 // Extend the two quadratic pieces to enclosing ranges.
 double gain(double m)const{
   I a=I(m)/A.K;
   double hi0=min(g,max(0.,-chi.l/2));
   double old=(I(hi0)*pos(1-a*b)).h;
   I lin=1-3*a*(chi+b);
   I fresh=sq(pos(lin))/(16*a)-a*(sq(chi)/2+b*chi);
   return max(old,fresh.h);
 }
 double height(double lambda)const{
   if(corner<=g)return 100.;
   return max(val,(I(tail)-lambda*(I(corner)-g)).h);
 }
 // Left height supplied by BD, nu K>=|beta| and slope guards
 // inherited from firstSame. May always fall back to v for Y<=v.
 double leftSupport(double m)const{
    I t=mn(A.J/2,R.f/(A.y-g));
    I rho=A.b*g+sq(pos(A.b-g))/2;
    return (I(g)+m*(A.v+pos(t+rho)/A.K)).h;
 }
};
// PROPAGATION (1). n is already known to give axis support.
inline bool leftRay(const Tdata&A,double m,double nu,double n,double z0){
   if(m*nu>=1)return false;
   I d=(1-I(m)*nu)/(I(m)+nu);
   if(d.l>=n)return true;
   d=mn(d,n);
   if(d.l<=0)return false;
   return ((1+sq(d))*A.F).h<(4*d*(A.x-d*z0)*(A.H-z0)).l;
}
// REFLECT-REVIEW (A), or the older direct polar test at the right
// origin alone, whose actual BC ellipse clearance was proved separately.
inline bool rightRay(const TentHalf&L,const Tdata&A,double n,double lambda,
                     double m,double g,double right){
   if(n*lambda>=1)return false;
   if(1-n*lambda>=n+lambda)return true;
   I d=(1-I(n)*lambda)/(I(n)+lambda);
   if(d.l>=m||(d*(A.H+m*A.y)).l>=A.arc(m))return true;
   return L.rays(n,lambda,g,right);
}

