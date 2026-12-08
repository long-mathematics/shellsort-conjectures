// Directed integer certificate for the paired energy inequalities.
// g++ -std=c++17 -O3 bounds.cpp -o bounds && ./bounds 60 1000
#include <cassert>
#include <iostream>
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <numeric>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
using I = int64_t;
using W = __int128_t;
constexpr I P=1000000, T=1000000000;
constexpr int H=1000;
I ce(I x,I y){assert(x>=0&&y>0);return (x+y-1)/y;}
I floorroot(I n){
    assert(n>=0 && n<=4000*P*P);
    I a=0,b=64*P;
    while(b>a+1){I c=(a+b)/2;if(c*c<=n)a=c;else b=c;}
    return a;
}
// sin(pi*d/g) interval scaled by T. Work on [0, pi/2] only.
pair<I,I> sine(int d,int g){
    assert(2*d<=g && d>0);
    I x=3141592653LL*d/g;
    I lo=x,hi=x,sl=lo,sh=hi;
    for(int k=1;k<=8;k++){
        I den=(2*k)*(2*k+1);
        lo=(lo*x/T)*x/(T*den);
        hi=ce(ce(hi*x,T)*x,T*den);
        if(k%2)sl-=hi,sh-=lo;
        else {if(k<8)sl+=lo;sh+=hi;}
    }
    return {sl,sh+2};
}
I atom[H][H],center[H][H],gamma_[25001],energy[H+1][H/2+1],cross_[H+1][H];
// Lower bound for numerator integral on base variance in [i/100,(i+1)/100].
I gamma_calc(int i){
    I s=0;
    for(int j=1;j<=100;j++){
        // 10000 times the lower bound on the variance.
        I v=(100-j)*i-5000;
        if(v<=20000)continue;
        I x=ce(20000*P,v-10000);
        I y=max(I(0),P-ce(x,16));
        for(int k=0;k<4;k++)y=y*y/P;
        s+=y;
    }
    return s/100;
}
void init(){
    for(int i=0;i<=25000;i++)gamma_[i]=gamma_calc(i);
    for(int k=0;k<H;k++)for(int l=0;l<H;l++){
        center[k][l]=k+l==0 ? 0 : floorroot(I(W(4)*(k+l)*P*P*10000/(62832LL*(4*k*l+k+l))));
        atom[k][l]=(k==0||l==0)?P:floorroot(I(W(k+l)*P*P*10000/(62831LL*k*l)))+1;
    }
    for(int g=4;g<=H;g++){
        I de=g*sine(1,g).second;
        for(int d=1;d*2<=g;d++){
            I y=sine(d,g).first;
            energy[g][d]=I(W(2)*y*y*P/(W(de)*de));
        }
        I beta=(g<15?63:52)*P/100;
        for(int r=0;r<g;r++)
            cross_[g][r]=floorroot(ce(beta*P*r*(g-r),g*g))+1;
    }
}
int main(int argc,char**argv){
    assert(argc==3);
    int start=atoi(argv[1]),stop=atoi(argv[2]);
    assert(start>=19&&stop<=H&&start<=stop);
    init();
    I mn=1000*P*P;int mh=0,mg=0,n=0,dir=0;
    for(int h=start;h<=stop;h++){
        for(int g=4;g<h;g++)if(gcd(g,h)==1){
            int C=(h+g-1)/g,r=h%g;
            I beta=(g<15?63:52)*P/100;
            int t=h<2*g ? 7 : 1;
            I mult=(h-r)*P+I(t)*(h-r)*P*r/(t*h+g);
            I balance=0;
            for(int d=1;2*d<=g;d++){
                I k=h*d/g-1,l=h-h*d/g-2;
                int f=h*d%g;
                I D=beta+ce(I(C*t+1)*P*f*(g-f),t*h*g)+ce((2*t+1)*g*cross_[g][f],t*h);
                I R=max(I(0),mult*energy[g][d]/P-C*P/2-beta-ce(D,h-1));
                I gamma=gamma_[100*k*(h-1-k)/(h-1)]*center[k][l]/P;
                balance+=(2*d==g?1:2)*(gamma*R-atom[k][l]*D);
                dir++;
            }
            if(balance<=0){cerr<<"failure "<<h<<' '<<g<<' '<<balance<<endl;return 1;}
            if(balance/(g-1)<mn)mn=balance/(g-1),mh=h,mg=g;
            n++;
        }
        if(h%100==0||h==stop)cout<<start<<' '<<h<<' '<<n<<' '<<dir<<' '<<mh<<' '<<mg<<' '<<mn<<endl;
    }
}
