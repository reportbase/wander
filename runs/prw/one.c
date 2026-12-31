// PRW run 1: one ball among fixed balls on a three-cornered lattice, contact radius 1, spacing 2.2. One mode a call.
// Directions are pairs; the places' edges are composed from one step got by halving a quarter turn. No angle is taken.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#include <quadmath.h>
#ifdef QUAD
typedef __float128 R;
#define SQ sqrtq
#define LG(x) ((double)logq(x))
#else
typedef double R;
#define SQ sqrt
#define LG(x) log(x)
#endif
#define SP ((R)2.2Q)
static uint32_t S=12345; static double rnd(void){S+=0x6D2B79F5u;uint32_t t=S;t=(t^(t>>15))*(t|1u);t^=t+(t^(t>>7))*(t|61u);return (t^(t>>14))/4294967296.0;}
static R lx[400],ly[400]; static int li[400],lj[400],nl=0;
static int K=0; static R ec[2000],es[2000],mc[2000],ms[2000],dc[8000],ds[8000];
static void setup(int k){K=k;nl=0;R h=SQ((R)3)/2;
 for(int i=-9;i<=9;i++)for(int j=-9;j<=9;j++){R x=SP*(i+(R)j/2),y=SP*h*j;if((i||j)&&x*x+y*y<100){lx[nl]=x;ly[nl]=y;li[nl]=i;lj[nl++]=j;}}
 for(int a=1;a<nl;a++)for(int b=a;b>0&&lx[b]*lx[b]+ly[b]*ly[b]<lx[b-1]*lx[b-1]+ly[b-1]*ly[b-1];b--){R t=lx[b];lx[b]=lx[b-1];lx[b-1]=t;t=ly[b];ly[b]=ly[b-1];ly[b-1]=t;int q=li[b];li[b]=li[b-1];li[b-1]=q;q=lj[b];lj[b]=lj[b-1];lj[b-1]=q;}
 if(!K)return; // a quarter turn halved until it is half a place: K is a power of two
 R c=0,s=1;for(int m=2*K;m>1;m/=2){R c2=SQ((1+c)/2);s=s/(2*c2);c=c2;}
 R C=1,Z=0;for(int j=0;j<=2*K;j++){if(j%2==0){ec[j/2]=C;es[j/2]=Z;}else{mc[j/2]=C;ms[j/2]=Z;}R t=C*c-Z*s;Z=C*s+Z*c;C=t;}
 R c1=c*c-s*s,s1=2*c*s;C=1;Z=0;for(int j=0;j<4*K;j++){dc[j]=C;ds[j]=Z;R t=C*c1-Z*s1;Z=C*s1+Z*c1;C=t;}}
typedef struct{R nx,ny,ux,uy,u0x,u0y;int k;long ci,cj;} B; // where on its ball, which way, the first way, steps turned, which ball
typedef struct{int place,ball;double lg;R a,tau,cosin,cosout;} E;
static int RK=0;static int placeof(R c,R s);static int placek(R c,R s){int o=K;K=RK;int j=placeof(c,s);K=o;return j;}
static int placeof(R c,R s){R as=s<0?-s:s;int lo=0,hi=K;while(hi-lo>1){int m=(lo+hi)/2;if(as*ec[m]-c*es[m]>=0)lo=m;else hi=m;}return lo;}
static int step(B*b,E*e){ // fly to the next ball and meet it
 R best=1e9;int bi=-1;for(int i=0;i<nl;i++){R dx=b->nx-lx[i],dy=b->ny-ly[i],p=dx*b->ux+dy*b->uy;if(p>=0)continue;R h=dx*b->uy-dy*b->ux;R q=1-h*h;if(q<=0)continue;R t=-p-SQ(q);if(t>1e-12&&t<best){best=t;bi=i;}}
 if(bi<0){fprintf(stderr,"lost\n");exit(1);}
 R x=b->nx+best*b->ux-lx[bi],y=b->ny+best*b->uy-ly[bi],r=SQ(x*x+y*y);x/=r;y/=r;b->ci+=li[bi];b->cj+=lj[bi];
 R wx=-b->ux,wy=-b->uy,c=wx*x+wy*y,s=wx*y-wy*x;e->ball=bi;e->tau=best;e->cosin=c;
 if(!K){b->ux=b->ux+2*c*x;b->uy=b->uy+2*c*y;e->a=c*c;e->cosout=c;e->lg=0;e->place=RK?(s<0?-1:1)*(placek(c,s)+1):0;}
 else{int j=placeof(c,s);int sg=s<0?-1:1;R C=mc[j],Z=sg*ms[j];
  b->k=((b->k+2*K+sg*(2*j+1))%(4*K)+4*K)%(4*K);b->ux=b->u0x*dc[b->k]-b->u0y*ds[b->k];b->uy=b->u0x*ds[b->k]+b->u0y*dc[b->k];
  R co=b->ux*x+b->uy*y;e->a=C*C;e->cosout=co;e->lg=LG(co/c);e->place=sg*(j+1);}
 b->nx=x;b->ny=y;return bi;}
static void dirn(R*x,R*y){double a,b,q;do{a=2*rnd()-1;b=2*rnd()-1;q=a*a+b*b;}while(q>1||q<.01);R X=a,Y=b,r=SQ(X*X+Y*Y);*x=X/r;*y=Y/r;}
static B fresh(void){B b;memset(&b,0,sizeof b);R x,y;dirn(&b.ux,&b.uy);b.u0x=b.ux;b.u0y=b.uy; // leaving a ball with the offset even across it
 double p=2*rnd()-1;R P=p,q=SQ(1-P*P);x=q*b.ux-P*b.uy;y=q*b.uy+P*b.ux;b.nx=x;b.ny=y;return b;}
static double Dk(int k){double w=M_PI/2/k,t=0;for(int j=0;j<k;j++)for(int i=0;i<4000;i++){double h=(j+(i+.5)/4000)*w;t-=cos(h)*log(cos((2*j+1)*w-h)/cos(h))*w/4000;}return t;}
#ifndef QUAD
// ---- P5: records along a line of starts, one direction; halved wherever two neighbours' records differ
#define NM 1200
typedef struct{short p[NM],b[NM];}H; static int N5,NG,G[64]; static B L0;
static void hist(double x,H*h){B b=L0;double q=sqrt(1-x*x);b.nx=q*b.ux-x*b.uy;b.ny=q*b.uy+x*b.ux;E e;for(int i=0;i<N5;i++){step(&b,&e);h->b[i]=e.ball;h->p[i]=e.place;}}
#define HS (1<<24)
static uint64_t*hk;static double*hw;static long pieces;
static void give(H*h,double w){uint64_t x=1469598103934665603ULL;int g=0;for(int i=0;i<N5&&g<NG;i++){x=(x^(uint64_t)(h->p[i]+5000))*1099511628211ULL;x^=x>>29;if(i+1==G[g]){uint64_t y=(x+g*0x9E3779B97F4A7C15ULL)|1;y=(y&~127ULL)|(g<<1)|1;uint64_t q=(y*0x9E3779B97F4A7C15ULL)>>40;while(hk[q]&&hk[q]!=y)q=(q+1)&(HS-1);hk[q]=y;hw[q]+=w;g++;}}}
static void rec(double x0,H*a,double x1,H*b){if(!memcmp(a,b,sizeof(H))||x1-x0<2e-13){give(a,(x1-x0)/2);give(b,(x1-x0)/2);pieces++;return;}
 double x=(x0+x1)/2;H*c=calloc(1,sizeof(H));hist(x,c);rec(x0,a,x,c);rec(x,c,x1,b);free(c);}
static void p5(int k,int beside,int lines){double D=Dk(k);N5=beside?9:(int)(100/D);if(N5>NM)N5=NM;if(getenv("CONT"))N5=atoi(getenv("CONT"));NG=0;int gs[]={1,2,3,4,5,6,7,8,9,10,20,21,40,41,80,81,160,161,320,321,640,641,1000,1001};
 for(int i=0;i<24;i++)if(gs[i]<=N5)G[NG++]=gs[i];if(G[NG-1]!=N5&&!beside){G[NG++]=N5-1;G[NG++]=N5;}
 double Hs[64]={0},Cs[64]={0};hk=malloc(8L*HS);hw=malloc(8L*HS);pieces=0;
 for(int l=0;l<lines;l++){memset(hk,0,8L*HS);memset(hw,0,8L*HS);L0=fresh();if(beside)K=0;H*a=calloc(1,sizeof(H)),*b=calloc(1,sizeof(H));double x0=-.999999;hist(x0,a);
  for(int i=1;i<=2000;i++){double x1=-.999999+i*(1.999998/2000);hist(x1,b);rec(x0,a,x1,b);H*t=a;a=b;b=t;x0=x1;}
  for(long q=0;q<HS;q++)if(hk[q]){int g=(hk[q]>>1)&63;double p=hw[q]/1.999998;Hs[g]-=p*log2(p)/lines;Cs[g]+=1./lines;}free(a);free(b);K=k;}
 printf("P5 K %d %s, %d lines, %ld pieces\n",k,beside?"record kept beside the ordinary table":"going on from the kept place",lines,pieces);
 for(int g=0;g<NG;g++){printf("  n %d records %.0f bits %.3f",G[g],Cs[g],Hs[g]);if(g&&G[g]-G[g-1]==1)printf("  this contact %.5f, records times %.4f",Hs[g]-Hs[g-1],Cs[g]/Cs[g-1]);printf("\n");}}
#endif
int main(int n,char**v){char m=v[1][0];int k=atoi(v[2]);int M=n>3?atoi(v[3]):400;S=2026+k;setup(k);E e;
 if(m=='3'){double D=Dk(k?k:2);int n1=(int)(1/D+.5);
#ifdef QUAD
  double g=0;int c=0;for(int i=0;i<M;i++){B a=fresh(),b=a;R d=1e-12Q;R nx=a.nx-d*a.uy,ny=a.ny+d*a.ux,r=SQ(nx*nx+ny*ny);b.nx=nx/r;b.ny=ny/r;
   R g0=(b.nx-a.nx)*a.uy-(b.ny-a.ny)*a.ux;if(g0<0)g0=-g0;int ok=1;for(int t=0;t<n1;t++){E f;step(&a,&e);step(&b,&f);if(e.ball!=f.ball||(k&&e.place!=f.place)){ok=0;break;}}
   if(!ok)continue;R g1=(b.nx-a.nx)*a.uy-(b.ny-a.ny)*a.ux;if(g1<0)g1=-g1;g+=LG(g1/g0)/n1;c++;}
  printf("P3 pairs K %d contacts %d pairs %d gap's log a contact %.4f (D %.4f)\n",k,n1,c,g/c,D);
#else
  double g=0,g1=0;for(int i=0;i<M;i++){B b=fresh();for(int t=0;t<n1;t++){step(&b,&e);g+=e.lg;if(!t)g1+=e.lg;}}
  printf("P3 K %d first %d contacts: %.4f a contact, first alone %.4f, D %.4f, ratio %.3f\n",k,n1,g/M/n1,g1/M,D,-g/M/n1/D);
#endif
 }
#ifndef QUAD
 if(m=='4'){double D=Dk(k?k:2);long T=(long)(100/D);int hit=0,home=0;long ps=0;int pmax=0;double lgs=0,as=0;long an=0;long tt=0;
  for(int i=0;i<M;i++){B b=fresh();long when=-1;int per=0;B z=b;
   for(long t=0;t<T;t++)step(&b,&e);
   z=b;double l=0,a=0;for(int q=1;q<=20000;q++){step(&b,&e);l+=e.lg;a+=e.a;int same=k?(b.k==z.k):(fabs(b.ux-z.ux)+fabs(b.uy-z.uy)<1e-7);if(same&&fabs(b.nx-z.nx)+fabs(b.ny-z.ny)<1e-7){per=q;break;}}
   if(per){hit++;if(b.ci==z.ci&&b.cj==z.cj)home++;ps+=per;if(per>pmax)pmax=per;lgs+=l/per;as+=a/per;}(void)when;(void)tt;(void)an;}
  printf("P4 K %d after %ld contacts: %d of %d on a closed path, %d of them back in place; period mean %.1f most %d; closing a contact there %.4f; mean a over 2/3 there %.4f\n",k,T,hit,M,home,hit?(double)ps/hit:0,pmax,hit?lgs/hit:0,hit?as/hit*1.5:0);}
 if(m=='o'){ // those not on a closed path: how they go on much later (looked at after P4 missed)
  int left=0,late=0,neut=0;double top=0;for(int i=0;i<M;i++){B b=fresh();B z;int per=0;for(long T=20000;T<=640000&&!per;T*=2){for(long t=0;t<T;t++)step(&b,&e);z=b;for(long q=1;q<=T&&!per;q++){step(&b,&e);if(b.k==z.k&&fabs(b.nx-z.nx)+fabs(b.ny-z.ny)<1e-7)per=q;}}
   if(per){double l=0;for(int q=0;q<per;q++){step(&b,&e);l+=e.lg;}if(per>20000)late++;if(fabs(l)<1e-6)neut++;}
   else{left++;double l=0;for(long t=0;t<200000;t++){step(&b,&e);l+=e.lg;}l/=200000;if(fabs(l)>top)top=fabs(l);}}
  printf("later K %d: of %d, never closed %d (largest closing a contact among them %.6f), closed only with a round over 20000 %d, closed with no closing left %d\n",k,M,left,top,late,neut);}
 if(m=='a'){ // the mean share and closing as time goes on
  for(long T0=1,T1=10;T1<=100000;T0=T1,T1*=10){S=99+k;double a=0,l=0;long c=0;int MM=T1>10000?M/10:M;for(int i=0;i<MM;i++){B b=fresh();for(long t=0;t<T1;t++){step(&b,&e);if(t>=T0-1){a+=e.a;l+=e.lg;c++;}}}
   printf("share K %d contacts %ld to %ld: mean a over 2/3 %.4f, closing %.4f\n",k,T0,T1,a/c*1.5,l/c);}}
 if(m=='5'){RK=k;p5(k,n>4,M);}
 if(m=='2'){double t=0,q=0;for(int i=0;i<M;i++){B a=fresh(),b=a;int c=0;for(;;c++){K=0;step(&a,&e);K=k;step(&b,&e);double di=a.ci-b.ci,dj=a.cj-b.cj,h=sqrt(3)/2,dx=SP*(di+dj/2)+a.nx-b.nx,dy=SP*h*dj+a.ny-b.ny;if(dx*dx+dy*dy>.25)break;}c++;t+=c;q+=c*(double)c;}
  printf("P2 K %d parted at contact %.3f (+- %.3f)\n",k,t/M,sqrt((q/M-t/M*t/M)/M));}
 if(m=='l'){double g=0;long c=0;for(int i=0;i<M;i++){B b=fresh();double kap=1/1e300;for(int t=0;t<200;t++){step(&b,&e);double f=1+e.tau*kap;if(t>=20){g+=log(f);c++;}kap=kap/f+2/e.cosin;}}
  printf("P2 ordinary growth a contact %.4f, ln2 over it %.4f\n",g/c,M_LN2/(g/c));}
#endif
 return 0;}
