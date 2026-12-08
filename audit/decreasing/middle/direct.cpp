// Standalone integer sign verifier. Inputs from independent_inputs.py.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using I=int64_t;
using W=__int128;
constexpr I Q=I(1)<<47, P=Q/256;
struct Z{I a=0,b=0;};
Z operator+(Z x,Z y){return {x.a+y.a,x.b+y.b};}
Z operator-(Z x,Z y){return {x.a-y.a,x.b-y.b};}
Z operator*(Z x,Z y){
    return {I((W(x.a)*y.a-W(x.b)*y.b)>>47),I((W(x.a)*y.b+W(x.b)*y.a)>>47)};
}
Z operator*(Z x,I k){return {x.a*k,x.b*k};}
Z operator/(Z x,I k){return {x.a/k,x.b/k};}
Z root[60][60],aa[60][60],cc[60][60];
struct Pair {int h,g; I upper=INT64_MIN; int b=-1,j=-1,x=-1,r=-1; I tests=0;};
// Rows are 240 times the Bernstein coefficients of the Lagrange basis.
// Evaluations are at 0, 1/10, ..., 1/2.
constexpr I L[6][6]={
    {240,0,0,0,0,0},{-308,1200,-1200,800,-300,48},
    {269,-1450,2950,-2300,925,-154},
    {-154,925,-2300,2950,-1450,269},
    {48,-300,800,-1200,1200,-308},{0,0,0,0,0,240}
};
I upper_abs(I a,I b){
    W n=W(a)*a+W(b)*b;
    I y=I(sqrt(double(n)));
    while(W(y)*y<n) y++;
    while(y && W(y-1)*(y-1)>=n) y--;
    assert(W(y)*y>=n && (!y || W(y-1)*(y-1)<n));
    return y;
}
void verify(Pair &job){
    int h=job.h, g=job.g;
    int inv=1;
    while((inv*h)%g!=1) inv++;
    Z T[60][60]{}, A[60][60]{}, C[60][60]{};
    for(int k=1;k<g;k++){
        Z partial{};
        for(int d=1;d<g;d++){
            partial=partial+root[g][(d*(g-k))%g];
            T[d][k]=partial/g;
        }
    }
    for(int k=1;k<g;k++)for(int l=1;l<g;l++){
        Z wa{},wc{};
        for(int d=1;d<g;d++){
            Z prod=T[d][k]*T[d][l];
            wa=wa+aa[h][h*d/g]*prod;
            wc=wc+cc[h][h*d/g]*prod;
        }
        A[k][l]=wa/g;C[k][l]=wc/g;
    }
    // Evaluate pointwise by deleting each tag in turn. No run sum update.
    Z p[6][60][60], tag[6][60][60], sums[6][60], prod[60];
    for(int b=0;b<h;b++){
        for(int j=0;j<=5;j++)for(int k=0;k<g;k++){
            Z z=(Z{Q,0}*(10-j)+root[g][k]*j)/10;
            Z tot{};
            for(int i=0;i<h;i++){
                Z phase=root[g][i*inv*k%g];
                tag[j][k][i]=(i<b)?phase*z:phase;
                p[j][k][i]=tag[j][k][i]*z;
                tot=tot+p[j][k][i];
            }
            sums[j][k]=tot;
        }
        I rows[2][6][30]{};
        for(int k=1;k<g;k++)for(int l=1;l<g;l++){
            // One orbit of (k,l)->(l,k), (k,l)->(-k,-l) per iteration.
            if(k>l || k+l>g) continue;
            int r=(2*g-k-l)%g;
            W X[2][6]{},Y[2][6]{};
            for(int j=0;j<=5;j++){
                Z dot{};
                for(int i=0;i<h;i++){
                    prod[i]=p[j][k][i]*p[j][l][i];
                    dot=dot+prod[i];
                }
                for(int i=0;i<h;i++){
                    Z s=sums[j][k]-p[j][k][i], u=sums[j][l]-p[j][l][i];
                    Z term=tag[j][r][i]*(A[k][l]*(s*u)-C[k][l]*(dot-prod[i]));
                    X[0][j]+=term.a; Y[0][j]+=term.b;
                    X[1][j]+=(1+(i<b))*term.a; Y[1][j]+=(1+(i<b))*term.b;
                }
            }
            for(int x=0;x<2;x++)for(int j=0;j<=5;j++){
                W real=0,imag=0;
                for(int v=0;v<=5;v++){
                    real+=L[j][v]*X[x][v]; imag+=L[j][v]*Y[x][v];
                }
                I a=I(real/(240*256)), d=I(imag/(240*256));
                I val=(r==0?a:upper_abs(a,d))+P/100000+1;
                if(k+l<g) val*=2;
                rows[x][j][min(k,g-k)]+=val;
                if(k!=l)rows[x][j][min(l,g-l)]+=val;
            }
        }
        for(int x=0;x<2;x++)for(int j=0;j<=5;j++){
            I running=0;
            for(int a=1;a<=g/2;a++){
                running+=rows[x][j][a];job.tests++;
                assert(running<0);
                if(running>job.upper){
                    job.upper=running;job.b=b;job.j=j;job.x=x;job.r=a;
                }
            }
        }
    }
}
int main(){
    ios::sync_with_stdio(false);
    for(int g=4;g<59;g++){
        int check;cin>>check;assert(check==g);
        for(int i=0;i<g;i++)cin>>root[g][i].a>>root[g][i].b;
    }
    for(int h=19;h<=59;h++){
        int check;cin>>check;assert(check==h);
        for(int q=1;q<h-1;q++)cin>>aa[h][q].a>>cc[h][q].a;
    }
    assert(cin); string extra;assert(!(cin>>extra) && cin.eof());
    // Check interpolation on monomials (2t)^a, a=0,...,5.
    auto fall=[](int x,int n){I v=1;for(int i=0;i<n;i++)v*=x-i;return v;};
    for(int j=0;j<6;j++)for(int a=0;a<6;a++){
        I s=0,v=1;
        for(int k=0;k<6;k++){
            I p=1;for(int z=0;z<a;z++) p*=k;
            s+=L[j][k]*p;
        }
        for(int z=0;z<a;z++)v*=5;
        assert(s*fall(5,a)==240*fall(j,a)*v);
    }
    vector<Pair> jobs;
    for(int h=59;h>=19;h--)for(int g=h-1;g>=4;g--)if(gcd(h,g)==1)jobs.push_back({h,g});
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<int(jobs.size());i++)verify(jobs[i]);
    I total=0; Pair best=jobs[0];
    for(auto &p:jobs){
        assert(p.tests==I(12)*p.h*(p.g/2));
        total+=p.tests;
        if(p.upper>best.upper)best=p;
    }
    assert(jobs.size()==894 && total==5579256);
    cout<<jobs.size()<<" pairs, "<<total<<" prefixes\n";
    cout<<"Largest upper bound "<<best.upper<<" * 2^-39 at h,g,b,x,j,r = "<<best.h<<' '<<best.g<<' '<<best.b<<' '<<best.x<<' '<<best.j<<' '<<best.r<<'\n';
}
