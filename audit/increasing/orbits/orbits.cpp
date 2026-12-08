// Fixed-point certificate. Compile with assertions, C++17 and OpenMP.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Assertions are required
#endif
using I=int64_t;
using W=__int128_t;
constexpr I S=I(1)<<39;
constexpr int H=501;
struct Z {
    I a=0,b=0;
    Z operator+(Z y)const{return {a+y.a,b+y.b};}
    Z operator-(Z y)const{return {a-y.a,b-y.b};}
    Z operator*(Z y)const{
        return {I((W(a)*y.a-W(b)*y.b)/S),I((W(a)*y.b+W(b)*y.a)/S)};
    }
    Z operator*(I x)const{return {a*x,b*x};}
    Z operator/(I x)const{return {a/x,b/x};}
    I upper()const{
        W x=W(a)*a+W(b)*b;
        I y=I(sqrt(double(x)))+1;
        assert(y>=0 && W(y)*y>=x);
        assert(y<=2 || W(y-2)*(y-2)<=x);
        return y;
    }
};
struct Job{
    int h,g;
    Z w[H],L[H]; I slope[H], A0[H], C0[H];
    I worst=INT64_MIN,num=0;
    int wb=-1;
    void run(){
        // T, A and C as in Section 4. L is the Fourier transform
        // of the directional slopes, including the external 1/g.
        // For g<=100 retain the whole cycle. Above 100 retain complete
        // unordered triples inside radius 49 and charge the tail to W_1.
        const bool limited=g>100;
        const int K=limited ? 49 : g/2;
        const int size=limited ? 2*K+1 : g;
        auto radius=[&](int i){return min(i,g-i);};
        vector<int> modes;
        for(int k=1;k<g;++k) if(radius(k)<=K) modes.push_back(k);
        auto id=[&](int i){return !limited || i<=K ? i : i-g+size;};
        constexpr int D0=100;
        Z T[D0][H]{}, A[D0][D0]{}, C[D0][D0]{};
        for(int k:modes){
            Z accum{};
            for(int d=1;d<g;d++){
                accum=accum+w[(g-k)*d%g];
                T[id(k)][d]=accum/g;
                L[k]=L[k]+T[id(k)][d]*Z{slope[d],0};
            }
            L[k]=L[k]/g;
        }
        for(int k:modes)for(int l:modes)if(k<=l && radius((k+l)%g)<=K){
            for(int d=1;d<g;d++){
                Z prod=T[id(k)][d]*T[id(l)][d];
                A[id(k)][id(l)]=A[id(k)][id(l)]+prod*Z{A0[d],0};
                C[id(k)][id(l)]=C[id(k)][id(l)]+prod*Z{C0[d],0};
            }
            A[id(k)][id(l)]=A[id(k)][id(l)]/g;
            C[id(k)][id(l)]=C[id(k)][id(l)]/g;
        }
        // Absolute allowance per ordered entry, in units of 2^-39.
        I err=256LL*(h+1)*(h+1)*(h+1);
        int u=1;
        while(u*h%g!=1)u++;
        // Fourier character sums for short and long columns at this remainder.
        Z e[2][H]{};
        for(int k=0;k<g;k++)for(int i=0;i<h;i++)
            e[0][k]=e[0][k]+w[i*u*k%g];
        for(int b=0;b<h;b++){
            // For n>g the lower endpoint for m is floor((g-b)/h)+1.
            // In full-spectrum mode we prove the comparison for all m>=1.
            int baseM=limited ? (g+h-b)/h : 1;
            W prefix[2][6][H]{};
            using Block=Z[2][6];vector<Block> group(D0*D0);
            I counts[D0][D0]{};
            for(int k:modes)for(int l:modes)if(k<=l && radius((k+l)%g)<=K){
                int r=(2*g-k-l)%g;
                // Sorted nonnegative residues identify the unordered triple.
                int alpha=min({k,l,r}), gamma=max({k,l,r}), beta=k+l+r-alpha-gamma;
                counts[id(alpha)][id(beta)] += (k==l?1:2);
                // Expand the three extra-column bits and the two common
                // factors. This is the polynomial of the original verifier.
                Z a=A[id(k)][id(l)],c=C[id(k)][id(l)],coef[2][6]{};
                Z poly[2][4]{};
                for(int i=0;i<2;i++)for(int j=0;j<2;j++){
                    Z x=w[i*k],y=w[j*l],xy=w[(i*k+j*l)%g];
                    Z p=e[0][k]+e[1][k]*x,q=e[0][l]+e[1][l]*y;
                    Z U=e[0][(k+l)%g]+e[1][(k+l)%g]*xy;
                    Z base=a*p*q-c*U;
                    Z f=e[0][r]*base-a*(e[0][g-l]*q+e[0][g-k]*p)+(a+c)*(h-b);
                    Z v=e[1][r]*base-a*(e[1][g-l]*x*q+e[1][g-k]*y*p)+(a+c)*xy*b;
                    for(int z=0;z<2;z++){
                        Z longtag=v*w[z*r];
                        poly[0][i+j+z]=poly[0][i+j+z]+f+longtag;
                        poly[1][i+j+z]=poly[1][i+j+z]+f+longtag*2;
                    }
                }
                for(int x=0;x<2;x++){
                    for(int i=0;i<4;i++){
                        Z v=poly[x][i];
                        coef[x][i]=coef[x][i]+v;
                        coef[x][i+1]=coef[x][i+1]+v*(w[k]+w[l]);
                        coef[x][i+2]=coef[x][i+2]+v*w[(k+l)%g];
                    }
                    // Subdivide the degree-five Bernstein polynomial at 1/2.
                    int binom[]={1,5,10,10,5,1};
                    for(int i=0;i<=5;i++)coef[x][i]=coef[x][i]/binom[i];
                    for(int i=0;i<=5;i++){
                        Z v=coef[x][0];
                        Z &t=group[id(alpha)*D0+id(beta)][x][i];
                        t=t+v*(k==l?1:2);
                        for(int j=0;j<5-i;j++)coef[x][j]=(coef[x][j]+coef[x][j+1])/2;
                    }
                }
            }
            for (int kk=0;kk<size;kk++)for(int ll=kk;ll<size;ll++)if(counts[kk][ll]){
                int k=kk<=K ? kk : kk+g-size, l=ll<=K ? ll : ll+g-size;
                int r=(2*g-k-l)%g;
                int a=min(k,g-k),b0=min(l,g-l),c0=min(r,g-r);
                int hi=max({a,b0,c0}),mid=a+b0+c0-hi-min({a,b0,c0});
                for(int x=0;x<2;x++)for(int i=0;i<=5;i++){
                    Z c0x=group[kk*D0+ll][0][i];
                    Z c=c0x+(group[kk*D0+ll][x][i]-c0x)/baseM;
                    I pad=counts[kk][ll]*err;
                    if(!k){ // Diagonal triple. The multiplier is exactly W_hi.
                        prefix[x][i][hi]+=c.a+pad;
                        continue;
                    }
                    I add=c.upper()+pad;
                    int d=std::max(1,mid/2);
                    if(hi>d) {
                        // Compare the common complex multiplier to the
                        // power at radius hi by telescoping powers.
                        Z numerator=w[k]+w[l]+w[r]-Z{S+2*w[hi].a,0};
                        I diff=2*(w[d].a-w[hi].a)-4;
                        assert(diff>0);
                        W proposal=(W(add)*(numerator.upper()+6)+diff-1)/diff;
                        I real=c.a+pad;
                        if(proposal<W(add)*3/4 && W(real)<W(add)*3/4) {
                            I transfer=I(proposal);
                            prefix[x][i][d]+=transfer;
                            prefix[x][i][hi]+=real-transfer;
                            continue;
                        }
                    }
                    // Fallback uses the two largest radii and AM-GM.
                    prefix[x][i][mid]+=(add+1)/2;
                    prefix[x][i][hi]+=(add+1)/2;
                }
            }
            for(int k:modes){
                // Retain the exact linear contribution in the same radial rows.
                Z E=e[0][k]+e[1][k],Ec=e[0][g-k]+e[1][g-k];
                Z B=e[1][k],Bc=e[1][g-k];
                Z all=L[k]*(E*Ec-Z{h*S,0});
                Z cc=L[k]*(B*Bc-Z{b*S,0});
                Z ca=L[k]*(E*Bc-Z{b*S,0});
                Z D=w[k]+w[g-k]-Z{2*S,0};
                for(int x=0;x<2;x++)for(int i=0;i<=5;i++){
                    Z extra=ca*x/baseM;
                    Z val=all+extra+((cc+extra)*D)*(i*(9-i))/80;
                    prefix[x][i][min(k,g-k)]+=val.a+err;
                }
            }
            for(auto &row:prefix)for(auto &col:row){
                W sum=limited ? (W(h)*h*h*S+399999)/400000 : 0;
                for(int j=1;j<=K;j++){
                    sum+=col[j];num++;
                    if(sum>worst){assert(sum<=INT64_MAX);worst=I(sum);wb=b;}
                }
            }
            for(int k=0;k<g;k++){
                Z v=w[b*u*k%g];
                e[0][k]=e[0][k]-v;e[1][k]=e[1][k]+v;
            }
        }
    }
};
int main(int argc, char** argv){
    assert(argc==5);
    int lo=atoi(argv[1]),hi=atoi(argv[2]),gl=atoi(argv[3]),gu=atoi(argv[4]);
    assert(lo>=4 && lo<=hi && gl<=gu && gu<H);
    assert((hi<=59 && gl>=5 && gu<=100) || (hi<=48 && gl>=101));
    ios::sync_with_stdio(false);cin.tie(nullptr);
    vector<Job> jobs;
    for(int h=lo;h<=hi;h++)for(int g=max(h+1,gl);g<=gu;g++)if(gcd(h,g)==1){
        Job &job=jobs.emplace_back();
        cin>>job.h>>job.g;
        assert(cin&&job.h==h&&job.g==g);
        for(int k=0;k<g;k++)cin>>job.w[k].a>>job.w[k].b;
        for(int d=1;d<g;d++)cin>>job.slope[d]>>job.A0[d]>>job.C0[d];
        assert(cin);
    }
    I extra;
    assert(!(cin>>extra)&&cin.eof());
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=int(jobs.size())-1;i>=0;i--)jobs[i].run();
    cout<<"h\tg\tprefixes\tupper_units_2^-39\tb\n";
    for(const auto& j:jobs){
        assert(j.num==12*j.h*(j.g<=100 ? j.g/2 : 49) && j.wb>=0 && j.wb<j.h);
        assert(j.worst<0);
        cout<<j.h<<'\t'<<j.g<<'\t'<<j.num<<'\t'<<j.worst<<'\t'<<j.wb<<'\n';
    }
}
