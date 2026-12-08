// Build with g++ -O3 -std=c++17 -fopenmp paired.cpp -o paired
// Run ./paired > trials.csv     then python3 analyze.py
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
int pass(vector<int>&a, int h){
 int c=0;
 for(int i=h;i<(int)a.size();++i){
   int v=a[i],j=i;
   while(j>=h){ ++c; if(a[j-h]<=v)break; a[j]=a[j-h]; j-=h; }
   a[j]=v;
 }
 return c;
}
void run(int n,vector<int> A,vector<int>B,int trials){
 vector<array<int,4>> out(trials);
 #pragma omp parallel for schedule(static)
 for(int t=0;t<trials;t++){
   mt19937_64 rng(0x1261200739ULL+1000000ULL*n+t);
   vector<int>x(n); iota(x.begin(),x.end(),0);
   for(int i=n-1;i>0;--i){
     uint64_t b=i+1,u; do{u=rng();}while(u<(-b)%b); swap(x[i],x[u%b]);
   }
   for(int k=0;k<2;k++){
     const auto &gaps=k?B:A; auto y=x; int top=0;
     for(auto it=gaps.rbegin();it!=gaps.rend();it++)top+=pass(y,*it);
     for(int r=0;r<2;r++){
       auto z=y; int c=top+pass(z,r?701:644);
       for(int h:{301,132,57,23,10,4,1})c+=pass(z,h);
       assert(is_sorted(z.begin(),z.end())); out[t][2*k+r]=c;
     }
   }
 }
 for(int t=0;t<trials;t++){
   cout<<n<<","<<t;for(auto c:out[t])cout<<","<<c;cout<<"\n";
 }
 cout.flush();
}
int main(){
 cout<<"n,trial,A644,A701,B644,B701\n";
 run(30000,{1445,3466,11049,28068},{1561,3581,11410,28751},4096);
 run(100000,{1408,3227,7190,17096,60421,98718},{1504,3230,7294,17098,59751,98033},4096);
}
