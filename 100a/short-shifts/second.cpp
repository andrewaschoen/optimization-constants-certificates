// Real cosine recurrence, evaluated with integer division towards zero.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using I=std::int64_t;
using D=__int128_t;
constexpr I Q=I(1)<<60;
bool bounded(I x){return -2*Q<=x && x<=2*Q;}
int main(){
    int n,k,m;
    if(!(std::cin>>n>>k>>m)||n!=294||k<=0||k>16000000||m<1||m>k||k%m) return 1;
    std::vector<I> z(k+1,0);
    for(int j=0;j<n;++j){
        I a,b,c,w;
        if(!(std::cin>>a>>b>>c>>w)||!bounded(c)||w < -4000000000000LL||w>4000000000000LL) return 2;
        for(int i=0;i<=k;++i){
            if(!bounded(a)||!bounded(b))return 3;
            z[i]+=I(D(a)*w/Q);
            D v=2*D(c)*b/Q-a;
            if(v < -2*Q || v>2*Q)return 4;
            a=b; b=I(v);
        }
    }
    for(int i=0;i<k;i+=m){
        I least=z[i];for(int j=1;j<=m;++j)least=std::min(least,z[i+j]);
        std::cout<<least<<'\n';
    }
}
