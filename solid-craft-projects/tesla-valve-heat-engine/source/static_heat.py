"""Sealed loop: chamber 1 (1 L) held at 400 K, chamber 2 (1 L) at 300 K, joined by two Tesla valves
(one each way), no height difference. Starts cold; also the same loop with the hot side pulsed."""
import numpy as np
R=287.;V=1e-3;A=32e-6;NU=1.57e-5
def K(Q,hard,ratio):                      # 4 stages, 0.85*4 easy; valve only works above Re~50-200
    re=abs(Q)/8e-3/NU; d=1+(ratio-1)*min(1,re/200); return 3.4*(d if hard else 1)+4*40/max(re,1e-3)
def flow(dp,hard,ratio):                  # dp>0
    if dp<=0: return 0.
    Q=1e-5
    for _ in range(40): Q=.5*Q+.5*A*np.sqrt(2*dp/1.1/K(Q,hard,ratio))
    return Q
def loop(pulse,ratio=4,T=60,dt=2e-3,tau=.15):
    m1=m2=101325*V/R/300; T1=300.; circ=0; log=[]
    for i in range(int(T/dt)):
        t=i*dt; goal=400. if (not pulse or (t*pulse)%1<.5) else 300.
        T1+=(goal-T1)*dt/(tau if pulse else 3); p1=m1*R*T1/V; p2=m2*R*300/V; d=p1-p2
        # valve a easy 1->2, valve b easy 2->1
        qa=np.sign(d)*flow(abs(d),d<0,ratio); qb=np.sign(d)*flow(abs(d),d>0,ratio)
        dm=1.1*(qa+qb)*dt; lim=abs(d)*V/R/(T1+300); dm=np.clip(dm,-lim,lim); m1-=dm; m2+=dm
        log.append((qa-qb)/2)             # circulation around the loop
    log=np.array(log)*1e3; n=int(1/dt); return [round(float(log[k*n:(k+1)*n].mean()),4) for k in(0,2,5,10,20,59)]
print('circulation L/s averaged over second  0,2,5,10,20,59')
print('constant heat      ',loop(0)); print('hot/cold at 1 Hz   ',loop(1))
V5=5e-6
for f in(1,5,20): Q=V5*100/350*2*f; print(f'heating the 5 mL of air inside the valve by 100 K, {f} Hz: gross {Q*1e6:.0f} mL/s, Re {Q/8e-3/NU:.0f}')
for h in(.3,1,2):
    dp=(1.177-.883)*9.81*h; A2=np.pi*.02**2; Q=A2*np.sqrt(2*dp*2/3/1.18/3); print(f'chimney loop h={h} m, 40 mm pipe: {dp:.1f} Pa, {Q*1e3:.1f} L/s, pneumatic {dp/3*Q*1e3:.1f} mW')
