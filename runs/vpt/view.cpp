// VPT: ten thousand balls run event to event; views of it run on by themselves from one look.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <queue>
#include <cstdint>
using namespace std;
struct Rng{uint32_t s;double operator()(){s+=0x6D2B79F5u;uint32_t t=s;t=(t^(t>>15))*(t|1u);t^=t+(t^(t>>7))*(t|61u);return (t^(t>>14))/4294967296.0;}};
const double L=sqrt(10000*M_PI/4/.2),CS=1.1,MG=66;const int G=(int)((L+2*MG)/CS)+1;
struct Ball{double x,y,u,v,t;int c,n,id;}; // n counts its changes, so old events are known for old
struct Ev{double t;int i,j,ni,nj;bool operator<(const Ev&o)const{return t>o.t;}}; // j: a ball, -1 a cell's edge, -2/-3 a cushion
struct Sim{vector<Ball>b;vector<vector<int>>cell;priority_queue<Ev>q;double now=0;bool walls;long hits=0;
 Sim(vector<Ball>B,bool w):b(B),cell(G*G),walls(w){for(size_t i=0;i<b.size();i++){b[i].t=0;b[i].n=0;b[i].c=cof(b[i].x,b[i].y);cell[b[i].c].push_back(i);}for(size_t i=0;i<b.size();i++)look(i,true);}
 static int cof(double x,double y){int a=(int)((x+MG)/CS),c=(int)((y+MG)/CS);if(a<1)a=1;if(c<1)c=1;if(a>G-2)a=G-2;if(c>G-2)c=G-2;return a*G+c;}
 void sync(Ball&p){p.x+=p.u*(now-p.t);p.y+=p.v*(now-p.t);p.t=now;}
 void look(int i,bool half=false){Ball&p=b[i];int A=p.c/G,C=p.c%G;
  for(int a=A-1;a<=A+1;a++)for(int c=C-1;c<=C+1;c++)for(int j:cell[a*G+c]){if(j==i||(half&&j<i))continue;Ball&o=b[j];double X=o.x+o.u*(now-o.t)-p.x,Y=o.y+o.v*(now-o.t)-p.y,a1=o.u-p.u,b1=o.v-p.v,B=X*a1+Y*b1;if(B>=0)continue;double Q=a1*a1+b1*b1,R=X*X+Y*Y-1,D=B*B-Q*R;if(D<=0)continue;double t=R<=0?0:(-B-sqrt(D))/Q;q.push({now+t,i,j,p.n,o.n});}
  double te=1e18;double x0=A*CS-MG,y0=C*CS-MG;if(p.u>0)te=min(te,(x0+CS-p.x)/p.u);if(p.u<0)te=min(te,(x0-p.x)/p.u);if(p.v>0)te=min(te,(y0+CS-p.y)/p.v);if(p.v<0)te=min(te,(y0-p.y)/p.v);q.push({now+max(te,0.)+1e-9,i,-1,p.n,0});
  if(walls){if(p.u>0)q.push({now+(L-.5-p.x)/p.u,i,-2,p.n,0});if(p.u<0)q.push({now+(.5-p.x)/p.u,i,-2,p.n,0});if(p.v>0)q.push({now+(L-.5-p.y)/p.v,i,-3,p.n,0});if(p.v<0)q.push({now+(.5-p.y)/p.v,i,-3,p.n,0});}}
 void run(double T){while(!q.empty()&&q.top().t<=T){Ev e=q.top();q.pop();Ball&p=b[e.i];if(p.n!=e.ni)continue;if(e.j>=0&&b[e.j].n!=e.nj)continue;now=e.t;sync(p);
   if(e.j==-1){int c=cof(p.x,p.y);if(c!=p.c){auto&w=cell[p.c];for(size_t k=0;k<w.size();k++)if(w[k]==e.i){w[k]=w.back();w.pop_back();break;}p.c=c;cell[c].push_back(e.i);p.n++;look(e.i);}else if(p.x>-MG+2*CS&&p.x<L+MG-3*CS&&p.y>-MG+2*CS&&p.y<L+MG-3*CS){p.n++;look(e.i);}}
   else if(e.j<0){(e.j==-2?p.u:p.v)*=-1;p.n++;look(e.i);}
   else{Ball&o=b[e.j];sync(o);double X=o.x-p.x,Y=o.y-p.y,r=sqrt(X*X+Y*Y);X/=r;Y/=r;double d=(p.u-o.u)*X+(p.v-o.v)*Y;p.u-=d*X;p.v-=d*Y;o.u+=d*X;o.v+=d*Y;p.n++;o.n++;hits++;look(e.i);look(e.j);}}
  now=T;}
 void at(int i,double&x,double&y){Ball&p=b[i];x=p.x+p.u*(now-p.t);y=p.y+p.v*(now-p.t);}};
int main(int n,char**a){int seed=atoi(a[1]);Rng r{(uint32_t)(7000+seed*977)};int N=10000;vector<Ball>B;
 int m=(int)ceil(sqrt(N));double g=(L-1)/(m-1);for(int i=0;i<N;i++){double p,q,k;do{p=2*r()-1;q=2*r()-1;k=p*p+q*q;}while(k>=1||k==0);double f=sqrt(-log(k)/k);B.push_back({.5+(i%m)*g,.5+(i/m)*g,p*f,q*f,0,0,0,i});}
 double E=0;for(auto&p:B)E+=p.u*p.u+p.v*p.v;for(auto&p:B){p.u/=sqrt(E/N);p.v/=sqrt(E/N);}
 {Sim s(B,true);s.run(40);for(int i=0;i<N;i++){s.sync(s.b[i]);B[i]=s.b[i];}} // from rows to a mixed table: 40 is some twenty-five contacts a ball
 const double dt=.05;const int NT=400;vector<vector<float>>X(NT+1,vector<float>(2*N));Sim F(B,true);for(int k=0;k<=NT;k++){F.run(k*dt);for(int i=0;i<N;i++){double x,y;F.at(i,x,y);X[k][2*i]=x;X[k][2*i+1]=y;}}
 fprintf(stderr,"table %d: contacts a ball a unit of time %.3f\n",seed,2.*F.hits/N/(NT*dt));
 int W[4]={10,20,40,80},V[4]={40,20,8,4};
 for(int w=0;w<4;w++)for(int e=0;e<=26;e++){ // e 0: exact; else K = 2^(e+2)
  if(e&&W[w]/pow(2,e+2)>.5)continue; // a place wider than half a ball can put two balls in one spot
  static vector<double>ok,all;ok.assign(NT+1,0);all.assign(NT+1,0);Rng z{(uint32_t)(31*seed+w)};double K=e?pow(2,e+2):0;
  for(int v=0;v<V[w];v++){double x0=25+z()*(L-50-W[w]),y0=25+z()*(L-50-W[w]);vector<Ball>S;vector<int>me(N,-1);for(auto p:B)if(p.x>=x0&&p.x<x0+W[w]&&p.y>=y0&&p.y<y0+W[w]){me[p.id]=S.size();if(K){double h=W[w]/K,s=6/K;p.x=x0+(floor((p.x-x0)/h)+.5)*h;p.y=y0+(floor((p.y-y0)/h)+.5)*h;p.u=(floor(p.u/s)+.5)*s;p.v=(floor(p.v/s)+.5)*s;}S.push_back(p);}
   Sim s(S,false);int T=min(NT,(int)(W[w]*.3/dt)+20);for(int k=0;k<=T;k++){s.run(k*dt);for(int i=0;i<N;i++){double x=X[k][2*i],y=X[k][2*i+1];if(x<x0||x>=x0+W[w]||y<y0||y>=y0+W[w])continue;all[k]++;if(me[i]>=0){double c,d;s.at(me[i],c,d);if((c-x)*(c-x)+(d-y)*(d-y)<.25)ok[k]++;}}}}
  printf("%d %d %d",seed,W[w],e);for(int k=0;k<=NT;k++)printf(" %.0f/%.0f",ok[k],all[k]);printf("\n");fflush(stdout);}
}
