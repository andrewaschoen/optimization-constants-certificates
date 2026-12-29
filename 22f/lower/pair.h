#pragma once
#include "tent.h"
// PAIRED-SIGNED, crossed assignment only. Each retained upper threshold
// belongs to a complete choice of arms with the other conditions checked.
struct PairArms {
    double g=0;
    double U[11];
    PairArms(){for(double &u:U)u=10.;}
    void add(int j,double u){U[j]=min(U[j],u);}
};
struct PairCharge {
    const Tdata&A;
    double m,upper,g,base;
    I c,lambda,chi,B1,a2;
    PairCharge(const Tdata&d,const PairArms&r,int j):A(d),m(TentHalf::slopes[j]),
             upper(r.U[j]),g(r.g),base(d.support(m,d.J)){}
    bool price(double k,double a0,double a1){
       if(k<.001||k<pos(A.b).h)return false;
       I A0=::g(I(a0)),A1=::g(I(a1)),B0=A0-1;B1=A1-1;
       I q=(I(a0)+B0*m)/A0;
       I den=A.H+m*A.y-m*A.r+A.r*q;
       if(den.l<.001)return false;
       lambda=(I(a1)-B1*m+A1*q)/den;
       I mu=A1-lambda*A.r;
       if(mu.l<0||lambda.l<0)return false;
       chi=B1-mu*B0/A0;
       I zeta=pos(1-pos(A.b)/I(k));
       a2=rt(sq(B1)+2*B1*zeta);
       c=I(a1)+a2;
       return true;
    }
    // Q in X=y-S. Use lower envelope of the three coefficients at X>=0.
    I lower(double k,const PairCharge&j)const{
       I T=(A.K+k*j.c)/m;
       I p2=2*(1+k*lambda)/(1+sq(I(m)));
       I p1=p2*(m*A.H-A.y)+k*(lambda*(A.y-A.r)+chi)-T;
       I p0=T*A.y-A.K*A.v-A.J/2-k*(B1*A.l+a2*A.v);
       I X(max(0.,(A.y-upper).l)),b(p1.l),a(p2.l);
       assert(a.l>0);
       I Q=p0+X*(b+X*a)-sq(pos(-b-2*a*X))/(4*a);
       auto cost=[&](double u){
           I z=j.A.b*u+sq(pos(j.A.b-u))/2;
           if(g>=base)z=mx(z,-A.K*A.v);
           return (2*I(k)-T)*u-z;
       };
       return Q+mn(cost(0.),cost(g));
    }
};
inline bool pairCheck(const Tdata&A,const Tdata&B,const PairArms&R,const PairArms&L,
                    double W0,int level){
    // Put likely slopes first. Proposals can fail independently.
    constexpr int order[]={4,2,8,3,1,0,7,6,5,9,10};
    for(int i:order)if(R.U[i]<1.)for(int j:order)if(L.U[j]<1.){
        PairCharge P(A,R,i),Q(B,L,j);
        auto trial=[&](double k,double a0,double a1){
            if(!(k>.01&&k<=5.)||!P.price(k,a0,a1)||!Q.price(k,a0,a1))return false;
            return (P.lower(k,Q)+Q.lower(k,P)-2*I(k)*W0).l>0;
        };
        for(double a1:{.1875,.09375,.25,.03125,.3125}){
           double low=min(P.m,Q.m),high=max(P.m,Q.m);
           double k1=.5/max(.1,low-a1),k2=.5/max(.1,high-a1);
           double a0=clamp(3*a1,.25,1.);
           if(trial(k1,a0,a1)||trial(k2,a0,a1))return true;
           if(level>=3&&(trial(.5*(k1+k2),1.,a1)||trial(k2,.375,a1)||
                         trial(k1,.75,a1)||trial(.5,.5,a1)))return true;
        }
    }
    return false;
}

