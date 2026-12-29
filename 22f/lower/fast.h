#pragma once
#include "dual.h"
#include "peak.h"
// Precalculate only the low penalties needed, try the best slope.
// All slope candidates are fixed dyadics. Order and scores have no proof role.
struct Fast {
 const Tdata&A;const Tdata&B;
 Peak peak;
 static constexpr double ns[]={.5,.625,.375,.75,.5625,.4375,.6875,.3125,.8125};
 double low[9]={},coarse[9]={},Z;
 int N,bits,depth;
 Fast(const Tdata& a,const Tdata& b,int level):
    A(a),B(b),peak(a),Z(a.zcap()),N(level==1?4:9),bits(level==1?8:12),depth(level==1?3:6){
    for(int i=0;i<N;i++){
        double n=ns[i];
        low[i]=coarse[i]=1.e8;
        if(!angular(B,n,Z))continue;
        Cut L(B,n);
        L.bound(bits);
        coarse[i]=L.base;low[i]=L.low(level==1?5:10);
    }
 }
 bool high(double m)const{
    if(!angular(A,m,Z))return false;
    Cut R(A,m);
    double best=-1.e9;
    int j=0;
    double slope=A.K.mid()-min(.60,A.ccap());
    for(int i=0;i<N;i++){
        double score=slope*ns[i]-low[i];
        if(score>best)best=score,j=i;
    }
    if(low[j]>1.e6)return false;
    double n=ns[j],k=m+n;
    double M=(2*A.a+k*A.K-A.h-low[j]).l;
    double price=peak.cost(k);
    if(up(R.ar+price)>=M)return false;
    if(up(R.base+price)<M)return true;
    R.bound(bits);
    if(up(R.base+price)<M)return true;
    if(!R.ready)return false;
    double left=dn(M-price);
    if(left>R.top)return true;
    return highRange(R,k,M,left,R.top,depth);
 }
 bool solve(int level)const{
    for(double m:{.875,.6875,1.,.5625})if(high(m))return true;
    if(level>1)for(double m:{.75,.9375,.8125,.625,.5,.4375})if(high(m))return true;
    return false;
 }
};
