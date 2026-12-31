// PRW run 2: forty balls of width 1, a fifth of a table that joins round, no loss. Event to event.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <math.h>
#define N 40
static uint32_t S; static double rnd(void){S+=0x6D2B79F5u;uint32_t t=S;t=(t^(t>>15))*(t|1u);t^=t+(t^(t>>7))*(t|61u);return (t^(t>>14))/4294967296.0;}
static double L,x[N],y[N],u[N],v[N],tl[N],nt[N],now;static int np[N];static int K;static double ec[65],es[65],mc[65],ms[65];
static void tab(void){double c=0,s=1;for(int m=2*K;m>1;m/=2){double d=sqrt((1+c)/2);s/=2*d;c=d;}double C=1,Z=0;for(int j=0;j<=2*K;j++){if(j&1){mc[j/2]=C;ms[j/2]=Z;}else{ec[j/2]=C;es[j/2]=Z;}double t=C*c-Z*s;Z=C*s+Z*c;C=t;}}
static double meet(int i,int j){double dx=x[j]+u[j]*(now-tl[j])-x[i]-u[i]*(now-tl[i]),dy=y[j]+v[j]*(now-tl[j])-y[i]-v[i]*(now-tl[i]);dx-=L*rint(dx/L);dy-=L*rint(dy/L);
 double a=u[j]-u[i],b=v[j]-v[i],q=a*a+b*b,best=1e18;if(q<1e-300)return best;for(int p=-2;p<=2;p++)for(int r=-2;r<=2;r++){double X=dx+p*L,Y=dy+r*L,B=X*a+Y*b;if(B>=0)continue;double c=X*X+Y*Y-1,D=B*B-q*c;if(D<=0)continue;double t=(-B-sqrt(D))/q;if(t<0)t=0;if(t<best)best=t;}return now+best;}
static void look(int i){nt[i]=1e18;for(int j=0;j<N;j++)if(j!=i){double t=meet(i,j);if(t<nt[i]){nt[i]=t;np[i]=j;}}}
static void start(void){int m=0;now=0;while(m<N){double X=rnd()*L,Y=rnd()*L;int ok=1;for(int j=0;j<m;j++){double a=X-x[j],b=Y-y[j];a-=L*rint(a/L);b-=L*rint(b/L);if(a*a+b*b<1.02)ok=0;}if(ok){x[m]=X;y[m]=Y;m++;}}
 double a=0,b=0;for(int i=0;i<N;i++){double p,q,r;do{p=2*rnd()-1;q=2*rnd()-1;r=p*p+q*q;}while(r>1||r<.01);r=sqrt(r);u[i]=p/r;v[i]=q/r;a+=u[i]/N;b+=v[i]/N;tl[i]=0;}for(int i=0;i<N;i++){u[i]-=a;v[i]-=b;}for(int i=0;i<N;i++)look(i);}
static double kept,came,lg;static void hit(void){int i=0;for(int j=1;j<N;j++)if(nt[j]<nt[i])i=j;int j=np[i];now=nt[i];
 for(int q=0;q<2;q++){int k=q?j:i;x[k]+=u[k]*(now-tl[k]);y[k]+=v[k]*(now-tl[k]);x[k]-=L*floor(x[k]/L);y[k]-=L*floor(y[k]/L);tl[k]=now;}
 double X=x[j]-x[i],Y=y[j]-y[i];X-=L*rint(X/L);Y-=L*rint(Y/L);double r=sqrt(X*X+Y*Y);X/=r;Y/=r;double a=u[i]-u[j],b=v[i]-v[j],g=sqrt(a*a+b*b),wx=a/g,wy=b/g,c=wx*X+wy*Y,s=wx*Y-wy*X;came=c*c;double nx=X,ny=Y,C=c;lg=0;
 if(K){double as=fabs(s);int q=0;for(int k=1;k<K;k++)if(as*ec[k]-c*es[k]>=0)q=k;C=mc[q];double Z=s<0?-ms[q]:ms[q];nx=wx*C-wy*Z;ny=wx*Z+wy*C;}
 double d=g*C;u[i]-=d*nx;v[i]-=d*ny;u[j]+=d*nx;v[j]+=d*ny;kept=C*C;double out=-((u[i]-u[j])*X+(v[i]-v[j])*Y)/g;if(K)lg=log(fabs(out)/c);
 for(int k=0;k<N;k++)if(k==i||k==j||np[k]==i||np[k]==j)look(k);else for(int q=0;q<2;q++){int o=q?j:i;double t=meet(k,o);if(t<nt[k]){nt[k]=t;np[k]=o;}}}
static double four(void){double a=0,b=0;for(int i=0;i<N;i++){double q=u[i]*u[i]+v[i]*v[i];a+=q;b+=q*q;}return N*b/a/a;}
int main(int n,char**z){char m=z[1][0];K=atoi(z[2]);int M=atoi(z[3]);if(K)tab();L=sqrt(N*M_PI/4/.2);
 if(m=='a'){ // P6, P7
  double A=0,B=0,F=0,F2=0;long c=0;double lo=0,e0=0,e1=0;for(int r=0;r<M;r++){S=1000+r;start();e0=0;for(int i=0;i<N;i++)e0+=u[i]*u[i]+v[i]*v[i];double f=0;for(int t=0;t<2000;t++){hit();A+=kept;B+=came;lo+=lg;c++;}for(int t=0;t<2000;t++){hit();f+=four()/2000;}F+=f;F2+=f*f;e1=0;for(int i=0;i<N;i++)e1+=u[i]*u[i]+v[i]*v[i];}
  double mu=F/M,sd=sqrt(F2/M-mu*mu);printf("K %d tables %d: mean a kept over 2/3 %.4f, came in %.4f, closing %.4f; speeds' fourth moment %.4f, spread between tables %.4f; energy kept to %.1e\n",K,M,A/c*1.5,B/c*1.5,lo/c,mu,sd,fabs(e1/e0-1));}
 if(m=='s'){ // P6 looked at longer: from 500 to 2,500 contacts a ball
  double F=0,F2=0;for(int r=0;r<M;r++){S=9000+r;start();for(int t=0;t<10000;t++)hit();double f=0;for(int t=0;t<40000;t++){hit();f+=four()/40000;}F+=f;F2+=f*f;}F/=M;printf("later K %d tables %d fourth moment %.4f (+- %.4f); on paper for forty balls 1.9500\n",K,M,F,sqrt((F2/M-F*F)/(M-1)));}
 if(m=='l'){ // P8: 10,000 contacts a ball
  for(int r=0;r<M;r++){S=5000+r;start();double q=0;long c=0;printf("K %d table %d closing a contact:",K,r);for(long t=1;t<=200000;t++){hit();q+=lg;c++;if(t==2000||t==20000||t==100000||t==200000){printf(" to %ld %.4f",t/20,q/c);q=0;c=0;}}printf("; fourth moment at the end %.3f\n",four());}}
}
