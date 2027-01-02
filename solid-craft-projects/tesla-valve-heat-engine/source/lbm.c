// D2Q9 TRT lattice-Boltzmann + Smagorinsky, periodic in x, half-way bounce-back walls.
// A PI-controlled body force (= mean pressure gradient) holds the flow rate at the target.
// usage: lbm mask.bin nx ny W Re(signed) U steps Cs [osc_period] -> mean force over the last half
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float F;
static const int cx[9]={0,1,-1,0,0,1,-1,1,-1},cy[9]={0,0,0,1,-1,1,-1,-1,1},op[9]={0,2,1,4,3,6,5,8,7};
static const F w[9]={4/9.f,1/9.f,1/9.f,1/9.f,1/9.f,1/36.f,1/36.f,1/36.f,1/36.f};
int main(int c,char**v){int nx=atoi(v[2]),ny=atoi(v[3]);double W=atof(v[4]),Re=atof(v[5]),U=atof(v[6]);long T=atol(v[7]);double Cs=atof(v[8]);
 size_t n=(size_t)nx*ny;unsigned char*m=malloc(n);FILE*f=fopen(v[1],"rb");if(!f||fread(m,1,n,f)!=n)return 1;fclose(f);
 int nf=0;int*id=malloc(n*4);for(size_t i=0;i<n;i++)id[i]=m[i]?nf++:-1;
 int*nb=malloc((size_t)nf*9*4);F*a=malloc((size_t)nf*36),*b=malloc((size_t)nf*36);
 for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){int k=id[y*nx+x];if(k<0)continue;for(int q=0;q<9;q++){int X=(x-cx[q]+nx)%nx,Y=y-cy[q];int s=(Y<0||Y>=ny)?-1:id[Y*nx+X];nb[k*9+q]=s<0?k*9+op[q]:s*9+q;}}
 double nu=U*W/fabs(Re),sg=Re>0?1:-1;double target=sg*U*W*nx; // total x-momentum = Q*Lx
 F r0=1e-3;for(int k=0;k<nf;k++){for(int q=0;q<9;q++)a[k*9+q]=0;a[k*9+5]=r0*((k*7919)%13-6)/60;}
 double g=0,I=0,sum=0,s2=0;long cnt=0;F tau0=3*nu+.5;double ux_tot=0;double tt=nx/U;
 double kp=2.0/300,ki=kp/3000;double umax=0;
 for(long t=0;t<T;t++){double e=(target*fmin(1,t/3000.)-ux_tot)/nf;I+=ki*e;g=kp*e+I;double tot=0;F gg=g;
  for(int k=0;k<nf;k++){F h[9];int*p=nb+k*9;for(int q=0;q<9;q++)h[q]=a[p[q]];
   F r=0;for(int q=0;q<9;q++)r+=h[q];F u=h[1]-h[2]+h[5]-h[6]+h[7]-h[8]+.5f*gg,z=h[3]-h[4]+h[5]-h[6]-h[7]+h[8];tot+=u;
   F uu=1.5f*(u*u+z*z),e[9];for(int q=0;q<9;q++){F cu=3*(cx[q]*u+cy[q]*z);e[q]=w[q]*(r+cu+.5f*cu*cu-uu);}
   F pxx=0,pyy=0,pxy=0;for(int q=1;q<9;q++){F d=h[q]-e[q];pxx+=cx[q]*cx[q]*d;pyy+=cy[q]*cy[q]*d;pxy+=cx[q]*cy[q]*d;}
   F S=sqrtf(pxx*pxx+pyy*pyy+2*pxy*pxy);F tau=.5f*(tau0+sqrtf(tau0*tau0+18*1.41421356f*(F)(Cs*Cs)*S));
   F wp=1/tau,wm=1/(.25f/(tau-.5f)+.5f);F*o=b+k*9;o[0]=h[0]-wp*(h[0]-e[0]);
   for(int q=1;q<9;q+=2){F hp=.5f*(h[q]+h[q+1]),hm=.5f*(h[q]-h[q+1]),ep=.5f*(e[q]+e[q+1]),em=.5f*(e[q]-e[q+1]);
    F A=wp*(hp-ep),B=wm*(hm-em),G=(1-.5f*wm)*w[q]*3*cx[q]*gg;o[q]=h[q]-A-B+G;o[q+1]=h[q+1]-A+B-G;}
   if(t==T-1){if(c>9){static FILE*o2=0;if(!o2)o2=fopen(v[9],"wb");F z2[2]={u,z};fwrite(z2,4,2,o2);}}
  }
  F*s=a;a=b;b=s;ux_tot=tot;if(t>=T/2){sum+=g;s2+=tot/target;cnt++;}
  if(!(fabs(tot)<1e9)){puts("nan nan");return 0;}}
 printf("%.9g %.5f\n",sum/cnt*sg*nx/(.5*U*U),s2/cnt); // K per period (referred to channel mean velocity), flow / target
}
