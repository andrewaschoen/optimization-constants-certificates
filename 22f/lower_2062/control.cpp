#include "doubleh.h"
#include <iostream>
int main(){
    assert(fegetround()==FE_TONEAREST);
    target=2062;
    // A box inside the initial domain near the difficult t=0.243 region.
    // Only data consistency is needed. No actual band is asserted to exist.
    Box z;
    z.X[0]=I(.243); z.X[1]=I(-.0151); z.X[2]=I(-.186);
    z.X[3]=I(-.0732); z.X[4]=I(0.);
    Tdata a;
    if(!a.set(z) || a.v.h!=0. || a.y.l<=.125 || a.l.l<=0.)return 2;
    Tdata b=a.flip();
    double_horizontal::Side r(a,3),s(b,3);
    std::cout<<"Target "<<target<<"/1000\n";
    // A closed exterior set containing (y,0), an inner set containing
    // (0,v), and an upper quadrant containing (0,H) must all stay open.
    bool ext=r.outerBelow(.125,0.,0.);
    bool in=r.innerBelow(.0625,0.,0.,false);
    bool top=r.quadrantClear(s,0.,a.H.h);
    // Sanity check that the base tests can reject high thresholds.
    bool high=r.outerBelow(.125,0.,1.) && r.innerBelow(.0625,0.,1.,false);
    std::cout<<"excluded exterior "<<ext<<" inner "<<in<<" upper "<<top
             <<" high "<<high<<"\n";
    return (ext||in||top||!high)?1:0;
}
