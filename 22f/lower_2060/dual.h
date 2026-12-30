#pragma once
#include "data.h"
#include "split.h"
// All slopes m,n and sums k are dyadic with denominator at most 256.
inline double maxPrice(const Tdata& A,double k,bool refine){
  double cap=A.ccap(), c=A.price(k,cap);
  if(!refine)return c;
  // Lower test on Z. Choose the two coefficients by a scalar heuristic.
  double l=A.l.h;
  for(int j=0;j<10;++j){
    double z=(cap+A.v.h)/2-.0125*j; // trial scalar
    if(z<=A.v.h)break;
    I V0=A.K*(z-A.v)-pos(A.b)*(A.l-z)+pos(-A.b)*(z-A.v);
    if(V0.l<=0)continue;
    I X0=A.y+(A.t*z-A.F/(4*V0))/A.a;
    double r=(A.l-len(pos(X0),z-A.v)).h;
    double small=A.price(k,(2*I(z)-A.v).h);
    if(r<z){c=min(small,c);continue;}
    if(2*r>=l)continue;
    // Any dyadic h between 0 and k is valid
    for(double h:{.25,.5,.75,1.,1.25,1.5}){
       if(h>k)break;
       I a=g(I(k+h)),b=g(I(k-h));
       double large=((b-1)*A.l+(a-b)*r-h*A.v).h;
       c=min(c,max(small,large));
    }
  }
  return c;
}
inline bool angular(const Tdata& A,double m,double Z){
  // For the trial wedge from left horizontal to slope 1/m. Opposite is the left upper arc.
  if(m<=.577)return true;
  if(m>1)return false;
  return (A.F*(1+sq(I(m)))).h<(4*A.x*(A.H-Z)).l;
}
struct Cut {
 const Tdata& A;
 I d0,R,R2,mu,coeff,kt;
 double m,ar,dg,top,base;
 bool ready;
 Cut(const Tdata& X,double M):A(X),m(M){
   d0=m*A.H-A.y; R2=1+sq(I(m)); R=rt(R2);
   ar=rt(sq(d0)+R2*A.G).h;dg=rt(sq(d0)+R2*A.J).h;
   mu=m*A.a/(A.H+m*A.y);coeff=A.a*A.H/(A.H+m*A.y);
   kt=A.t+mu*A.r;
   ready=false; base=max(ar,dg);top=base;
   if(ar>=dg || (A.H-m*A.x).l<=0)return;
   I X0=A.x+m*A.H;
   // impossibility at e>=a
   if(((coeff+kt/R)*A.a-mu*A.J/2).l<=(A.F*R/(2*X0)).h)return;
   ready=true;
   // absolute bound on Pi by e<=a
   top=(2*A.a+d0).h;
 }
 // Given Pi >= p, lower bound on e, and upper bound on Q.
 bool q(double p,double &el,double &Q)const{
    el=max(0.,((I(p)-d0)/2).l);
    if(el>A.a.h)return false;
    double wh=((I(p)+d0)/2).l;
    if(wh<1.e-6){Q=1.e9;return true;}
    I v=A.F/wh;
    Q=rt(v*(A.a-el)+R2*sq(v)/4).h;
    return ((coeff+kt/R)*el-mu*A.J/2).l<=Q;
 }
 void bound(int N=9){
    if(!ready)return;
    double e,Q;
    if(!q(ar,e,Q)){top=base=ar;return;}
    double lo=ar;
    for(int i=0;i<N;i++){
       double p=(lo+top)/2;
       if(q(p,e,Q))lo=p;else top=p;
    }
    base=max(ar,min(dg,top));
 }
 struct Bounds {
    double e,Q,s0,s1,Yu,Yl,V;
    bool ok;
 };
 Bounds bounds(double le,double ri)const{
    Bounds z{};double e,Q;
    if(!q(le,e,Q))return z;
    if(Q>=1.e9){z.Q=1.e9;z.ok=true;z.Yu=1.e9;return z;}
    z.e=e;z.Q=Q;
    z.s0=(I(e)/R).l;
    z.s1=min(A.l.h,((Q-coeff*e+mu*A.J/2)/kt).h);
    if(z.s0>z.s1)return z;
    double emax=min(A.a.h,((I(ri)-d0)/2).h),wmax=((I(ri)+d0)/2).h;
    if(emax<e||wmax<=0)return z;
    double gam=pos((A.a-emax)/wmax).l; // (d-w)/w
    double u0=max(0.,((coeff+kt/R)*e-mu*A.J/2).l);
    if((2*sq(I(wmax))*Q).l>1.e-10&&u0>0)gam=max(gam,(I(gam)+A.F*R2*u0/(2*sq(I(wmax))*Q)).l);
    // u0 can be clamped to zero only for the mixed improvement.
    I spare=Q-(coeff+kt/R)*e+mu*A.J/2;
    z.V=min((A.J/2).h,(spare/(mu+gam)).h);
    if(z.V<0)return z;
    I tr=A.t/A.r;
    z.Yu=((I(Q)-(A.a+tr*A.y)*e-tr*A.J/2+pos(tr-gam)*z.V)/(A.a*m+tr*(A.H+m*A.y))).h;
    z.Yu=min(z.Yu,(A.v+(I(z.V)+pos(A.b)*(A.l-z.s0))/A.K).h);
    z.Yl=((A.x*e+A.p*z.s0-A.J/2-Q)/(A.H-m*A.x)).l;
    z.ok=z.Yl<=z.Yu;
    return z;
 }
 double low(int nsplit=6,double clampGain=10)const{
    if(!ready||base<=ar)return base;
    double ans=ar,high=top;
    for(int j=1;j<=nsplit;j++){
       double low=(j==nsplit?ar:top-(top-ar)*j/nsplit);
       if(low>=high)continue;
       Bounds b=bounds(low,high);
       if(b.ok){
          double gain=0;
          if(b.Yu<0)gain=(sq(A.v-2*I(b.Yu))/(2*A.l)).l;
          ans=max(ans,up(min(high,dg)-min(clampGain,gain)));
       }
       high=low;
       if(high<=ans)break;
    }
    return min(base,ans);
 }
};
// Test that all Pi in the indicated range have effective loss+B < M.
inline bool highRange(const Cut &c,double k,double M,double left,double right,int depth){
    auto b=c.bounds(left,right);
    if(!b.ok)return true;
    if(b.Q>=1.e9)return false;
    auto& A=c.A;double m=c.m;
    double need=dn(M-min(c.dg,right));
    I gp=g(I(k))-1;
    double qp=(gp*A.l-need).h;
    if(qp<0)return true;
    double z=A.v.l;
    if(need>0){
        I L(A.l.h),br(need);
        I disc=(1+sq(I(k)))*sq(L)-sq(L+br);
        if(disc.h<0)return true;
        I cz=(br*(2*L+br))/(k*(L+br)+rt(disc));
        z=max(z,((A.v+cz)/2).l);
    }
    if(z>A.zcap())return true;
    double q=b.Q,e=b.e,s0=b.s0;
    bool post=(A.K*(I(z)-A.v)-pos(A.b)*(A.l-s0)).l>b.V;
    if(!post){
       double y=max(b.Yl,((gp*s0-qp)/k).l);
       if(y>b.Yu||(A.a*e+A.t*s0+A.a*m*y).l>q)post=true;
    }
    double yl=max({b.Yl,(2*I(z)-b.s1).l,(A.v+(gp*pos(A.l-b.s1)-qp)/k).l});
    bool pre=yl>b.Yu;
    if(!pre||!post){
       double cap=A.ccap();
       if(!post){
         double C=min({cap,(A.l-s0+b.Yu).h,(A.v+2*(b.V+pos(A.b)*(A.l-s0+b.Yu-A.v))/(A.K+mx(A.b,-A.b))).h});
         post=priceFail(k,need,(A.l-s0).h,b.Yu,C);
       }
       if(!pre){
         double C=min(cap,(I(b.s1)+b.Yu-A.v).h);
         pre=priceFail(k,need,b.s1,(I(b.Yu)-A.v).h,C);
       }
    }
    // Use inscribed dyadic directions on the unit disk.
    static constexpr double dirs[][2]={{.625,.78},{.8,.599},{.5,.865},{.706,.707},{.9,.435},{.375,.925},{.25,.968},{.95,.312},{.999,0.},{0.,1.}};
    if(!pre)for(auto &p:dirs){
        I ax(p[0]),ay(p[1]);assert((sq(ax)+sq(ay)).h<1||(p[0]==0&&p[1]==1));
        I den=A.H-m*A.x+A.p*(ay-m*ax);
        if(den.l<=1.e-6)continue;
        yl=max(yl,(((A.x+A.p*ax)*e+2*A.p*ay*z-A.J/2-q)/den).l);
        if(yl>b.Yu){pre=true;break;}
    }
    if(!pre)for(auto &p:dirs){
        I ax(p[0]),ay(p[1]);
        I coeff=m*A.a-2*I(z)-A.t*(ay-m*ax);
        if(((A.a+A.t*ax)*e+2*A.t*ay*z+2*sq(I(z))+coeff*I(yl,b.Yu)).l>q){pre=true;break;}
    }
    if(pre&&post)return true;
    if(depth<=0)return false;
    double mid=(left+right)/2;
    return highRange(c,k,M,mid,right,depth-1)&&highRange(c,k,M,left,mid,depth-1);
}
inline bool variation(const Tdata& A,const Tdata& B,double m,double n,int level){
    double k=m+n,Z=A.zcap();
    if(!angular(A,m,Z)||!angular(B,n,Z))return false;
    double rhs=(2*A.a+k*A.K-A.h).l;
    double price=A.price(k,A.ccap());
    double ar=A.arc(m),al=B.arc(n),dr=A.diag(m),dl=B.diag(n);
    if((I(max(ar,dr))+max(al,dl)+price).h<rhs)return true;
    if(!level)return false;
    if(level>=2)price=maxPrice(A,k,true);
    if((I(ar)+al+price).l>=rhs)return false;
    Cut R(A,m),L(B,n);
    L.bound(level==1?7:11);
    double low=L.base;
    if((I(max(ar,dr))+low+price).h<rhs)return true;
    R.bound(level==1?7:11);
    if((I(R.base)+low+price).h<rhs)return true;
    if(level<2)return false;
    low=L.low(level>=4?36:9);
    double M=dn(rhs-low);
    if(up(ar+price)>=M)return false;
    if(up(R.base+price)<M)return true;
    if(!R.ready)return false;
    double left=dn(M-price);
    if(left>R.top)return true;
    return highRange(R,k,M,left,R.top,level==2?3:(level==3?6:10));
}
