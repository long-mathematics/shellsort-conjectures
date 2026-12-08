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
constexpr I S=I(1)<<38;
constexpr int H=60;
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
    Z w[H],A[H][H],C[H][H];
    I worst=INT64_MIN,num=0;
    int wb=-1;
    void run(){
        int u=1;
        while(u*h%g!=1)u++;
        Z e[2][H]{};
        for(int k=0;k<g;k++)for(int i=0;i<h;i++)
            e[0][k]=e[0][k]+w[i*u*k%g];
        for(int b=0;b<h;b++){
            I prefix[2][6][H]{};
            for(int k=1;k<g;k++)for(int l=k;l<g;l++){
                int r=(2*g-k-l)%g;
                Z a=A[k][l],c=C[k][l],coef[2][6]{};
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
                    int binom[]={1,5,10,10,5,1};
                    for(int i=0;i<=5;i++)coef[x][i]=coef[x][i]/binom[i];
                    for(int i=0;i<=5;i++){
                        Z v=coef[x][0];
                        I add=(r?v.upper():v.a)+S/1000+1;
                        prefix[x][i][min(k,g-k)]+=add;
                        if(k!=l)prefix[x][i][min(l,g-l)]+=add;
                        for(int j=0;j<5-i;j++)coef[x][j]=(coef[x][j]+coef[x][j+1])/2;
                    }
                }
            }
            for(auto &row:prefix)for(auto &col:row){
                I sum=0;
                for(int j=1;j<=g/2;j++){
                    sum+=col[j];num++;
                    if(sum>worst)worst=sum,wb=b;
                }
            }
            for(int k=0;k<g;k++){
                Z v=w[b*u*k%g];
                e[0][k]=e[0][k]-v;e[1][k]=e[1][k]+v;
            }
        }
    }
};
int main(int argc,char **argv){
    assert(argc==1 || argc==2);
    const string mode=argc==2 ? argv[1] : "";
    assert(mode.empty() || mode=="--reverse" || mode=="--survey");
    const bool survey=mode=="--survey";
    ios::sync_with_stdio(false);cin.tie(nullptr);
    vector<Job> jobs;
    for(int h=19;h<=59;h++){
      const int first=mode.empty()?4:h+1;
      const int last=mode.empty()?h-1:(survey?59:min(58,(3*h-12)/2));
      for(int g=first;g<=last;g++)if(gcd(h,g)==1){
        Job &job=jobs.emplace_back();
        cin>>job.h>>job.g;
        assert(cin&&job.h==h&&job.g==g);
        for(int k=0;k<g;k++)cin>>job.w[k].a>>job.w[k].b;
        for(int k=1;k<g;k++)for(int l=k;l<g;l++){
            Z &a=job.A[k][l],&c=job.C[k][l];
            cin>>a.a>>a.b>>c.a>>c.b;
        }
        assert(cin);
      }
    }
    I extra;
    assert(!(cin>>extra)&&cin.eof());
    #pragma omp parallel for schedule(dynamic,1)
    for(int i=int(jobs.size())-1;i>=0;i--)jobs[i].run();
    // The survey reports every outcome. Both proof modes below still
    // require strict negativity for every pair in their stated ranges.
    if(survey){
        cout<<"h\tg\tprefixes\tmax_upper_units_2^-38\tb_at_max\tstatus\n";
        for(const auto &j:jobs){
            assert(j.num==12*j.h*(j.g/2) && j.wb>=0 && j.wb<j.h);
            cout<<j.h<<'\t'<<j.g<<'\t'<<j.num<<'\t'<<j.worst<<'\t'<<j.wb
                <<'\t'<<(j.worst<0?"certified":"inconclusive")<<'\n';
        }
        return 0;
    }
    I worst=INT64_MIN,count=0;
    int wh=0,wg=0,wb=0;
    for(auto &j:jobs){
        if(j.worst>worst)worst=j.worst,wh=j.h,wg=j.g,wb=j.wb;
        if(j.worst>=0)cerr<<"FAIL "<<j.h<<" "<<j.g<<" "<<j.wb<<" "<<double(j.worst)/S<<"\n";
        count+=j.num;
    }
    cout<<"pairs "<<jobs.size()<<" prefixes "<<count<<" largest "<<worst
        <<" units of 2^-38 at h g b "<<wh<<" "<<wg<<" "<<wb<<endl;
    assert(worst<0);
}
