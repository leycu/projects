"""Tesla valve planform: zigzag trunk + return loops, all sizes in channel widths (W=1).
One period = 2 mirrored stages. +x is the HARD (blocked) direction."""
import numpy as np
from shapely.geometry import LineString, box
from shapely.ops import unary_union
from shapely import contains_xy
def centerlines(theta=45, turn=180, R=1.0, Ls=0.8, seg=5.0, loops=True, n=1):
    t=np.radians(theta); dx=seg*np.cos(t); dy=seg*np.sin(t); out=[]
    trunk=[(0,0)]
    for k in range(2*n):
        trunk.append(((k+1)*dx, dy if k%2==0 else 0))
    out.append(np.array(trunk))
    if loops:
        for k in range(2*n):
            # corner at trunk[k+1]; the incoming stream overshoots straight on into the loop
            B=np.array([dx,dy]); u=np.array([np.cos(t),np.sin(t)]); nr=np.array([u[1],-u[0]])
            P=B+u*Ls; C=P+nr*R
            a0=np.arctan2(*(P-C)[::-1]); a=a0-np.radians(np.linspace(0,turn,40))
            arc=C+R*np.c_[np.cos(a),np.sin(a)]
            h=t-np.radians(turn); v=np.array([np.cos(h),np.sin(h)]); d=np.array([np.cos(t),-np.sin(t)])
            s=np.linalg.solve(np.c_[v,-d],B-arc[-1])   # arc_end+s0*v = B+s1*d
            if s[0]<0 or not 0.9<s[1]<seg-0.6: raise ValueError(f"loop misses trunk {s}")
            pts=np.vstack([B,P,arc,arc[-1]+v*s[0]])
            if k%2: pts=np.c_[pts[:,0],dy-pts[:,1]]
            out.append(pts+[k*dx,0])
    return out,2*dx,dy
def planform(**kw):
    L,per,dy=centerlines(**kw)
    return unary_union([LineString(p).buffer(0.5,quad_segs=16) for p in L]),per,dy
def mask(N,**kw):
    kw=dict(kw,n=3); g,per,dy=planform(**kw)
    nx=int(round(per*N)); y0,y1=g.bounds[1]-2/N,g.bounds[3]+2/N; ny=int(np.ceil((y1-y0)*N))
    X,Y=np.meshgrid(per+(np.arange(nx)+.5)*per/nx, y0+(np.arange(ny)+.5)/N)
    return contains_xy(g,X,Y).astype(np.uint8),per
