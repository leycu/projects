"""Buildable versions: copper-mesh heat exchangers on both faces, a plug of 2 cm or more; then a 4-stage loop.
usage: real_study.py tube|loop"""
import sys,numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
from ta import *
import tube_study as ts
Tc=285.; HX=(.005,.0006,.7)                       # exchanger length, pore radius, open fraction
def rtube(Th,L,R,xs,Ls,r,por,hx=HX):
    A=np.pi*R*R; hl,hr,hp=hx
    def F(w):
        M=seg(Tc,Tc,L-xs-Ls-2*hl,A,R,w)@seg(Tc,Tc,hl,A*hp,hr,w)@seg(Th,Tc,Ls,A*por,r,w)@seg(Th,Th,hl,A*hp,hr,w)@seg(Th,Th,xs,A,R,w)
        p,U=M[:,0]; rho,_,c=props(Tc); k=w/c; return p-rho*c/A*(.25*(k*R)**2+.6j*k*R)*U
    return solve(F,2*np.pi*343/4/(L+.6*R)*(1+.1*(Th/Tc-1)*min(1,(xs+Ls)/L*2))+0j)
def ot(a):
    L,R,r,por,Ls=a; g=lambda x:min(onset(lambda Th:rtube(Th,L,R,x*L,Ls,r,por),Tc,900.),2000.)
    xs=np.arange(.08,.5,.04); v=[g(x) for x in xs]; i=int(np.argmin(v)); return a,xs[i]*L,v[i]
def stage(Th,w,La,Ltb,Lr,rr,a,R):                  # R pipe radius, a = core area / pipe area, rr regenerator pore radius
    A=np.pi*R*R; hl,hr,hp=.008,.0005,.6
    return seg(Th,Tc,Ltb,A*a,R*a**.5,w)@seg(Th,Th,hl,A*a*hp,hr,w)@seg(Tc,Th,Lr,A*a*.75,rr,w)@seg(Tc,Tc,hl,A*a*hp,hr,w)@seg(Tc,Tc,La,A,R,w)
def loop(Th,N,*g):
    lam=np.exp(-2j*np.pi/N); Ltot=g[0]+g[1]+g[2]+.016
    return solve(lambda w:(lambda M:np.linalg.det(M-lam*np.eye(2)))(stage(Th,w,*g)),2*np.pi*343/N/Ltot*.8+0j)
def ol(a):
    N,La,R=a; best=(9e9,)
    def cost(v):
        Ltb,Lr,rr,ar=v[0]/10,v[1]/100,v[2]/1e4,v[3]
        if not(.05<Ltb<.3 and .008<Lr<.05 and .8e-4<rr<8e-4 and 1<=ar<12): return 2000.
        return min(onset(lambda Th:loop(Th,N,La,Ltb,Lr,rr,ar,R),Tc,700.),2000.)
    for s in((1,1.5,2,4),(1,1.5,3,2.5),(1,2,1.5,7)):
        m=minimize(cost,s,method='Nelder-Mead',options=dict(xatol=.02,fatol=1,maxfev=90)); best=min(best,(m.fun,*m.x))
    return a,best
if __name__=='__main__':
    with Pool(4) as P:
        if sys.argv[1]=='tube':
            J=[(L,R,r,p,Ls) for L,R in((.3,.0125),(.6,.02),(1.,.025),(1.5,.0375),(2.,.05)) for r,p in((.0004,.95),(.00055,.75),(.0008,.95)) for Ls in(.02,.03)]
            print('tube cm, bore mm, channel mm, open, plug cm -> hot exchanger from closed end cm, onset difference K, Hz')
            for (L,R,r,p,Ls),x,T in P.imap(ot,J): print(f'{L*100:.0f} {R*2e3:.0f} {r*2e3:.1f} {p} {Ls*100:.0f} -> {x*100:.0f} cm, {T-Tc:.0f} K' + (f', {rtube(T,L,R,x,Ls,r,p).real/6.283:.0f} Hz' if T<890 else ' none'),flush=True)
        else:
            J=[(N,La,R) for N in(3,4) for La,R in((.5,.02),(1.,.02),(1.,.035),(2.,.035))]
            print('stages, pipe per stage m, pipe bore mm -> onset K, buffer cm, regenerator cm, pore mm, core/pipe area, Hz')
            for (N,La,R),b in P.imap(ol,J):
                g=(La,b[1]/10,b[2]/100,b[3]/1e4,b[4],R); print(f'{N} {La} {R*2e3:.0f} -> {b[0]-Tc:.0f} K, {b[1]*10:.0f}, {b[2]:.1f}, {b[3]/5:.2f}, {b[4]:.1f}, {loop(b[0],N,*g).real/6.283:.0f} Hz',flush=True)
