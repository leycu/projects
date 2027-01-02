// D3Q19 version of lbm.c: planform mask extruded to depth H cells, with floor and ceiling walls.
// usage: lbm3 mask.bin nx ny W Re(signed) U steps Cs H -> K per period, flow / target
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef float F;
static const int c[19][3]={{0,0,0},{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1},{1,1,0},{-1,-1,0},{1,-1,0},{-1,1,0},{1,0,1},{-1,0,-1},{1,0,-1},{-1,0,1},{0,1,1},{0,-1,-1},{0,1,-1},{0,-1,1}};
int main(int ac,char**v){int nx=atoi(v[2]),ny=atoi(v[3]),H=atoi(v[9]);double W=atof(v[4]),Re=atof(v[5]),U=atof(v[6]);long T=atol(v[7]);double Cs=atof(v[8]);
 size_t n=(size_t)nx*ny;unsigned char*m=malloc(n);FILE*f=fopen(v[1],"rb");if(!f||fread(m,1,n,f)!=n)return 1;fclose(f);
 int nf=0;int*id=malloc(n*H*4);for(int z=0;z<H;z++)for(size_t i=0;i<n;i++)id[z*n+i]=m[i]?nf++:-1;
 int*nb=malloc((size_t)nf*76);F*a=malloc((size_t)nf*76),*b=malloc((size_t)nf*76);F w[19];
 for(int q=0;q<19;q++)w[q]=q==0?1/3.f:q<7?1/18.f:1/36.f;
#define OP(q) ((q)==0?0:((q)&1)?(q)+1:(q)-1)
 for(int z=0;z<H;z++)for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){int k=id[z*n+y*nx+x];if(k<0)continue;for(int q=0;q<19;q++){int X=(x-c[q][0]+nx)%nx,Y=y-c[q][1],Z=z-c[q][2];int s=(Y<0||Y>=ny||Z<0||Z>=H)?-1:id[Z*n+Y*nx+X];nb[k*19+q]=s<0?k*19+OP(q):s*19+q;}}
 double nu=U*W/fabs(Re),sg=Re>0?1:-1,target=sg*U*W*H*nx,g=0,I=0,sum=0,s2=0,ux=0;long cnt=0;F t0=3*nu+.5;
 for(int k=0;k<nf;k++)for(int q=0;q<19;q++)a[k*19+q]=q==7||q==17?1e-3*((k*7919L)%13-6)/60:0;
 double kp=2.0/300,ki=kp/3000;
 for(long t=0;t<T;t++){double er=(target*fmin(1,t/3000.)-ux)/nf;I+=ki*er;g=kp*er+I;double tot=0;F gg=g;
  for(int k=0;k<nf;k++){F h[19],e[19];int*p=nb+k*19;for(int q=0;q<19;q++)h[q]=a[p[q]];F r=0;for(int q=0;q<19;q++)r+=h[q];
   F ua=h[1]-h[2]+h[7]-h[8]+h[9]-h[10]+h[11]-h[12]+h[13]-h[14]+.5f*gg,ub=h[3]-h[4]+h[7]-h[8]-h[9]+h[10]+h[15]-h[16]+h[17]-h[18],uc=h[5]-h[6]+h[11]-h[12]-h[13]+h[14]+h[15]-h[16]-h[17]+h[18];tot+=ua;
   F uu=1.5f*(ua*ua+ub*ub+uc*uc);F P[6]={0};
   for(int q=0;q<19;q++){F cu=3*(c[q][0]*ua+c[q][1]*ub+c[q][2]*uc);e[q]=w[q]*(r+cu+.5f*cu*cu-uu);F d=h[q]-e[q];P[0]+=c[q][0]*c[q][0]*d;P[1]+=c[q][1]*c[q][1]*d;P[2]+=c[q][2]*c[q][2]*d;P[3]+=c[q][0]*c[q][1]*d;P[4]+=c[q][0]*c[q][2]*d;P[5]+=c[q][1]*c[q][2]*d;}
   F S=sqrtf(P[0]*P[0]+P[1]*P[1]+P[2]*P[2]+2*(P[3]*P[3]+P[4]*P[4]+P[5]*P[5])),tau=.5f*(t0+sqrtf(t0*t0+18*1.41421356f*(F)(Cs*Cs)*S));
   F wp=1/tau,wm=1/(.25f/(tau-.5f)+.5f);F*o=b+k*19;o[0]=h[0]-wp*(h[0]-e[0]);
   for(int q=1;q<19;q+=2){F A=wp*.5f*(h[q]+h[q+1]-e[q]-e[q+1]),B=wm*.5f*(h[q]-h[q+1]-e[q]+e[q+1]),G=(1-.5f*wm)*w[q]*3*c[q][0]*gg;o[q]=h[q]-A-B+G;o[q+1]=h[q+1]-A+B-G;}}
  F*s=a;a=b;b=s;ux=tot;if(t>=T/2){sum+=g;s2+=tot/target;cnt++;}if(!(fabs(tot)<1e9)){puts("nan nan");return 0;}}
 printf("%.9g %.5f\n",sum/cnt*sg*nx/(.5*U*U),s2/cnt);}
