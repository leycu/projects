"""One run of the chosen valve. usage: check.py WORK_DIR signedRe cells_per_W steps [depth_in_W]  -> K per stage"""
import sys,subprocess
from geom import mask
BEST=dict(theta=21.5,turn=215,R=1.05,Ls=3.0,seg=4.4)
if __name__=='__main__':
    S,Re,N,T=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; H=float(sys.argv[5]) if len(sys.argv)>5 else 0
    m,p=mask(N,**BEST); fn=f'{S}/k{"_".join(sys.argv[2:])}.bin'; m.tofile(fn)
    a=[S+('/lbm3' if H else '/lbm'),fn,str(m.shape[1]),str(m.shape[0]),str(N),str(Re),'.05',T,'.17' if H else '.1']+([str(round(H*N))] if H else [])
    o=subprocess.run(a,capture_output=True,text=True).stdout.split(); print(f'Re {Re:6.0f} N {N} depth {H or "2D"} K/stage {float(o[0])/2:.3f} flow {o[1]}',flush=True)
