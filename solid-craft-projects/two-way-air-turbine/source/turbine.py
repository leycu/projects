"""What the turbine gives on a person's breath and on the 1 L engine, from the 2D moving-rotor results.
Torque = Ct(u/c) * rho c^2 * A * R and pressure = Kp * rho c^2 / 2, for jet speed c and blade speed u."""
import numpy as np
rho=1.18; R=.020; A=3.5e-3*3.5e-3; Kp=2.41
SR=[0,.15,.3,.45,.7]; CT=[1.05,.52,.49,.31,0]      # rotor_sim.py at 0.2 mm cells; zero at 0.7 is extrapolated
D3=.7                                              # guess: losses at floor, lid and gaps that 2D leaves out
def shaft(c,w): 
    c=np.maximum(c,1e-6); x=w*R/c
    return np.where(x<.7,np.interp(x,SR,CT),-.5*(x-.7))*rho*c*c*A*R*D3
def best(c,friction):
    r=[]
    for w in np.linspace(0,1500,151): r.append((np.mean(shaft(c,w)-friction)*w,w))
    p,w=max(r); return p*1e3,w*60/2/np.pi
def engine_c(V=1e-3,f=2.,Th=400.,Tc=300.,swing=.7,n=4000):
    P0=101325.;Rg=287.;x=.5-swing/2;S=V*(x/Th+(1-x)/Tc)/Rg;m=P0*S;dt=1/f/n;o=[];air=0
    for i in range(4*n):
        x=.5-swing/2*np.cos(2*np.pi*f*(i+1)*dt);S=V*(x/Th+(1-x)/Tc)/Rg;d=m/S-P0
        c=np.sqrt(2*abs(d)/rho/Kp);m-=np.sign(d)*rho*A*c*dt
        if i>=3*n:o.append(c);air+=abs(d)*A*c*dt*f
    return np.array(o),air
if __name__=='__main__':
    for name,fr in(('ordinary small motor, 0.16 mN m drag',1.6e-4),('low-drag motor, 0.03 mN m',3e-5)):
        print(name)
        for Q in(.2,.3,.4,.6):
            c=Q*1e-3/A; p,n=best(np.array([c]),fr); print(f'  breath {Q} L/s: jet {c:.0f} m/s, {Kp*.5*rho*c*c:.0f} Pa, air {Kp*.5*rho*c*c*Q:.0f} mW, start torque {shaft(np.array([c]),0)[0]*1e3:.2f} mN m, usable {p:.0f} mW at {n:.0f} rpm')
        for V,f in((1e-3,2.),(1e-3,1.),(.3e-3,1.)):
            c,air=engine_c(V,f); p,n=best(c,fr); q=f*.7*(101325*V/287/350)*1005*100
            print(f'  engine {V*1e3:.1f} L {f} Hz: peak jet {c.max():.0f} m/s, {Kp*.5*rho*c.max()**2:.0f} Pa, air {air*1e3:.0f} mW from {q:.0f} W heat, usable {p:.0f} mW at {n:.0f} rpm')
    print('tip speed if nothing loads it, 60 m/s jet:',round(.7*60),'m/s =',round(.7*60/R*60/6.283),'rpm')
