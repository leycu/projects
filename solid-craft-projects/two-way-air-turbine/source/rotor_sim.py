"""usage: rotor_sim.py WORK_DIR blade_speed/jet_speed mm_per_cell steps [flip] -> torque, pressure, hydraulic efficiency"""
import os,sys,subprocess,numpy as np
from shapely import contains_xy
from shapely.affinity import rotate
from rotor_geom import *
S,sr,dx,T=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; flip='flip' in sys.argv
nx=int(round(-2*XE/dx)); ny=int(round(2*TOP/dx)); X,Y=np.meshgrid((np.arange(nx)+.5)*dx+XE,(np.arange(ny)+.5)*dx-TOP)
M=30; r=rotor(flip); tag=f'{S}/rot_{os.getpid()}'
with open(tag+'.bin','wb') as f:
    f.write(contains_xy(passage(),X,Y).astype(np.uint8).tobytes())
    for k in range(M): f.write(contains_xy(rotate(r,360/NB*k/M,origin=(0,0)),X,Y).astype(np.uint8).tobytes())
U=.08; h=THR/dx; Re=2000
o=subprocess.run(list(map(str,[S+'/rotor',tag+'.bin',nx,ny,M,U,U*h/Re,U*sr,RO/dx,-XE/dx-.5,TOP/dx-.5,h,BORE/dx,T,NB,tag+'.out'])),capture_output=True,text=True).stdout.split()
for e in ('.bin',)+(() if 'keep' in sys.argv else ('.out',)): os.path.exists(tag+e) and os.remove(tag+e)
if len(o)<2: print(sr,o)
else: t,p=map(float,o); print(f'{os.environ.get("TURB","")} blade/jet {sr:.2f}: torque/(rho U2 h R) {t:.3f}  dp/(half rho U2) {p:.2f}  efficiency {2*t*sr/p:.3f}',flush=True)
