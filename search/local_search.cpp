#include <bits/stdc++.h>
using namespace std;
int main(int c,char**a){int n=atoi(a[1]),k=atoi(a[2]),w=atoi(a[3]);double T=atof(a[4]);mt19937 r(atoi(a[5]));
vector<int>V;map<int,int>I;for(int x=0;x<1<<n;x++)if(__builtin_popcount(x)==k){I[x]=V.size();V.push_back(x);}
int N=V.size();vector<vector<int>>B(N),A(N);
for(int i=0;i<N;i++){B[i].push_back(i);for(int p=0;p<(w?n:n-1);p++){int q=(p+1)%n;if((V[i]>>p&1)!=(V[i]>>q&1))B[i].push_back(I[V[i]^(1<<p)^(1<<q)]);}}
for(int i=0;i<N;i++){set<int>s;for(int j:B[i])for(int l:B[j])if(l!=i)s.insert(l);A[i].assign(s.begin(),s.end());}
vector<char>in(N);vector<int>t(N);vector<long>tb(N);int sz=0,best=0;vector<int>bs;auto t0=clock();
for(long it=1;;it++){if(it%4096==0&&double(clock()-t0)/CLOCKS_PER_SEC>T)break;
int b=-1,bc=99,m=0;for(int i=0;i<N;i++)if(!in[i]){int cst=t[i];if(cst>1&&true)continue;if(cst&&tb[i]>it)continue;if(cst<bc){bc=cst;b=i;m=1;}else if(cst==bc&&r()%++m==0)b=i;}
if(b<0||r()%2000==0)b=r()%N;if(in[b])continue;
for(int j:A[b])if(in[j]){in[j]=0;sz--;tb[j]=it+7+r()%13;for(int l:A[j])t[l]--;}
in[b]=1;sz++;for(int l:A[b])t[l]++;if(sz>best){best=sz;bs.clear();for(int i=0;i<N;i++)if(in[i])bs.push_back(V[i]);}}
printf("%d %d %d best %d:",n,k,w,best);for(int x:bs)printf(" %d",x);puts("");}
