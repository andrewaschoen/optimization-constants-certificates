// Rotation coordinates are rational half angles within a quarter turn.
// No continuity assumption is made about the identity of a supporting vertex.
static long long tries,covered,arc_count,pose_calls,arc_leaf;
struct TestPath{
    int n;P p[15];
    int miss=0;
    double rank=0,hits=0,expense=0;
    int witness=0;
    void load(ifstream& f){
        need(2<=n&&n<=15);
        Z total=0;
        for(int i=0;i<n;i++){
            Z a,b;need(f>>a>>b);
            need(-W<a&&a<W&&-W<b&&b<W);
            p[i]={2*a,2*b};
            if(i){P t=p[i]-p[i-1];total+=ceilrt(t.dot(t));}
        }
        need(total<=W);
        P v=p[0]+p[n-1];v={v.x/2,v.y/2};
        for(int i=0;i<n;i++)p[i]=p[i]-v;
    }
    P at(int i,int t,Z K=U,Z unit=1)const{
        int k=t/K;t%=K;
        P v=p[i];for(int d=0;d<k;d++)v=v.J();
        Z x=K*K-Z(t)*t,y=2*K*t,z=K*K+Z(t)*t;
        return {small(I(v.x*x-v.y*y)*unit/z),small(I(v.x*y+v.y*x)*unit/z)};
    }
};
static vector<TestPath> tests;
struct Rotated{
    P v[15];
    Rotated(const TestPath& p,int t){for(int i=0;i<p.n;i++)v[i]=p.at(i,t);}
};
struct Pose{
    const Budget& e;
    const Space& s;
    TestPath& p;
    const Seeds& hints;
    int span;
    bool translations(int a,int b,const Rotated& x,const Rotated& y,
                      const Z* left,const Z* right0,Space& box)const{
        Z l[2]={-S,-S},h[2]={S,S};
        Z d[31];
        for(int i=0;i<e.n;i++){
            Z best=0;
            for(int j=0;j<p.n;j++)best=max(best,min(proj(e.N[i],x.v[j]),proj(e.N[i],y.v[j])));
            d[i]=max(Z(0),best-l1(e.N[i]));
        }
        for(int i=0;i<e.n;i++)for(int j=i+1;j<e.n;j++)for(int axis=0;axis<2;axis++){
            P g=e.N[i],t=e.N[j];
            Z f=axis?g.x:g.y,k=axis?t.x:t.y;
            if(I(f)*k>0||(!f&&!k))continue;
            Z u=abs(k),v=abs(f);
            I r=I(u)*(axis?g.y:g.x)+I(v)*(axis?t.y:t.x);
            I joint=min(I(u)*left[i]+I(v)*left[j],I(u)*right0[i]+I(v)*right0[j]);
            joint-=I(u)*l1(g)+I(v)*l1(t);
            I w=I(u)*e.H[i]+I(v)*e.H[j]+e.pairwise[i][j][axis]-max(I(u)*d[i]+I(v)*d[j],joint);
            if(!r){if(w<0)return false;continue;}
            I bound=updiv(w*(S/W),mag(r));
            if(bound<-S)return false;
            if(bound<S){
                if(r>0)h[axis]=min(h[axis],Z(bound));
                else l[axis]=max(l[axis],-Z(bound));
                if(h[axis]<l[axis])return false;
            }
        }
        int z=box.d;
        need(z<=12&&z%3==0);
        for(int j=0;j<2;j++){
            Z mid=(l[j]+h[j])/2;
            box.x[z+1+j]={mid,max(mid-l[j],h[j]-mid)};
        }
        need(a<b&&a/U==(b-1)/U);
        Z start=a%U;
        box.x[z]={0,small(updiv(I(S)*(b-a)*U,U*U+start*start))};
        for(int i=0;i<p.n;i++)box.vertex(p.at(i,a+b,2*U,S/W),z);
        box.d+=3;
        return true;
    }
    bool attempt(int a,int b,const Rotated& x,const Rotated& y,const Z* l,const Z* h)const{
        ++pose_calls;Space box=s;
        if(!translations(a,b,x,y,l,h,box))return true;
        Relax first(box);
        if(first.contradiction(hints))return true;
        Space narrow=box;int t=first.tighten(narrow);
        if(t<0)return true;
        if(!t)return false;
        Seeds w;first.update(w);
        Relax next(narrow);
        return next.contradiction(w);
    }
    bool arc(int a,int b,const Rotated& x,const Rotated& y,int guess)const{
        ++arc_count;
        int t=(a+b)/2;
        Rotated z(p,t);
        Z left[31],right[31];
        for(int i=0;i<e.n;i++){
            P h=e.N[i];Z m=proj(h,z.v[0]);int pos=0;
            for(int j=1;j<p.n;j++)if(Z b=proj(h,z.v[j]);b>m){m=b;pos=j;}
            left[i]=proj(h,x.v[pos]);right[i]=proj(h,y.v[pos]);
        }
        for(const auto& r:e.rows){
            auto test=[&](const Z* v){return I(r.a)*v[r.i]+I(r.b)*v[r.j]+I(r.c)*v[r.k]>r.limit;};
            if(test(left)&&test(right))return true;
        }
        bool add=s.d<=12&&p.n+s.count<=31;
        if(add&&b-a<=span&&attempt(a,b,x,y,left,right))return true;
        if(b-a<=(add?6:1)){
            ++arc_leaf;p.miss=t;return false;
        }
        if(guess>=t&&guess<b)return arc(t,b,z,y,guess)&&arc(a,t,x,z,guess);
        return arc(a,t,x,z,guess)&&arc(t,b,z,y,guess);
    }
    bool all()const{
        int guess=p.witness;
        need(guess>=0&&guess<4*U);
        ++tries;
        int lo=guess/4*4;
        if(!arc(lo,lo+4,Rotated(p,lo),Rotated(p,lo+4),guess))return false;
        for(int d=0;d<4;d++){
            int a=((guess/U+d)%4)*U;
            if(!arc(a,a+U,Rotated(p,a),Rotated(p,a+U),guess))return false;
        }
        ++covered;
        return true;
    }
};
