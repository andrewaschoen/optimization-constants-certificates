// C++17 with signed __int128. Every stored score is a lower bound.
// Run: c++ -std=c++17 -O3 check.cpp -o check && ./check table.txt
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <map>
#include <set>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Z=long long;
using I=__int128;
using W=uint64_t;
using Point=pair<int,int>;
using Region=set<Point>;
using Edge=pair<Point,Point>;
using Cut=vector<Edge>;
using Row=array<Z,19>;
using Table=vector<Row>;
const Z unit=1LL<<45, Q=100000000;
const I D=I(Q)*Q*Q;
void test(bool b){if(!b)throw runtime_error("failed check");}
Z narrow(I n){test(-(I(1)<<60)<n && n<(I(1)<<60));return Z(n);}
Z down(I n,I d=unit){return narrow(n>=0?n/d:-((-n+d-1)/d));}
Z lower(I n){return down(n*unit,D);}
int colour(Point a){
    int s=(a.first%3+3)%3;
    test(s && s==(a.second%3+3)%3);
    return s==1 ? 1 : -1;
}
vector<Point> adj(Point a){
    int x=a.first,y=a.second,s=colour(a);
    return {{x+s,y+s},{x-2*s,y+s},{x+s,y-2*s}};
}
Cut boundary(const Region& V){
    Region seen{*V.begin()};
    for(size_t i=0;i<V.size();++i)for(Point x:Region(seen))for(Point y:adj(x))if(V.count(y))seen.insert(y);
    test(seen==V);
    Cut all,b;
    for(Point x:V)for(Point y:adj(x))if(!V.count(y))all.emplace_back(x,y);
    test(!all.empty() && all.size()<=12);
    auto [x,y]=all.front();
    for(size_t k=0;k<10*V.size()+1;k++){
        if(V.count(y))swap(x,y);
        else if(!b.empty() && Edge(x,y)==all[0])break;
        else b.emplace_back(x,y);
        auto a=adj(x);auto j=find(a.begin(),a.end(),y)-a.begin();test(j<3);
        y=a[(j+2)%3];
    }
    test(b.size()==all.size() && set<Edge>(b.begin(),b.end())==set<Edge>(all.begin(),all.end()));
    return b;
}
Point iso(Point a,int op){
    if(op==6)return {9-a.first-a.second,a.second};
    int x=a.first-4,y=a.second+2;
    if(op>=3)swap(x,y);
    for(int i=0;i<op%3;i++){int z=-x-y;y=x;x=z;}
    return {x+4,y-2};
}
vector<int> perm(const Region& T,int op){
    Cut c=boundary(T);
    for(Point z:T)test(T.count(iso(z,op)) && colour(z)==colour(iso(z,op)));
    vector<int> p;
    for(auto [x,y]:c){
        auto k=find(c.begin(),c.end(),Edge(iso(x,op),iso(y,op)))-c.begin();
        test(k<int(c.size()));p.push_back(k);
    }
    return p;
}
using Labels=array<int,20>;
int at(W w,int i){return (w>>(4*i))&15;}
W canonical(Labels a,int n,int m=0,int l=1){
    if(m==l)return 0;
    int code[20]={},free=3,mark=1;
    W w=0;
    for(int j=0;j<n;j++){
        int t=a[j];test(t>=0 && t<20);
        if(!code[t])code[t]=(t==m || t==l)?mark++:free++;
        w|=W(code[t]-1)<<(4*j);
    }
    return mark==3?w:0;
}
W action(W w,const vector<int>&p){
    Labels a{};
    for(int j=0;j<int(p.size());j++)a[j]=at(w,p[j]);
    return canonical(a,int(p.size()));
}
// Restricted growth strings. Repeating a label bars every later-started
// block seen so far, exactly the prohibition on an alternating quadruple.
struct Words{
    vector<W> word{0};
    vector<int> hash;
    int n;
    int slot(W w)const{
        W j=(w*(W)11400714819323198485ULL)>>24;
        j&=hash.size()-1;
        while(hash[j] && word[hash[j]]!=w)j=(j+1)&(hash.size()-1);
        return int(j);
    }
    int index(W w)const{
        if(!w)return 0;
        int i=hash[slot(w)];test(i!=0);return i;
    }
    void gen(Labels& a,int j,int k,int dead){
        if(j==n){
            for(int u=0;u<k;u++)for(int v=u+1;v<k;v++)
                word.push_back(canonical(a,n,u,v));
            return;
        }
        for(int i=0;i<=k;i++)if(!(dead&(1<<i))){
            a[j]=i;
            int bar=i==k?0:(1<<k)-(1<<(i+1));
            gen(a,j+1,max(k,i+1),dead|bar);
        }
    }
    explicit Words(int count):n(count){
        Labels a{};gen(a,0,0,0);
        unsigned size=1;while(size<2*word.size())size*=2;
        hash.resize(size);
        for(int i=1;i<int(word.size());i++){
            test(word[i]);int k=slot(word[i]);test(!hash[k]);hash[k]=i;
        }
    }
};
const Words& words(int n){
    static map<int,Words> cache;
    return cache.try_emplace(n,n).first->second;
}
struct Law{
    I u,v;
    array<I,5> mass()const{return {D-3*u+2*v,u-v,u-v,u-v,v};}
    void check(int q)const{
        for(I x:mass())test(x>0 && x<D);
        test(q*u>10000*v && q*(D-u)>20000*(u-v));
    }
};
struct Interval{
    Z lo,hi;
    I mul(Z v)const{return I(v)*(v<0?hi:lo);}
};
Interval approx(I a){return {lower(a),lower(a)+1};}
Interval times(Interval a,Interval b){
    return {down(I(a.lo)*b.lo),-down(-I(a.hi)*b.hi)};
}
struct Input{
    int P,R,q,M,count,sig;
    Law a,b;
    explicit Input(ifstream &f){
        test(bool(f>>P>>R>>q>>M>>count));
        test(P>50000000 && P<55000000 && R>79000000 && R<83000000);
        test(q==2875 && P>=52400000 && P<=52500000 && M==1000000000 && count==109023);
        I p=P,r=R;
        a={r*r*Q,r*r*r};b={p*Q*Q+p*p*(Q-p),p*p*(3*Q-2*p)};
        a.check(10000);b.check(10000);test(3*a.u<2*D && 3*b.u<2*D);test(b.u>a.u && b.v>a.v && 2*b.u>D);
        auto u=approx(a.u),v=approx(a.v),s=approx(b.u),t=approx(b.v);
        I lo=3*I(u.lo)*s.lo-I(v.hi)*t.hi-I(unit)*unit;
        I hi=3*I(u.hi)*s.hi-I(v.lo)*t.lo-I(unit)*unit;
        test(hi<0 || lo>0);sig=hi<0?1:-1;
        cout<<"p="<<P<<"/100000000  r="<<R<<"/100000000  q=V/U "<<(sig==1?"LOWER":"UPPER")<<endl;
    }
};
// A local partition on the free legs of one cell or two adjacent cells.
// Partitions with identical connectivity are grouped. The unscaled
// probability coefficients are enclosed at the requested time endpoints.
struct Pattern{
    vector<pair<int,int>> joins;
    vector<int> read;
    array<Interval,2> w{};
};
struct Step{
    vector<Pattern> patterns;
    int inc=0;
    Step(const Region& large,const Region& small,vector<Point> block,const Input& in){
        auto outer=boundary(large),inner=boundary(small);
        test(block.size()==1 || block.size()==2);
        if(block.size()==2 && colour(block[0])<0)swap(block[0],block[1]);
        for(auto z:block)inc+=colour(z)>0;
        test(inc<=1);
        map<Edge,int> names;
        vector<array<int,3>> cells;
        vector<int> src;
        for(Point z:block){
            array<int,3> e{};int i=0;
            for(Point y:adj(z)){
                if(large.count(y) && !small.count(y)){e[i++]=4;continue;}
                int k=int(names.size());names[{z,y}]=k;e[i++]=k;
                auto it=find(outer.begin(),outer.end(),Edge(z,y));
                src.push_back(it==outer.end()?12+k:int(it-outer.begin()));
            }
            cells.push_back(e);
        }
        test(names.size()==2+block.size());
        map<vector<int>,array<Interval,2>> groups;
        for(int s=0;s<5;s++)for(int t=0;t<(block.size()==1?1:5);t++){
            vector<int> l{0,1,2,3,4};
            auto link=[&](int x,int y){
                int a=l[x],b=l[y];for(int &j:l)if(j==max(a,b))j=min(a,b);
            };
            for(int i=0;i<int(cells.size());i++){
                auto e=cells[i];int h=i?t:s;
                if(h==4){link(e[0],e[1]);link(e[1],e[2]);}
                else if(h)link(e[h-1],e[h%3]);
            }
            l.resize(names.size());
            for(int d=0;d<=inc;d++){
                Interval p=approx((inc && !d?in.a:in.b).mass()[s]);
                if(block.size()==2)p=times(p,approx(in.b.mass()[t]));
                auto &v=groups[l][d];v.lo+=p.lo;v.hi+=p.hi;
            }
        }
        for(const auto& [l,weight]:groups){
            Pattern h;h.w=weight;
            for(int j=0;j<int(l.size());j++)if(l[j]!=j)h.joins.emplace_back(src[l[j]],src[j]);
            for(auto [x,y]:inner){
                auto it=find(outer.begin(),outer.end(),Edge(x,y));
                h.read.push_back(it==outer.end()?src.at(names.at({y,x})):int(it-outer.begin()));
            }
            patterns.push_back(h);
        }
    }
    int dest(W w,const Pattern &h,const Words& less)const{
        Labels a{},b{};
        for(int i=0;i<16;i++)a[i]=i<12?at(w,i):i;
        // 0 and 1 are the labels of the marked blocks. Retain the smaller
        // label on every merge. A merge of the two marks kills the state.
        for(auto [i,j]:h.joins){
            int x=a[i],y=a[j];if(x==y)continue;
            if(x+y==1)return 0;
            for(int k=0;k<16;k++)if(a[k]==max(x,y))a[k]=min(x,y);
        }
        for(int i=0;i<less.n;i++)b[i]=a[h.read[i]];
        return less.index(canonical(b,less.n));
    }
};
void lift(Region& T,Table& H,int &degree,const vector<vector<Point>>& peel,const Input& in){
    for(auto it=peel.rbegin();it!=peel.rend();++it){
        Region V=T;for(auto z:*it)test(V.insert(z).second);
        Step m(V,T,*it,in);
        auto &big=words(int(boundary(V).size()));auto &small=words(int(boundary(T).size()));
        test(H.size()==small.word.size() && degree+m.inc<=9);
        Table Y(big.word.size());
        for(int i=1;i<int(Y.size());i++){
            array<I,10> acc{};
            for(auto& h:m.patterns){
                int j=m.dest(big.word[i],h,small);if(j==0)continue;
                for(int k=0;k<=m.inc;k++)for(int d=0;d<=degree;d++)
                    acc[d+k]+=h.w[k].mul(H[j][d]);
            }
            for(int d=0;d<=degree+m.inc;d++)Y[i][d]=down(acc[d]);
        }
        degree+=m.inc;T=V;H.swap(Y);
    }
}
void add_corrections(ifstream& f,const Input& in,const Region& T,Table& H){
    auto &A=words(10);auto p=perm(T,6);
    test(H.size()==A.word.size());
    vector<bool> done(H.size());
    Interval v=approx(in.b.v-in.a.v);
    for(int i=0;i<in.count;i++){
        W w;Z c[3];
        test(bool(f>>hex>>w>>dec>>c[0]>>c[1]>>c[2]));
        int j=A.index(w),k=A.index(action(w,p));
        test(j && k && j!=k && !done[j] && !done[k]);
        done[j]=done[k]=true;
        // Multiply degree-two Bernstein data by (X+Y)^3.
        for(int d=0;d<=2;d++){
            test(c[d]>=-in.M && c[d]<=in.M);
            for(int b=0;b<=3;b++){
                Z m=c[d]*(d==1?2:1)*(b==1||b==2?3:1);
                H[j][b+d]=narrow(I(H[j][b+d])+down(v.mul(m),in.M));
                H[k][b+d]=narrow(I(H[k][b+d])+down(v.mul(-m),in.M));
            }
        }
    }
    string junk;test(!(f>>junk) && f.eof());
    for(int j=1;j<int(done.size());j++)test(done[j]==(action(A.word[j],p)!=A.word[j]));
}
// Unnormalized detachment, scaled by U per contact. Nonfixed rows
// must be done before their fixed sources acquire this normalization.
void thin(Table& H,const Input& in,const Region& T){
    auto &A=words(12);auto cut=boundary(T);
    int degree=9;
    for(int pos=0;pos<12;pos++){
        bool a=colour(cut[pos].second)>0;
        int inc=int(a);
        Interval stay[2],split[2];
        for(int k=0;k<=inc;k++){
            auto law=(a && !k)?in.a:in.b;
            auto scaled=[](I n){Z lo=down(3*n*unit,2*D);return Interval{lo,lo+1};};
            stay[k]=scaled(law.v);
            split[k]=scaled(law.u-law.v);
        }
        vector<int> fixed;
        auto put=[&](int i,int j){
            for(int k=degree+inc;k>=0;k--){
                I total=0;
                for(int z=0;z<=inc;z++)if(z<=k && k-z<=degree)
                    total+=stay[z].mul(H[i][k-z])+split[z].mul(H[j][k-z]);
                H[i][k]=down(total);
            }
        };
        for(int i=1;i<int(H.size());i++){
            Labels w{};for(int k=0;k<12;k++)w[k]=at(A.word[i],k);
            w[pos]=12;int j=A.index(canonical(w,12));
            if(i==j)fixed.push_back(i);else put(i,j);
        }
        for(int i:fixed)put(i,i);
        degree+=inc;
    }
    test(degree==18);
}
// For an already noncrossing word, a new crossing after merging
// the marks needs an unmarked chord with marks on both sides.
bool cofacial(W w){
    for(int i=0;i<12;i++)for(int k=i+2;k<12;k++){
        if(at(w,i)<2 || at(w,i)!=at(w,k))continue;
        bool inside=false,outside=false;
        for(int j=0;j<12;j++)if(at(w,j)<2){
            if(i<j && j<k)inside=true;else outside=true;
        }
        if(inside && outside)return false;
    }
    return true;
}
void certify(const char* path){
    ifstream f(path);Input in(f);
    Region T{{4,-2}};
    auto &A=words(3);
    Table H(A.word.size());
    for(int i=1;i<int(H.size());i++){
        int n=1;W w=A.word[i];if(max({at(w,0),at(w,1),at(w,2)})==1)n=2;
        H[i][0]=lower(in.sig*((n==2?in.b.v-in.a.v:0)-n*(in.b.u-in.a.u)));
    }
    int degree=0;
    lift(T,H,degree,{{{8,-7}},{{1,1},{2,-1}},{{2,2}},{{4,1},{5,2}},{{7,1},{8,-1}},
                     {{5,-4},{7,-5}},{{7,-2},{8,-4}},{{5,-1}}},in);
    test(T.size()==14 && degree==5 && boundary(T).size()==10);
    Region overlap=T;
    add_corrections(f,in,T,H);
    lift(T,H,degree,{{{-2,1},{-1,2}},{{-1,-1}},{{7,-8},{5,-7}},{{4,-5},{2,-4}},{{1,-2}}},in);
    test(T.size()==22 && degree==9 && boundary(T).size()==12);
    Region check,ext;
    for(auto [x,y]:T)if(T.count({x-3,y}))check.insert({x,y});
    test(check==overlap);
    for(auto [x,y]:boundary(T))test(ext.insert(y).second);
    vector<vector<int>> group;
    for(int k=0;k<6;k++)group.push_back(perm(T,k));
    thin(H,in,T);
    Cut cut=boundary(T);Region used=T;
    for(auto e:cut)test(used.insert(e.second).second);
    for(int j=0;j<12;j++)test(colour(cut[j].second)==(j%4?1:-1));
    for(int j:{1,2,5,6,9,10}){
        auto a=adj(cut[j].second),b=adj(cut[j+1].second);
        int found=0;
        for(Point v:a)if(find(b.begin(),b.end(),v)!=b.end()){
            test(used.insert(v).second && colour(v)==-1);found++;
        }
        test(found==1);
        auto &W12=words(12);
        for(int i=1;i<int(H.size());i++){
            Labels t{};for(int k=0;k<12;k++)t[k]=at(W12.word[i],k);
            int l=min(t[j],t[j+1]),r=max(t[j],t[j+1]);
            if(l==r)continue;
            int outer=(j%4==1?j:j+1), label=t[outer], multiplicity=0;
            for(int k=0;k<12;k++)multiplicity+=int(t[k]==label);
            int rate=(label<2||multiplicity>1?3160:in.q);
            for(int k=0;k<12;k++)if(t[k]==r)t[k]=l;
            int y=r==1?0:W12.index(canonical(t,12));
            for(int k=0;k<19;k++)
                H[i][k]=down(I(10000-rate)*H[i][k]+I(rate)*H[y][k],10000);
        }
    }
    auto &B=words(12);
    // Eligibility is frozen on the input word. Process high block counts
    // first. Every nonidentity image has fewer blocks, so is still original.
    {
        vector<vector<int>> bucket(12);
        for(int i=1;i<int(H.size());i++){
            int z=0;
            for(int k=0;k<12;k++)z=max(z,at(B.word[i],k));
            bucket.at(z).push_back(i);
        }
        for(int block=11;block>=1;block--)for(int i:bucket[block]){
            Labels input{};
            int times[16]={},sel[6],m=0;
            for(int k=0;k<12;k++)++times[input[k]=at(B.word[i],k)];
            for(int c:{2,6,10}){
                int a=input[c];
                if((a<2||times[a]>1)&&input[c-1]!=a&&input[c+1]!=a){
                    sel[m++]=c-1;sel[m++]=c;
                }
            }
            if(!m)continue;
            array<I,19> acc{};I sum=0;
            for(int mask=0;mask<(1<<m);mask++){
                Labels t=input;
                I factor=1;bool dead=false;
                for(int j=0;j<m;j++){
                    if(!(mask>>j&1)){factor*=389;continue;}
                    factor*=11;
                    int a=t[sel[j]],b=t[sel[j]+1];
                    if(a>b)swap(a,b);
                    if(a==b)continue;
                    if(b==1)dead=true;
                    for(int k=0;k<12;k++)if(t[k]==b)t[k]=a;
                }
                sum+=factor;
                if(dead)continue;
                int id=B.index(canonical(t,12));
                if(id!=i){
                    int z=0;
                    for(int k=0;k<12;k++)z=max(z,at(B.word[id],k));
                    test(z<block);
                }
                for(int k=0;k<19;k++)acc[k]+=factor*H[id][k];
            }
            I e=1;for(int k=0;k<m;k++)e*=400;test(sum==e);
            for(int k=0;k<19;k++)H[i][k]=down(acc[k],sum);
        }
    }

    vector<bool> visited(H.size());int triples=0,sixes=0,visible=0,orbits=0;
    Row mn;mn.fill(numeric_limits<Z>::max());
    array<W,19> worst{};
    for(int i=1;i<int(H.size());i++)if(!visited[i]){
        set<int> orbit;
        for(auto &g:group)orbit.insert(B.index(action(B.word[i],g)));
        test(orbit.count(i) && (orbit.size()==3 || orbit.size()==6));
        if(orbit.size()==3)triples++;else sixes++;
        Row sum{};
        for(int j:orbit){
            test(j>0 && !visited[j]);visited[j]=true;
            for(int k=0;k<19;k++)sum[k]=narrow(I(sum[k])+H[j][k]);
        }
        if(!cofacial(B.word[i]))continue;
        visible+=orbit.size();orbits++;
        for(int k=0;k<19;k++)if(sum[k]<mn[k]){mn[k]=sum[k];worst[k]=B.word[i];}
    }
    cout<<"words "<<H.size()-1<<" triples "<<triples<<" sixes "<<sixes<<endl;
    test(H.size()==3879877 && triples==4520 && sixes==644386);
    cout<<"cofacial states "<<visible<<" orbits "<<orbits<<endl;
    test(visible==1961256 && orbits==328066);
    Z bin=1;
    cout<<"d   min (units of 2^-45)   floor(10^12 normalized)   word (hex)"<<endl;
    for(int k=0;k<19;k++){
        cout<<k<<" "<<mn[k]<<" "<<down(I(1000000000000LL)*mn[k],I(bin)*unit)<<" "<<hex<<worst[k]<<dec<<endl;
        bin=bin*(18-k)/(k+1);
    }
    test(*min_element(mn.begin(),mn.end())>0);
    cout<<"COFACIAL PASS "<<in.P<<endl;
}
int main(int argc,char**argv){
    test(argc>1);bool ok=true;
    for(int i=1;i<argc;i++)try{certify(argv[i]);}
        catch(const exception& e){cerr<<"FAIL "<<argv[i]<<" "<<e.what()<<endl;ok=false;}
    return ok?0:1;
}
