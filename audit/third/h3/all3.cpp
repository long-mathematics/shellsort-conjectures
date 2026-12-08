// Downward integer evaluation of the complementary cost. See the proof note.
// g++ -std=c++17 -O3 -march=native -fopenmp all_sizes.cpp -o all_sizes
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Keep assertions enabled
#endif
using U=uint64_t;
using W=__uint128_t;
constexpr int bits=46, maxh=50;
constexpr U P=U(1)<<bits;
using Row=array<U,maxh>;
inline U down(W z){return U(z>>bits);}
Row product(const Row& a,const Row& b,int g){
    Row c{};
    for(int i=0;i<g;i++){
        W s=0;
        for(int j=0;j<=i;j++)s+=W(a[j])*b[i-j];
        for(int j=i+1;j<g;j++)s+=W(a[j])*b[i+g-j];
        c[i]=down(s);
    }
    return c;
}
struct Node{ U x,w; };
struct Job{
    int h,g,q,l;
    U target,allowance;
    vector<Node> nodes;
    vector<int> grid;
    Row eval(int k,U x)const{
        // t=x/P times min(1/2, g^2/(3k)). Always round both bits downward.
        int den=max(2*g*g,3*k);
        U z=x*(W)g*g/den, y=P-z-(W(x)*g*g%den!=0);
        Row bit{y,z}, power=bit, u{P};
        for(int i=k;i;i>>=1){
            if(i&1) u=product(u,power,g);
            if(i>1) power=product(power,power,g);
        }
        Row v=product(u,bit,g), w=product(v,bit,g);
        U sv=accumulate(v.begin(),v.begin()+g,U(0)), sw=accumulate(w.begin(),w.begin()+g,U(0));
        Row result{};
        int inv=1;while(h*inv%g!=1)inv++;
        for(int j=0;j<g;j++){
            array<U,3> a{},b{},tag0{},tag1{};
            for(int d=1;2*d<=g;d++){
                int q0=h*d/g;
                // Opposite arcs have complementary counts and threshold.
                for(int i=0;i<3;i++){
                    int s=(j+(g*h-i)*inv)%g;
                    int e=(s+d)%g;
                    a[i]+=v[e];b[i]+=w[e];
                    tag0[i]=u[s]+(2*d==g?0:u[e]);
                    tag1[i]=v[s]+(2*d==g?0:v[e]);
                }
                for(int r=0;r<3;r++){
                    // Mark exactly one column, weighted relative to a short column.
                    array<U,3> f{P}, t{};
                    for(int i=0;i<3;i++){
                        U hit=i<r?b[i]:a[i],miss=(i<r?sw:sv)-hit;
                        U tag=i<r?tag1[i]:tag0[i];
                        // Weight relative to short columns. All weights <=2.
                        if(i<r)tag=U(W(tag)*(k+2)/(k+1));
                        if(i+1<3)f[i+1]=down(W(f[i])*hit);
                        for(int l=i;l>0;l--){
                            t[l]=down(W(t[l])*miss+W(t[l-1])*hit+W(f[l])*tag);
                            f[l]=down(W(f[l])*miss+W(f[l-1])*hit);
                        }
                        t[0]=down(W(t[0])*miss+W(f[0])*tag);
                        f[0]=down(W(f[0])*miss);
                    }
                    U value=0;
                    for(int l=0;l<3;l++) value+=t[l]*(h-1-abs(l-q0));
                    result[r]+=U(W(value)*(k+1)/(h*(k+1)+r));
                }
            }
        }
        return result;
    }
    void run()const{
        assert(h==3&&4<=g&&g<=maxh&&gcd(g,h)==1);
        U smallest=P*1000;int km=-1,rm=-1;
        #pragma omp parallel for schedule(dynamic)
        for(int i=0;i<l;i++){
            int k=grid[i];
            assert(k>=0&&k<100000000);
            array<W,maxh> totals{};
            for(auto node:nodes){
                Row values=eval(k,node.x);
                for(int r=0;r<3;r++)totals[r]+=W(values[r])*node.w;
            }
            for(int r=0;r<3;r++){
                U score=down(totals[r]);
                U cost=3*k>=2*g*g?allowance:P/1000+1;
                if(score<=target+cost){
                    #pragma omp critical
                    {cerr<<"Failure "<<h<<' '<<g<<' '<<k<<' '<<r<<' '<<(double(score)-target-cost)/P<<endl; abort();}
                }
                #pragma omp critical
                {
                    if(score-target-cost<smallest){
                        smallest=score-target-cost;km=k;rm=r;
                    }
                }
            }
        }
        cout<<h<<' '<<g<<' '<<q<<' '<<l<<' '<<grid.back()<<' '<<km<<' '<<rm<<' '<<smallest<<endl;
    }
};
int main(){
    Job job;int jobs=0;
    cout<<"h g nodes samples last_k min_k min_b slack_units_2^-46"<<endl;
    while(cin>>job.h>>job.g>>job.q>>job.l>>job.target>>job.allowance){
        job.nodes.resize(job.q);job.grid.resize(job.l);
        for(auto &x:job.nodes)cin>>x.x>>x.w;
        for(auto &k:job.grid)cin>>k;
        assert(cin);job.run();jobs++;
    }
    assert(cin.eof()&&jobs);
}
