// Directed fixed-point arithmetic for the projection checks.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <algorithm>
#include <array>
using I=long long;
using Z=__int128;
using std::min;
using std::max;
using Box=std::array<std::array<I,2>,4>;
constexpr I N=1LL<<31, M=1LL<<51;
constexpr I pl=3141592653LL*N/1000000000;
constexpr I pu=3141592654LL*N/1000000000+1;
constexpr I l(I v){return v*N/1000;}
constexpr I u(I v){return (v*N+999)/1000;}
void need(bool pass){if(!pass){std::fputs("arithmetic range failure\n",stderr);std::abort();}}
I dn(Z x,I y){need(y>0);Z z=x/y-(x%y<0);need(-(Z(1)<<61)<z&&z<(Z(1)<<61));return I(z);}
I up(Z x,I y){return -dn(-x,y);}
I L(I a,I b){return dn(Z(a)*N,b);}
I U(I a,I b){return up(Z(a)*N,b);}
I ml(I a,I b){return dn(Z(a)*b,N);}
I mu(I a,I b){return up(Z(a)*b,N);}
I sl(I a){return ml(a,a);}
I su(I a){return mu(a,a);}
I root(Z a){
    need(0<=a&&a<Z(512*N)*(512*N));
    I t=I(std::sqrt(double(a)));need(t>=0&&t<=512*N);
    while(Z(t)*t>a)--t;
    while(Z(t+1)*(t+1)<=a)++t;
    return t;
}
I rl(I a){return root(Z(a)*N);}
I ru(I a){return rl(a)+1;}
// Lower or negative-upper coefficients at internal scale M.
// f=0 cosine, 1 sine, 2 arctangent.
constexpr I coeff(int f,int up0,int j){
    Z a=((j+up0)%2==1)?-M:M, b=1;
    if(f==2) b=2*j+1;
    else for(int k=2;k<=2*j+f;k++)b*=k;
    return I(a/b-(a%b<0));
}
template<int f,int uu,int j> I series(Z z){
    if constexpr(j==9+uu)return coeff(f,uu,j);
    else return coeff(f,uu,j)+dn(z*series<f,uu,j+1>(z),N*N);
}
template<int f,int uu> I horner(I x){
    need(x>=0&&x<=(f==2?u(201):2*N));
    I v=series<f,uu,0>(Z(x)*x);
    I ans=f==0?dn(Z(v)*N,M):dn(Z(v)*x*(f==2?8:1),M);
    return uu?-ans:ans;
}
I co(I a){
    need(a>=0);
    return a<=2*N?horner<0,0>(a):-horner<0,1>(max(0LL,pl-a));
}
I Co(I a){
    need(a>=0&&a<=pu);
    return a<=2*N?horner<0,1>(a):-horner<0,0>(pu-a);
}
I sn(I a){
    need(a>=0&&a<=pu);
    return max(0LL,horner<1,0>(a<=2*N?a:max(0LL,pl-a)));
}
I Sn(I a){
    need(a>=0&&a<=pu);
    if(pl/2<=a&&a<=up(pu,2))return N;
    return min(N,horner<1,1>(a<=2*N?a:pu-a));
}
template<int uu> I av(I a,I b){
    if(b<=0)return uu?up(pu,2):pl/2;
    need(a>=0);
    for(int i=0;i<3;i++){
       I y=b+root(Z(a)*a+Z(b)*b);
       a=uu?U(a,y):L(a,y+1);
       b=N;
    }
    return horner<2,uu>(a);
}
I at(I a,I b){return av<0>(a,b);}
I AT(I a,I b){return av<1>(a,b);}
I il(I a){need(0<=a&&a<=N);return at(a,root(Z(N)*N-Z(a)*a)+1);}
I iu(I a){need(0<=a&&a<=N);return AT(a,root(Z(N)*N-Z(a)*a));}
I G(I x){return max(0LL,pl-2*iu(min(N,up(x,2))));}
I E(I x){
    need(x>=N);I y=root(Z(x)*x-Z(N)*N);
    return max(0LL,y-AT(y+1,N));
}
I eup(I x){
    need(x>=N);I y=root(Z(x)*x-Z(N)*N);
    return y+1-at(y,N);
}
I radial(I x,I a){
    I s=max(0LL,min(a,pl/2-iu(U(N,x))));
    return max(0LL,ml(x,sn(s))-s);
}
template<typename F> bool cover(const Box& initial,const F& f,I& number,I limit,I minspan){
    if(++number>limit){std::puts("box budget exhausted");return false;}
    if(f(initial))return true;
    int i=0;
    for(int j=1;j<4;j++)if(initial[j][1]-initial[j][0]>initial[i][1]-initial[i][0])i=j;
    auto [a,b]=initial[i];
    if(b-a<minspan){
        std::printf("unresolved");
        for(auto p:initial)std::printf(" [%lld,%lld]",p[0],p[1]);
        std::puts("");
        return false;
    }
    Box child=initial;
    child[i][0]=(a+b)/2;
    if(!cover(child,f,number,limit,minspan))return false;
    child[i][0]=a;child[i][1]=(a+b)/2;
    return cover(child,f,number,limit,minspan);
}

