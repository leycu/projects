// 2D lattice-Boltzmann with a turning rotor (bounce-back on moving walls).
// usage: rotor file nx ny nmask u_throat nu tip_speed R_tip(cells) cx cy throat_cells port_cells steps n_blades [snapshot]
// file: passage mask, then nmask rotor masks covering one blade pitch; pitch_cells given by tip path/nmask
// prints mean torque/(rho U^2 h R) and pressure drop/(1/2 rho U^2)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef float F;
static const int cx[9]={0,1,-1,0,0,1,-1,1,-1},cy[9]={0,0,0,1,-1,1,-1,-1,1},op[9]={0,2,1,4,3,6,5,8,7};
static const F w[9]={4/9.f,1/9.f,1/9.f,1/9.f,1/9.f,1/36.f,1/36.f,1/36.f,1/36.f};
static void eq(F*e,F r,F u,F v){F uu=1.5f*(u*u+v*v);for(int q=0;q<9;q++){F c=3*(cx[q]*u+cy[q]*v);e[q]=w[q]*(r+c+.5f*c*c-uu);}}
int main(int ac,char**v){int nx=atoi(v[2]),ny=atoi(v[3]),M=atoi(v[4]);double U=atof(v[5]),nu=atof(v[6]),tip=atof(v[7]),R=atof(v[8]),X0=atof(v[9]),Y0=atof(v[10]),h=atof(v[11]),port=atof(v[12]);long T=atol(v[13]);int NB=atoi(v[14]);
 size_t n=(size_t)nx*ny;unsigned char*pas=malloc(n),*rot=malloc(n*M);FILE*f=fopen(v[1],"rb");if(fread(pas,1,n,f)!=n||fread(rot,1,n*M,f)!=n*M)return 1;
 F*a=calloc(n*9,4),*b=calloc(n*9,4);double om=tip/R,pitch=2*M_PI/NB,ang=0;int cur=0;unsigned char*rm=rot;double tq=0,dp=0;long cnt=0;F t0=3*nu+.5,Uin=U*h/port;
 for(long t=0;t<T;t++){F ramp=fmin(1,t/4000.);ang+=om*ramp;int k=(int)floor(fmod(ang,pitch)/pitch*M);if(k>=M)k=M-1;
  if(k!=cur){unsigned char*nw=rot+n*k;for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){size_t i=y*(size_t)nx+x;if(rm[i]&&!nw[i]){eq(a+i*9,0,-om*ramp*(y-Y0),om*ramp*(x-X0));}}cur=k;rm=nw;}
  double tt=0,pin=0;int np=0;
  for(int y=0;y<ny;y++)for(int x=0;x<nx;x++){size_t i=y*(size_t)nx+x;if(!pas[i]||rm[i])continue;F g[9];
   for(int q=0;q<9;q++){int X=x-cx[q],Y=y-cy[q];
    if(X<0||X>=nx){g[q]=a[i*9+q];continue;}
    size_t s=Y*(size_t)nx+X;if(!pas[s])g[q]=a[i*9+op[q]];
    else if(rm[s]){F ux=-om*ramp*(y-.5*cy[q]-Y0),uy=om*ramp*(x-.5*cx[q]-X0),z=6*w[q]*(cx[q]*ux+cy[q]*uy);g[q]=a[i*9+op[q]]+z;
      F mom=2*a[i*9+op[q]]+z;/* force on wall along -c_q */ tt+=-mom*((x-.5*cx[q]-X0)*cy[q]-(y-.5*cy[q]-Y0)*cx[q]);}
    else g[q]=a[s*9+q];}
   F r=0;for(int q=0;q<9;q++)r+=g[q];F u=g[1]-g[2]+g[5]-g[6]+g[7]-g[8],z=g[3]-g[4]+g[5]-g[6]-g[7]+g[8],e[9];
   F nloc=0;if(x==0){u=Uin*ramp;z=0;pin+=r/3;np++;eq(b+i*9,r,u,z);continue;}if(x==nx-1){eq(b+i*9,0,u,z);continue;}
   if(x>nx-40)nloc=.1f*(x-nx+40)/40;
   eq(e,r,u,z);F pxx=0,pyy=0,pxy=0;for(int q=1;q<9;q++){F d=g[q]-e[q];pxx+=cx[q]*cx[q]*d;pyy+=cy[q]*cy[q]*d;pxy+=cx[q]*cy[q]*d;}
   F S=sqrtf(pxx*pxx+pyy*pyy+2*pxy*pxy),tau=.5f*(t0+sqrtf(t0*t0+18*1.41421356f*.0225f*S))+nloc,wp=1/tau,wm=1/(.25f/(tau-.5f)+.5f);
   b[i*9]=g[0]-wp*(g[0]-e[0]);for(int q=1;q<9;q+=2){F A=wp*.5f*(g[q]+g[q+1]-e[q]-e[q+1]),B=wm*.5f*(g[q]-g[q+1]-e[q]+e[q+1]);b[i*9+q]=g[q]-A-B;b[i*9+q+1]=g[q+1]-A+B;}
  }
  F*s=a;a=b;b=s;if(t>T*.4){tq+=tt;dp+=pin/np;cnt++;}if(!(fabs(pin)<1e6)){puts("nan");return 0;}}
 printf("%.4f %.3f\n",tq/cnt/(U*U*h*R),dp/cnt/(.5*U*U));
 if(ac>15){F*o=malloc(n*8);for(size_t i=0;i<n;i++){F*g=a+i*9;int s=pas[i]&&!rm[i];o[2*i]=s?g[1]-g[2]+g[5]-g[6]+g[7]-g[8]:0;o[2*i+1]=s?g[3]-g[4]+g[5]-g[6]-g[7]+g[8]:0;}f=fopen(v[15],"wb");fwrite(o,8,n,f);fwrite(rm,1,n,f);fclose(f);}
}
