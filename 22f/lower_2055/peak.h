#pragma once
#include "data.h"
// Peak split in Z, uniform upper on arclength r for each slice.
// Derivation in SPLIT 3.  Only call with z>v.h.
inline double r_upper(const Tdata& A,double z){
    I V0=A.K*(z-A.v)-pos(A.b)*(A.l-z)+pos(-A.b)*(z-A.v);
    double r=A.l.h;
    if(V0.l<=1.e-6)return r;
    if(V0.l>(A.J/2).h)return -1;
    I f=A.F/(4*A.a*V0),b=A.t/A.a,d0=z-A.v;
    I C=A.y+b*A.l-f;
    if((C-b*d0).l>1.e-6)
        r=min(r,(A.l-(sq(C)+sq(d0))/(rt(sq(C)+(1-sq(b))*sq(d0))+b*C)).h);
    // Also combine U,V at the peak to eliminate r.
    auto cost=[&](I v){return A.t*v+A.r*A.F/(4*v);};
    I V1=A.J/2;
    if(V1.l>1.e-6){
       I pay=mx(cost(V0),cost(V1));
       I X=A.y+(A.t*(A.H*z+V1)-pay)/(A.a*A.r+A.t*A.y);
       r=min(r,(A.l-len(pos(X),d0)).h);
    }
    return r;
}
// Direction of the supporting line to the semicircle.
inline double tangent(double Z,double r){
    return Z<=0 ? 0 : (r<=Z ? 16 : min(16.,Z/sqrt((r-Z)*(r+Z))));
}
struct Peak {
 const Tdata&A;
 static constexpr int MAX=20;
 int count=0;
 double coarse,cut[MAX],rad[MAX],upper;
 Peak(const Tdata& X):A(X),coarse(X.ccap()),upper(X.zcap()){
    if(A.F.l>.085)return; // heuristic
    for(int i=1;i<=MAX;++i){
       double z=upper-.0078125*i;
       if(z<=A.v.h)break;
       double r=r_upper(A,z);
       if(2*r>A.l.h)break;
       cut[count]=z;rad[count]=r;count++;
    }
 }
 double cost(double k)const{
    double crude=A.price(k,coarse);
    if(!count)return crude;
    double prev=upper,ans=-10;
    for(int i=0;i<count;++i){
       double z=cut[i],r=rad[i];
       if(r>=z){
          // Use an arbitrary tested pair of nonnegative prices, alpha>=gamma.
          double mid=(z+prev)*.5,alpha=tangent(mid,r);
          double gam=min(alpha,tangent(mid-A.v.mid(),A.l.h-r));
          I a=g(I(alpha)),b=g(I(gam));
          I bound=(b-1)*A.l+(a-b)*r+(2*I(k)-alpha-gam)*I(z,prev)+(I(gam)-k)*A.v;
          ans=max(ans,bound.h);
          if(ans>=crude)return crude;
       }
       prev=z;
    }
    ans=max(ans,A.price(k,(2*I(prev)-A.v).h));
    return min(ans,crude);
 }
};
