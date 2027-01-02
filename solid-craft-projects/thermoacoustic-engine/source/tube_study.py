"""Best simple tube: where to put the stack, how long, how hot, how much sound power."""
import numpy as np,sys
from scipy.optimize import minimize
from multiprocessing import Pool
from ta import *
Tc=300.
def field(Th,L,R,xs,Ls,r,por,w):
    """p,U along the tube for unit pressure at the closed end; returns stored energy and heat carried through the stack middle"""
    A=np.pi*R*R; wr=w.real; E=0; y=np.array([1,0],complex); out=None
    for T0,T1,l,a,rr,n in((Th,Th,xs,A,R,30),(Th,Tc,Ls,A*por,r,20),(Tc,Tc,L-xs-Ls,A,R,80)):
        for i in range(n):
            Ta,Tb=T0+(T1-T0)*i/n,T0+(T1-T0)*(i+1)/n; y=seg(Ta,Tb,l/n,a,rr,w,1)@y; T=(Ta+Tb)/2; rho,nu,c=props(T)
            E+=(abs(y[0])**2/(4*rho*c*c)+rho*abs(y[1]/a)**2/4)*a*l/n
            if T0!=T1 and i==n//2-1:
                fn,fk=f(rr,nu,wr),f(rr,nu/PR,wr); p,U=y; cf=np.conj(fn); g=(Tc-Th)/Ls
                H=.5*(p*np.conj(U)*(1-(fk-cf)/((1+PR)*(1-cf)))).real+rho*CP*abs(U)**2/(2*a*wr*(1-PR**2)*abs(1-fn)**2)*(fk+PR*cf).imag*g
                out=H,(a*.035+A*(1-por)*KS)*(-g)
    return E,out[0],out[1],abs(y[1]/A)
KS=1.5                                   # cordierite honeycomb; steel wool is similar or lower in bulk
def opt(a):
    L,R,r,por=a; best=(9e9,)
    def cost(v):
        xs,Ls=v[0]*L,v[1]*L
        if not(.03<v[0]<.6 and .03<v[1]<.3): return 2000.
        t=onset(lambda Th:tube(Th,Tc,L,R,xs,Ls,r,por),Tc); return min(t,2000.)
    for s in((.15,.06),(.25,.1),(.35,.15)):
        m=minimize(cost,s,method='Nelder-Mead',options=dict(xatol=.01,fatol=2,maxfev=45)); best=min(best,(m.fun,*m.x))
    return a,best
if __name__=='__main__':
    jobs=[(L,R,r,p) for L,R in((.18,.011),(.3,.0125),(.6,.02),(1.,.025)) for r,p in((.0003,.75),(.00055,.75),(.0004,.95),(.0008,.95))]
    with Pool(4) as P: res=P.map(opt,jobs,1)
    print('tube cm | bore mm | channel width mm | open % | hot face from closed end cm | plug cm | onset difference K | Hz | at onset+100 K: sound W at 2% , heat W (sound+conduction), air stroke at mouth mm')
    for (L,R,r,por),(T,x,l) in res:
        if T>1190: print(L*100,R*2e3,r*2e3,por,'none found'); continue
        x,l=x*L,l*L; w=tube(T+100,Tc,L,R,x,l,r,por); E,H,Q,u=field(T+100,L,R,x,l,r,por,w); s=(.02*PM)**2
        print(f'{L*100:.0f} | {R*2e3:.0f} | {r*2e3:.1f} | {por*100:.0f} | {x*100:.1f} | {l*100:.1f} | {T-Tc:.0f} | {w.real/6.283:.0f} | {-2*w.imag*E*s:.2f}, {H*s:.0f}+{Q:.0f}, {2e3*u*.02*PM/w.real:.1f}')
