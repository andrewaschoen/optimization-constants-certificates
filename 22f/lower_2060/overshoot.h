#pragma once
#include "data.h"
// Point d on the horizontal projection of a half with negative b.
inline bool incompatible(const Tdata& A,int level){
 if(A.b.h>=0||A.F.l>.13)return false;
 I a=A.a,t=A.t,gap=sq(A.l)-sq(A.y),K=A.K;
 auto tryr=[&](double frac){
    I r=A.y*frac,q=A.y*(1-I(frac));
    I h=rt(gap*(1-sq((q-r)/A.l)))/2;
    auto check=[&](I b,I bmax){
       I U=a*r+t*len(r,b);
       I V=-A.b*len(q,A.v+bmax)-K*(A.v+bmax);
       return (4*U*V).l>A.F.h;
    };
    if(check(0,h))return true;
    if(level<2)return false;
    return check(0,h*.75)&&check(h*.75,h);
 };
 for(double x:{.0625,.125,.25})if(tryr(x))return true;
 if(level>1)for(int i=1;i<=12;i++)if(tryr(i/32.))return true;
 return false;
}
inline double cornerSupport(const Tdata&A,double w,double n){
    I P0=A.v+(A.F/(4*(A.a+A.t)*A.y)+pos(A.b)*(A.l-A.y))/A.K;
    I Pw=A.v+(A.F/(4*(A.a+A.t)*(A.y+w))+pos(A.b)*(A.l-A.y-w))/A.K;
    return max((n*P0).h,(w+n*Pw).h);
}
