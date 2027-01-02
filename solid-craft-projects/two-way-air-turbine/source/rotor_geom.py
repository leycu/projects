"""Plan-view geometry of the turbine in mm (rotor turns counter-clockwise, axis at 0,0).
Any value can be overridden through the TURB environment variable, e.g. TURB='{"RO":20}'."""
import os,json,numpy as np
from shapely.geometry import Point,Polygon,box,LineString
from shapely.ops import unary_union
from shapely.affinity import rotate
G=dict(RO=16.,rr=.7,gap=2.,NB=18,TB=1.,f=.92,THR=2.,BORE=6.3,BETA=35.,LT=18.,HUB=3.5,TIPIN=90.)
G.update(json.loads(os.environ.get('TURB','{}')))
RO,RI,NB,TB,THR,BORE,BETA=G['RO'],G['RO']*G['rr'],int(G['NB']),G['TB'],G['THR'],G['BORE'],G['BETA']
CAV=RO+G['gap']; YN=RO*G['f']               # chamber radius, offset of the jet line from the axis
XT=-np.sqrt(max(CAV**2-(YN+THR/2)**2,0)) if YN+THR/2<CAV else -1.
XT-=.5; XS=XT-G['LT']; XE=XS-4
TOP=max(CAV,YN+BORE/2)+.6
def blade():
    """circular arc: BETA from the tangent at the tip, radial at the root"""
    b=np.radians(BETA); rb=(RO**2-RI**2)/(2*RO*np.cos(b)); c=np.array([RI,-rb]); t=np.linspace(np.pi/2,-np.pi/2,800)
    p=c+rb*np.c_[np.cos(t),np.sin(t)]; n=np.argmax(np.hypot(*p.T)>RO) or len(p); return p[:n]
def rotor(flip=False):
    b=LineString(blade()).buffer(TB/2,cap_style='round',quad_segs=6)
    return unary_union([rotate(b,360*i/NB,origin=(0,0)) for i in range(NB)]+[Point(0,0).buffer(G['HUB'])])
def passage():
    n=Polygon([(XT,-YN-THR/2),(XS,-YN-BORE/2),(XS,-YN+BORE/2),(XT,-YN+THR/2)])
    n=unary_union([n,box(XE,-YN-BORE/2,XS+.01,-YN+BORE/2),box(XT-.01,-YN-THR/2,min(XT+4,0),-YN+THR/2)])
    return unary_union([Point(0,0).buffer(CAV,quad_segs=64),n,rotate(n,180,origin=(0,0))])
