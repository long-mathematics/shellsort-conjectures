// Integer-only certificate of the total linear term for all pairs of column lengths.
// g++ -O3 -std=c++17 -fopenmp reverse.cpp -o reverse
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
constexpr int MAX=1000;
constexpr I DIV=128; // Final scale S/DIV = 2^23
struct Data{
    I f[3*MAX],b[3*MAX],c[MAX],ca[MAX],cc[MAX],j[MAX];
    I t1[MAX/2],t2[MAX/2],t3[MAX/2];
    I check(int h,int g){
        assert(h<g&&h>=4&&g<=MAX&&gcd(h,g)==1);
        if(g==2)return h; // all exact slopes zero.
        vector<I> a(g);
        for(int d=1;2*d<g;d++){a[d]=slope(h,g,d);a[g-d]=-a[d];}
        for(int d=g-1;d>=1;d--)a[d]+=a[(d+1)%g];
        I sum=accumulate(a.begin(),a.end(),I(0));
        // Floor all centered values, then add one at as many sites as necessary.
        for(I &v:a){I x=g*v-sum;v=x/(g*DIV)-(x%(g*DIV)<0);}
        I left=-accumulate(a.begin(),a.end(),I(0));
        assert(left>=0&&left<g);
        for(int z=0;z<left;z++)a[z]++;
        I top=0;
        for(int z=0;z<g;z++){
            top=max(top,abs(a[z]));
            f[z]=f[z+g]=f[z+2*g]=a[z];
        }
        assert(W(top)*h*h*g<(W(1)<<59));
        I e0=1+(2LL*h*h*S+M-1)/M;
        I err=1+(2*g*e0+DIV-1)/DIV;
        I unit=err*h*(h-1);
        int u=1;
        while(h*u%g!=1)u++;
        auto B=box(a,h,u);
        auto C=box(B,h,g-u);
        for(int z=0;z<g;z++){
            ca[z]=cc[z]=j[z]=0;
            b[z]=b[z+g]=b[z+2*g]=B[z];
            c[z]=C[z]-h*a[z];
        }
        I X=0;
        for(int r=0;r<g/2;r++){
            X-=r?c[r]+c[g-r]:c[0]; // minus AA interval
            I E=unit*min(2*r+1,g-2*r-1);
            assert(X>=E);
            t1[r]=4*(X-E-unit);
            t2[r]=X-2*E;
            t3[r]=4*(X-2*E-2*unit);
        }
        int v=0;
        for(int k=0;k<h;k++){
            int w=(v+u)%g;
            const I *shift=b+g-v,*plus=f+g+w,*minus=f+g-w;
            for(int z=0;z<g;z++){
                ca[z]+=shift[z]-f[z];
                cc[z]+=j[z];
                j[z]+=plus[z]+minus[z];
            }
            I Y=0;
            I x0=2*ca[0],y0=2*cc[0];
            for(int r=0;r<g/2;r++){
                Y+=r?x0:ca[0];
                I x1=ca[r+1]+ca[g-1-r],y1=cc[r+1]+cc[g-1-r];
                I D=y1-y0,W0=x1-x0;
                if(D>t1[r]||Y>t2[r]||4*Y+D+W0>t3[r]){
                    cerr<<"failed h g b r "<<h<<' '<<g<<' '<<k+1<<' '<<r
                        <<" margins "<<t1[r]-D<<' '<<t2[r]-Y<<' '<<t3[r]-4*Y-D-W0<<endl;
                    abort();
                }
                x0=x1;y0=y1;
            }
            v=w;
        }
        for(int z=0;z<g;z++)assert(ca[z]==c[z]&&cc[z]==c[z]);
        return I(h)*(g/2);
    }
};
int main(int argc,char**argv){
    assert(argc==3);
    int lo=atoi(argv[1]),hi=atoi(argv[2]);
    assert(4<=lo&&lo<=hi&&hi<=MAX);
    I count=0,pairs=0;
    cout<<"first last pairs b_intervals"<<endl;
    for(int block=lo;block<=hi;block+=50){
        int end=min(hi,block+49);
        #pragma omp parallel reduction(+:count,pairs)
        {
            Data a;
            #pragma omp for schedule(dynamic,1)
            for(int h=block;h<=end;h++)for(int g=h+1;g<=1000;g++)
                if(gcd(g,h)==1){count+=a.check(h,g);pairs++;}
        }
        cout<<lo<<' '<<end<<' '<<pairs<<' '<<count<<endl;
    }
}
