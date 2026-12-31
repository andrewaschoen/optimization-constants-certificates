// Independent maximization on the same signed table stream.
// Expand sparse keys onto physical sites. Use 3 x 12-bit lookups only
// for dense terms. Relax crossing terms onto the core and RIGHT wing,
// drop all penalties in those relaxed terms, and cut by binary search.
#include <algorithm>
#include <iostream>
#include <vector>
#include <array>
#include <utility>
#include <unordered_map>
#include <stdexcept>
#include <cstdint>
using namespace std;
using Z=int64_t;
using U=uint64_t;
Z num(){ Z v; if(!(cin>>v))throw runtime_error("stream");return v; }
struct Fn {
    U sup=0;
    vector<Z> v;
    unordered_map<U,Z> r,relaxed;
    array<vector<unsigned>,3> lut;
    Fn(bool sparse,U rightcore){
        int k=num();
        vector<U> sites;
        if(!sparse)for(auto& t:lut)t.assign(4096,0);
        for(int i=0;i<k;i++){
            int j=num(); U s=U(1)<<j;
            sup|=s; sites.push_back(s);
            if(!sparse)lut[j/12][1u<<(j%12)]=1u<<i;
        }
        if(!sparse){
            for(auto& t:lut)for(int j=1;j<4096;j++)t[j]=t[j&(j-1)]|t[j&-j];
            v.assign(1u<<k,0);
        }
        for(int m=num();m--;){
            int key=num(); Z val=num();
            if(!sparse)v.at(key)=val;
            else {
                U mask=0;
                for(int j=0;j<k;j++)if(key>>j&1)mask|=sites[j];
                r.emplace(mask,val);
                if(val>0){
                    auto& a=relaxed[mask&rightcore];
                    a=max(a,val);
                }
            }
        }
    }
    Z eval(U x) const {
        if(!v.empty())return v[lut[0][x&4095]|lut[1][x>>12&4095]|lut[2][x>>24]];
        auto i=r.find(x&sup);return i==r.end()?0:i->second;
    }
    Z upper(U x) const {
        auto i=relaxed.find(x&sup);return i==relaxed.end()?0:i->second;
    }
};
using Entry=pair<Z,U>;
void work(int probe){
    int n=num(),c=num(),l=num();Z cap=num();
    U C=(1ULL<<c)-1, L=((1ULL<<l)-1)<<c, R=((1ULL<<n)-1)^C^L;
    vector<U> tri; for(int k=num();k--;)tri.push_back(num());
    auto ok=[&](U x){for(auto t:tri)if(!(t&~x))return false;return true;};
    vector<Fn> a,b,d,m;
    for(int j=0;j<=1;j++)for(int k=num();k--;){
        Fn f(j,C|R);
        if((f.sup&L)&&(f.sup&R))m.push_back(std::move(f));
        else if(f.sup&L)a.push_back(std::move(f));
        else if(f.sup&R)b.push_back(std::move(f));
        else d.push_back(std::move(f));
    }
    U count=0, witness=0;
    Z best=-1; // certified caps are strictly positive
    for(U h=C;;h=(h-1)&C){
        if(ok(h)){
            Z core=0;for(auto& t:d)core+=t.eval(h);
            auto extensions=[&](U side,const vector<Fn>& group){
                vector<Entry> rows;
                for(U w=side;;w=(w-1)&side){
                    if(ok(w|h))rows.emplace_back(0,w|h);
                    if(!w)break;
                }
                for(auto& t:group)for(auto& z:rows)z.first+=t.eval(z.second);
                return rows;
            };
            auto x=extensions(L,a),y=extensions(R,b);
            sort(x.begin(),x.end());
            for(auto [s,y0]:y){
                Z ub=s+core;
                for(auto& f:m)ub+=f.upper(y0);
                auto first=lower_bound(x.begin(),x.end(),Entry{cap-ub,0});
                for(;first!=x.end();first++){
                    U z=first->second|y0;
                    if(!ok(z))continue;
                    ++count;
                    Z total=s+core+first->first;
                    for(auto& f:m)total+=f.eval(z);
                    if(total>best){best=total;witness=z;}
                }
            }
        }
        if(!h)break;
    }
    cout<<"audit "<<probe<<" pairs "<<count<<" best "<<best<<" at "<<witness<<endl;
    if(best!=cap)throw runtime_error("audit discrepancy");
}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr); for(int i=0;i<3;i++)work(i);}
