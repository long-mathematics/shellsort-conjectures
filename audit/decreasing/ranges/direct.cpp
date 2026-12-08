// Re-evaluate all 66 reported minimizing (k,b) using direct tag deletion.
// Usage: ./direct final.log < regenerated-grid
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions required
#endif
using Z = uint64_t;
using W = __uint128_t;
constexpr Z P=Z(1)<<46, U=Z(1)<<54;
using Law=array<Z,19>;
Law convolution(Law x, Law y, int g){
    array<W,19> p{};
    for(int i=0;i<g;i++)for(int j=0;j<g;j++)p[(i+j)%g]+=W(x[i])*y[j];
    Law v{};for(int i=0;i<g;i++)v[i]=Z(p[i]/U);
    return v;
}
Law distribution(Law p,int k,int g){
    if(k==0)return Law{U};
    if(k==1)return p;
    auto a=distribution(p,k/3,g);
    a=convolution(convolution(a,a,g),a,g);
    for(int i=0;i<k%3;i++)a=convolution(p,a,g);
    return a;
}
struct Rule { Z x,w; };
struct Case {
    int h,g,k,b;
    Z ref;
    vector<Rule> rule;
    W lower=0,upper=0;
    void check(){
        int n=(k+1)*h+b;
        int A=(g-1)*(h-1);
        for(auto node:rule){
            // Bernoulli advancement by h physical sites, probabilities rounded down.
            W numerator=W(node.x)*(U/P)*g*g, den=max(2*g*g,3*k);
            Law step{};
            step[0]=Z((U*den-numerator)/den); step[h%g]=Z(numerator/den);
            array<Law,3> law;
            for(int i=0;i<=2;i++)law[i]=distribution(step,k+i,g);
            W cost=0,gain=0;
            for(int j=0;j<g;j++){
                // All directions, no complementary pairing. Compute fresh arc
                // membership by testing each location of every full counter.
                bool arc[19]={};
                for(int d=1;d<g;d++){
                    arc[(j+d*h)%g]=true;
                    const int q=h*d/g;
                    Z hit[19]={},miss[19]={};
                    for(int i=0;i<h;i++)for(int z=0;z<g;z++)
                        (arc[(i+z)%g]?hit[i]:miss[i])+=law[1+(i<b)][z];
                    for(int tag=0;tag<h;tag++){
                        const Z at=law[tag<b][(j+g-tag%g)%g];
                        if(!at)continue;
                        Law p{U};
                        int degree=0;
                        for(int i=h-1;i>=0;i--)if(i!=tag){
                            Law a{};
                            // Round each term separately, unlike the production rule.
                            for(int r=0;r<=degree;r++){
                                a[r]+=Z(W(p[r])*miss[i]/U);
                                a[r+1]+=Z(W(p[r])*hit[i]/U);
                            }
                            p=a;degree++;
                        }
                        Z f=0,c=0;
                        for(int r=0;r<h;r++){
                            f+=p[r]*abs(r-q); c+=p[r]*(h-1-abs(r-q));
                        }
                        const int sites=k+1+(tag<b);
                        cost+=(W(f)*at/U)*sites;gain+=(W(c)*at/U)*sites;
                    }
                }
            }
            assert(cost+gain<=W(n)*U*A);
            lower+=node.w*(gain/n);
            upper+=node.w*(W(A)*U-cost/n);
        }
        // Both F and A-F were rounded down. The quadrature upper bound
        // on A-F therefore uses A minus the lower bound on F at each node.
        assert(lower<=upper && lower>W(ref)*U);
        assert((upper-W(ref)*U)*1000<W(P)*U);
        assert((upper-lower)*100000<W(P)*U);
    }
};
int main(int argc,char**argv){
    assert(argc==2);ifstream rows(argv[1]);string header;getline(rows,header);
    vector<Case> jobs;
    for(int h=5;h<=18;h++)for(int g=4;g<h;g++)if(gcd(h,g)==1){
        int H,G,J,L,H2,G2,J2,L2,last,k,b;Z target,allow,slack;
        rows>>H>>G>>J>>L>>last>>k>>b>>slack;
        cin>>H2>>G2>>J2>>L2>>target>>allow;
        assert(cin&&rows&&H==h&&G==g&&H2==h&&G2==g&&J==J2&&L==L2&&J<=168);
        assert(k>=0&&k<=500000&&b>=0&&b<h&&slack*100>P);
        auto &c=jobs.emplace_back();c.h=h;c.g=g;c.k=k;c.b=b;
        c.ref=target+(3*k>=2*g*g?allow:P/1000+1)+slack;
        for(int j=0;j<J;j++){
            Z x,w;cin>>x>>w;assert(x>0&&x<P&&w>0&&w<P);c.rule.push_back({x,w});
        }
        int count=0,a=-1;
        for(int i=0;i<L;i++){cin>>a;count+=a==k;}
        assert(cin&&count==1&&a==last);
    }
    string s; assert(!(cin>>s)&&!(rows>>s)&&jobs.size()==66);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<int(jobs.size());i++)jobs[i].check();
    W gap=0,width=0;int nodes=0;
    for(auto &c:jobs){
        gap=max(gap,c.upper-W(c.ref)*U);width=max(width,c.upper-c.lower);
        nodes+=c.rule.size();
    }
    cout<<"Validated "<<jobs.size()<<" minimizing inputs at "<<nodes<<" nodes.\n";
    cout<<"Maximum excess of direct upper over production lower in 2^-46 units (ceiling): "<<Z((gap+U-1)/U)<<"\n";
    cout<<"Maximum enclosure width in 2^-46 units (ceiling): "<<Z((width+U-1)/U)<<"\n";
}
