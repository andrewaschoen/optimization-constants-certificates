#include "doubleh.h"
#include <array>
#include <cstdlib>
#include <string_view>

struct Pocket {
    int target;
    const char* name;
    std::array<double,5> center;
    bool arclengthCoordinates;
    double neighborhoodRadius=.0002;
};

static int test(const Tdata& a,const Tdata& b,int){
    bool used=false;
    if(!double_horizontal::test(a,b,3,true,&used))return 0;
    return used?22:21;
}

#include "tree.h"

static Box enclose(const Pocket& point,double radius=2e-8){
    I delta(-radius,radius);
    I t=I(point.center[0])+delta;
    I f=I(point.center[1])+delta;
    I j=I(point.center[2])+delta;
    Box box;
    box.X[0]=t;
    if(point.arclengthCoordinates){
        I offset=g(t)*j;
        box.X[1]=(lengthL()+t)*f-offset;
        box.X[2]=(lengthL()-t)*f+offset;
    }else{
        box.X[1]=f;
        box.X[2]=j;
    }
    box.X[3]=I(point.center[3])+delta;
    box.X[4]=pos(I(point.center[4])+delta);
    return box;
}

static int replayParents(){
    struct Parent {
        int target,root;
        std::array<I,5> coordinates;
    };
    const Parent cases[]={
        {2060,31,{I(.2495117188,.25),I(-.02125579699,-.02073736292),
                  I(-.1884509084,-.1873018175),I(-.08326178068,-.08275097221),I(0,.0006267486841)}},
        {2060,32,{I(.2575683594,.2578125),I(-.01757505217,-.01696901588),
                  I(-.1926736399,-.1915402655),I(-.1042238752,-.1036838551),I(0,.0004730019055)}},
        {2065,32,{I(.2517089844,.251953125),I(-.02185733807,-.02153110914),
                  I(-.200171645,-.199599726),I(-.1078257627,-.1075456958),I(0,.000354037144)}},
        {2070,33,{I(.2624206543,.2624359131),I(-.0207205478,-.02070152067),
                  I(-.1844819066,-.1844463267),I(-.1551126789,-.1550752384),I(0,2.350084701e-05)}},
        {2070,62,{I(.484375,.4843750596),I(.3441411282,.344141232),
                  I(.3248566315,.3248569397),I(-.02651236613,-.02651223128),I(0,1.890046576e-07)}},
        {2070,63,{I(.4921875,.4921875005),I(.3420314281,.3420314309),
                  I(.3330943812,.333094383),I(-.02617501793,-.02617501585),I(0,8.933591859e-10)}},
    };
    int open=0;
    for(const auto& parent:cases){
        target=parent.target;
        Box box;
        for(int i=0;i<5;++i)box.X[i]=parent.coordinates[i]+I(-2e-9,2e-9);
        box.X[4]=pos(box.X[4]);
        cout<<target<<" root "<<parent.root<<" logged subdivision parent"<<endl;
        Tree tree(150000,double(clock())/CLOCKS_PER_SEC+12.);
        open+=!tree.check(box,parent.root);
    }
    return open?1:0;
}

int main(int argc,char**argv){
    assert(fegetround()==FE_TONEAREST);
    cout<<std::setprecision(12);
    if(argc==2&&std::string_view(argv[1])=="--parents")return replayParents();
    const Pocket points[]={
        {2060,"root-31 deep parent center",{.2497558594,-.02099657995,-.1878763075,-.08300635173,.00031337434205},false},
        {2060,"root-32 deep parent center",{.2576904297,-.017272034025,-.1921075096,-.1039544057,.00023650095275},false},
        {2065,"root-31 reported small box",{.24999999975,-.0190064603,-.1952014152,-.106391544,.0000000005966105705},false},
        {2065,"root-31 late cut bracket",{.24999999975,-.01888223502,-.19933292525,-.1021358821,.0000000005966105705},false,.00002},
        {2065,"sample 1",{.2571090325,.05306970987,.09792962503,.09698337587,0},true},
        {2065,"sample 2",{.2545075729,.05505298605,.09566991956,.09093999963,0},true},
        {2065,"sample 3",{.2601291694,-.04765477979,-.09583596109,-.08980917194,0},true},
        {2065,"sample 4",{.2603294058,-.04923452336,-.09573036511,-.08986477511,0},true},
        {2065,"sample 5",{.2525372763,-.05404398812,-.09514041542,-.08621700276,0},true},
        {2065,"sample 6",{.2509037746,.05100902951,.09404133741,.06834942766,0},true},
        {2065,"sample 7",{.2475989661,.04610972716,.08619274816,.06065305163,0},true},
        {2065,"sample 8",{.2506363705,-.05270074875,-.09130760352,-.06644989337,0},true},
        {2070,"root-31 reported small box",{.24999999975,-.0087505519,-.176408594,-.1413992581,.0000000004191881477},false},
        {2070,"root-32 reported small box",{.25781249975,-.0184140058,-.182553243,-.1483753163,.0000000003286213543},false},
        {2070,"root-33 deep parent center",{.2624282837,-.020711034225,-.18446461875,-.15509395865,.000011750423505},false},
        {2070,"root-63 central roof",{.4973892835,.1057675507,-.04409158711,.1330452311,0},true},
        {2070,"root-62 central roof",{.4863006517,.09556882606,-.04587128535,.1598998226,0},true}
    };
    if(argc==2&&std::string_view(argv[1])=="--negative"){
        target=points[0].target;
        Box point=enclose(points[0]);
        point.X[4]=I(0.);
        Tdata data;
        if(!data.set(point)||data.v.h!=0.||data.y.l<.125)return 2;
        Tdata opposite=data.flip();
        double_horizontal::Side side(data,3),other(opposite,3);
        // The closed target sets contain the base exterior endpoint
        // (y,0) and the upper endpoint C=(0,H), respectively.
        bool base=side.outerBelow(.125,0.,0.);
        bool upper=side.quadrantClear(other,0.,data.H.h);
        cout<<"Base endpoint: "<<(base?"CLEAR":"FAIL")<<endl;
        cout<<"Upper endpoint: "<<(upper?"CLEAR":"FAIL")<<endl;
        return base||upper?0:1;
    }
    const bool wider=argc==2&&std::string_view(argv[1])=="--neighborhoods";
    if(argc!=1&&!wider)return 2;
    int open=0;
    int index=0;
    for(const auto& point:points){
        target=point.target;
        if(wider){
            cout<<target<<" "<<point.name<<" radius "<<point.neighborhoodRadius<<endl;
            Tree tree(40000,double(clock())/CLOCKS_PER_SEC+3.);
            open+=!tree.check(enclose(point,point.neighborhoodRadius),index++);
            continue;
        }
        Tdata data;
        if(!data.set(enclose(point)))return 2;
        Tdata opposite=data.flip();
        bool old=double_horizontal::test(data,opposite,3,false);
        bool used=false;
        bool clear=double_horizontal::test(data,opposite,3,true,&used);
        cout<<point.target<<" "<<point.name<<" inherited "<<(old?"CLEAR":"OPEN")
            <<" updated "<<(clear?"CLEAR":"OPEN")
            <<" "<<(clear&&used?"new predicate":"")<<endl;
        open+=!clear;
    }
    return open?1:0;
}
