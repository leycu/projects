"""The buildable tube: 54 mm copper pipe (51 inside), 2-inch PVC (52.5 inside), speaker on a side branch near the open end.
usage: speaker.py [hot_length_cm total_cm]"""
import sys,numpy as np
from ta import *
Tc=285.; R1,R2=.0255,.02625; HX=(.006,.0006,.7); PLUG=(.03,.00055,.75)
SPK=dict(Fs=85.,M=4.5e-3,Qms=3.,Bl=4.,Re=3.6,Sd=55e-4)     # typical 4 inch driver, assumed figures
VF=1.6e-4                                                  # air between pipe and cone, m3
def Ys(w,RL,s=SPK):
    """admittance of the speaker branch; RL None = no speaker (blocked)"""
    if RL is None: return 0
    M=s['M'];K=M*(2*np.pi*s['Fs'])**2;Rm=2*np.pi*s['Fs']*M/s['Qms']
    return s['Sd']**2/(Rm+1j*w*M+K/(1j*w)+s['Bl']**2/(s['Re']+RL))+1j*w*VF/(G*PM)
def eff(RL,s=SPK):
    Rm=2*np.pi*s['Fs']*s['M']/s['Qms']; e=s['Bl']**2/(s['Re']+RL); return e/(e+Rm)*RL/(s['Re']+RL)
def tube(Th,xs,L,tail,RL,s=SPK,plug=PLUG,hx=HX):
    """xs: closed end to hot mesh, L: whole air column, tail: speaker centre to open end"""
    hl,hr,hp=hx; Ls,r,por=plug; A,B=np.pi*R1**2,np.pi*R2**2
    def F(w):
        M=seg(Tc,Tc,.15,A,R1,w)@seg(Tc,Tc,hl,A*hp,hr,w)@seg(Th,Tc,Ls,A*por,r,w)@seg(Th,Th,hl,A*hp,hr,w)@seg(Th,Th,xs,A,R1,w)
        M=seg(Tc,Tc,L-xs-Ls-2*hl-.15-tail,B,R2,w)@M; M=np.array([[1,0],[-Ys(w,RL,s),1]])@M; M=seg(Tc,Tc,tail,B,R2,w)@M
        p,U=M[:,0]; rho,_,c=props(Tc); k=w/c; return p-rho*c/B*(.25*(k*R2)**2+.6j*k*R2)*U
    return solve(F,2*np.pi*343/4/(L+.016)*1.03+0j)
def on(*a,**k): return onset(lambda Th:tube(Th,*a,**k),Tc,600.)-Tc
if __name__=='__main__':
    print('no speaker load: onset K for hot length (cm) x total length (cm)')
    for L in(1.,1.2,1.4): print(f'  {L*100:.0f}:',{int(x*100):int(round(on(x,L,.1,None))) for x in(.12,.15,.18,.22,.28)})
    for xs,L in((.18,1.),(.18,1.2),(.22,1.2)):
        print(f'hot {xs*100:.0f} cm, total {L*100:.0f} cm; onset K by speaker-to-mouth distance')
        for RL in(4.,8.,1e9): print('   load',RL if RL<1e6 else 'open circuit',{t:int(round(on(xs,L,t/100,RL))) if on(xs,L,t/100,RL)<1e3 else None for t in(4,6,8,10,14)},'electrical share',round(eff(RL),2) if RL<1e6 else 0)
