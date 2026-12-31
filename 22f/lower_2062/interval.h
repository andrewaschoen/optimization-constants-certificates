// Endpoints are binary64, round to nearest, strictly evaluated.
// Results are inflated by more than 128 ulps even allowing for the final
// addition or subtraction rounding. All operations used are elementary;
// hardware square root is required to be correctly rounded.
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iomanip>
#include <limits>
#include <cfenv>
#include <ctime>
#include <random>
#include <vector>
#if defined(__FAST_MATH__) || defined(NDEBUG)
#error unsafe settings
#endif
using std::min;
using std::max;
using std::abs;
using std::sqrt;
using std::cout;
using std::endl;
static_assert(std::numeric_limits<double>::is_iec559);
static_assert(std::numeric_limits<double>::digits==53);
inline double up(double x){assert(abs(x)<1e100);return x+(1+abs(x))*0x1p-44;}
inline double dn(double x){assert(abs(x)<1e100);return x-(1+abs(x))*0x1p-44;}
struct I {
 double l,h;
 I():l(0),h(0){}
 I(double a):l(a),h(a){}
 I(double a,double b):l(a),h(b){}
 bool empty()const{return l>h;}
 double mid()const{return (l+h)*.5;}
 double wid()const{return h-l;}
 void show()const{cout<<"["<<l<<","<<h<<"] ";}
 void meet(I b){l=max(l,b.l);h=min(h,b.h);}
};
inline I operator+(I a,I b){return {dn(a.l+b.l),up(a.h+b.h)};}
inline I operator-(I a,I b){return {dn(a.l-b.h),up(a.h-b.l)};}
inline I operator-(I a){return {-a.h,-a.l};}
inline I operator*(I a,I b){
 if(a.l>=0&&b.l>=0)return {dn(a.l*b.l),up(a.h*b.h)};
 double x=a.l*b.l,y=a.l*b.h,z=a.h*b.l,w=a.h*b.h;
 return {dn(min(min(x,y),min(z,w))),up(max(max(x,y),max(z,w)))};
}
inline I operator/(I a,I b){assert(b.l>0);return a*I(dn(1/b.h),up(1/b.l));}
inline I sq(I a){
 double x=a.l*a.l,y=a.h*a.h;
 return {(a.l<=0&&a.h>=0)?0.:max(0.,dn(min(x,y))),up(max(x,y))};
}
inline I mn(I a,I b){return {min(a.l,b.l),min(a.h,b.h)};}
inline I mx(I a,I b){return {max(a.l,b.l),max(a.h,b.h)};}
inline I pos(I a){return mx(a,0);}
inline I rt(I a){return {max(0.,dn(sqrt(max(0.,a.l)))),up(sqrt(max(0.,a.h)))};}
inline I g(I a){return rt(1+sq(a));}
inline I len(I a,I b){return rt(sq(a)+sq(b));}
inline double sqd(double x){return x*x;}
inline double gd(double x){return sqrt(1+x*x);}
inline double clamp(double a,double lo,double hi){return min(hi,max(lo,a));}
inline I isect(I a,I b){a.meet(b);assert(!a.empty());return a;}
inline double hi(double x){return up(x);}
