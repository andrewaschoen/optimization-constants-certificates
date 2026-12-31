// Exact finite maximization. Read the checked integer tables from check.py.
// The first score separates into two functions when the core mask is fixed.
// The new terms can use *both* wings. We test them on every unpruned pair.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;
using Value = int64_t;
using Mask = uint64_t;
using Code = uint32_t;

void require(bool ok) { if (!ok) throw runtime_error("finite certificate rejected"); }
Value readnum() {
    Value x;
    require(bool(cin >> x));
    return x;
}
struct Table {
    Mask support = 0;
    array<array<Code,256>,5> lookup{};
    vector<Value> dense;
    unordered_map<Code,Value> sparse;
    Value upper = 0;
    unordered_map<Code,Value> conditional;
    void prepare(Mask core) {
        Code filter=project(core);
        for(const auto& e:sparse) {
            auto& cell=conditional[e.first&filter];
            cell=max(cell,e.second);
        }
    }
    Value given(Mask h) const {
        auto it=conditional.find(project(h));
        return it==conditional.end()?0:it->second;
    }
    Table(bool extra, int n) {
        int k = readnum();
        require(k >= 1 && k <= (extra ? 30 : 20));
        for (int h=0; h<k; ++h) {
            int j = readnum();
            require(0 <= j && j < n && !(support & (Mask(1)<<j)));
            support |= Mask(1)<<j;
            for (int b=0; b<256; ++b)
                if (b & (1<<(j%8))) lookup[j/8][b] |= Code(1)<<h;
        }
        if (!extra) dense.resize(Code(1)<<k);
        int size = readnum();
        for (int h=0; h<size; ++h) {
            Value p=readnum(), v=readnum();
            require(0<=p && p<(Value(1)<<k));
            if (extra) require(sparse.emplace(p,v).second);
            else { require(!dense[p]); dense[p]=v; }
            upper=max(upper,v);
        }
    }
    Code project(Mask m) const {
        return lookup[0][m & 255] | lookup[1][(m>>8)&255] |
            lookup[2][(m>>16)&255] | lookup[3][(m>>24)&255] | lookup[4][m>>32];
    }
    Value bonus(Mask m) const {
        auto it=sparse.find(project(m));
        return it==sparse.end() ? 0 : it->second;
    }
};
struct Candidate { Mask m; Value score; Value allowance=0; };
bool legal(Mask m, const vector<Mask>& forbidden) {
    for (Mask tri:forbidden) if ((m & tri)==tri) return false;
    return true;
}
vector<Candidate> wing(Mask core, int start, int len, const vector<Mask>& triples,
                       const vector<Table>& base) {
    vector<Candidate> ans;
    Mask side=((Mask(1)<<len)-1)<<start;
    for (Mask w=0; w<(Mask(1)<<len); ++w) {
        Mask m=core | (w<<start);
        if (legal(m,triples)) ans.push_back({m,0});
    }
    for (const auto& t:base) if (t.support & side)
        for (auto& a:ans) a.score += t.dense[t.project(a.m)];
    sort(ans.begin(),ans.end(),[](Candidate a,Candidate b){return a.score>b.score;});
    return ans;
}
void verify(int i) {
    int n=readnum(), c=readnum(), l=readnum(), r=n-c-l;
    require(n<=36 && c>=1 && l>=1 && r>=1);
    Value target=readnum();
    vector<Mask> triples;
    int nt=readnum();
    for(int k=0;k<nt;k++) triples.push_back(readnum());
    vector<Table> base,extra,L,R;
    Mask left=((Mask(1)<<l)-1)<<c, right=((Mask(1)<<r)-1)<<(c+l);
    int nb=readnum();
    for (int k=0;k<nb;k++) {
        base.emplace_back(false,n);
        Mask s=base.back().support;
        require(!(s & left) || !(s & right));
    }
    Value U=0;
    int ne=readnum();
    for (int k=0;k<ne;k++) {
        extra.emplace_back(true,n);
        U+=extra.back().upper;
        if (!(extra.back().support & right)) {
            L.push_back(std::move(extra.back())); extra.pop_back();
        } else if (!(extra.back().support & left)) {
            R.push_back(std::move(extra.back())); extra.pop_back();
        } else extra.back().prepare(((Mask(1)<<c)-1) | left);
    }
    Value best=numeric_limits<Value>::min();
    Mask witness=0;
    uint64_t tested=0;
    for(Mask h=0; h<(Mask(1)<<c); ++h) {
        if (!legal(h,triples)) continue;
        Value root=0;
        for(const auto& t:base)
            if (!(t.support & (left|right))) root+=t.dense[t.project(h)];
        auto A=wing(h,c,l,triples,base);
        auto B=wing(h,c+l,r,triples,base);
        auto adjust=[](auto& w, const auto& terms) {
            for (const auto& t:terms)
                for (auto& a:w) a.score+=t.bonus(a.m);
            sort(w.begin(),w.end(),[](Candidate a,Candidate b){return a.score>b.score;});
        };
        adjust(A,L); adjust(B,R);
        for(const auto& t:extra)
            for(auto& a:A) a.allowance+=t.given(a.m);
        for(auto& a:A) a.score+=a.allowance;
        sort(A.begin(),A.end(),[](Candidate a,Candidate b){return a.score>b.score;});
        for(auto a:A) {
            if(root+a.score+B[0].score<target) break;
            for(auto b:B) {
                Value val=root+a.score+b.score;
                if(val<target) break;
                val-=a.allowance;
                Mask m=a.m|b.m;
                if(!legal(m,triples)) continue;
                ++tested;
                for(const auto& t:extra) val+=t.bonus(m);
                if (val>best) {best=val; witness=m;}
                if (val>target) {
                    cerr << "Counterexample " << i << " mask " << m << " score " << val << endl;
                    require(false);
                }
            }
        }
    }
    cout << "Probe " << i << " upper allowance " << U << " tested " << tested
         << " maximum " << best << " witness " << witness << endl;
    require(best==target);
}
int main() {
    ios::sync_with_stdio(false);cin.tie(nullptr);
    try {
        for(int i=0;i<3;i++) verify(i);
        cin>>ws;require(cin.eof());
    } catch(const exception& e) { cerr<<e.what()<<endl; return 1; }
}
