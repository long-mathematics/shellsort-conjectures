// Alternative certificate for unequal.tex (2). Replace rectangular sums
// by four evaluations of an integer potential on the residue cycle.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Enable assertions
#endif
using I = int64_t;
using W = __int128;
constexpr I S = I(1)<<40;
constexpr W M = W(1)<<66;

I slope(int h, int g, int d) {
    int n=h-2, k=(n+1)*d/g, q=h*d/g;
    W total=M, low=k<q ? M : 0;
    // Sum both tails out from a mode. Each downward rounding costs <1.
    for (int step : {-1,1}) {
        W x=M;
        for (int i=k; x && i+step>=0 && i+step<=n; i+=step) {
            int a=step<0 ? i*(g-d) : (n-i)*d;
            int b=step<0 ? (n-i+1)*d : (i+1)*(g-d);
            assert(0<a && a<=b);
            x=x*a/b;
            total+=x;
            if (i+step<q) low+=x;
        }
    }
    return S-(2*S*low+total/2)/total;
}

void check(int h,int g) {
    // p is a potential along the step u = inverse of h (mod g).
    int u=1;
    while (u*h%g!=1) ++u;
    vector<I> raw(g), p(g), f(g);
    for (int d=1; 2*d<g; ++d) {
        raw[d]=slope(h,g,d);
        raw[g-d]=-raw[d];
    }
    for (int d=g-2;d>0;--d) raw[d]+=raw[d+1];
    I sum=accumulate(raw.begin(),raw.end(),I(0));
    for (I &x:raw) x=g*x-sum;
    // Solve 2P(z)-P(z+u)-P(z-u) = raw(z)/g with P(0)=0.
    // Carry exact values in units of 1/(g^2 S) up to final rounding.
    W diff=0, value=0;
    for (int i=1;i<g;++i) diff+=W(g-i)*raw[i*u%g];
    // Use finer units on short cycles, where the potential is small.
    W den=W(g)*g*(1 << (g<64 ? 13 : 17));
    for (int i=1;i<=g;++i) {
        value+=diff;
        int z=i*u%g;
        W r=(value+(value<0 ? -den/2 : den/2))/den;
        assert(-(W(1)<<46)<r && r<(W(1)<<46));
        p[z]=I(r);
        diff-=W(g)*raw[z];
    }
    assert(value==0);
    for (int z=0;z<g;++z) {
        f[z]=2*p[z]-p[(z+u)%g]-p[(z+g-u)%g];
        assert(abs(f[z])<(I(1)<<30));
    }
    // H_[0,b),[0,w) where b<=w. The four p terms telescope in both indices.
    auto H=[&](int b,int w,int z) {
        return p[z]+p[(z+(w-b)*u)%g]-p[(z+w*u)%g]
               -p[(z+g-b*u%g)%g]-b*f[z];
    };
    vector<I> X(g/2);
    I x=0;
    for (int r=0;r<g/2;++r) {
        x-=H(h,h,r)+(r ? H(h,h,g-r) : 0);
        X[r]=x;
    }
    I U=3LL*h*(h-1);
    for (int b=0;b<h;++b) {
        I Y=0;
        int t=b*u%g;
        auto both=[&](int r, I &ca, I &cc) {
            // Sum of the two values at +r and -r, including twice 0.
            ca=cc=0;
            for (int z : {r,(g-r)%g}) {
                I row=p[z]-p[(z+g-t)%g]-b*f[z];
                ca+=row+p[(z+g+1-t)%g]-p[(z+1)%g];
                cc+=row+p[z]-p[(z+t)%g];
            }
        };
        I ca,cc;
        both(0,ca,cc);
        for (int r=0;r<g/2;++r) {
            Y+=r ? ca : ca/2;
            I next_ca,next_cc;
            both(r+1,next_ca,next_cc);
            I D=next_cc-cc, W0=next_ca-ca;
            I E=U*min(2*r+1,g-2*r-1);
            assert(X[r]>=E && 4*X[r]-D>=4*E+4*U);
            assert(X[r]-Y>=2*E && 4*(X[r]-Y)-D-W0>=8*E+8*U);
            ca=next_ca; cc=next_cc;
        }
    }
}
int main() {
    I pairs=0, intervals=0;
    #pragma omp parallel for schedule(dynamic,1) reduction(+:pairs,intervals)
    for (int h=1000;h>=4;--h) for (int g=3;g<h;++g) {
        if (gcd(h,g)!=1) continue;
        check(h,g);
        ++pairs;
        intervals+=h*(g/2);
    }
    cout << pairs << " pairs with 3 <= g < h <= 1000, " << intervals
         << " remainder/interval combinations passed.\n";
}
