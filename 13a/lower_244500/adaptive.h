#include "relax.h"
#include "support.h"
#include "arcs.h"
#include "guide.h"
static long long adaptive,opened,visited,rejected,contracted,branched,attempts,nospace;
static long long initial,depth_peak;
static int last_path=-1,effort=4,span0=96,maxwork=1500;
static double wall=600;
static Budget budget;
static void begin_proof(){
    q=double(num)/den;
    ifstream f("challenges");need(f.good());
    int m;
    while(f>>m){
        TestPath t{};t.n=m;t.load(f);
        tests.push_back(t);
    }
    need(f.eof()&&!tests.empty()&&tests.size()<5000);
    if(getenv("EFFORT"))effort=atoi(getenv("EFFORT"));
    if(getenv("SPAN"))span0=atoi(getenv("SPAN"));
    if(getenv("LIMIT"))maxwork=atoi(getenv("LIMIT"));
    if(getenv("SECONDS13"))wall=atoi(getenv("SECONDS13"));
    need(effort>0&&span0>=6&&maxwork>0);
}
static bool challenge(const Relax& l,const Seeds& next,int depth){
    auto& e=budget;
    if(!e.inner(l)){++nospace;return false;}
    if(e.avail<0)return true;
    e.charge(l);
    if(e.excess<0)return true;
    e.prices();
    Priority order(l);
    vector<pair<double,int>> v;
    int span=depth<15?span0:span0/2;
    auto ask=[&](int id){
        auto& t=tests[id];
        long long start=lp_calls;
        bool a=Pose{e,l.b,t,next,span}.all();
        t.expense=t.expense*.96+min(250LL,lp_calls-start)+2;
        t.hits=t.hits*.96+int(a);
        if(a)last_path=id;
        return a;
    };
    int prev=last_path;
    if(prev>=0){
        order.rank(tests[prev]);
        if(ask(prev))return true;
    }
    for(int i=0;i<(int)tests.size();i++)if(i!=prev){
        auto& t=tests[i];order.rank(t);
        double score=t.rank+.0014*log((t.expense+42.)/(t.hits+1.5));
        if(isfinite(score))v.emplace_back(score,i);
    }
    int k=min(int(v.size()),effort+(depth>=9?2:0));
    partial_sort(v.begin(),v.begin()+k,v.end());
    for(int i=0;i<k;i++)if(ask(v[i].second))return true;
    return false;
}
static void report(const char* s){
    printf("%s sec %.2f base %lld pending %lld open %lld adaptive visits %lld LP %lld row %lld tight %lld split %lld noinner %lld paths %lld/%lld intervals %lld poses %lld maxdepth %lld\n",
            s,double(clock())/CLOCKS_PER_SEC,leaves,adaptive,opened,visited,lp_calls,rejected,contracted,branched,nospace,covered,tries,arc_count,pose_calls,depth_peak);
    fflush(stdout);
}
static bool clear_box(const Space& b0,const Seeds& hints0,int depth){
    Space b=b0;
    Seeds hints=hints0;
    for(int cstep=0;cstep<2000;cstep++){
        ++visited;
        if(depth>140||visited-initial>maxwork)return false;
        depth_peak=max(depth_peak,(long long)depth);
        Relax l(b);
        if(l.contradiction(hints)){++rejected;return true;}
        Seeds next;int j=l.update(next);
        Space r=b;int a=l.tighten(r);
        if(a<0)return true;
        if(a>0){++contracted;b=r;hints=next;continue;}
        if(challenge(l,next,depth))return true;
        need(j>=0&&j<b.d);
        if(b.x[j].r<=2)return false;
        ++branched;
        r=b;
        auto& t=r.x[j];t.r=(t.r+1)/2;t.c-=t.r;
        if(!clear_box(r,next,depth+1))return false;
        t.c+=2*t.r;
        return clear_box(r,next,depth+1);
    }
    return false;
}
static void test_leaf(const Space& b,const Seeds& hints){
    ++adaptive;initial=visited;
    if(!clear_box(b,hints,0)){
        ++opened;
        printf("OPEN %lld %lld %lld\n",leaves,adaptive,visited-initial);
        if(opened<=3)report("CHECK");
    }
    if(adaptive%8192==0)report("PROGRESS");
    if((adaptive%256==0||opened>0)&&clock()>wall*CLOCKS_PER_SEC){report("LIMIT");exit(8);}
}
static void finish_proof(){
    report("END");
    need(opened==0);
    printf("INDEPENDENT ADAPTIVE ACCEPTED %lld/1000000\n",(long long)(num/2));
}
