"""The recommended tube: 1 m x 50 mm, and a bigger sister. Power, heat, tolerance, turbine match."""
import sys,numpy as np
from ta import *
from real_study import rtube,Tc,HX
import tube_study as ts
def field(Th,L,R,xs,Ls,r,por):
    """per (Pa at closed end)^2: net sound W available to a load, heat W carried by sound; also conduction W, mouth speed per Pa, pressure at cold face"""
    w=rtube(Th,L,R,xs,Ls,r,por); wr=w.real; A=np.pi*R*R; hl,hr,hp=HX; y=np.array([1,0],complex); E=0
    for T0,T1,l,a,rr,n,k in((Th,Th,xs,A,R,40,0),(Th,Th,hl,A*hp,hr,5,0),(Th,Tc,Ls,A*por,r,20,1),(Tc,Tc,hl,A*hp,hr,5,0),(Tc,Tc,L-xs-Ls-2*hl,A,R,100,0)):
        for i in range(n):
            Ta,Tb=T0+(T1-T0)*i/n,T0+(T1-T0)*(i+1)/n; y=seg(Ta,Tb,l/n,a,rr,w,1)@y; T=(Ta+Tb)/2; rho,nu,c=props(T); p,U=y
            E+=(abs(p)**2/(4*rho*c*c)+rho*abs(U/a)**2/4)*a*l/n
            if k and i==1:                                   # near the hot face: heat taken from the hot source
                fn,fk=f(rr,nu,wr),f(rr,nu/PR,wr); cf=np.conj(fn); g=(Tc-Th)/Ls
                H=.5*(p*np.conj(U)*(1-(fk-cf)/((1+PR)*(1-cf)))).real+rho*CP*abs(U)**2/(2*a*wr*(1-PR**2)*abs(1-fn)**2)*(fk+PR*cf).imag*g
                Q=(a*.028+A*(1-por)*ts.KS)*(-g)
    return -2*w.imag*E,H,Q,abs(y[1]/A),wr
if __name__=='__main__':
    for name,d in(('1 m x 50 mm',(1.,.025,.28,.03,.00055,.75)),('1.5 m x 75 mm',(1.5,.0375,.40,.03,.00055,.75))):
        on=lambda d,**k:onset(lambda Th:rtube(Th,*d,**k),Tc,900.)-Tc
        print(name,'onset',round(on(d)),'K'); L,R,x,l,r,po=d
        print('  tolerance: plug +-5 cm',[round(on((L,R,x+e,l,r,po))) for e in(-.05,.05)],' channels 0.9/1.3 mm',[round(on((L,R,x,l,q,po))) for q in(.00045,.00065)],' plug 2/4/5 cm',[round(on((L,R,x,q,r,po))) for q in(.02,.04,.05)],' exchangers 10 mm long or 0.8 mm gaps',[round(on(d,hx=h)) for h in((.01,.0006,.7),(.005,.0004,.7))])
        for dT in(70,90,150):
            g,H,Q,u,wr=field(Tc+dT,*d)
            print(f'  {dT} K, {wr/6.283:.0f} Hz:',' ; '.join(f'{100*D:.0f}% swing ({D*PM:.0f} Pa): sound {g*(D*PM)**2:.2f} W from {H*(D*PM)**2+Q:.0f} W heat, mouth air +-{1e3*u*D*PM/wr:.0f} mm' for D in(.01,.02,.03)))
    sys.path.insert(0,'../../two-way-air-turbine/source'); import turbine as t
    ph=np.linspace(0,np.pi,400)
    for p in(1000,2000,3000):
        c=np.sqrt(2*p*np.sin(ph)/1.18/t.Kp); print(f'printed turbine on +-{p} Pa: takes {np.mean(p*np.sin(ph)*c*t.A):.2f} W, air moves +-{1e3*c.max()/(2*np.pi*84):.0f} mm in the jet at 84 Hz, usable if it followed the slow-flow rules: {t.best(c,1.6e-4)[0]:.0f} / {t.best(c,3e-5)[0]:.0f} mW ordinary / low-drag')
