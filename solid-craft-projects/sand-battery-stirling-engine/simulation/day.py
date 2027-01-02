import json
from stirling import *
D=dict(nslot=72,por=.85,dslot=.0085,Lh=.080,Lc=.080,Lr=.075,Vduct=70e-6,drag=2.5)
E0=Eng(**D)
HOBBY=.60       # ratio of measured to modelled shaft power we plan on
GEN=.90*.85     # belt x ironless dc motor used as generator
if __name__=="__main__":
    print('speed sweep Th=350C wall'); 
    for r in (200,300,360,420,480,540,600,700):
        o=run(replace(E0,rpm=r)); print(r,{k:round(float(o[k]),2) for k in('Pind','Pshaft','Qin','eta','Ploss','Qcond','Qsh','Qreg','West','pmax','pmin','Tgh','Tgc')})
    tab=[]
    print('temperature sweep, best speed')
    for T in (180,200,225,250,275,300,325,350,375,400):
        best=max((run(replace(E0,Th=T+273.,rpm=r),n=360) for r in range(200,521,40)),key=lambda o:o['Pshaft'])
        tab.append((T,best['rpm'],float(best['Pshaft']),float(best['Qin']))); print(T,best['rpm'],round(best['Pshaft'],1),round(best['Qin'],0),'elec expected',round(max(0,best['Pshaft'])*HOBBY*GEN,1))
    json.dump(tab,open('table.json','w'))
    p7=run(replace(E0,pbar=3e5,rpm=420)); print('3 bar abs',p7['Pshaft'])
    # benchmark: an engine of the published beta size, same model
    bench=run(replace(E0,Dp=.066,Sp=.048,Sd=.048,Dd=.0725,Lh=.06,Lc=.06,nslot=50,Dshell=.096,Dliner=.0745,rpm=205,Vduct=5e-6)); print('165cc-class engine at 205 rpm, model',bench['Pshaft'],bench['Vp'])
    tT=np.array(tab)
    Csand=21.5*950; Cal=6.5*1000; C=Csand+Cal
    field=json.load(open('field.json'))
    out={}
    for name,day in zip(('March','June','December'),field):
        h=np.array([x[0] for x in day]);q=np.array([x[1] for x in day])
        for mode in('first day','steady'):
            T=20.; 
            for rep in range(1 if mode=='first day' else 4):
                log=[];Wh=0;run_h=0;Qs=0;on=False
                for t in np.arange(6,30,1/120):
                    qi=np.interp(t,h,q,left=0,right=0)
                    # absorber balance with 10.5 W/K to the sand
                    Ta=T+20
                    if qi>150:
                        for _ in range(30):
                            loss=.04*(.45*5.67e-8*((Ta+273)**4-298**4)+5*(Ta-25)); net=qi*.91*.94-loss; Ta+=.3*(T+net/10.5-Ta)
                    else: net=-.05*(T-25)     # insulated door closed
                    if T>300:on=True
                    if T<225:on=False
                    Th=T-22
                    Qe=np.interp(Th,tT[:,0],tT[:,3]) if on else .15*(T-40)
                    P=max(0,np.interp(Th,tT[:,0],tT[:,2]))*HOBBY*GEN if on else 0
                    leak=.50*(T-25)
                    T+=(net-Qe-leak)*30/C; Wh+=P/120; run_h+=on/120; Qs+=max(net,0)/120
                    log.append((round(t,3),round(T,1),round(P,2),round(float(net),0)))
            print(name,mode,'electric Wh',round(Wh),'hours running',round(run_h,1),'Tmax',max(l[1] for l in log),'T at end',log[-1][1],'solar into sand kWh',round(Qs/1000,2))
            out[name+' '+mode]=log[::10]
    json.dump(out,open('day.json','w'))
