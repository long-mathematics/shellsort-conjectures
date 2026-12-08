// Integer-only certificate of the total linear term for all equal lengths.
// g++ -O3 -std=c++17 linear.cpp -o linear && ./linear 3 1000
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Keep assertions enabled.
#endif
using I=int64_t;
using W=__int128_t;
constexpr I M=I(1)<<48, S=I(1)<<30;
I slope(int h,int g,int d){
    int n=h-2,mode=(h-1)*d/g,q=h*d/g;
    I lo=0,hi=0;
    (mode>=q?hi:lo)=M;
    I a=M;
    for(int k=mode;k>0&&a;k--){
        a=I(W(a)*(k*(g-d))/((n-k+1)*d));
        (k-1>=q?hi:lo)+=a;
    }
    a=M;
    for(int k=mode;k<n&&a;k++){
        a=I(W(a)*((n-k)*d)/((k+1)*(g-d)));
        (k+1>=q?hi:lo)+=a;
    }
    return I(W(S)*(hi-lo)/(hi+lo));
}
// For a cyclic vector f return z -> sum_{i=0}^{h-1} f(z+i*u).
// h*u is +1 or -1 modulo g. Use a sliding sum along the u cycle.
vector<I> box(const vector<I>& f,int h,int u){
    int g=f.size();
    vector<I> y(g);
    for(int i=0;i<h;i++)y[0]+=f[i*u%g];
    int z=0;
    for(int i=1;i<g;i++){
        int j=(z+u)%g;
        y[j]=y[z]+f[(z+h*u)%g]-f[z];
        z=j;
    }
    return y;
}
I check(int h,int g){
    assert(h>g&&g>=2&&h<=1000&&gcd(h,g)==1);
    if(g==2)return 1; // p=1/2, hence the exact slope vanishes.
    vector<I> f(g);
    for(int d=1;2*d<g;d++){
        f[d]=slope(h,g,d);
        f[g-d]=-f[d];
    }
    for(int d=g-1;d>=1;d--) f[d]+=f[(d+1)%g];
    I sum=accumulate(f.begin(),f.end(),I(0));
    for(I &v:f)v=g*v-sum;
    int u=1;
    while(h*u%g!=1)u++;
    // Bound for f is S*g^2, and the second box may exceed int64 for large h.
    auto b=box(f,h,u);
    vector<W> c(g);
    for(int i=0;i<h;i++)c[0]+=b[i*(g-u)%g];
    int z=0;
    for(int i=1;i<g;i++){
        int j=(z+g-u)%g;
        c[j]=c[z]+b[(z+g-1)%g]-b[z];
        z=j;
    }
    for(int i=0;i<g;i++)c[i]-=I(h)*f[i];
    I err=1+(2LL*h*h*S+M-1)/M;
    W budget=W(2)*g*g*err*h*(h-1);
    W val=-c[0];
    for(int r=0;r<g/2;r++){
        if(r)val-=c[r]+c[g-r];
        // The exact and computed sums over the full cycle are zero.
        if(val<budget*min(2*r+1,g-2*r-1)){
            cerr<<"gap "<<h<<' '<<g<<" radius "<<r<<endl;
            abort();
        }
    }
    return g/2;
}
int main(int argc,char**argv){
    assert(argc==3);
    int lo=atoi(argv[1]),hi=atoi(argv[2]);
    assert(3<=lo&&lo<=hi&&hi<=1000);
    I count=0,pairs=0;
    cout<<"first last pairs intervals"<<endl;
    for(int h=lo;h<=hi;h++){
        for(int g=2;g<h;g++)if(gcd(g,h)==1){count+=check(h,g);pairs++;}
        if(h%50==0||h==hi)cout<<lo<<' '<<h<<' '<<pairs<<' '<<count<<endl;
    }
}
