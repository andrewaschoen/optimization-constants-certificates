// Compute the sparse polynomial v^T M v. No floating point or modular reduction.
// The two signed limbs are accumulated separately. Bounds are checked per call.
#include <cassert>
#include <iostream>
#include <algorithm>
#include <vector>
#include <string>
#include <cstdint>
using I=__int128;
using U=unsigned __int128;
using namespace std;
struct P { I lo=0,hi=0; };
struct Atom {unsigned key; int coeff;};
I readlimb(){
    string s;
    assert(cin>>s);
    bool neg=s[0]=='-';
    I t=0;
    for(size_t i=neg;i<s.size();i++){
        assert('0'<=s[i] && s[i]<='9');
        t=t*10+s[i]-'0';
        assert(t<(I(1)<<89));
    }
    return neg?-t:t;
}
string str(I v){
    bool neg=v<0;
    if(neg)v=-v;
    string s;
    do{s.push_back(char('0'+v%10));v/=10;}while(v);
    if(neg)s.push_back('-');
    reverse(s.begin(),s.end());
    return s;
}
int main(){
    ios::sync_with_stdio(false);cin.tie(nullptr);
    unsigned tri[32768]={};
    unsigned count=0;
    for(unsigned i=0;i<32768;i++)if((i&31)+((i>>5)&31)+(i>>10)<=20)tri[i]=count++;
    assert(count==1771);
    vector<unsigned> dict(count*count,0);
    vector<unsigned> keys(1);
    for(unsigned k=0;k<(1u<<15);++k){
        unsigned a=(k&31)+((k>>5)&31)+(k>>10);
        if(a>20)continue;
        for(unsigned j=0;j<(1u<<15);++j){
            unsigned b=(j&31)+((j>>5)&31)+(j>>10);
            if(a+b>20)continue;
            dict[tri[k]*count+tri[j]]=keys.size();
            keys.push_back((k<<15)+j);
        }
    }
    assert(keys.size()==230231);
    int n;
    assert(cin>>n && n>0 && n<=1040);
    vector<vector<Atom>> v(n);
    uint64_t norm=0;
    for(auto &row:v){
        unsigned num;assert(cin>>num && num<20000);
        for(unsigned j=0;j<num;++j){
            unsigned w; int c;
            assert(cin>>w>>c && w<(1u<<30) && -1000000<c && c<1000000);
            int d=0; for(int s=0;s<30;s+=5)d+=(w>>s)&31;
            assert(d<=10);
            norm+=abs(c);row.push_back({w,c});
        }
    }
    assert(norm>0 && norm<(1u<<26));
    U maxlimb=((U(1)<<126)-1)/norm/norm;
    vector<P> out(keys.size());
    for(int i=0;i<n;++i)for(int j=i;j<n;++j){
        I x=readlimb(),y=readlimb();
        assert(U(x<0?-x:x)<=maxlimb && U(y<0?-y:y)<=maxlimb);
        if(i!=j){x*=2;y*=2;}
        for(auto a:v[i]){
            I u=x*a.coeff, h=y*a.coeff;
            for(auto b:v[j]){
                unsigned w=a.key+b.key;
                P &p=out[dict[tri[w>>15]*count+tri[w&32767]]];
                p.lo+=u*b.coeff;p.hi+=h*b.coeff;
            }
        }
    }
    string extra;assert(!(cin>>extra));
    for(unsigned id=1;id<keys.size();++id){
        auto &z=out[id];
        if(z.lo || z.hi)cout<<keys[id]<<" "<<str(z.lo)<<" "<<str(z.hi)<<"\n";
    }
}
