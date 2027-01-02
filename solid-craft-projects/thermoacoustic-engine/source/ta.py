"""Linear thermoacoustics (Rott's equations) in air at 1 atm, SI units, time factor exp(i w t).
State along the tube = (pressure p, volume flow U). Growth of the oscillation = -Im(w): onset is where it is zero."""
import numpy as np
from scipy.special import jve
from scipy.optimize import root,brentq
PM=101325.;G=1.4;RG=287.;CP=1005.;PR=.71
def props(T): mu=1.81e-5*(T/293.)**.7; rho=PM/RG/T; return rho,mu/rho,np.sqrt(G*RG*T)
def f(r,nu,w):                                   # round pore of radius r
    z=np.sqrt(-1j*w/nu+0j)*r; z=np.where(z.imag>0,-z,z); return 2*jve(1,z)/(z*jve(0,z))
def rhs(y,T,dT,A,r,w):
    rho,nu,_=props(T); fn=f(r,nu,w); fk=f(r,nu/PR,w); p,U=y
    return np.array([-1j*w*rho/A/(1-fn)*U, -1j*w*A/(G*PM)*(1+(G-1)*fk)*p+(fk-fn)/((1-fn)*(1-PR))*dT/T*U])
def seg(T0,T1,L,A,r,w,n=None):
    """transfer matrix of a piece of length L whose temperature runs T0 -> T1"""
    M=np.eye(2,dtype=complex)
    if T0==T1:
        rho,nu,_=props(T0); fn=f(r,nu,w);fk=f(r,nu/PR,w); a=-1j*w*rho/A/(1-fn); b=-1j*w*A/(G*PM)*(1+(G-1)*fk); k=np.sqrt(a*b+0j)
        return np.array([[np.cosh(k*L),a*np.sinh(k*L)/k],[b*np.sinh(k*L)/k,np.cosh(k*L)]])
    n=n or 24; h=L/n; dT=(T1-T0)/L
    for i in range(n):
        g=lambda Y,s:rhs(Y,T0+dT*(i+s)*h,dT,A,r,w)
        k1=g(M,0);k2=g(M+h/2*k1,.5);k3=g(M+h/2*k2,.5);k4=g(M+h*k3,1);M=M+h/6*(k1+2*k2+2*k3+k4)
    return M
def solve(F,w0):
    s=root(lambda v:(lambda z:[z.real,z.imag])(F(v[0]+1j*v[1])),[w0.real,w0.imag],tol=1e-10); return complex(*s.x) if s.success else np.nan
# ---- glass tube: closed hot end | stack | open cold end
def tube(Th,Tc,L,R,xs,Ls,r,por):
    """complex w of the lowest mode. xs = closed end to the hot face of the stack"""
    A=np.pi*R*R
    def F(w):
        M=seg(Tc,Tc,L-xs-Ls,A,R,w)@seg(Th,Tc,Ls,A*por,r,w)@seg(Th,Th,xs,A,R,w)
        p,U=M@np.array([1,0]); rho,_,c=props(Tc); k=w/c
        return (p-rho*c/A*(.25*(k*R)**2+.6j*k*R)*U)
    w0=2*np.pi*343/4/(L+.6*R)*(1+.1*(Th/Tc-1)*min(1,(xs+Ls)/L*2)); return solve(F,w0+0j)
def onset(fun,Tc,hi=1200.):
    g=lambda Th:-fun(Th).imag
    last=None
    for Th in np.arange(Tc+10,hi,20):
        v=g(Th)
        if np.isnan(v): last=None; continue
        if last and last[1]<0<=v: return brentq(g,last[0],Th,xtol=.5)
        last=(Th,v)
    return np.inf
if __name__=='__main__':
    L,R=.3,.0125; c=343.2
    w=tube(293.,293.,L,R,.05,.001,R,1.); print('check 1, empty tube Hz:',w.real/6.283,'simple formula',c/4/(L+.6*R),' (wall drag lowers it slightly)')
    A=np.pi*R*R; M=seg(293.,500.,.02,A,.0004,600.); print('check 2, no-gradient limit matches closed form:',np.abs(seg(293.,293.0001,.02,A,.0004,600.)-seg(293.,293.,.02,A,.0004,600.)).max()/np.abs(M).max())
    w=2000.; nu=props(293.)[1]; d=R/np.sqrt(2*nu/w); a=-(1/(R*props(293.)[2]))*np.sqrt(nu*w/2)*(1+.4/np.sqrt(PR)); m=seg(293.,293.,1.,A,R,w); lam=np.linalg.eigvals(m); print('check 3, wall damping 1/m:',-np.log(np.abs(lam).min()),'Kirchhoff',-a)
