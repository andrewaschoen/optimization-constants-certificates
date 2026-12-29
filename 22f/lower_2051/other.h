#pragma once
#include "tent.h"
// Opposite material half seen at positive abscissa s, left tent inclination nu.
// BEYOND-TILT (12); retain both coordinate variations at the far end.
inline double pastTip(const TentHalf&L,double s,double nu,double t0){
    if(s<=0)return max(0.,t0);
    const auto& B=L.A;
    double j=max(0.,((B.l-B.y)/2).h);
    double zero=(I(max(t0,L.cap(0.)))-nu*I(s)).h;
    double a=min(j,s);
    auto point=[&](double b){return (I(L.cap(-b))-nu*(I(s)-b)).h;};
    double best=max({0.,zero,point(a)});
    if(a<=0)return min(best,max(0.,t0));
    double cap=L.cap(-a),c=max(0.,cap-B.v.l/2);
    double b=min(a,max(0.,j-c*c/B.l.h)); // trial only
    if(b<a){
       I y=B.y+2*I(b);
       double z=(I(B.v)+rt(sq(B.l)-sq(y))).h;
       double extra=max(B.v.h,z/2.);
       if((sq(y)*(1+sq(I(nu)))).l>=(sq(B.l)*sq(I(nu))).h)
           extra=max(B.v.h,(I(z)/2-nu*(I(s)-b)).h);
       best=min(best,max({0.,zero,point(b),extra}));
    }
    return min(best,max(0.,t0));
}
