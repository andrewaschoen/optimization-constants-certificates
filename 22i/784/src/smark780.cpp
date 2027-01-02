// Two angular windows and a transverse cut.  All arithmetic is integer.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
using namespace std;
using I=long long;
constexpr I N=1LL<<24, L=31415926LL*N/10000000, U=31415927LL*N/10000000+1;
constexpr I ll(I i){return i*N/10000;}
constexpr I uu(I i){return (i*N+9999)/10000;}
#if !defined(BUDGET) || BUDGET!=784000
#error missing_or_wrong_threshold
#endif
#ifndef BUDGET
#define BUDGET 78000
#endif
constexpr I budget=(I(BUDGET)*N+99999)/100000; I cap=(budget+1)/2;
void req(bool b){if(!b){fputs("assertion failed\n",stderr);abort();}}
I dn(I a,I b){req(b>0);return a/b-(a%b<0);}
I up(I a,I b){return -dn(-a,b);}
I mul(I a,I b){return dn(a*b,N);}
I high(I a,I b){return up(a*b,N);}
I divl(I a,I b){return dn(a*N,b);}
I divh(I a,I b){return up(a*N,b);}
I sq(I a){return a*a/N;}
I sqh(I a){return up(a*a,N);}
I low(I a,I b,I c){return mul(a,a>=0?b:c);}
I high(I a,I b,I c){return high(a,a>=0?c:b);}
I divl(I a,I b,I c){return divl(a,a>=0?c:b);}
I divh(I a,I b,I c){return divh(a,a>=0?b:c);}
I rt(I a){
 if(a<=0)return 0;
 I r=I(sqrt(double(a))); req(0<=r&&r<100*N);
 while(r*r>a)--r;
 while((r+1)*(r+1)<=a)++r;
 return r;
}
I sqrtl0(I a){return rt(a*N);}
I sqrth0(I a){return rt(a*N)+1;}
constexpr I STEP=128,NN=L/STEP;
I ct[NN+1],lc[NN+1];
int index0[2*N/STEP+1];
void table(){
 for(I i=0;i<=NN;i++){
  I x=i*STEP,a=N,b=N,v=N;
  for(I k=1;k<=9;k++){
    I j=2*k*(2*k-1);
    a=mul(a,sq(x))/j;
    b=up(high(b,sqh(x)),j);
    v+=k%2?-b:a;
  }
  lc[i]=max(-N,v);
 }
 ct[NN]=lc[NN];
 for(I i=NN;i>0;i--)ct[i-1]=max(lc[i-1],ct[i]);
 I m=NN-1;for(I k=0;k<=2*N/STEP;++k){while(m>0&&ct[m]<k*STEP-N)--m;index0[k]=int(m);}
}
I co(I x){if(x<0)x=-x;return x>=(NN*STEP)?-N:ct[up(x,STEP)];}
I Co(I x){return x<=0?N:-co(U-x);}
I loss(I t){return t<L/2?0:max(0LL,t-L/2+Co(t));}
I sinl0(I x){req(0<=x&&x<=U);return max(0LL,co(max(up(U,2)-x,x-L/2)));}
I acos0(I x){
 if(x>=N)return 0; if(x<=-N)return L;
 I a=index0[(x+N)/STEP];while(a>0&&ct[a]<x)--a;return a*STEP;
}
I acos1(I x){return U-acos0(-x);}
I asin0(I x){return acos0(-x)-up(U,2);}
I asin1(I x){return up(U,2)-acos0(x);}
I G(I x){return 2*acos0(up(x,2));}
I angle(I x){return acos0(divh(N,x));}
I E(I x){return x<=N?0:max(0LL,rt(x*x-N*N)-acos1(divl(N,x)));}
I Ehi(I x){return x<=N?0:rt(x*x-N*N)+1-angle(x);}
I rad(I x,I th){I t=max(0LL,min(angle(x),th));return max(0LL,mul(x,sinl0(t))-t);}
I at(I x,I y){
 if(y<=0)return L/2;
 return max(0LL,asin0(divl(x,rt(x*x+y*y)+1)));
}
I Phi(I w,I h){
 if(w>=2*N)return 0;
 if(h*h>N*N+w*w)return L-asin1(divh(w,h));
 return acos0(divh(sqh(w)-sq(h)-N,2*h));
}
I kk(I h){return h*h<=2*N*N?acos0(-h/2)-up(2*U,3):L-asin1(divh(N,h))-up(2*U,3);}
I extra(I y){
 if(y>=2*N)return 2*N-y;
 I g=G(y);
 if(g>=up(U,3))return g;
 I r=5*N;
 for(I a=N;a<2*N;a+=N/16)r=min(r,max(N+a-y-Ehi(a),g+rad(a+N/16,g)-Ehi(a+N/16)));
 return r;
}
struct R{I l,u;};
I gain(I w,I o,I h,I k,I r,I R,I t,I g,I d,I smax){
 if(smax<N||t<=0||g<=0)return 0;
 I z0=max(N,sqrtl0(N+sq(w)-2*k));
 I z1=sqrth0(sq(smax)+1+sqh(o)-2*mul(smax,h));
 I tl=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
 I g1=U-at(mul(r,tl),max(0LL,sqh(o)+high(k,r,R)));
 I cos1=divh(sqh(o)-low(h,N,smax),mul(w,z0),high(o,z1));
 I cos0=divl(sq(w)-high(k,N,smax),mul(w,z0),high(o,z1));
 I beta0=acos0(cos1),beta1=acos1(cos0);
 if(beta0>beta1||g<=beta1||g1>=L||z1>=2*N)return 0;
 I den=min(co(beta0)+co(g1-beta0),co(beta1)+co(g1-beta1));
 I nu=min({L/2,g-beta1,L-g1+beta0}),nu2=min(beta0,L-beta1);
 if(nu<=0||nu2<=0||den<=0)return 0;
 I ca=co(beta1),cb=Co(g-beta1);
 if(ca>0){
   I f3=max(0LL,sq(ca)-high(cb,ca,N));
   den+=mul(den,mul(ll(2900),f3));
 }
 I beta=max(beta0,min(beta1,g1/2));
 I cc=min(2*N,z0);
 if(cc<2*N){
   I q1=acos0(divh(high(cc,Co(beta)),2*N));
   I q2=acos0(divh(high(cc,Co(g1-beta)),2*N));
   den=max(den,divl(2*(q1+q2-g1-4),2*N-cc));
 }
 den=min(den,2*mul(z0,sinl0(nu)));
 I v=divh(den,2*z0);
 return max(0LL,den-high(den,up(z1,2))+v-asin1(v)+rad(w,nu2)-E(w));
}
I nodes=0,ninner=0;
I corner(I w,I o,I h,I k,I j,I m,I lo,I hi,I ga,I gm,I ph,I bdd,I Dhi,I shi,I t,I d,I d0,I cot){
 if(bdd>=ll(22300)||ph<uu(6000)||cot<N)return 0;
 I t0=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
 I sp=min(sinl0(ph),sinl0(bdd)); if(t0<=0||sp<=0)return 0;
 I z1=sqh(o)+sqh(shi)-2*mul(shi,h);
 I z0=max(N,N+sq(w)-2*k),r0=sqrtl0(z0-N),r1=sqrth0(z1-N);
 I ck0=max(-N,divl(mul(t0,r0)-shi+h,z0,z1));
 I ck1=min(N,divh(high(t,r1)-N+k,z0,z1));
 I sk0=sqrtl0(N-sqh(max(abs(ck0),abs(ck1))));
 I cp0=co(bdd),cp1=Co(ph), cg0=co(gm),cg1=Co(ga);
 I x0=h-high(cg1,j,m),x1=k-low(cg0,j,m);
 I xx=max(high(cp0,x0,x1),high(cp1,x0,x1));
 I xlow=divl(cg0-divh(xx,N,Dhi),sp,N);
 I u0=mul(t0,sp);
 if(u0<=0)return 0;
 I l0=lo-high(h,cg0,cg1),l1=hi-low(h,cg0,cg1);
 l0=min(l0,lo-high(k,cg0,cg1));
 l1=max(l1,hi-low(k,cg0,cg1));
 I p0=low(l0,j,m)-sqh(t),p1=high(l1,j,m)-sq(t0);
 I q0=l0+divl(min(low(cp0,p0,p1),low(cp1,p0,p1)),N,Dhi);
 I q1=l1+divh(max(high(cp0,p0,p1),high(cp1,p0,p1)),N,Dhi);
 I yl=max(-N,divl(q0,u0,t)),yh=min(N,divh(q1,u0,t));
 if(yl>yh||xlow>N)return 0;
 I dot=low(max(-N,xlow),sk0,N)-max(high(ck0,yl,yh),high(ck1,yl,yh));
 I D=acos0(-dot)/2,wt=ll(2000);
 if(D<2*wt)return 0;
 I extra=high(divh(max(0LL,-ck0),2*t0),sqh(wt));
 I M=max(wt,-co(up(U,2)+D)-sinl0(D-2*wt)+256);
 I ca=co(bdd+up(U,4)),sa=sinl0(bdd+up(U,4));
 if(sa<=0)return 0;
 I bz=divh(max(0LL,-ca),sa);
 I K=divl(2*wt-uu(27)-extra-M,N+high(wt,bz));
 return max(0LL,d0+K-d);
}
I lowerU(I e,I H){
   const I q=ll(4500);
   if(H>ll(15000)||e>=L+q)return N;
   if(e<q)return 10*N;
   I d=2*N+2*co(e-q)-sqh(H)-sqh(q);
   I x=divl(d,H);
   I x0=(x+sqrtl0(sq(x)+4*N-4*sqh(q)))/2;
   if(e<q||H>=ll(11000))return max(N,x0);
   I ch=sqrth0(N-sq(min(N,divl(max(0LL,2*N-sqh(H)),H))));
   for(I u:{ll(550),ll(1000),ll(1500)}){
     I t=ll(4500)-up(u,2); if(e<t+u)continue;
     I v=divl(2*N+2*co(e-t-u)-sqh(H)-sqh(t+u),H)-2*high(ch,u)-2*sqh(u);
     x0=max(x0,(v+sqrtl0(sq(v)+4*N-4*sqh(t)))/2);
   }
   return max(N,x0);
}
constexpr I aa=ll(9600);
constexpr I sc=ll(1900);
I bturn(I w,I o,I h,I k,I r,I Rr,I m,I lo,I hi,I ga,I gm,I shi,I Rhi,I t,I eup){
 I T0=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
 if(T0<ll(2000)||w<ll(11000))return 0;
 I S=sqrtl0(sq(w)-N),S1=sqrth0(sqh(o)-N);
 I CE=divl(min(low(S-divh(k,T0,t),lo,hi),low(S1-divl(h,T0,t),lo,hi)),sq(w),sqh(o));
 I CI=divl(T0+low(h,S,S1),sq(w),sqh(o));
 if(CE+divl(co(gm),T0,t)<ll(3500)&&CI<ll(5000))return 0;
 I P=max(0LL,sqh(o)+high(k,r,Rr)-mul(mul(r,T0),S));
 I C=divh(P,2*mul(sq(w),mul(r,T0)));
 I gain=0;
 const I ws[]={ll(2500),ll(3500),ll(4000),ll(4600),ll(5500),ll(6250),ll(7000)};
 I d1[7],d2[7],err[7],dmin=N;
 I angleMax=angle(w);
 for(int ix=0;ix<7;ix++){
   I wt=ws[ix];
   d1[ix]=divh(sqh(shi)+sqh(wt)-N,2*shi);
   I Z2=G(m)>wt&&eup>=wt?max(N,2*co(up(eup-wt,2))):N;
   d2[ix]=divh(sqh(m)+sqh(wt)-sq(Z2),2*m);
   err[ix]=high(C,sqh(wt))+(wt<=angleMax?0:up(high(wt,sqh(wt)),6));
   dmin=min(dmin,d2[ix]);
 }
 for(I a:{0LL,ll(3500),ll(7000),ll(9500),ll(12000)}){
    I ca=max(high(a-divl(N,t),co(gm),Co(ga)),high(a-divh(N,T0),co(gm),Co(ga)));
    for(I b:{0LL,ll(3500),ll(7000),ll(9500),ll(12000)}){
       I B=N+sqh(a)+sqh(b)+2*high(b,ca)-2*mul(a,CI)-2*mul(b,CE);
       if(B>=N&&dmin>=0)continue;
       I Z=sqrth0(B);
       for(int ix=0;ix<7;ix++)
         gain=max(gain,mul(ws[ix],N-Z)-high(a,d1[ix])-high(b,d2[ix])-err[ix]);
    }
 }
 if(gm-ga<uu(1500)){
    I ce=CE+divl(co(gm),T0,t);
    for(I a:{ll(5000),ll(7000),ll(8000),ll(9000),N,ll(11000),ll(12000),ll(14000),ll(17000),ll(20000)}){
       I l=sqrtl0(N+sq(a)+2*mul(a,co(gm))),u=sqrth0(N+sqh(a)+2*high(a,Co(ga)));
       if(l<N/10)continue;
       I rho=divl(CI+mul(a,ce),l,u);
       if(rho>N)return 10*N;
       if(rho<0)continue;
       for(int ix=0;ix<7;ix++){
          I wt=ws[ix],c=divh(d1[ix]+high(a,d2[ix]),mul(wt,l),high(wt,u));
          if(c>=rho)continue;
          if(c< -N)return 10*N;
          I rem=high(c,rho)+sqrth0(high(N-sq(rho),N-sq(c)));
          gain=max(gain,mul(wt,N-rem)-err[ix]);
       }
    }
 }
 return gain;
}
void linear(){
 req(sinl0(aa)>=uu(8190)&&-co(up(U,2)+aa)<=ll(8200));
  I wt=ll(3000);
  for(I c=-N;c<N;c+=N/1024){
    I R=uu(490)+high(uu(1180),c+N/1024)+1;
    if(R<=0)continue;
    I D=acos0(-c)/2; wt=min(ll(3000),D/2);
    I M=max(wt,-co(up(U,2)+D)-sinl0(D-2*wt)+256);
    I J=divl(2*wt-uu(90)-M,N+wt);
    req(J>=R);
  }
}
I Tc[2][3][15][23];
I rotor[33][23][6];
void make_rotor(){
   for(I i=0;i<=32;i++)for(I j=0;j<=22;j++){
     I f=N+i*(N/32),r=j*(N/64);
     for(I h=0;h<6;h++)rotor[i][j][h]=10*N;
     for(I k=-N;k<N;k+=N/256){
        I mu=k+mul(N-k,r),ce=k+N/256;
        I D=acos0(-mu)/2,wt=min(ll(3000),D/2);
        I M=max(wt,-co(up(U,2)+D)-sinl0(D-2*wt)+256);
        I J=wt<uu(1800)?0:max(0LL,divl(2*wt-uu(90)-M,N+wt));
        for(I h=0;h<6;h++){
           I S=ll(7000+500*h);
           I c=ce>=0?high(ce,uu(8200)):high(ce,mul(S,ll(8190)));
           rotor[i][j][h]=min(rotor[i][j][h],mul(f,J)-high(sc,c));
        }
     }
   }
}
I closeCap(I H){return H<=ll(10500)?ll(30000):H<=ll(11000)?ll(29500):H<=ll(13000)?ll(27000):H<=ll(16000)?ll(25000):H<=ll(17000)?ll(24000):L/2+E(2*N);}
I excursion(I H,I V,I res=24){
  if(V<=2*N)return G(H);
  I J0=closeCap(H),step=up(V-2*N,res);
 req(step>0);
  I x=V/2,F=2*x-N;
  if(H<2*N&&x>N&&sqh(x)<=N+sq(H)&&Ehi(F)>0){
    I cc=H>=x?N+divl(sq(H)-sqh(x),F):N+sq(H)-sqh(x);
    I a=min(N,divl(mul(max(0LL,cc),F-N),high(2*x,Ehi(F))));
    I D=4*sq(x)-sqh(max(abs(sqh(H)-N-sq(x)),abs(sq(H)-N-sqh(x))));
    if(D>0&&sqh(sqh(x)+sqh(H)-N)<=mul(mul(sq(N+2*a),sq(x)-N),D))
      return max(G(H),min({J0,G(H)+mul(N+a,E(F)),Phi(H,x)+E(x)}));
  }
  for(I a=N;a<=V/2;a+=step){
    I b=a+step,F=V-a;
    I d0=E(max(a,V-b)),d1=Ehi(b),c=0;
    if(H<2*N&&sqh(b)<N+sq(H)&&Ehi(F)>0&&F>N)
      c=min(N,divl(mul(min(N,N+sq(H)-sqh(b)),F-N),2*high(b,Ehi(F))));
    J0=min(J0,Phi(H,a)+d0+mul(c,max(0LL,d0-d1)));
  }
  return max(G(H),J0);
}
bool obstruct(I w,I o,I h,I j,I m,I sr,I r,I rad0,I Rhi,I K,I Zm,I bdd,I g,I ph,I ga,I gm,I LS,I d,I l1,I tail,I bonus,I shi){
 if(g<up(U,2)||ph<uu(9010)||j<high(shi,Co(ga))||bdd>ll(23400))return false;
 
 I EPS=budget+U-LS-d-ph-K-j;
 I zmax=sqh(Zm)-N,lo0=sq(w)-sqh(m);
 I kap;
 if(lo0< -N)return false;
 kap=divl(Zm+lo0,2*high(m,high(Zm,Zm+N)));
 if(lo0<0)kap=divl(N+lo0,2*high(m,Zm+N));
 I c1=divh(sqh(o)-sq(j)-N,2*j,2*m);
 I sn=min(sinl0(ph),sinl0(bdd));
 I zco=c1,qh=high(c1,co(aa),Co(aa));
 I width=max((gm-ga+151)/152,ll(5));
 auto piece0=[&](I a,I b,int Qtest){
   I c0=co(b),c1=Co(a);
   I q=Qtest?5*N/8:3*N/4;
   I YY=sqrth0(sqh(shi)+sqh(m)-2*low(c0,j,high(m,shi)));
   I dr=a+at(mul(j,min(sinl0(a),sinl0(b))),shi-low(c0,j,m))-aa-acos1(divl(N,YY));
   if(dr<0)return false;
   I dstar=sq(w)-sqh(m)+2*low(h-high(c1,j,m),sr,r);
   if(dstar<=0)return false;
   I X=min(cap+b,budget+U-d-l1-j);
   I mx=X-E(sr)-E(j)-bonus-tail-q;
   if(mx<0)return true;
   if(mx>=L)return false;
   I v=low(co(mx),rad0,Rhi);
   I P=divl(dstar-sqh(q)+(v< -N?-sqh(v):N+2*v),2*q);
   I D2=sqh(r)+sqh(m)+2*high(c1,mul(sr,j),high(r,m));
   if(P>sqrth0(D2))return true;
   I y=sqrth0(N+sqh(m)-2*low(c0,j,m));
   I f=high(y,r);
   I eta=acos1(divl(sqrtl0(dstar),Rhi)), extra=0;
   I Amax=sqrth0(D2);
   for(I u:{ll(1000),ll(2000),ll(3000),ll(4000)})
      extra=max(extra,mul(divl(sqrtl0(dstar),Amax),sqrtl0(N+2*mul(u,Amax))-N)-asin1(u));
   I wLS=L+E(j)+E(sr)+bonus+tail-eta+extra;
   I ee=EPS-max(0LL,wLS-LS)+loss(b);
   if(ee<0)return true;
   I gap=X-max(LS,wLS);if(gap<0)return true;
   I zl=divl(mul(rad0,min(sinl0(mx),sinl0(max(0LL,mx-gap)))),q);
   I coupled=mul(min(f,zl),gap);
   I Q0=mul(j,co(aa))+low(min(co(a-aa),co(b-aa)),sr,r);
   I um=lowerU(X-L-E(j)-E(sr)-bonus,m);
   I Dm=min(um,divl(N,Co(ll(6000)))); I charge=2*max(E(Dm),rad(min(um,ll(13500)),ll(6000)));
   ee-=charge;
   if(ee<0)return true;
   I sa=divh(N,Dm);
   I term=mul(ll(1180),N-sqh(sa));
   I a0=ll(490)-1+term, slope=ll(1180)-term;
   I rot=mul(a0,f)+min({0LL,mul(slope,f)-high(sc,uu(8200)),mul(mul(sc,sn),ll(8190))-high(slope,f)});
   rot=max(rot,min(mul(mul(mul(sc,sn),ll(8190)),ll(4000)),mul(ll(1669),f)-high(sc,uu(8200))));
   if(f>=N&&sn>=uu(7000)){I h=5;while(sn<uu(7000+h*500))h--;
    rot=max(rot,rotor[min(32LL,(f-N)/(N/32))][min(22LL,(N-sqh(sa))/(N/64))][h]);}
   I k=um<=divl(N,Co(ll(4000)))?2:um<=divl(N,Co(ll(5000)))?1:0;
   I am=ll(6000-1000*k);
   I e0=j+low(c0,sr,r)-high(sc,zco);
   I ub=max(uu(10250),min(um,ll(13500)));
   I r1=min(N,divh(sqh(ub)+sqh(q)-N,2*mul(ub,q)));
   I diff=mul(f,2*rad(ll(13500),am)-charge);
   for(I tau:{0LL,ll(2400),ll(3000)}){
      if(tau>0&&f<N)continue;
      I Q=Q0-high(f,ee)+coupled+rot-high(sc,q/2+qh);
      Q-=high(tau,Co(aa))+max(high(tau,r1),tau-diff);
      I B=D2+sqh(sc)+high(sc,N-dstar)+sqh(tau)-2*mul(tau,e0);
      if(B<=N/16||f<up(sqrth0(B),2))continue;
      I disc=sc+sqh(sc)-divl(mul(tau,sc),m);
      I zdisc=divl(mul(sc,co(aa)),2*m)+mul(f,kap)-divh(sc,2*q)-high(sc,uu(4100))-divh(disc,sqrtl0(B));
      Q+=mul(min(0LL,zdisc),zmax);
      if(zdisc>0&&v>-N){
        I m0=sqrtl0(N-sqh(q)/4),m1=sqrth0(N-sq(q)/4),win=0;
        I p2=min(zdisc,divl(N+min(0LL,v),2*q));
        I ka=divl(mul(rad0,min(sinl0(mx),sinl0(max(0LL,mx-gap-uu(200))))),q);
        for(I tt:{ll(500),ll(800),ll(1100),ll(1400)}){
          I cost=divh(tt,2*m0);
          I gain=mul(q,sqrtl0(N-sqh(tt))-N)+2*mul(tt,N-m1);
          win=max(win,mul(min(ka,divl(p2,cost)),min(gain,ll(200))));
        }
        Q+=win;
      }
      I a1=min(14LL,(divl(f,sqrth0(B))-N/2)/(N/16)),a2=min(22LL,dr/(N/32));
      I mxT=Tc[Qtest][k][a1][a2];
      if(P+Q>high(mxT,sqrth0(B)))return true;
   }
   return false;
 };
 auto piece=[&](I a,I b){int which=a>=ll(16500);return piece0(a,b,which)||(b-a<=width&&piece0(a,b,1-which));};
 I factor=8;for(I a=ga;a<=gm;){
    while(!piece(a,min(gm,a+factor*width))){
      if(factor==1)return false;
      factor/=2;
    }
    a+=factor*width;factor=min(8LL,2*factor);
 }
 return true;
}
void curve(){
 for(int Qtest=0;Qtest<2;Qtest++){I q=Qtest?5*N/8:3*N/4;
 for(I i=0;i<=14;i++){
  I a=N/2+i*(N/16);
  for(I k=0;k<=22;k++)for(I x=N;x<=2*N;x+=N/512){
   I y=x+N/512;
   I delta=min(N,divh(sqh(y)+sq(q)-N,2*mul(y,q)));
   for(I v=0;v<3;v++){I z=sqrth0(2*N+2*delta)-mul(a,rad(x,ll(599+v*1000))+rad(x,k*(N/32)));
   Tc[Qtest][v][i][k]=max(Tc[Qtest][v][i][k],z);}
  }
 }
}
}
I omega(I i,I j,I m){
 if(i>=2*N||sq(j)<N+sqh(i))return 0;
 I y=sqrtl0(sq(j)-sqh(i));
 I extra=0;
 for(I t:{ll(1000),ll(2000),ll(3000),ll(4000),ll(5000)})
  extra=max(extra,mul(divl(y,i),sqrtl0(N+2*mul(t,i))-N)-asin1(t));
 return extra;
}
bool dbg=false;
I strong(I H,I V,I I0=16*N){
 if(V<=2*N)return G(H);
 I threshold=closeCap(H);
 I g=G(H), basic=2*E(V/2), gain=basic;
 if(H<2*N){
   I top=L+g+basic-I0;
   for(I ang:{ll(3500),ll(4000),ll(4500),ll(5000),ll(5250),ll(5500),ll(6000),ll(6500),ll(7000),ll(7500),ll(8000)}){
      if(ang>top)break;
      I s=sinl0(ang), c=2*s-N/2;
      gain=max(gain,2*mul(s,V)-2*ang-asin1(c)-N/2);
   }
   gain=min(gain,basic+ll(3000));
 }
 // Additional first-branch support.
 if(H>=ll(12500)&&H<2*N){
   I top=L+g+basic-I0;
   I slope=N/2+(sq(H)-N)/3,improved=0;
   for(I ang:{ll(5000),ll(6000),ll(6750),ll(7500),ll(8000),ll(8500),ll(9250)}){
      if(ang>top)break;
      I v=2*sinl0(ang), c=max(0LL,v-slope);
      if(c>=N)continue;
      improved=max(improved,mul(v,V-N)+c-2*ang-asin1(c));
   }
   gain=max(gain,min(improved,Phi(H,3*N/2)+E(3*N/2)-g));
 }
 return max(g,min(threshold,g+gain));
}
// If labels at bz,bc differ, the common-ball condition forces the quiet bounds.
bool covered(I w,I o,I h,I k,I a,I b,I Z,I j,I ga,I ph){
 I mx=max({o,b,Z});
 if(mx>=2*N)return false;
 I D=max({G(o)+G(b),ph+ga+mul(j,sinl0(min(ga,L/2))),ph+ga+j-Ehi(b)});
 I test=D>=U?N:(N-Co(D))/2;
 if(sqh(mx)<3*test)return true;
 if(k<=0&&sqh(mx)<4*test)return true;
 return high(sqh(o),sqh(Z))<4*mul(test,sq(w)-sqh(max(abs(h),abs(k))));
}
constexpr int NA=202, NB=64,NW=6;
I rtTable[NW][NB+1][NA];
I sharpTable[NW][NB+1][NA];
void sharpInit(){
 for(int t=0;t<NW;t++){
   I wt=ll(3000+1000*t),c=divl(sinl0(wt),wt);
   for(int i=0;i<NA;i++){
     I a=i*(N/64),p;
     I su=Co(max(L/2-a,a-up(U,2))); // upper sine at a
     if(a<=2*wt)p=wt+up(su-a,2);
     else p=up(su-sinl0(a-2*wt),2);
     p=max(0LL,p);
     for(int j=0;j<=NB;j++){
       I B=j*(N/8);
       I m=high(B,sqh(wt))+2*p;
       I val=wt-divh(m,c+sqrtl0(sq(c)+mul(B,m)));
       sharpTable[t][j][i]=max({0LL,val,t?sharpTable[t-1][j][i]:0LL});
       I rt=divl(wt-up(high(wt,sqh(wt)),6)-p,N+high(wt,B));
       rtTable[t][j][i]=max({0LL,rt,t?rtTable[t-1][j][i]:0LL});
     }
   }
 }
}
int widthCode(I w){
 for(int i=NW;i>0;i--)if(w>=ll(2000+1000*i))return i-1;
 return -1;
}
I sharpGap(I D,I Bz,I Bc,I fz,I fc,bool useRT=false){
 int p=widthCode(fz),q=widthCode(fc);
 if(p<0||q<0)return 0;
 int j=int(min((I)NB+1,up(Bz,N/8))),k=int(min((I)NB+1,up(Bc,N/8)));
 if(j>NB||k>NB)return 0;
 int m=int(2*D/(N/64));
 I best=N;
 auto &tt=useRT?rtTable:sharpTable; for(int i=0;i<=m;i++)best=min(best,tt[p][j][i]+tt[q][k][max(0,m-i-1)]);
 return best;
}
I extraC(I s,I H,I g){
 if(g<L/2||g>U)return -N;
 I Y=sqrtl0(sq(s)+sq(H)-2*high(Co(g),mul(s,H),high(s,H)));
 I a=at(mul(H,sinl0(g)),s-mul(H,co(g)));
 return a+E(Y)-H;
}
I lengthen(I V,I tail){
 if(V<=2*N)return V;
 I w=V;
 for(int j=0;j<5;j++){
   I delta=min(L,max(0LL,L+2*E(w/2)-tail));
   if(!delta)break;
   w=max(w,sqrtl0(sq(V)+min(4*N,2*mul(w-N,N-Co(delta)))));
 }
 return w;
}
I strongX(I H,I V,I I0){return strong(H,lengthen(V,I0),I0);}
I shifted(I Z,I J,I B,I W){
 if(B<=0||W<ll(2000))return 0;
 if(B>Z)return 100*N;
 I A=divl(B,Z),C=N-sq(A),best=0;
 I end=min({W,G(Z)-1,J,ll(13000)});
 for(I i=2;i<=13;i++){
   I w=ll(i*1000);if(w>end)break;
   I D=(J-w>=L?N:max(N,2*N+2*co(J-w)))-sqh(Z)-sqh(w);
   I P=max(-N,divl(D,2*mul(w,Z),2*high(w,Z)));
   if(P>N)return 100*N;
   if(A+P<=0)continue;
   best=max(best,mul(w,N+mul(A,P)-sqrth0(high(C,N-sq(P)))));
 }
 return best;
}
I invE(I val){
 if(val<0)return 0;
 I R=max(4*N,2*(val+N));
 for(I t:{ll(2000),ll(3000),ll(4000),ll(5000),ll(6000),ll(7000),ll(8000),ll(9000),ll(10000)})
   R=min(R,divh(val+t,sinl0(t)));
 return R;
}
bool lens(I Z,I V,I J,I mb,I Vb,I j,I m,I a,I b,I g0,I g1){
 if(Z>=2*N||V<=2*N||J>=closeCap(Z)||G(m)<=up(U,2)||Vb<=2*N)return false;
 I c0=co(g1),c1=Co(g0),C=high(c1,a,b);
 if(j+N<C)return false;
 I base=excursion(m,Vb);
 for(I l=N;l<2*N;l+=N/128){
    I u=l+N/128;
    I maxE=J-Phi(Z,l);
    if(maxE<E(l))return true;
    I F=invE(maxE);
    if(u<=Z){
      for(int it=0;it<2;it++)if(F>N&&Ehi(F)>0&&F>u){
        I be=min(N,divl(F-N,high(2*u,Ehi(F))));
        F=min(F,invE(divh(maxE+high(be,Ehi(u)),N+be)));
      }
    }
    if(F+u<V)continue;
    I v=F+u;
    I X=C+sqrth0(sqh(v)-sq(a)+sqh(C));
    if(X<j+N)continue;
    I ub=X-j;
    I D2=up(sqh(F)+sqh(u),2)-sq(V)/4;
    if(D2<0)continue;
    I d=sqrth0(D2);
    I lo=N-m, hi=ub-j;
    I add=max(high(lo,c0,c1),high(hi,c0,c1));
    I p=d+up(sqrth0(sqh(b)+sqh(max(abs(lo),abs(hi)))+2*high(add,a,b)),2);
    I Y=d+up(sqrth0(sqh(b)+sqh(X)+2*high(C,j+N,X)),2);
    for(I l:{ll(3000),ll(5000),ll(7000),ll(9000),ll(12000),ll(15000),ll(20000)}){
       I A=divl(l,b)+divl(N,X),B=sqrth0(N+sqh(l)+2*high(l,c1));
       I Cc=mul(l,a-divh(sqh(u),a))+j+N-divh(sqh(F),j+N);
       if(A>0)Y=min(Y,divh(B+sqrth0(sqh(B)-mul(A,Cc)),A));
    }
    I p2=divh(high(ub,sqh(Y))+high(m,sqh(F)),j+N)-j;
    p=min(p,sqrth0(p2));
    if(p>=N)return false;
    I g=G(u);
    if(base+g<=cap)return false;
    I f=max(N,V-u);
    bool fail=false;
    for(int i=0;i<5;i++){
      if(Y<N){fail=true;break;}
      I low=excursion(Y,Vb);
      if(low+g>cap||low>mb){fail=true;break;}
      p=min(p,mb-low);
      I z0=2*high(high(Co(g0),j,m)+p,a,b);
      Y=min(Y,sqrth0(sqh(u)-sq(a)+z0));
      Y=min(Y,sqrth0(sqh(p)+sqh(m)+high(ub+divh(sqh(p)-sq(f),ub),j,m)));
    }
    if(!fail)return false;
 }
 return false;
}
I crest(I an,I f,I V,I T){
 if(f<uu(10200)||V<=2*N)return 0;
 I ret=0;
 for(I w:{ll(1800),ll(1250),ll(750),ll(400)}){
   if(T<w+acos1(divl(N,f+w))||sqh(an+f+w)>sq(V-w)+4*N)continue;
   I w2=sqh(w);
   I both=2*E(f-w2)+divl(2*mul(w,f-N-up(w2,3)),f+w);
   ret=max(ret,E(an)+both);
 }
 return ret;
}
I first2(I H,I V,I J0,I J1,I S,I res=24,I X0=0,bool near=false,I Wo=0,I Hl=0,bool weak=false,I Imax=4*N,I Vraw=0){
 I limit=H<=ll(10500)?ll(30000):H<=ll(11000)?ll(29500):ll(27000);
 if(H>ll(13000)||V<=2*N||J0>=limit||J1<J0)return J0;
 I step=up(V-2*N,res);
 req(step>0);
 I left=J0,right=min(J1+1,limit);
 while(left<right){
    I eu=min(right,left+(res>24?N/256:N/64));
    if(S<max(X0,left))return J1+1; I ub=5*N;
    if(near)ub=S-max(X0,left); else for(I a:{ll(2000),ll(3000),ll(4000),ll(5000),ll(6000),ll(7000),ll(7500)})
      ub=min(ub,divh(up(S-max(X0,left),2)+a,sinl0(a)));
    if(near){
      I l=S+H-max(X0,left)-Wo;
      for(I a:{ll(1000),ll(2000),ll(3000),ll(4000),ll(5000),ll(6000),ll(7000),ll(8000)})
        ub=min(ub,divh(S-max(X0,left)+a,N+sinl0(a)));
      if(l>=0&&l<=N&&Wo>=H){
        I rad=2*Wo; // Bound from delta+H sin delta <= l
        if(l>0)rad=divh(l,N+divl(mul(Hl,sinl0(l)),l));else rad=0;
        I z=sqrth0(sqh(Wo-Hl)+high(high(Wo,H),sqh(rad)));
        I d=max(0LL,z-N),r1=sqrth0(d)+high(uu(12248),l);
        ub=min(ub,N+sqh(r1));
      }
    }
    if(ub<N)return J1+1;
    auto block=[&](I l){
      I h=l+step, E0=max(E(l),weak?E(V-h):2*E(V-h)-Ehi(h));
      if(Phi(H,l)+E(l)>eu)return true;
      I Q=max(E(l)+E(V-h),2*E(V/2));
      if(Phi(H,l)+Q+rad(V-h,L+G(H)+Q-Imax)>eu)return true;
      if(Phi(H,l)+crest(l,V-h,Vraw,L+Phi(H,l)+Q-Imax)>eu)return true;
      for(I q:{ll(3500),ll(4500),ll(5250),ll(6000),ll(6750),ll(7500),ll(8250),ll(9000)}){
        if(H+q>2*N)continue;
        I QQ=max(E0,Q+rad(V-h,L+G(H+q)+Q-Imax));
        QQ=max(QQ,crest(l,V-h,Vraw,L+G(H+q)+Q-Imax));
        I M=max(uu(12000),eu-q-QQ);
        I f=mul(l,co(M));
        I R=sq(l)-sqh(H)-sqh(q)+(f>=-N?N+2*f:-sqh(f));
        I D=divh(high(H,sqh(ub)+sqh(q)-N),ub);
        if(R>D)return true;
      }
      return false;
    };
    bool any=false;
    for(I l=N;l<=V-N;l+=step)if(!block(l)){any=true;break;}
    if(any)return left;
    left=eu;
 }
 return left;
}
I ypen(I w,I o,I h,I k,I j,I m,I r,I rr,I lo,I hi,I gm,I D0,I Zm,I Rhi,I er){
  if(D0<=0||Zm>3*N||o>=2*N)return er;
  I t=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
  if(t<=0||mul(r,t)<=0)return er;
  I T=sqrth0(sqh(o)-sq(max({0LL,h,-k})));
  I f=sq(w)+low(h,r,rr),F=sqh(o)+high(k,r,rr);
  I low0=low(co(gm),f,F)-max(high(h+r,lo,hi),high(k+rr,lo,hi));
  I A=mul(r,sq(t))+low(low0,j,m);
  I z2=min(sqh(Zm),max(0LL,2*sqh(Rhi)-D0));
  I ss=sqh(Zm)>=2*sq(Rhi)-D0?sqrth0(sqh(Rhi)-D0):sqrth0(z2-sq(divl(z2+D0,2*Rhi)));
  if(ss<=0)return er;
  I den=high(high(T,Rhi),ss),tr=t;
  if(den<=0||tr<=0)return er;
  I best=er;
  for(I a:{ll(3000),ll(4000),ll(5000),ll(6000)}){
    if(er<=a)continue;
    I sinA=sinl0(a);
    I C=divl(A,mul(tr,sinA),den);
    I B=max(divh(Co(a),sinA),divh(F,mul(r,t)));
    I D=acos0(-C)/2;
    I wt=min(ll(3000),D/2);
    I M=max(wt,-co(up(U,2)+D)-sinl0(D-2*wt)+256);
    I J=divl(2*wt-uu(90)-M,N+high(wt,B));
    best=min(best,max(a,er-J));
  }
  return best;
}
bool pre=false;
I cnext(I Z,I a,I b,I D0,I U0,I gi,I V,I Imax){
 if(gi<up(U,2)||Z>=2*N||V<=2*N)return G(Z);
 I qo=Co(gi),so=Co(gi-up(U,2)),top=lengthen(V,Imax);
 I cut=closeCap(Z), mx=sqrtl0(sq(V)+4*N);
 for(I lo=N;lo<=7*N/4;lo+=N/64){
   I hi=lo+N/64;
   I C=Phi(Z,lo);
   if(C+E(lo)>=cut)break;
   if(lo==7*N/4){cut=min(cut,C+E(lo));break;}
   I f=max(N,top-hi);
   I p=divl(N+sq(a)-sqh(hi),2*b);
   if(p>=0 && p<N && qo<=0){
     I qu=sqrth0(N-sq(p)),ql=sqrtl0(N-sqh(p));
     if(ql>0){
       I slope=divh(qo,b)+divh(high(N-divl(p,b),so),ql);
       if(high(D0,slope)<=N){
         I ax=high(p,qo)+high(qu,so);
         f=max(f,min(sqrtl0(N+mul(U0,D0)),sqrtl0(sq(D0)+N-2*high(D0,ax))));
       }
     }
   }
   f=min(f,mx-lo);
   I Q=E(lo)+E(f);
   cut=min(cut,C+max(Q+rad(f,L+C+Q-Imax),crest(lo,f,V,L+C+Q-Imax)));
 }
 return cut;
}
I swing(I w,I o,I k,I a,I j,I beta){
 I top=min(beta/4,ll(4000));
 if(top<=0||o+top>=N+j)return -16*N;
 I D=beta/2,B=L+L/2+E(j)-o-k;
 I best=-16*N;
 for(I i=1;i<=4;i++){
   I v=top*i/4;
   I loss=sq(j)>=N+sqh(o+v)?0:max(0LL,U+Ehi(j)-o-v-acos0(divh(sqh(o+v)-sq(j)-N,2*j)));
   I gap=max(0LL,v+k-a);
   I M=Co(L/2-D)-sinl0(D-2*v);
   best=max(best,B+2*v-M-divh(sqh(v),2*w)-loss-asin1(gap)+gap);
 }
 return best;
}
I mboost(I w,I h,I j,I m,I Rr,I gi,I gj,I top,I bonus){
 if(sqh(top)>=2*N||gi<up(U,2)||gj>=L)return 0;
 I trace=divl(sq(w)-sqh(m)-sqh(top),2*m);
 if(trace<=0)return 0;
 I B=h-high(Co(gi),j+trace);
 if(B<=0)return 0;
 I A=divl(divl(B,Co(gi-up(U,2)))+mul(sqrtl0(sq(j)-N),trace),high(m,top));
 if(A<=0)return 0;
 I alpha=asin0(min(A,N))-acos1(divl(2*N-sqh(top),top));
 I t=min({ll(5000),alpha/2,L-gj-(bonus>0?acos1(divl(N,Rr)):0)});
 if(t<=0)return 0;
 I d=max(0LL,t-angle(j));
 return max(0LL,t-up(Co(L/2-alpha)-sinl0(alpha-2*t),2)-up(high(d,sqh(d)),6));
}
bool dual(I Z,I a,I b,I r0,I ga,I gm,I X,I P,I d,I L1,I w,I o,I h,I k,I t){
 if(Z<ll(12500)||Z>=2*N||gm<ga||gm>=L||r0<high(b,Co(ga))||a<high(r0,Co(ga)))return false;
 I due=budget-d-2*E(a), minP=max(P,X-gm);
 if(minP+min(closeCap(Z),Phi(Z,3*N/2)+E(3*N/2))<=due)return false;
 I gc=min(gm,max(ga,X-P));
 auto V=[&](I g){return sqrtl0(sq(a)+sq(r0)-2*high(high(Co(g),a),r0));};
 I A=V(ga);
 if(A<=2*N)return false;
 I B=V(gc),g=G(Z),basic=2*E(A/2);
 I Imax=due+U-minP-L1;
 I top=L+g+basic-Imax;
 I slope=N/2+(sq(Z)-N)/3;
 I small=sqrtl0(sq(w)+sq(a)-2*high(a,k));
 I edge=sqrth0(sqh(o)+sqh(a)-2*mul(a,h));
 if(small>=ll(12500)&&edge<=Z&&Z<2*N&&k<=a){
    I lowT=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
    I rate=divl(lowT+mul(a-k,sqrtl0(sq(small)-N)),sqh(Z));
    I denom=mul(small,sqrtl0(4*N-sqh(Z)));
    if(denom>0&&rate>=divh(2*(b-h),denom)){
       I D0=L/2+at(a-k,t)+E(small);
       I gh=D0+G(edge)-d;
       if(gh>g){g=gh;slope=N/2+(sq(edge)-N)/3;}
    }
 }
 I P1=max(P,X-ga),P2=max(P,X-gc);
 for(I ang:{ll(5000),ll(6000),ll(6750),ll(7250),ll(7750),ll(8250),ll(8750),ll(9500)}){
    if(ang>top)break;
    I v=2*sinl0(ang), c=max(0LL,v-slope);
    if(c>=N)continue;
    I gain=min(P1+mul(v,A-N),P2+mul(v,B-N))+g+c-2*ang-asin1(c);
    if(gain>due)return true;
 }
 return false;
}
I zboost(I w,I o,I k,I a,I j,I beta){
 if(sq(j)<=N+sqh(o)||a<=k)return -16*N;
 I v=min({beta/4,ll(4000),a-k,sqrtl0(sq(j)-N)-o});
 if(v<=0)return -16*N;
 I D=beta/2;
 I M=Co(L/2-D)-sinl0(D-2*v);
 return L+L/2+E(j)-o-k+2*v-M-divh(sqh(v),2*w);
}
I closeGain(I j,I a,I b){
 if(sq(j)<=N+sqh(b)||sqh(b)>=2*N)return 0;
 I alpha=max(0LL,asin0(divl(2*N-sqh(b),b)));
 I g=0;
 for(I i=1;i<=12;i++){
    I d=ll(500*i);
    if(sq(j)<N+sqh(b+d))break;
    I p=up(Co(L/2-alpha)-(alpha>=2*d?sinl0(alpha-2*d):alpha-2*d),2);
    g=max(g,a+d-sqrth0(sqh(a)+2*high(a,p)+sqh(d)));
 }
 return g;
}
I folded(I w,I h,I k,I r,I Rr,I T,I a,I b){
 if(w<b||r+h<=0||a<=k)return 0;
 I T0=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
 if(T0<=0)return 0;
 I alo=at(a-k,T),ahi=up(U,2)-at(T0,b-h);
 I tlo=at(T0,Rr+k),thi=up(U,2)-at(r+h,T);
 if(tlo<ahi)return 0;
 I sigma=L-max(thi-2*alo,2*ahi-tlo);
 if(sigma<up(U,2))return 0;
 I pay=sigma+E(a);
 if(tlo>=2*ahi){
   I Z=max(N,sqrtl0(sq(w)+sq(a)-2*mul(a,k)));
   I mu=Co(L/2-(thi-alo)),nu=co(thi-alo);
   if(mu>=N||nu<=0)return pay;
   I diff=mul(nu,tlo-2*ahi);
   for(I D:{ll(12500),ll(13500),ll(14500),ll(15500),ll(16500),ll(18000)}){
      I c=min(N,divl(Z,2*D));
      if(c<mu)continue;
      I gain=mul(diff,max(0LL,c-high(divh(mu,nu),sqrth0(N-sq(c)))));
      pay=max(pay,min(L+gain+E(a),sigma+E(D)-Ehi(b)));
   }
 }
 return pay;
}
bool test(R W,R B,R H,R A,bool hit){cap=(budget+1)/2;
 I w=W.l,o=W.u, h=B.l,k=B.u,j=H.l,m=H.u,r=A.l,Rr=A.u;
 if(h>o||k<-o)return true;
 I t=sqrth0(sqh(o)-sq(max({0LL,h,-k})));
 I rad0=sqrtl0(sq(w)+sq(r)+2*low(h,r,Rr));
 I Rhi=sqrth0(sqh(o)+sqh(Rr)+2*high(k,r,Rr));
 if(Rhi<N)return true;
 I Hm=sq(w)+low(h,r,Rr);
 I g=Hm>=0?L/2+at(Hm,high(Rr,t)):0;
 I beta=acos0(divh(-h,w,o));
 if(k<0){
   I betaHi=acos1(divl(-k,w,o));
   I idx=(betaHi+N/20-1)/(N/20);
   if(idx<=18){
     const int cost[]={499,499,499,498,496,494,491,488,485,482,478,471,465,460,456,451,445,439,433};
     cap=min(cap,budget-ll(100*cost[idx])+betaHi);
   }
 }
 g=max(g,beta);
 I p0=g+E(rad0)+E(w);
 if(Hm>=0&&r+h>=N){
   I G0=L/2+at(Hm,high(r,t));
   p0=max(p0,G0+E(rad0)+E(w));
 }
 I Vby=Hm>=0?sqrtl0(sq(w)+N+2*divl(Hm,Rhi)):0;
 if(h>=0){
   I R0=sqrth0(sq(w)+1+sqh(Rr)+2*high(h,Rr));
   Vby=max(Vby,sqrtl0(sq(w)+N+2*divl(sq(w)+mul(h,Rr),R0)));
 }
 I base=p0+E(r);
 // Independent early return from the two-obstacle bound (C2)
 if(h>=0){
   I lowtau=sqrtl0(max(0LL,sq(w)-sqh(k)));
   I numer=mul(sq(w)+h,sqrtl0(sq(w)+2*h))+lowtau;
   I lower=L/2+asin0(divl(h,o))+E(w)+divl(numer,N+sqh(o)+2*k);
   if(lower+E(r)>cap)return true;
 }
 if(k<0){
   I x=min(L/4,beta);
   I n=max(x+E(2*co(x)),-k);
   if(mul(w,sinl0(beta))>=Co(beta))n=max(n,w);
   base=max(base,beta+n+E(w));
 }
 if(base>cap)return true;
 if(k>=N&&G(o)>=up(U,2)&&sqh(o)<2*h&&base+E(h+sqrtl0(N-sqh(t)))>cap)return true;
 if(k>=N||(sq(w)<2*k&&G(o)<up(U,2))){pre=true;if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 I v=max(N-k,sqrtl0(N-sqh(t)));
 I Zl=sqrtl0(max(N,N+sq(w)-2*k));
 I d=L/2+max(v,at(v,t)+E(Zl));
 I dpr=L/2+at(v,t)+E(Zl);
 I fs=base-up(U,2)-k;
 if(k<0)fs=max(fs,base+acos0(divh(k,w,o))+rad(w,max(0LL,asin0(divl(-k,o))))-U);
 if(fs+extra(o)<=uu(29000)){pre=true;if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 if(k<0)d=max(d,acos0(divh(k,w,o))+N+rad(w,max(0LL,asin0(divl(-k,o)))));
 I l1=max({Phi(o,j),j+N-o,extra(o)+kk(j)});
 if(sq(j)>=N+sqh(o))l1=max(l1,L+E(j)-o);
 if(o>=2*N&&o<N+j)l1=max(l1,j*j>N*N+o*o?L-asin1(divh(o,j)):acos0(divh(sqh(o)-sq(j)-N,2*j)));
 if(fs+l1+ll(30900)+kk(j)>budget)return true;
 I const0=budget+U-d-l1;
 // ell2 >= gamma plus at least H*sin(min(gamma,pi/2)).
 I lim=const0-base;
 I ga=max(0LL,L+G(m)-cap+E(r));
 I gm=max(up(U,2),lim-j);
 if(gm<ga)return true;
 I a0=rad(j,L-gm);
 ga=max(ga,L+G(m)+E(r)+a0-cap);
 if(gm<ga)return true;
 if(ga+mul(j,sinl0(min(ga,L/2)))>lim)return true;
 if(ga<up(U,4)&&j<high(uu(29000),Co(ga))&&E(divl(j,Co(ga)))<=cap-base&&fs+l1+N+j+2*E(divl(j,Co(ga)))<=budget){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 // For these angles ell2+E(s) >= gamma+H.
 I P=const0-j;
 gm=P-base;
 if(gm<ga)return true;
 a0=rad(j,L-gm);
 ga=max(ga,L+G(m)+E(r)+a0-cap);
 if(L+G(m)+E(r)+a0>P)return true;
 for(int i=0;i<3;i++){
   I delta=max({0LL,acos0(divh(k,w,o))-gm,ga-acos1(divl(h,w,o))});
   l1=max(l1,delta+mul(j,sinl0(min(delta,L/2))));
   P=budget+U-d-l1-j;
   gm=P-base;
   if(gm<ga)return true;
   a0=rad(j,L-gm);
   ga=max(ga,L+G(m)+E(r)+a0-cap);
   if(L+G(m)+E(r)+a0>P||gm<ga)return true;
 }
 if(gm>=U){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 bool before=cap-G(m)<L+E(rad0);if(L-gm<acos1(divl(N,m))){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 I F0=G(m)+E(j);
 I dzfar=budget-d-j-F0-E(r);
 if(dzfar<l1)return true;
 if(rad0<N||Hm<0){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 I bdd=min(dzfar,U);
 I ph=Phi(o,j);
 I LS=max(L+F0+E(r),ga+base);
 I bonus=(L-gm>=acos1(divl(N,m))+acos1(divl(N,Rr)))?E(r):0;
 LS=max(LS,L+F0+E(r)+bonus); if(LS>P)return true; ga=max(ga,LS-cap);
 if(before&&m<2*N&&Hm>=0){
   I V=lengthen(Vby,cap-E(r)-E(rad0));
   if(V>2*N){
     I J0=max(excursion(m,V),strong(m,V,cap-E(r)-E(rad0)));
     LS=max(LS,L+J0+E(j)+E(r)+bonus); if(LS>P)return true;
     ga=max(ga,LS-cap);
   }
 }
 // SS6 and yb obstacle inserted here
 I shi=uu(29000),inc=0;
 for(int i=0;i<3;i++){
   shi=min(shi,budget+U-LS-j-l1-L/2+k);
   I eh=min(cap-base,budget+U-LS-j-l1-d);
   if(shi<max(N,h+v)||eh<0)return true;
   if(shi>N){
     I a=N,b=shi;
     for(int ix=0;ix<5;ix++){I y=(a+b)/2;if(E(y)>eh||E(y)+L/2+at(y-k,t)+E(sqrtl0(sq(y)+sq(w)-2*high(y,k)))>budget+U-LS-j-l1)b=y;else a=y;}
     shi=b;
   }
   inc=max(inc,gain(w,o,h,k,r,Rr,t,g,d,shi));
   base=max(base,p0+E(r)+inc);
   if(base>cap)return true;
   LS=max(LS,ga+base);
   if(dbg)printf("LS %.6f d %.6f bdd %.6f ph %.6f ga %.6f gm %.6f shi %.6f base %.6f l1 %.6f\n",LS/double(N),d/double(N),bdd/double(N),ph/double(N),ga/double(N),gm/double(N),shi/double(N),base/double(N),l1/double(N));
   if(LS>P)return true;
   I D0=sq(w)-sqh(m)+2*low(h-high(Co(ga),j,m),r,Rr);
   if(before&&D0<=N&&g>=acos1(divl(N,o))){
     I et=acos1(divl(N+D0,2*rad0,2*Rhi));
     LS=max(LS,L+E(j)+E(r)+bonus+g+E(w)-et+inc);
   }
   if(before&&D0>0){
     I eta=acos1(divl(sqrtl0(D0),Rhi));
     I Amax=sqrth0(sqh(Rhi)-D0);
     I xtra=0;
     if(Amax>0)for(I a:{ll(1000),ll(2000),ll(3000),ll(4000)})
       xtra=max(xtra,mul(divl(sqrtl0(D0),Amax),sqrtl0(N+2*mul(a,Amax))-N)-asin1(a));
     if(g>=eta)LS=max(LS,L+E(j)+E(r)+bonus+g+E(w)-eta+xtra+inc);
   }
   ga=max(ga,LS-cap);
   gm=min(gm,P-base);
   if(LS>P||gm<ga)return true;
 }
 if(shi<h+v)return true;
 if(shi>=N){
   I cos0=-N;
   for(I H0:{j,m}) for(I S0:{N,shi})cos0=max(cos0,divh(sqh(H0)+sqh(S0)-N,2*mul(H0,S0)));
   ga=max(ga,acos0(cos0));
   if(sq(j)>=N+sqh(shi)){
      I slack=budget-base-L/2+k-l1-E(j); if(slack<0)return true;
      I st=2*invE(up(slack,2));
      if(st<2*N)return true;
      I cos1=-N;
      for(I H0:{j,m}) for(I S0:{2*N,st})cos1=max(cos1,divh(sqh(H0)+sqh(S0)-N,2*mul(H0,S0)));
      ga=max(ga,acos0(cos1));
   }
   if(ga>gm)return true;
 }
 if(!before && Vby-m>cap-E(r)-E(rad0)-L-G(m))before=true;
 if(o<2*N&&before&&g>=up(U,2)&&shi>=N){
   I sb=shi;
   if(sq(j)>=N+sqh(shi)){
     I slack=budget-base-L/2+k-l1-E(j); if(slack<0)return true;
     for(I a:{ll(1000),ll(2000),ll(3000),ll(4000),ll(5000),ll(6000),ll(7000),ll(8000),ll(9000)})
       sb=min(sb,divh(up(slack,2)+a,sinl0(a)));
   }
   if(sb<N)return true;
   I win=bturn(w,o,h,k,r,Rr,m,-o,o,ga,gm,sb,Rhi,t,0);
   base=max(base,p0+E(r)+win);
   if(base>cap)return true;
   if(sq(j)>=N+sqh(sb)&&base+L/2-k+l1+E(j)>budget)return true;
 }
 if(shi>=N){
   I cut=12*N;
   for(I a=N;a<=shi;a+=N/32){
     I b=min(shi,a+N/32);
     I Z=sqrth0(sqh(o)+sqh(b)-2*mul(b,h));
     I ang=L/2+at(a-k,t),Za=sqrtl0(sq(w)+sq(a)-2*high(a,k));
     I D=max({d,L/2+a-k,ang+E(Za)}),g0=G(Z);
     if(!hit&&j+N>=high(Co(ga),a,b))g0=strongX(Z,sqrtl0(sq(a)+sq(j+N)-2*high(high(Co(ga),a,b),j+N)),budget+U-D-base-l1-2*E(a));
     I X=max(0LL,D-g0); I T=2*co(up(X,2));
     I minD=hit?max({D+E(T),E(2*N)+g0,ang+2*E(2*N)-Ehi(Z)}):D;
     I C2=Phi(b,j);
     if(hit&&covered(w,o,h,k,a,b,Z,j,ga,ph))continue;
     I principal=max(base,E(rad0)+E(r)+folded(w,h,k,r,Rr,t,a,b));
     if(!hit&&dual(Z,a,b,j+N,ga,gm,LS,principal,D,l1,w,o,h,k,t))continue;
     if(sq(j)>=N+sqh(b)){
        I off=max({L/2-k,minD-b,L/2+at(b-k,t)+E(sqrtl0(sq(w)+sq(b)-2*mul(b,k)))-b});
        off=max(off,zboost(w,o,k,a,j,beta)-l1);
        off=max(off,swing(w,o,k,a,j,beta)-l1);
        if(principal+off+l1+E(j)+2*E(a)+closeGain(j,a,b)>budget)continue;
     }
     I cbar=hit?cap:min(cap,budget-D-g0-E(a));
     if(cbar<base+E(a))continue;
     if(cbar<principal+E(a))continue;
     if(C2>up(U,2)&&ph>up(U,2)){
       I anglelo=max(ga,LS+E(a)-cbar);
       if(anglelo>gm)continue;
       I delta=max({0LL,acos0(divh(k,w,o))-gm,anglelo-acos1(divl(h,w,o))});
       I Y=sqrtl0(sq(a)+sq(j)-2*high(Co(anglelo),mul(a,j),high(m,b)));
       I Zm=sqrtl0(sq(w)+sq(j)-2*high(Co(delta),mul(w,j),high(o,m)));
       if(base+minD+ph+C2+max(E(Y),omega(b,j,m))+max(E(Zm),omega(o,j,m))+2*E(a)>budget+U)continue;
     }
     cut=min(cut,hit?minD:D+g0+E(a));
   }
   if(hit)d=cut;else cap=min(cap,budget-cut);
   if(base>cap||LS+j+l1+d>budget+U)return true;
 }
 if(base+d+l1+Phi(shi,j)+2*E(max(N,h+v))>budget+U)return true;
 if(sq(j)>=N+sqh(shi)&&base+L/2-k+l1+E(j)>budget)return true;
 if(g>=acos1(divl(N,o))){
   I T=4*N,TL=N,E0=cap-E(r)-E(rad0)-g-E(w)-inc;
   if(E0<0)return true;
   if(E(T)>E0){
     for(int ix=0;ix<9;ix++){I b=(T+TL)/2;if(E(b)>E0)T=b;else TL=b;}
     I tb=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
     I ang=at(tb,k+high(Rr,divh(T,rad0+T)));
     I V=Vby;
     I sep=sqrtl0(2*mul(mul(j,V),N-Co(max(0LL,ang-gm))));
     I loss=min(cap+gm,budget+U-d-l1-j)-E(r)-E(j)-bonus-g-E(w)-inc;
     if(!before&&sep>cap-E(r)-E(rad0)-L-G(m))before=true; if(before&&sep>loss)return true;
   }
 }
 if(Phi(shi,j)>up(U,2)&&ph>=up(U,2)){
   I delta=max({0LL,acos0(divh(k,w,o))-gm,ga-acos1(divl(h,w,o))});
   I Y=sqrtl0(N+sq(j)-2*high(Co(ga),j,high(m,shi)));
   I Z=sqrtl0(sq(w)+sq(j)-2*high(Co(delta),mul(w,j),high(o,m)));
   if(base+d+ph+Phi(shi,j)+max(E(Y),omega(shi,j,m))+max(E(Z),omega(o,j,m))+2*E(max(N,h+v))>budget+U)return true;
   if(base+d+ph+Phi(shi,j)+E(Y)+E(Z)+2*E(max(N,h+v))>budget+U)return true;
 }
 // large W
 if(w>=ll(17500)&&ga>=N&&gm<L){
   for(int iz=0;iz<4;iz++){
   I Smax=budget+U-d-j-LS;
   if(Smax<0)return true;
   if(Smax<L/2){
     I upper=Smax;
     for(int it=0;it<3;it++){
       I x=Smax;
       if(upper>0)x=min(x,divh(Smax,N+divl(mul(j,sinl0(upper)),upper)));
       upper=min(upper,x);
     }
     I lo=mul(w,max(0LL,co(upper)));
     I gm2=min(gm,acos1(divl(h,w,o))+upper);
     I ga2=max(ga,acos0(divh(k,w,o))-upper);
     if(ga2>gm2)return true;
     I x0=budget-d-j-l1-E(j)-E(r)-bonus;
     I inc3=bturn(w,o,h,k,r,Rr,m,lo,o,ga2,gm2,shi,Rhi,t,x0);
     I tb=sqrtl0(sq(w)-sqh(max(abs(h),abs(k))));
     if(tb>ll(2000)&&angle(w)>upper){
       I rho=sinl0(angle(w)-upper);
       I S=sqrtl0(sq(w)-N);
       I C=divh(max(0LL,sqh(o)+high(k,r,Rr)-mul(mul(r,tb),S)),2*mul(sq(w),mul(r,tb)));
       for(I i=3;i<=14;i++){
         I wt=ll(500*i),Z2=G(m)>wt&&x0>=wt?max(N,2*co(up(x0-wt,2))):N;
         I ce=divh(sqh(m)+sqh(wt)-sq(Z2),2*mul(m,wt),2*high(m,wt));
         if(ce>=rho)continue;
         if(ce< -N)return true;
         I up0=high(ce,rho)+sqrth0(high(N-sq(ce),N-sq(rho)));
         inc3=max(inc3,mul(wt,N-up0)-high(C,sqh(wt)));
       }
     }
     if(p0+E(r)+inc3>cap)return true;
     if(p0+E(r)+inc3+d+j+l1+ga2>budget+U)return true;
     ga=max(ga,ga2); gm=min(gm,gm2); base=max(base,p0+E(r)+inc3); LS=max(LS,base+ga);
     if(ga2>=up(U,2)&&before&&m<=ll(13000)&&ph<uu(3000)&&Vby>2*N&&cap-E(r)-E(rad0)<L+2*E(Vby/2)){
       I V=lengthen(Vby,cap-E(r)-E(rad0));
       I A=E(j)+E(r)+bonus;
       I e0=excursion(m,V);
       I e1=min(x0,cap+gm2-L-A);
       I J0=first2(m,V,e0,e1,budget-d-2*j-A+o,64,LS-L-A,true,o,j,false,cap-E(r)-E(rad0));
       if(J0>e1)return true;
       LS=max(LS,L+A+J0);
       ga=max(ga,LS-cap); if(ga>gm)return true;
       if(LS+d+j+l1>budget+U)return true;
     }
   }
 }
 }
 ga=max(ga,LS-cap);gm=min(gm,budget+U-d-j-l1-base);if(ga>gm)return true;
 if(gm>ga){
    I v0=ga;
    for(int it=0;it<8;it++){
       I mid=(v0+gm)/2, delta=max(0LL,mid-acos1(divl(h,w,o)));
       if(base+d+j+mid+delta+mul(j,sinl0(min(delta,L/2)))>budget+U)gm=mid;
       else v0=mid;
    }
 }
 bdd=min(bdd,budget+U-d-j-LS);
 if(gm>ll(25000)&&w>=m){
   I dx=max(0LL,ll(25000)-acos1(divl(h,w,o)));
   I Z0=max(N,sqrtl0(sq(w)+sq(j)-2*high(Co(dx),mul(w,j),high(o,m))));
   I ph0=max(ph,acos0(divh(sqh(o)-sq(j)-sq(Z0),2*mul(j,Z0),2*high(m,Z0))));
   if(base+d+j+ll(25000)+ph0+rad(Z0,ph0)>budget+U)gm=ll(25000);
 }
 if(!before||ph<uu(3000)||(ga<uu(4800)&&(ga<uu(2000)||j<ll(16500)))||gm>ll(28200)||bdd>=L){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 if(Phi(shi,j)-uu(3000)<acos1(divl(N,shi+m))&&ga+at(mul(j,min(sinl0(ga),sinl0(gm))),shi-low(co(gm),j,m))-uu(3000)<acos1(divl(N,shi+m))){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
 if(before&&m<=ll(13000)&&Hm>=0&&ph>=uu(7500)&&ga>=N){
    I V=lengthen(Vby,cap-E(r)-E(rad0));
    I A=E(j)+E(r)+bonus;
    I J=cap-E(r)-E(rad0)>=L+2*E(V/2)?0:first2(m,V,excursion(m,V),budget-d-l1-j-A,budget-d-ph-mul(j,sinl0(min(ga,L/2)))-A);
    LS=max(LS,L+A+J);
    if(LS+d+j+l1>budget+U)return true;
 }
 I jbase=excursion(m,lengthen(Vby,cap-E(r)-E(rad0)));
 jbase=max(jbase,strong(m,lengthen(Vby,cap-E(r)-E(rad0)),cap-E(r)-E(rad0)));
 LS=max(LS,L+jbase+E(j)+E(r)+bonus);
 int niter=7;for(int z=0;z<niter;z++){
   ++ninner;
   ga=max(ga,LS-cap);
   gm=min(gm,budget+U-d-j-l1-base);
   bdd=min(bdd,budget+U-d-j-LS);
   if(gm<ga||bdd<ph)return true;
   I c=co(bdd);
   I d0=max(0LL,-low(c,j,m));
   I Zm=d0+sqrth0(sqh(o)-sq(j)+sqh(d0));
   if(Zm<N)return true;
   I lo=j+low(c,N,Zm),hi=min(o,divh(sqh(o)+sqh(m)-N,2*j));
   if(lo>hi)return true;
   I zeta=h-max(high(Co(ga),lo,hi),high(co(gm),lo,hi));
   I tr=sqrth0(sqh(o)-sq(max({0LL,lo,-hi})));
   I sg=min(sinl0(ga),sinl0(gm));
   if(tr<=0||sg<=0){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
   I trmin=mul(sg,sqrtl0(sq(w)-sqh(max(abs(lo),abs(hi)))));
   if(zeta<0&&trmin<=0){if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;} I cv=divl(zeta,max(1LL,trmin),tr);
   I D=acos0(-cv)/2;
   I cot=max(divh(max(0LL,m-co(gm)),sg),divh(max(0LL,-c),max(1LL,sinl0(bdd))));
   I ww=min(ll(3000),D/2);
   I M=max(ww,-co(up(U,2)+D)-sinl0(D-2*ww)+256);
   I B=max(0LL,-co(gm));
   I J=divl(2*ww-uu(90)-M,N+high(ww,cot))-loss(gm);
   I K=corner(w,o,h,k,j,m,lo,hi,ga,gm,ph,bdd,Zm,shi,t,d,dpr,cot);
   I y1=sqrth0(sqh(shi)+sqh(m)-2*low(co(gm),j,high(m,shi)));
   I psi=ga+at(mul(j,sg),shi-low(co(gm),j,m));
   I A=min(ph-uu(5000),psi-uu(3000)-acos1(divl(N,y1)));
   I radial=0;
   if(A>0&&ph>=uu(6000)){
     I hi=budget-d-j-l1-E(j)-E(r)-bonus;
     I um=lowerU(hi,m);
     I sec=divl(N,max(N/4,Co(A)));
     radial=2*E(min(um,sec));
     I best=hi+radial+N,lower=hi,upper=0;
     for(I a=jbase;a<=hi;a+=N/128){
       I t=lowerU(min(hi,a+N/128),m);
       I t0=min(t,sec),sa=divh(N,t0);
       I ca=N-high(max(0LL,N-cv),sqh(sa));
       I dd=acos0(-ca)/2;
       I wt=min(ll(3000),dd/2),MM=max(wt,-co(up(U,2)+dd)-sinl0(dd-2*wt)+256);
       I JJ=divl(2*wt-uu(90)-MM,N+high(wt,cot))-loss(gm);
       I sum=a+2*E(t0)+max(0LL,JJ-J);
       best=min(best,sum);
       if(sum+ph+J+K+d+j+E(j)+E(r)+bonus<=budget){lower=min(lower,a); upper=max(upper,min(hi,a+N/128));}
       if(t<=N){upper=hi;break;}
     }
     if(best+ph+J+K+d+j+E(j)+E(r)+bonus>budget)return true;
     LS=max(LS,L+lower+E(j)+E(r)+bonus);
     radial=max(radial,2*E(min(lowerU(upper,m),sec)));
   }
   J+=K; l1=max(l1,ph+J+radial);
   bdd=min(bdd,budget+U-d-j-LS-J-radial);
   if(bdd<ph)return true;
   shi=min(shi,budget+U-LS-j-l1-L/2+k);
   I eh=min(cap-base,budget+U-LS-j-l1-d);
   if(shi<max(N,h+v)||eh<0)return true;
   if(shi>N){
     I a=N,b=shi;
     for(int ix=0;ix<6;ix++){I y=(a+b)/2;if(E(y)>eh||E(y)+L/2+at(y-k,t)+E(sqrtl0(sq(y)+sq(w)-2*high(y,k)))>budget+U-LS-j-l1)b=y;else a=y;}
     shi=b;
   }
   I inc2=max(inc,gain(w,o,h,k,r,Rr,t,g,d,shi));
   if(!hit&&z%4==3){
     I top=0;
     for(I a=N;a<=shi;a+=N/48){
       I b=min(shi,a+N/48);
       I Z=sqrth0(sqh(o)+sqh(b)-2*mul(b,h));
       I D=max({d,L/2+a-k,L/2+at(a-k,t)+E(sqrtl0(sq(w)+sq(a)-2*high(a,k)))});
       I g0=G(Z);
       if(j+N>=high(Co(ga),a,b))g0=strongX(Z,sqrtl0(sq(a)+sq(j+N)-2*high(high(Co(ga),a,b),j+N)),budget+U-D-base-ph-2*E(a));
       if(dual(Z,a,b,j+N,ga,gm,LS,base,D,ph,w,o,h,k,t))continue;
       top=max(top,budget-D-g0-E(a));
     }
     cap=min(cap,top);
     if(cap<base||cap+gm<LS)return true;
   }
   inc2=max(inc2,bturn(w,o,h,k,r,Rr,m,lo,hi,ga,gm,shi,Rhi,t,budget-d-j-l1-E(j)-E(r)-bonus));
   base=max(base,p0+E(r)+inc2);
   if(base>cap)return true;
   I D0=sq(w)-sqh(m)+2*low(h-high(Co(ga),j,m),r,Rr);
   if(before&&D0<=N&&g>=acos1(divl(N,o))){
     I et=acos1(divl(N+D0,2*rad0,2*Rhi));
     LS=max(LS,L+E(j)+E(r)+bonus+g+E(w)-et+inc2);
   }
   if(before&&D0>0){I eta=acos1(divl(sqrtl0(D0),Rhi)); I Amax=sqrth0(sqh(Rhi)-D0); I xtra=0;
     if(Amax>0)for(I a:{ll(1000),ll(2000),ll(3000),ll(4000)})
       xtra=max(xtra,mul(divl(sqrtl0(D0),Amax),sqrtl0(N+2*mul(a,Amax))-N)-asin1(a));
     if(g>=eta){LS=max(LS,L+E(j)+E(r)+bonus+g+E(w)-eta+xtra+inc2);LS=max(LS,L+E(j)+E(r)+bonus+g+E(w)-ypen(w,o,h,k,j,m,r,Rr,lo,hi,gm,D0,Zm,Rhi,eta-xtra));}
     if(sqh(Zm)<D0){I e1=acos1(divl(sq(Zm)+D0,2*high(Zm,Rhi)));
       if(g>=e1)LS=max(LS,L+E(j)+E(r)+bonus+g+E(w)-e1+inc2);}
   }
   LS=max(LS,ga+base);
   if(dbg)printf("LS %.6f d %.6f bdd %.6f ph %.6f ga %.6f gm %.6f shi %.6f base %.6f l1 %.6f\n",LS/double(N),d/double(N),bdd/double(N),ph/double(N),ga/double(N),gm/double(N),shi/double(N),base/double(N),l1/double(N));
   if(z==niter-1&&ga>=uu(4800)&&obstruct(w,o,h,j,m,r,Rr,rad0,Rhi,ph<uu(11010)?0:K,Zm,bdd,g,ph,ga,gm,LS,d,l1,g+E(w)+inc2,bonus,shi))return true;
   if(LS+l1+d+j>budget+U)return true;
   if(z==niter-1){
     I D0x=D;
     auto blocked=[&](I a,I b,I gi,I gj,int rounds=4){
       I X=LS,U1=cap-E(a),M=base;
       I fold=folded(w,h,k,r,Rr,t,a,b);
       M=max(M,E(rad0)+E(r)+fold); X=max(X,M+gi);
       I Z=sqrth0(sqh(o)+sqh(b)-2*mul(b,h));
       I theta=L/2+at(a-k,t);
       I D=max({d,L/2+a-k,theta+E(sqrtl0(sq(w)+sq(a)-2*high(a,k)))});
       if(hit)D=max(D,theta+2*E(2*N)-Ehi(Z));
       if(hit&&covered(w,o,h,k,a,b,Z,j,gi,ph))return true;
       I Amax=budget+U-j-max(d+l1,D+ph)-E(a);
       I C0=L+E(j)+E(r)+bonus;
       I U0=N;
       I localJ=max(0LL,J-K);
       for(int i=0;i<rounds;i++){
         U0=lowerU(min(Amax,U1+gj)-C0,m);
         if(!hit&&j+U0>=high(Co(gi),a,b)){
           I V=sqrtl0(sq(a)+sq(j+U0)-2*high(high(Co(gi),a,b),j+U0));
           U1=min(U1,budget-D-max(excursion(Z,V,24),strongX(Z,V,budget+U-D-X+gj-2*E(a)-ph))-2*E(a));
           if(gi>=up(U,2)&&i>=1)U1=min(U1,budget-D-cnext(Z,a,b,j+U0,U0,gi,V,budget+U-D-X+gj-2*E(a)-ph)-2*E(a));
           if(dual(Z,a,b,j+U0,gi,gj,X,M,D,ph,w,o,h,k,t))return true;
         }
         I Bmax=min(Amax,U1+gj);
         if(X>Bmax||M>U1)return true;
         I p1=min(bdd,budget+U-D-E(a)-j-X);
         if(p1<ph)return true;
         I xt=max(0LL,-low(co(p1),j,m));
         I Zm1=min(Zm,xt+sqrth0(sqh(o)-sq(j)+sqh(xt)));
         I L0=max(lo,j+low(co(p1),N,Zm1));
         if(L0>hi)return true;
         I jointJ=0,sharpD=D0x;
         if(gi>=up(U,2)){
           I zeta=h-max(high(Co(gi),L0,hi),high(co(gj),L0,hi));
           I tr=sqrth0(sqh(o)-sq(max({0LL,L0,-hi})));
           I sg=min(sinl0(gi),sinl0(gj));
           if(zeta>0&&tr>0&&sg>0&&p1<L&&sinl0(p1)>0){
             I cv=divl(zeta,high(tr,min(N,-co(U+up(U,2)-gi))));
             I D1=acos0(-cv)/2;
             sharpD=max(sharpD,D1);
             I wt=min(ll(3000),D1/2);
             I M1=max(wt,-co(up(U,2)+D1)-sinl0(D1-2*wt)+256);
             I bb=max(divh(max(0LL,divh(m,a)-co(gj)),sg),divh(max(0LL,-co(p1)),sinl0(p1)));
             I q=max(0LL,-co(gj));
             localJ=max(localJ,divl(2*wt-uu(90)-M1,N+high(wt,bb))-loss(gj));
           }
           I psiLow=gi+at(mul(j,sg),b-low(co(gj),j,m));
           I Ybounded=sqrth0(sqh(b)+sqh(m)-2*low(co(gj),j,high(m,b)));
           I zB=divh(max(0LL,-co(p1)),max(1LL,sinl0(p1)));
           I cB=divh(divh(m,a)-co(gj),max(1LL,sg));
           I zW=min(ph,ll(7000)),cW=psiLow-acos1(divl(N,Ybounded));
           I turnBonus=sharpGap(sharpD,zB,cB,zW,cW);
           jointJ=max(0LL,turnBonus+min(extraC(a,m,gi),extraC(a,m,gj)));
           Amax=min(Amax,budget+U-D-j-ph-max(localJ,jointJ)-2*E(a));
           if(X>Amax)return true;
           p1=min(p1,budget+U-D-j-X-max(localJ,jointJ)-2*E(a));
           if(p1<ph)return true;
           L0=max(L0,j+low(co(p1),N,Zm1));
           if(L0>hi)return true;
         }
         if(!hit&&L0>high(Co(gi),a,b)){
           I C=high(Co(gi),a,b);
           I J1=budget-D-X+gj-2*E(a);
           I shift=shifted(Z,J1,L0-C,j-C);
           I incr=shift;
           I aa1=max(0LL,min(ph-uu(3000),ll(6000)));
           I radialG=2*E(min(U0,divl(N,Co(aa1))));
           I mm0=max(ww,-co(up(U,2)+D0x)-sinl0(D0x-2*ww)+256);
           incr+=2*rad(U0,min(ph,ll(9000)));
           I B=L0-C;
           I A=a-k+min(low(co(gj),B,Z),low(Co(gi),B,Z));
           I sg=min(sinl0(gi),sinl0(gj));
           I dt=m-low(co(gj),a,b);
           if(sg>=uu(4600))for(I ang:{ll(2000),ll(3500),ll(5000),ll(6500)}){
             I v=mul(B,co(ang))+low(A>=0?A:divl(A,max(1LL,sg)),sinl0(ang),-co(up(U,2)+ang));
             I penalty=high(dt,N-co(ang))+ang-mul(mul(a,sg),sinl0(ang));
             if(v>0){
                I value=shifted(Z,J1,v,j-C)-penalty;
                I J=divl(2*ww-uu(90)-mm0,N+high(ww,max(cot,divh(Co(ang),sinl0(ang)))));
                incr=max(incr,value+max(2*rad(U0,min(ph,ll(9000))),J+radialG));
             }
           }
           shift=incr;
           I delta=gj<up(U,2)?0:min(0LL,L/2-gj-Co(gj));
           I lower=max(L/2-gj-C+E(a),delta);
           Amax=min(Amax,budget+U-j-D-ph-E(a)-shift-lower);
           if(X>Amax)return true;
         }
         I win=bturn(w,o,h,k,r,Rr,m,L0,hi,gi,gj,b,Rhi,t,Bmax-C0);
         M=max(M,p0+E(r)+win);
         win=max(win,fold-g-E(w));
         X=max(X,M+gi);
         if(sq(j)>=N+sqh(b)){
            I off=max({L/2-k,D-b,L/2+at(b-k,t)+E(sqrtl0(sq(w)+sq(b)-2*mul(b,k)))-b});
            I zz=max(ph,sq(j)>=N+sqh(o)?L+E(j)-o:0LL);
            off=max(off,zboost(w,o,k,a,j,beta)-zz);
            off=max(off,swing(w,o,k,a,j,beta)-zz);
            I fx=L+E(j)+closeGain(j,a,b);
            I ang=max(gi,min(X-M,asin0(divl(N,a))));
            if(ang>=asin1(divh(N,j)) && ang<L/2){
               I y0=sqrtl0(sq(j)+sq(a)-2*high(Co(ang),mul(j,a),high(j,a)));
               I y1=sqrth0(sqh(j)+sqh(a)-2*low(co(ang),mul(j,a),high(j,a)));
               if(y0>=N)fx=max(fx,a+E(y0)+acos0(divh(high(a,Co(ang))-j,y0,y1)));
            }
            if(M+zz+off+fx+2*E(a)>budget+U)return true;
         }
         I dt=sq(w)-sqh(m)+2*low(h-high(Co(gi),j,m),r,Rr);
         if(dt<=N && g>=acos1(divl(N,o))){
           I et=acos1(divl(N+dt,2*rad0,2*Rhi));
           X=max(X,C0+g+E(w)+win-et);
           if(X>Bmax)return true;
         }
         if((dt<=0||w<m)&&g>=acos1(divl(N,o))&&Zm1>=N){
           I rest=D+j+(C0-L)+E(a)+(gi>=up(U,2)?E(a):0)+g+E(w)+win;
           if(sq(j)>=N+sqh(b))rest=max(rest,D+E(j)-b-gj+L+(C0-L)+2*E(a)+g+E(w)+win);
           bool clear=true;
           for(I d1=N;d1<=Zm1;d1+=N/128){
             I d2=min(d1+N/128,Zm1);
             I num=sqh(o)-sq(j)-sq(d1);
             I cp=divh(num,2*mul(d1,j),2*high(d2,m));
             I fp=max(ph,acos0(cp));
             if(fp>p1)continue;
             I et=acos1(divl(sq(d1)+dt,2*mul(d1,rad0),2*high(d2,Rhi)));
             I cut=rad(d1,L-et)+rad(d1,fp);
             if(rest+fp+cut-et<=budget){clear=false;break;}
           }
           if(clear)return true;
         }
         if(dt>0){
// In blocked, at dt>0, after win update; requires m before y and g>=acos(1/W).
if(w>=m && g>=acos1(divl(N,o)) && dt>0 && Zm1>=N) {
   I rest=D+j+(C0-L)+E(a)+(gi>=up(U,2)?E(a):0)+g+E(w)+win;
   // For gi>=pi/2 this uses ell2>=gamma+H (SS3).
   bool clear=true;
   for(I d1=N;d1<=Zm1;d1+=N/128){
      I d2=min(d1+N/128,Zm1);
      I num=sqh(o)-sq(j)-sq(d1);
      I cp=divh(num,2*mul(d1,j),2*high(d1,m));
      I fp=max(ph,acos0(cp));
      if(fp>p1)break;
      I lowc=sqh(d2)<=dt?d2+divl(dt,d2):sq(d1)>=dt?d1+divl(dt,d1):2*sqrtl0(dt);
      I et=acos1(divl(lowc,2*Rhi));
      I cut=E(d1)+max(rad(d1,fp),jointJ+rad(d1,fp-min(ph,ll(7000))));
      if(rest+fp+cut-et<=budget){ clear=false;break; }
   }
   if(clear)return true;
}
           I eta=acos1(divl(sqrtl0(dt),Rhi));
           if(dt<N)eta=min(eta,acos1(divl(N+dt,2*Rhi)));
           if(sqh(Zm1)<dt)eta=min(eta,acos1(divl(sq(Zm1)+dt,2*high(Zm1,Rhi))));
           if(g>=eta)X=max(X,C0+g-eta+E(w)+win);
           I A=sqrth0(sqh(Rhi)-dt),extra=0;
           if(A>0)for(I u:{ll(1000),ll(2000),ll(3000),ll(4000)})extra=max(extra,mul(divl(sqrtl0(dt),A),sqrtl0(N+2*mul(u,A))-N)-asin1(u));
           I e1=acos1(divl(sqrtl0(dt),Rhi))-extra;
           X=max(X,C0+g+E(w)+max(win-e1,-ypen(w,o,h,k,j,m,r,Rr,L0,hi,gj,dt,Zm1,Rhi,min(eta,e1))));
         }
         if(X>Bmax||M>U1)return true;
         if(i==rounds-1&&m<=ll(13000)&&gi>=up(U,2)&&ph>=uu(7500)&&Vby>2*N){
           I S=budget-D-j-ph-(C0-L)-2*E(a);
           I a00=ll(7500);
           I si=min(sinl0(gi),sinl0(gj));
           I psi0=gi+at(mul(j,si),b-low(co(gj),j,m));
           I Yhi=sqrth0(sqh(b)+sqh(m)-2*low(co(gj),j,high(m,b)));
           I save=0;
           if(ph>=uu(10500)&&psi0-uu(10500)>=acos1(divl(N,Yhi))&&S-jbase<2*E(divl(N,Co(a00))))save=localJ;
           I zB1=divh(max(0LL,-co(p1)),max(1LL,sinl0(p1)));
           I cB1=divh(divh(m,a)-co(gj),max(1LL,si));
           I cMax=psi0-acos1(divl(N,Yhi));
           I vc=min(extraC(a,m,gi),extraC(a,m,gj));
           for(I ix=9;ix<=15;ix++){
             I ay=ll(ix*500);
             if(cMax<ay||S-jbase>=2*E(divl(N,Co(ay))))continue;
             save=max(save,vc+sharpGap(sharpD,zB1,cB1,ph-ay,cMax-ay,true));
             break;
           }
           S-=save;
           I J0=first2(m,lengthen(Vby,U1-E(r)-E(rad0)),jbase,min(Amax,U1+gj)-C0,S,64,X-C0,false,0,0,U1-E(r)-E(rad0)>=L+2*E(Vby/2),U1-E(r)-E(rad0),Vby);
           if(dbg)printf("final a %.6f gi %.6f gj %.6f D %.6f X %.6f C0 %.6f S %.6f J0 %.6f Jmax %.6f V %.6f I %.6f\n",a/double(N),gi/double(N),gj/double(N),D/double(N),X/double(N),C0/double(N),S/double(N),J0/double(N),(min(Bmax,Amax)-C0)/double(N),lengthen(Vby,U1-E(r)-E(rad0))/double(N),(U1-E(r)-E(rad0))/double(N));
           X=max(X,C0+J0);
           if(w>=m && sq(w)>sqh(m)+N && Zm1>=N){
             bool discarded=true;
             for(I d1=N;d1<=Zm1;d1+=N/256){
               I d2=min(d1+N/256,Zm1);
               I fp=max(ph,acos0(divh(sqh(o)-sq(j)-sq(d1),2*mul(d1,j),2*high(d2,m))));
               if(fp>p1)continue;
               I f=mboost(w,h,j,m,Rr,gi,gj,d2,bonus);
               if(C0+J0+f>min(Amax,U1+gj))continue;
               if(C0+J0+f+D+j+fp+max(localJ,jointJ)+2*E(a)>budget+U)continue;
               discarded=false;break;
             }
             if(discarded)return true;
           }
           if(X>min(Bmax,Amax))return true;
         }
         gi=max(gi,X-U1);
         gj=min(gj,Amax-M);
         if(gi>gj)return true;
       if(i==rounds-1&&!hit&&Hm>=0&&sq(w)-sqh(m)+2*low(h-high(Co(gi),j,m),r,Rr)>0&&gj-gi<=ll(4000)){
         I V=sqrtl0(sq(a)+sq(j+U0)-2*high(high(Co(gi),a,b),j+U0));
         I Vb=Vby;
         I J=budget-D-X+gj-2*E(a);
         I M=min(Amax,U1+gj)-C0;
         if(lens(Z,V,J,M,Vb,j,m,a,b,gi,gj))return true;
       }
       }
       return false;
     };
     for(I a=N;a<=shi;a+=N/48){
       I b=min(shi,a+N/48);
       if(blocked(a,b,ga,gm))continue;
       for(I gl=ga;gl<=gm;gl+=N/40)if(!blocked(a,b,gl,min(gm,gl+N/40))){
         if(o-w<ll(120)&&k-h<ll(120)&&Rr-r<ll(120)&&m-j<ll(120)){
           bool ok=true;
           const bool fine=(o-w<12000&&k-h<12000&&Rr-r<12000&&m-j<12000);
           const I ss=fine?N/1024:N/256, gg=fine?N/1024:N/200;
           for(I st=a;st<b+1 && ok;st+=ss){
             I en=min(b,st+ss);
             if(blocked(st,en,gl,min(gm,gl+N/40),6))continue;
             for(I gt=gl;gt<=min(gm,gl+N/40);gt+=gg)
               if(!blocked(st,en,gt,min({gm,gl+N/40,gt+gg}),7)){ok=false;break;}
           }
           if(ok)continue;
         }
         if(dbg)printf("active s %.6f ga %.6f bhi %.6f\n",a/double(N),gl/double(N),b/double(N)); return false;}
     }
     return true;
   }
 }
 {if(dbg)printf("line %d cap %.6f\n", __LINE__,cap/double(N));return false;}
}

const char *prefix;
int used=0;
bool prove(R b[4],I tot){
 ++nodes;
 if(nodes>tot)return false;
 if(nodes%250000==0){printf("Checkpoint %lld inner %lld top W %.6f h %.6f H %.6f r %.6f\n",nodes,ninner,b[0].u/double(N),b[1].u/double(N),b[2].u/double(N),b[3].u/double(N));fflush(stdout);}
 pre=false;
 if(test(b[0],b[1],b[2],b[3],true)&&test(b[0],b[1],b[2],b[3],false))return true;
 int j=0;
 for(int i=1;i<4;i++)if((!pre||i!=2)&&b[i].u-b[i].l>b[j].u-b[j].l)j=i;
 R old=b[j];
 if(old.u-old.l<5000){
   for(int i=0;i<4;i++)printf("%.8f %.8f; ",b[i].l/double(N),b[i].u/double(N));
   puts("unresolved");  
   dbg=true; printf("hit %d quiet %d\n",test(b[0],b[1],b[2],b[3],true),test(b[0],b[1],b[2],b[3],false));
   return false;
 }
 I mid=(old.u+old.l)/2;
 if(prefix[used]){
   char bit=prefix[used++];
   req(bit=='0'||bit=='1');
   if(bit=='0') b[j].u=mid; else b[j].l=mid;
   return prove(b,tot);
 }
 b[j].l=mid;
 if(!prove(b,tot))return false;
 b[j].l=old.l;b[j].u=mid;
 if(!prove(b,tot))return false;
 b[j]=old;
 return true;
}
int main(int argc,char **argv){
 req(argc==3);
 int selected=atoi(argv[1]);
 req(selected==0||selected==1);
 prefix=argv[2];
 printf("part %d prefix %s\n",selected,prefix); fflush(stdout);
 table();linear();curve();make_rotor();
 sharpInit();
 for(I q=N;q<2*N;q+=4096)req(q+2*E(q)+extra(q+4096)>uu(30900));
 req(2*N+2*E(ll(29000))+ll(29000)>budget);
 req(ll(29000)+N+ll(50000)>budget);
 req(E(ll(55000))>cap);
 for(int part=selected;part<=selected;++part){
 nodes=ninner=0;
 R b[]={{part?ll(17500):N,part?uu(24000):ll(17500)},{-uu(24000),uu(24000)},{N,uu(50000)},{N,uu(55000)}};
 bool ok=prove(b,5500000);
 printf("used %d\n",used);
 printf("nodes %lld inner %lld %s\n",nodes,ninner,ok?"pass":"unresolved");
 if(!ok)return 1;
 }
 return 0;
}
