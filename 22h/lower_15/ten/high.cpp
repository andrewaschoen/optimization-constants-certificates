// Replay the terminal-edge exclusion. All decisions by integer inequalities.
// Compile as C++17 on a target supporting signed 128-bit integers, assertions on.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using I=__int128;
using ll=long long;
using std::max;
using std::min;
constexpr I Q=10000000, Q2=Q*Q;
constexpr I one=Q,half=Q/2,thr=9*Q/4;
struct Range{I l,h; I span()const{return h-l;}};
struct Box{Range x,y,s,p,q;};
I sq(I a){return a*a;}
I floorq(I a,I b){assert(b>0);return a/b-(a%b<0);}
I ceilq(I a,I b){return -floorq(-a,b);}
I root(I a){
  assert(a>=0);
  I x=(I)std::sqrt((long double)a);
  while(x*x>a)--x;
  while((x+1)*(x+1)<=a)++x;
  assert(x>=0 && x*x<=a && (x+1)*(x+1)>a);
  return x;
}
I R(Range x){return 3*Q/4+sq(max({I(0),x.l-half,half-x.h}))/Q;}
I RR(Range x){return Q-min(x.l*(Q-x.l),x.h*(Q-x.h))/Q;}
std::vector<ll> cosine;
int pi;
void make_grid(){
  const I k=48000,L=1000000000000000000LL;
  I c=L,s=0;
  for(int i=0;i<90000;i++){
    if(s< -2*i)break;
    assert(i==0||s>2*i);
    cosine.push_back((ll)-ceilq((c+2*i)*Q,L));
    I a=floorq((k*k-1)*c-2*k*s,k*k+1);
    s=floorq((k*k-1)*s+2*k*c,k*k+1);
    c=a;
  }
  assert(cosine.size()>75390&&cosine.size()<75410);
  assert(std::is_sorted(cosine.begin(),cosine.end()));
  pi=int(cosine.size())-1;
}
int ac(I lower){assert(lower>-(I(1)<<62) && lower<(I(1)<<62));return (int)(std::lower_bound(cosine.begin(),cosine.end(),(ll)-lower)-cosine.begin());}
int angle(I a,I b,I t=Q){
  if(b<a)std::swap(a,b);
  assert(a>0&&t>=0);
  if(a+t<b)return ac(root((b-t)*Q2/b));
  I n=a+b-t;
  I c=root(n*n*Q2/(4*a*b));
  return ac(n<0?-c-1:c);
}
I slidemin(I s,I d,bool three){
  // Cauchy at a succession of safe lengths, using the same initial square for each.
  for(int j=0;j<=13;j++){
    I r=(three?5*Q/3:3*Q/2)-j*Q/50;
    if(r*r<2*Q2)break;
    if(r*(2*Q+d)+(Q-d)*root(2*(3*Q2-r*r))>3*s*Q)return r*r/Q-Q;
  }
  return 0;
}
// Component after a late hit with travel to the vertex at most t.
I late(I v,I m,I t){
  I w=v-t+t*t/Q;
  I y=ceilq(t*t,Q);
  if(m>=w+y)return -root((m-y)*Q);
  I u=y-m-w;
  return ceilq(u*Q,2*(root(w*Q)+(u<=0)));
}
struct Arc{int k;I r,ex;};
struct Payment{
  I x,r,j,xi,escape;
  std::vector<Arc> rows;
  I operator()(I extra)const{
    I m=r+(Q-x)*extra/Q;
    I best=late(r+j,m,Q);
    for(auto [k,u,H]:rows){
      if(k<pi)continue;
      if(2*k>3*pi)return 4*Q;
      // -cos K bounded below and -sin K bounded above.
      I c=max<I>(0,cosine[2*pi-k]),sn=1+root(Q2-c*c);
      I X= -c*root(u*Q)/Q;
      I value=X+Q;
      if(value<=best)continue;
      if(m>Q+u+2*X){
        I a,b;
        if(m<=Q+u){
          a=(u+m-Q)*Q/(2*(root(u*Q)+1));
          b=root(max<I>(0,m*Q-a*a))+1;
        }else{
          a=root((m-Q)*Q);
          b=Q;
        }
        value=min(value,ceilq(-c*a+sn*b,Q));
      }
      if(H<3*(Q-x)){
        I z=Q+ceilq(Q*H,Q-x);
        I g=xi-X,h=z-extra,M=z*Q;
        if(2*g>h){
          if(g*g>M)continue;
          // Use a rational support normal, not the cap intersection formula.
          I lam=100*Q;
          if(g*g<M){
            I v=root((M-g*g)*Q2/(4*M-h*h));
            lam=max<I>(0,(g*Q-v*h)*Q/M);
          }
          I cost=Q2*Q2-2*lam*g*Q2+lam*lam*M;
          if(cost<0)continue;
          value=min(value,X+ceilq(2*root(cost)+2+lam*h,2*Q));
        }
      }
      best=max(best,value);
    }
    return best;
  }
};
I escape_axis(int k,I r){
  if(k<pi)return -8*Q;
  if(2*k>3*pi)return 4*Q;
  return -max<I>(0,cosine[2*pi-k])*root(r*Q)/Q;
}
Payment assemble(Range x,Range y,Range s,Range p,Range q,I D,I M,I A,I C){
  I a=x.l,b=x.h,c=y.l,d=y.h;
  I r=R(x),sl=s.l*s.l/Q;
  I low=min((Q-c)*A+c*C,(Q-d)*A+d*C)/Q;
  I delta=low-M;
  if(b&&D>p.h)delta=max(delta,(Q-b)*(D-p.h)/b);
  I j=0;
  auto charge=[&](I dt,I f){
    I t=floorq((dt-f)*Q,(dt<f)?s.l:s.h);
    if(t>0){
      for(int n=0;n<8;n++)j=max(j,t*root((r-Q/4+j)*Q)/Q-f);
    }else if(f<0)j=max(j,floorq(t*(1+root((RR(x)-f)*Q)),Q)-f);
    return t;
  };
  I t=charge(delta,ceilq(max((Q-a)*(Q-2*a),(Q-b)*(Q-2*b)),Q));
  charge(p.l-M,ceilq(max(a*(2*a-Q),b*(2*b-Q)),Q));
  I u=std::clamp(Q/4,a,b);
  I num=D-p.h-ceilq(u*(Q-2*u),Q);
  I xi=max(-b,floorq(num*Q,2*(num>=0?s.h:s.l)));
  if(t>0&&a<Q)xi=max(xi,t*a/(2*(Q-a)));
  int H=angle(sl,r+q.l,ceilq(d*d,Q)),T=angle(r,r),G=angle(r,thr);
  int e1=angle(sl,thr,ceilq(d*d,Q))+G+3*T,e2=H+2*G+2*T,e3=H+angle(r+q.l,r)+2*T+G;
  I escape=max(escape_axis(max(e1,e2),r),escape_axis(e3,thr));
  Payment out{b,r,j,xi,escape,{}};
  auto beta=[&](I start){
    int answer=min(H+angle(r+q.l,r+start),angle(sl,r+start,ceilq(sq(Q+d),Q)));
    if(!a||b==Q||A<5*Q/4||x.span()+y.span()>Q/4)return answer;
    I cl=R(y)+max(low,D+delta);
    I cu=min(ceilq(sq(s.h+Q-a),Q),RR(y)+ceilq(M*Q-(Q-b)*p.l,a));
    int g=angle(cl,Q+A,ceilq(d*d,Q))+angle(Q+A,Q);
    if(2*g>pi||cl>cu)return answer;
    I dot=max<I>(0,-cosine[g]-2)*root(cl*Q)/Q;
    int val=0;
    I l=start;
    for(int end:{12,30,60,120,200,375,750,1500,3000,36000}){
       I h=end*Q/1000;if(h<=l)continue;
       I lower=dot+floorq(sl-cu-ceilq(b*(Q-a),Q)-ceilq(h*(Q-a),a),2);
       I co=lower>=0?lower*Q2/(s.h*(root((RR(x)+h)*Q)+1)):floorq(lower*Q2,s.l*root((r+l)*Q));
       val=max(val,min(ac(co),H+angle(r+q.l,r+l)));
       if(val>=answer)break;
       l=h;
    }
    return min(val,answer);
  };
  int B=beta(0),F=angle(r+j,r),early=beta(j)+F;
  auto add=[&](I L,I U,int n){
    int k=B+F+angle(r+j,r+L);
    if(early>=pi)k=max(k,early+angle(r,r+L));
    out.rows.push_back({k,r+L,U});
    if(!j||U<j)return;
    I h=max(j,L);
    int bound=-1;
    for(int i=n-1;i>=0;--i){
      I lo=j*i/n,hi=ceilq(j*(i+1),n);
      int a0=B+angle(r,r+lo)+angle(r+lo,r+h);
      if(a0<=bound||a0<pi)continue;
      I length=hi>=j?Q:ceilq(Q*(U-j),U-hi);
      I z=late(r+j,r+h,length);
      I coshi=ceilq(z*Q,z>0?root((r+h)*Q):root((RR(x)+U)*Q)+1);
      a0=min(a0,2*(pi+1)-max(0,ac(coshi+2)-1));
      I argument=Q2-ceilq(length*length*Q,r+h);
      if(argument>0)a0=min(a0,pi+1+ac(root(argument)));
      bound=max(bound,a0);
    }
    out.rows.push_back({bound,r+h,U});
  };
  add(0,36*Q,3);
  I span=x.span()+y.span();
  if(span<Q/4&&out(0)>-Q/4){
    out.rows.clear();
    I L=0;
    for(int n:{20,42,72,110,160,220,295,390,515,665,850,1150,1550,36000}){
      I U=n*Q/1000;add(L,U,7);L=U;
    }
  }
  if(span<Q/300&&out(0)>-Q/4){
    out.rows.clear();
    for(int n=0;n<100;n++)add(3*Q*n/200,3*Q*(n+1)/200,15);
    add(3*Q/2,36*Q,5);
  }
  return out;
}
ll checks,paid,depthHi;
I gap;
bool exclude(Box b,int level){
  ++checks;depthHi=max<ll>(depthHi,level);
  auto x=b.x,y=b.y;auto &s=b.s,&p=b.p,&q=b.q;
  I A=slidemin(s.h,x.l-y.h,false),B=slidemin(s.h,y.l-x.h,false);
  I C=slidemin(s.h,x.l+y.l-Q,true);
  if(2*Q2>s.h*s.h){A=max(A,Q);B=max(B,Q);C=max(C,Q);}
  I cash=(x.l*(Q-y.h)*A+y.l*(Q-x.h)*B+x.l*y.l*C)/Q2;
  I low=max(cash,16*x.l*y.l/(9*Q));
  I b0=R(x)+R(y)-Q,b1=RR(x)+RR(y)-Q;
  s.l=max(s.l,root(Q*(b0+low)));
  if(s.l>s.h)return true;
  I D=max(low,s.l*s.l/Q-b1),M=ceilq(s.h*s.h,Q)-b0;
  p.l=max(p.l,y.l*B/Q);q.l=max(q.l,x.l*A/Q);
  if(x.h<Q)p.h=min(p.h,ceilq(M*Q2-x.l*((Q-y.h)*A+y.l*C),Q*(Q-x.h)));
  if(y.h<Q)q.h=min(q.h,ceilq(M*Q2-y.l*((Q-x.h)*B+x.l*C),Q*(Q-y.h)));
  if(p.span()<0||q.span()<0)return true;
  auto l=assemble(x,y,s,p,q,D,M,A,C);
  auto r=assemble(y,x,s,q,p,D,M,B,C);
  I u=l(0),v=r(0),value=u+v;
  I target=s.l-Q-50,need=0,esc=max(min(u,l.escape)+v,min(v,r.escape)+u);
  if(value>=target&&M<3*Q/2&&x.h<Q&&y.h<Q&&esc<target){
    I ell=min({ceilq(Q*p.h-y.l*B,Q-y.h),ceilq(Q*q.h-x.l*A,Q-x.h),
               ceilq(Q2*(M-cash),(Q-x.h)*(Q-y.h))});
    if(ell<0)return true;
    need=5*Q/2-2*(root(Q*(Q+ell))+1);
    if(need>0){
      ++paid;
      I total=esc;
      int n=x.span()+y.span()<Q/125?20:6;
      // Closed intervals for the first excess, cap the sum of the two lower bounds by need.
      for(int i=0;i<n;i++){
        I z=l(need*i/n),zz=r(need*(n-1-i)/n);
        total=max(total,min(u,z)+min(v,zz));
        if(total>=target)break;
      }
      value=min(value,total);
    }
  }
  if(value<target){gap=min(gap,s.l-Q-value);return true;}
  if(level>108||checks>200000){
    std::printf("residual at level %d cells %lld\n",level,checks);
    for(auto z:{x,y,s,p,q})std::printf("[%lld,%lld] ",ll(z.l),ll(z.h));
    std::printf("\nshortfall %lld first %lld second %lld escape %lld need %lld charge %lld %lld\n",ll(value+Q-s.l),ll(u),ll(v),ll(esc),ll(need),ll(l.j),ll(r.j));
    return false;
  }
  Range Box::*which=&Box::x;
  I big=0;
  for(auto field:{&Box::x,&Box::y,&Box::s,&Box::p,&Box::q}){
    I v=(b.*field).span()*(field==&Box::s?57:field==&Box::x?41:field==&Box::y?40:10);
    if(v>big){big=v;which=field;}
  }
  Box right=b;auto &z=b.*which;assert(z.span()>1);
  (right.*which).l=z.h=(z.l+z.h)/2;
  return exclude(b,level+1)&&exclude(right,level+1);
}
int main(){
 make_grid();
 std::printf("Q=%lld N=%d\n",ll(Q),pi);
 bool success=true;
 for(int end:{17,15,14}){
   int start=end==17?15:end-1;
   gap=10*Q;checks=paid=depthHi=0;
   bool ok=exclude({{0,Q},{0,Q},{start*Q/10,end*Q/10},{0,8*Q},{0,8*Q}},0);
   std::printf("band %d %d %s %lld nodes %lld paired depth %lld gap %lld\n",start,end,ok?"closed":"OPEN",checks,paid,depthHi,ll(gap));
   std::fflush(stdout);success&=ok;
 }
 return success?0:1;
}
