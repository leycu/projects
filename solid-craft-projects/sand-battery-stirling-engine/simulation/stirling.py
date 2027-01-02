"""Gamma Stirling engine, second-order model.
Ideal-adiabatic cycle (five gas spaces, one pressure) with finite heater and cooler
conductance, regenerator effectiveness, flow friction, shuttle and wall conduction,
piston leakage and Senft's mechanism-effectiveness treatment of friction."""
import numpy as np
from dataclasses import dataclass, replace
R=287.; cp=1005.; cv=718.; g=1.4; PATM=101325.
mu=lambda T:1.716e-5*(T/273.15)**1.5*(273.15+111)/(T+111)
kg=lambda T:0.0241*(T/273.15)**0.81
@dataclass
class Eng:
    Dd:float=.0998      # liner bore (displacer swept area)
    Sd:float=.060       # displacer stroke
    Dp:float=.080       # power piston bore
    Sp:float=.060       # power stroke
    Dshell:float=.1237  # shell bore
    Dliner:float=.1016  # liner outside
    nslot:int=60; wslot:float=.002; dslot:float=.008
    Lh:float=.081; Lc:float=.060; Lr:float=.050
    por:float=.80; dw:float=.00015      # mesh porosity, wire
    clr_h:float=.002; clr_c:float=.002; Vduct:float=25e-6
    Lcap:float=.20      # displacer length between hot and cold
    Th:float=623.; Tc:float=318.        # metal wall temperatures
    rpm:float=480.; phase:float=90.; pbar:float=PATM
    Emech:float=.82; drag:float=2.2     # Senft effectiveness, constant-torque friction at 480 rpm [W]
def run(e,full=False,n=720,cycles=14):
    f=e.rpm/60; w=2*np.pi*f; Ad=np.pi/4*e.Dd**2; Ap=np.pi/4*e.Dp**2
    Vd=Ad*e.Sd; Vp=Ap*e.Sp
    As=e.nslot*e.wslot*e.dslot; per=e.nslot*2*(e.wslot+e.dslot); Dh=4*As/per
    Vh=As*e.Lh; Vc=As*e.Lc
    Ar=np.pi/4*(e.Dshell**2-e.Dliner**2); Vr=Ar*e.Lr*e.por
    Awh=per*e.Lh; Awc=per*e.Lc
    t=np.linspace(0,2*np.pi,n+1); dth=t[1]
    xd=lambda a:(1+np.cos(a))/2              # displacer up = hot space open
    Ve=lambda a:Vd*(1+np.cos(a))/2+Ad*e.clr_h+5e-6
    Vcs=lambda a:Vd*(1-np.cos(a))/2+Ad*e.clr_c+e.Vduct+Vp*(1+np.cos(a-np.radians(e.phase)))/2+Ap*.002
    dVe=lambda a:-Vd*np.sin(a)/2
    dVc=lambda a:Vd*np.sin(a)/2-Vp*np.sin(a-np.radians(e.phase))/2
    Tgh,Tgc=e.Th-30,e.Tc+15
    res=None; M=None
    for it in range(40):
        Tr=(Tgh-Tgc)/np.log(Tgh/Tgc)
        if M is None: M=1.6e-3*.5
        # find the mass that gives the wanted mean pressure
        def cyc(M,Te,Tc_):
            P=[];TE=[];TC=[];ME=[];MC=[]
            a=0.
            p=M*R/(Vcs(a)/Tc_+Vc/Tgc+Vr/Tr+Vh/Tgh+Ve(a)/Te); me=p*Ve(a)/R/Te; mc=p*Vcs(a)/R/Tc_
            def d(a,y):
                me,mc,p=y; ve,vc=Ve(a),Vcs(a); te=p*ve/R/max(me,1e-9); tc=p*vc/R/max(mc,1e-9)
                # flow directions from the previous slope decide the interface temperature
                the=d.the;tck=d.tck
                num=-g*p*(dVc(a)/tck+dVe(a)/the)
                den=vc/tck+g*(Vc/Tgc+Vr/Tr+Vh/Tgh)+ve/the
                dp=num/den
                dmc=(p*dVc(a)+vc*dp/g)/(R*tck); dme=(p*dVe(a)+ve*dp/g)/(R*the)
                d.the=Tgh if dme>0 else te; d.tck=Tgc if dmc>0 else tc
                return np.array([dme,dmc,dp])
            d.the=Tgh;d.tck=Tgc
            y=np.array([me,mc,p])
            for c in range(cycles):
                rec=[]
                for i in range(n):
                    a=t[i]
                    k1=d(a,y);k2=d(a+dth/2,y+dth/2*k1);k3=d(a+dth/2,y+dth/2*k2);k4=d(a+dth,y+dth*k3)
                    rec.append((a,*y)); y=y+dth/6*(k1+2*k2+2*k3+k4)
                y0=np.array(rec[0][1:])
                if np.abs(y/y0-1).max()<2e-4: break
            return np.array(rec)
        rec=cyc(M,Tgh,Tgc); pm=rec[:,3].mean()
        M*=e.pbar/pm
        a,me,mc,p=rec.T; p=p*e.pbar/pm; me=me*e.pbar/pm; mc=mc*e.pbar/pm
        We=np.sum(p*dVe(a))*dth; Wc=np.sum(p*dVc(a))*dth; W=We+Wc
        # flows
        mh=p*Vh/R/Tgh; mr=p*Vr/R/Tr; mk=p*Vc/R/Tgc
        gr=lambda x:np.gradient(np.r_[x[-1],x,x[0]],dth)[1:-1]*w
        fh=-gr(me)-gr(mh)/2; fr=-gr(me)-gr(mh)-gr(mr)/2; fc=gr(mc)+gr(mk)/2   # + toward cold
        mfh,mfr,mfc=[np.abs(q).mean() for q in(fh,fr,fc)]
        def hx(mf,T):
            Re=np.abs(mf)/As*Dh/mu(T); rho=e.pbar/R/T; v=np.abs(mf)/As/rho
            fD=np.where(Re<2300,82/np.maximum(Re,1),.316/np.maximum(Re,1)**.25)
            return Re,rho,v,fD
        Reh,rh,vh,fDh=hx(fh,Tgh); Rec,rc,vc_,fDc=hx(fc,Tgc)
        dph=(fDh*e.Lh/Dh+2.0)*rh*vh**2/2; dpc=(fDc*e.Lc/Dh+2.0)*rc*vc_**2/2
        # mesh: Gedeon and Wood random-fibre/screen friction
        rr=e.pbar/R/Tr; ur=np.abs(fr)/(rr*Ar*e.por); dhr=e.dw*e.por/(1-e.por)
        Rer=np.maximum(rr*ur*dhr/mu(Tr),.01); fF=129/Rer+2.91*Rer**-.103
        dpr=fF*e.Lr/dhr*rr*ur**2/2
        qv=np.abs(fh)/rh;Ploss=(dph*qv).mean()+(dpr*np.abs(fr)/rr).mean()+(dpc*np.abs(fc)/rc).mean()
        # regenerator NTU
        Rm=Rer.mean(); Nu=(1+.99*(Rm*.7)**.66)*e.por**1.79
        hr=Nu*kg(Tr)/dhr; Awr=4*Ar*e.por*e.Lr/dhr; NTU=hr*Awr/(mfr*cp)
        eff=NTU/(NTU+2)
        Qreg=mfr/2*2*cp*(Tgh-Tgc)*(1-eff)/2   # each half cycle
        # conduction: shell + liner + displacer wall + mesh, and shuttle
        dT=e.Th-e.Tc; kss=17.
        Lw=e.Lr+.02
        Qcond=kss*dT/Lw*np.pi*(.1253*.0016+.1007*.0009)+kss*dT/.16*np.pi*.098*.0005+kg(Tr)*dT/.16*Ad+.3*dT/e.Lr*Ar*.2
        gap=.0009; Qsh=.4*e.Sd**2*kg(Tr)*np.pi*e.Dd*dT/(gap*.16)*.5
        # gas in the displacer gap carried each stroke
        Qgap=np.pi*e.Dd*gap*.5*.16*(p.max()-p.min())/R/Tr*cp*dT*f*.15
        # heater/cooler steady balances
        Nuh=max(7.0,.023*Reh.mean()**.8*.7**.4); hh=Nuh*kg(Tgh)/Dh
        Nuc=max(7.0,.023*Rec.mean()**.8*.7**.4); hc=Nuc*kg(Tgc)/Dh
        finh=.9
        Qh=We*f+Qreg; Qk=-Wc*f+Qreg+Ploss
        Tgh2=e.Th-Qh/(hh*finh*Awh)-Qh/(450*np.pi*e.Dshell*e.Lh)
        Tgc2=e.Tc+Qk/(hc*finh*Awc)+Qk/(1500*np.pi*e.Dshell*e.Lc)
        done=abs(Tgh2-Tgh)+abs(Tgc2-Tgc)<.3
        Tgh+=.6*(Tgh2-Tgh);Tgc+=.6*(Tgc2-Tgc)
        if done and it>3: break
    # indicated, forced work, shaft
    dV=(dVe(a)+dVc(a))*dth; gw=(p-PATM)*dV if e.pbar<1.2e5 else (p-e.pbar)*dV
    Wneg=-gw[gw<0].sum()
    Pind=W*f-Ploss
    leak=.03*Pind
    Pnet=Pind-leak
    Psh=e.Emech*Pnet-(1/e.Emech-e.Emech)*Wneg*f-e.drag*e.rpm/480*(1 if e.pbar<1.2e5 else 1.5)
    Qin=Qh+Qcond+Qsh+Qgap-Ploss/2
    out=dict(rpm=e.rpm,Pgross=W*f,Ploss=Ploss,Pind=Pind,Pshaft=Psh,Qin=Qin,eta=Psh/Qin,Tgh=Tgh,Tgc=Tgc,eff=eff,
      pmax=p.max()/1e5,pmin=p.min()/1e5,Qreg=Qreg,Qcond=Qcond,Qsh=Qsh,Wneg=Wneg*f,West=Psh/(e.pbar*Vp*f*(e.Th-e.Tc)/(e.Th+e.Tc)),
      Vp=Vp*1e6,Vd=Vd*1e6,Vdead=(Vh+Vc+Vr)*1e6,Reh=Reh.mean())
    if full: out.update(a=a,p=p,V=Ve(a)+Vcs(a),Ve=Ve(a),Vcs=Vcs(a))
    return out
if __name__=="__main__":
    def show(o,tag=""): print(tag,{k:(round(float(v),3)) for k,v in o.items()})
    for r in(240,360,480,600,720): show(run(Eng(rpm=r)))
