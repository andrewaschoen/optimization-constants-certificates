// Fixed point, Q=2^50. Each input tuple consists of a signed integer
// amplitude and two complex numbers in signed Q units (phase and step).
#include <cstdint>
#include <iostream>
#include <vector>
#include <algorithm>
using I=std::int64_t;
using D=__int128_t;
constexpr I Q=I(1)<<50;
static inline I truncq(D v){return I(v/Q);}
int main(){
    int n,k,m;
    if(!(std::cin>>n>>k>>m) || n<=0 || n>400 || k<1 || k>16000000 || m<1 || m>k || k%m) return 1;
    std::vector<I> total(k+1,0);
    for(int j=0;j<n;++j){
        I w,a,b,c,d;
        if(!(std::cin>>w>>a>>b>>c>>d)) return 2;
        if(w < -4000000000000LL || w > 4000000000000LL || c < -2*Q || c>2*Q || d < -2*Q || d>2*Q) return 3;
        for(int i=0;i<=k;++i){
            if(a < -2*Q || a>2*Q || b < -2*Q || b>2*Q) return 4;
            total[i]+=truncq(D(a)*w);
            I r=truncq(D(a)*c-D(b)*d), s=truncq(D(b)*c+D(a)*d);
            a=r; b=s;
        }
    }
    for(int i=0;i<k;i+=m){
        auto p=std::min_element(total.begin()+i,total.begin()+i+m+1);
        std::cout<<*p<<' '<<(p-total.begin())<<'\n';
    }
}
