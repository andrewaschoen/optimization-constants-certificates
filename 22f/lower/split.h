#pragma once
#include "data.h"
// SPLIT (2), entire expression with outward arithmetic.
// b is an arbitrary trial binary64 in [0,k].
inline bool priceFail(double k,double need,double A,double Y,double C){
  if(C<0||A<0)return true;
  double u=C-Y;
  double b= u<=0 ? 0 : (u>=A ? k : min(k,u/sqrt((A-u)*(A+u))));
  if(!(0<=b&&b<=k))return false;
  return ((g(I(b))-1)*A+I(b)*Y+(I(k)-b)*C).h<need;
}
