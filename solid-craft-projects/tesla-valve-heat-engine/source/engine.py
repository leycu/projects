"""Lumped model: 1 L vessel whose air is shuttled between a hot and a cold end, breathing through
ports to the room. Compares ways of turning the breathing into turbine power.
Every port: dp = 1/2 rho K (Q/A)^2. Pneumatic power = time-mean of dp*Q at the turbine."""
import numpy as np
from numba import njit
from scipy.optimize import minimize
R=287.;p0=101325.;rho=1.18
@njit
def run(mode,Av,At,Ke,Kh,Th,Tc,f,V,swing,ncyc=6,n=6000):
    kt=1/At**2; P=p0; dt=1/f/n; E=0.;Qnet=0.;Qgross=0.;pmx=0.;x=.5-swing/2
    S=V*(x/Th+(1-x)/Tc)/R; m=P*S
    if mode==1: Kh=1e9
    for i in range(ncyc*n):
        x=.5-swing/2*np.cos(2*np.pi*f*(i+1)*dt); S=V*(x/Th+(1-x)/Tc)/R; P=m/S; d=P-p0; s=1. if d>0 else -1.; a=2*abs(d)/rho
        if mode==2: Qt=np.sqrt(a/kt); Qi=0.                       # bidirectional turbine, no valves
        else:
            Qt=np.sqrt(a/((Ke if d>0 else Kh)/Av**2+kt)); Qi=np.sqrt(a*Av**2/(Kh if d>0 else Ke))
        m-=s*rho*(Qt+Qi)*dt
        if i>=(ncyc-2)*n:
            if d>0 or mode==2: E+=.5*rho*kt*Qt**3*dt
            Qnet+=s*Qt*dt; Qgross+=Qt*dt; pmx=max(pmx,abs(d))
    T=2/f; return E/T,Qnet/T,Qgross/T,pmx
def best(mode,Ke=1,Kh=1,Th=400.,Tc=300.,f=2.,V=1e-3,swing=.7):
    g=lambda z:-run(mode,np.exp(z[0]),np.exp(z[1]),Ke,Kh,Th,Tc,f,V,swing)[0]
    r=min((minimize(g,np.log([a,b]),method='Nelder-Mead',options=dict(xatol=.02,fatol=1e-6)) for a in(1e-5,1e-4) for b in(3e-6,3e-5)),key=lambda r:r.fun)
    Av,At=np.exp(r.x); return (Av*1e6,At*1e6)+run(mode,Av,At,Ke,Kh,Th,Tc,f,V,swing)
if __name__=='__main__':
    print('gas 400/300 K, 2 Hz, 1 L, each design at its own best port sizes')
    print(f"{'rectifier':34}{'A valve':>8}{'A turb':>8} mm2 {'pneum mW':>9}{'net L/s':>8}{'gross':>7}{'peak Pa':>9}")
    c=[('flap valves',1,2,1)]+[(f'Tesla, ratio {d}, easy K={k}',0,k,k*d) for k in(4,) for d in(2,2.5,3,5,8)]+[('no valves, two-way turbine',2,1,1)]
    for n,mo,ke,kh in c:
        r=best(mo,ke,kh); print(f'{n:34}{r[0]:8.1f}{r[1]:8.1f}     {r[2]*1e3:9.1f}{r[3]*1e3:8.3f}{r[4]*1e3:7.3f}{r[5]:9.0f}' if mo<2 else f'{n:34}{"-":>8}{r[1]:8.1f}     {r[2]*1e3:9.1f}{r[3]*1e3:8.3f}{r[4]*1e3:7.3f}{r[5]:9.0f}')
    for f in(.5,1,4): print('two-way turbine',f,'Hz',round(best(2,f=f)[2]*1e3),'mW; flap',round(best(1,2,1,f=f)[2]*1e3),'mW; Tesla ratio 3',round(best(0,4,12,f=f)[2]*1e3))
    m=p0*1e-3/R/350; print('heat to gas without regenerator, W at 2 Hz:',round(2*.7*m*1005*100))
