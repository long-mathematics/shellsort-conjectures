// Exact moment values for the small-column-length proof, C++17.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
using namespace std;
using I=int64_t;
using Z=__int128_t;
void print(Z x){assert(x>=0);if(x>=10)print(x/10);cout<<int(x%10);}
void generate(int h,int g,int m) {
    int D=3*m+2,L=2*D;
    int u=1;while((u*h)%g!=1)u++;
    Z data[64][12]{};
    for(int k=0;k<=D;k++){
        I pm[5][64]{},den[5]{1};pm[0][0]=1;
        for(int i=1;i<=m+1;i++){
            den[i]=den[i-1]*L;
            for(int l=0;l<=i;l++)pm[i][l]=(L-k)*pm[i-1][l]+(l?k*pm[i-1][l-1]:0);
        }
        I C=den[m+1];
        for(int j=0;j<g;j++){
            I p[2][64]{},w[2][64]{};
            int start[64]{};
            for(int i=0;i<h;i++){
                start[i]=(j+(g*h-i)*u)%g;
                w[0][i]=m*L*pm[m-1][start[i]];
                w[1][i]=(m+1)*pm[m][start[i]];
            }
            for(int d=1;d<g;d++){
                I a=-C*(h*d/g),v=0,s=0,e=0;
                Z f=0;
                for(int i=0;i<h;i++){
                    int x=(start[i]+d)%g;
                    p[0][i]+=L*pm[m][x];
                    p[1][i]+=pm[m+1][x];
                    I P=p[0][i],W=w[0][i];
                    a+=P;v+=P*(C-P);s+=W;e+=W*P;f+=Z(W)*P*P;
                }
                for(int b=0;b<h;b++){
                    data[b][k]+=Z(s)*(v+a*a)-Z(2*a+C)*e+2*f;
                    I P=p[0][b],Q=p[1][b],W=w[0][b],Y=w[1][b];
                    a+=Q-P;v+=Q*(C-Q)-P*(C-P);s+=Y-W;e+=Y*Q-W*P;
                    f+=Z(Y)*Q*Q-Z(W)*P*P;
                }
            }
        }
    }
    #pragma omp critical
    for(int b=0;b<h;b++){
        cout<<h<<' '<<g<<' '<<m<<' '<<b;
        for(int k=0;k<=D;k++){cout<<' ';print(data[b][k]);}
        cout<<'\n';
    }
}
int main(){
    #pragma omp parallel for schedule(dynamic,1)
    for(int h=19;h<64;h++)for(int g=h/2+1;g<h;g++)if(gcd(g,h)==1)
        for(int m=1;m<=3;m++)generate(h,g,m);
}
