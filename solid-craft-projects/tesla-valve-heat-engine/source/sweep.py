"""Random search over planforms at one Re. usage: sweep.py WORK_DIR(with lbm) SEED COUNT RE [fine]"""
import sys,subprocess,json,numpy as np
from geom import mask,planform
S=sys.argv[1]
def K(kw,Re,N=16,steps=20000,U=.06,Cs=.12,tag='s'):
    m,p=mask(N,**kw); fn=f'{S}/{tag}.bin'; m.tofile(fn)
    o=subprocess.run([f'{S}/lbm',fn,str(m.shape[1]),str(m.shape[0]),str(N),str(Re),str(U),str(steps),str(Cs)],capture_output=True,text=True).stdout.split()
    return float(o[0])/2   # per stage
if __name__=='__main__':
    seed,cnt,Re=int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4])
    lim=dict(theta=(18,30),turn=(188,222),R=(.8,1.4),Ls=(1.8,4),seg=(3.2,5)) if len(sys.argv)>5 else dict(theta=(15,50),turn=(170,235),R=(.8,1.8),Ls=(0,2.5),seg=(3,7))
    r=np.random.default_rng(seed); k=0
    while k<cnt:
        kw={q:float(r.uniform(*z)) for q,z in lim.items()}
        try: holes=[h for h in planform(n=3,**kw)[0].interiors if __import__('shapely').Polygon(h).buffer(-.15).area>.05]
        except ValueError: continue
        if len(holes)!=6: continue   # loops must stay separate, with printable islands
        a,b=K(kw,Re,tag=f'w{seed}'),K(kw,-Re,tag=f'w{seed}'); k+=1
        print(json.dumps(dict(Di=round(a/b,3),hard=round(a,3),easy=round(b,3),**{q:round(z,2) for q,z in kw.items()})),flush=True)
