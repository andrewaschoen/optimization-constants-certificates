#pragma once
#include "data.h"
#include <string>
struct Tree {
 using Count=long long;
 Count nodes=0,leaves[22]={},bydepth[256]={},failed=0;
 int depthmax=0,depthworst=0;
 double worst=10;
 Box hard;
 bool cutoff=false;
 Count budget;
 double endtime;
 Tree(Count maxnodes,double stop):budget(maxnodes),endtime(stop){}
 double cpu()const{return double(clock())/CLOCKS_PER_SEC;}
 void walk(Box z,int depth){
   if(cutoff)return;
   if(nodes>=budget||((nodes&4095)==0 && cpu()>=endtime)){cutoff=true;return;}
   nodes++;assert(depth<256);
   bydepth[depth]++;
   depthmax=max(depthmax,depth);
   Tdata A;
   if(!A.set(z)){leaves[0]++;return;}
   z.X[0]=A.t;z.X[1]=A.f;z.X[2]=A.j;z.X[3]=A.b;z.X[4]=A.v;
   const double weights[]={1.85,1.10,.52,.92,.80};
   int axis=0;
   double width=-1.;
   for(int i=0;i<5;++i){
     double value=weights[i]*z.X[i].wid();
     if(value>width)width=value,axis=i;
   }
   Tdata B=A.flip();
   assert(!B.l.empty());
   int level=(width<.042)+(width<.0055)+(width<.00065);
   int k=test(A,B,level);
   if(k){leaves[k]++;return;}
   if(width<worst)worst=width,hard=z,depthworst=depth;
   if(depth>=160||width<1e-9){
      if(failed++<2){cout<<"uncertified ";z.show();}
      if(failed>=5)cutoff=true;
      return;
   }
   Box left=z,right=z;
   double middle=z.X[axis].mid();
   assert(z.X[axis].l<middle&&middle<z.X[axis].h);
   left.X[axis].h=right.X[axis].l=middle;
   walk(left,depth+1);
   walk(right,depth+1);
 }
 bool check(Box z,int idx){
   double start=cpu();
   walk(z,0);
   bool ok=!cutoff&&!failed;
   Count total=0;for(auto a:leaves)total+=a;
   if(ok)assert(2*total==nodes+1);
   cout<<"interval "<<idx<<" ";z.X[0].show();
   cout<<(ok?"CLEAR":"OPEN")<<" nodes "<<nodes<<" fails "<<failed<<" depth "<<depthmax;
   cout<<" cpu "<<cpu()-start<<" leaves";
   for(auto a:leaves)cout<<" "<<a;cout<<endl;
   if(worst<10){cout<<"narrowest unsplit-parent "<<worst<<" depth "<<depthworst<<" ";hard.show();}
   return ok;
 }
};
int cover(int argc,char**argv){
  assert(argc==7);
  int N=atoi(argv[2]),L=atoi(argv[3]),R=atoi(argv[4]);
  long long budget=atoll(argv[5]);double limit=atof(argv[6]);
  assert(N>0&&N<10000000&&L>=0&&L<R&&R<=N);
  int n=0;
  auto t=[&](int i){return 1.*i/N;};
  for(int i=L;i<R;++i){
     Box z;z.X[0]=I(t(i),t(i+1));
     Tree run(budget,double(clock())/CLOCKS_PER_SEC+limit);
     if(run.check(z,i))n++;
  }
  cout<<"cover N="<<N<<" ["<<L<<","<<R<<") passed "<<n<<" / "<<R-L<<" cpu "<<double(clock())/CLOCKS_PER_SEC<<endl;
  return (n==R-L)?0:3;
}
