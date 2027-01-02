"""Evolutionary search for hydraulic efficiency. usage: rotor_opt.py WORK_DIR n_random n_evolve out.jsonl"""
import sys,os,json,subprocess,re,threading,numpy as np
S,n0,n1,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
LIM=dict(rr=(.5,.88),NB=(5,20),BETA=(20,65),f=(.6,1.05),gap=(.6,3.5),THR=(1.5,4.5),sr=(.12,.5))
rng=np.random.default_rng(3); done=[]; lock=threading.Lock(); left=[n0+n1]
def ok(g): return 16*g['f']+g['THR']/2<16+g['gap']-.1
def pick():
    while 1:
        if len(done)<n0: g={k:rng.uniform(*v) for k,v in LIM.items()}
        else:
            top=sorted(done,key=lambda d:-d[0])[:8]; a,b=rng.choice(len(top),2); a,b=top[a][1],top[b][1]
            g={k:float(np.clip((a[k] if rng.random()<.6 else b[k])+rng.normal()*.1*(v[1]-v[0]),*v)) for k,v in LIM.items()}
        g['NB']=int(round(g['NB'])); g={k:round(float(x),3) for k,x in g.items()}
        if ok(g): return g
def work():
    while 1:
        with lock:
            if left[0]<=0: return
            left[0]-=1; g=pick()
        o=subprocess.run([sys.executable,'rotor_sim.py',S,str(g['sr']),'.25','24000'],env=dict(os.environ,TURB=json.dumps(g)),capture_output=True,text=True).stdout
        m=re.search(r'dp\S* rho U2\) (\S+)  efficiency (\S+)',o)
        if m:
            with lock: done.append((float(m[2]),g)); open(out,'a').write(json.dumps(dict(eff=float(m[2]),dp=float(m[1]),**g))+'\n')
T=[threading.Thread(target=work) for _ in range(4)]; [t.start() for t in T]; [t.join() for t in T]
