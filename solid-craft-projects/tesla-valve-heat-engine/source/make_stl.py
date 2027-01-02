"""Printable straw test piece of the simulated valve: 4 stages, channel 3 x 12 mm, 6 mm straw sockets."""
import sys,numpy as np,trimesh
from shapely.geometry import LineString,Polygon,box
from shapely.affinity import scale,translate
from shapely.ops import unary_union
from geom import planform
from check import BEST
W,H,N=3.0,12.0,2; FLOOR,ROOF,WALL=1.6,1.6,2.4; SOCK,DEEP=6.3,12.0
g,per,dy=planform(n=N,**BEST); L=per*N*W
ch=scale(g,W,W,origin=(0,0))
lead=8.0
L2,Y2=L*(2*N+1)/(2*N),dy*W     # last return loop needs one more trunk leg after it
ch=unary_union([ch,LineString([(-lead,0),(0,0)]).buffer(W/2,cap_style='flat'),LineString([(L,0),(L2,Y2),(L2+lead,Y2)]).buffer(W/2,cap_style='flat')])
x0,y0,x1,y1=ch.bounds
body=unary_union([ch.buffer(WALL,quad_segs=8),box(-lead-DEEP,-6,-lead+2,6),box(L2+lead-2,Y2-6,L2+lead+DEEP,Y2+6)]).buffer(6).buffer(-6)
body=Polygon(body.exterior)                      # one solid outline
T=FLOOR+H+ROOF; zc=FLOOR+H/2
ex=lambda p,h,z:trimesh.creation.extrude_polygon(p,h).apply_translation([0,0,z])
def cyl(xa,xb,d,y=0):
    c=trimesh.creation.cylinder(d/2,xb-xa,sections=64); c.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2,[0,1,0])); return c.apply_translation([(xa+xb)/2,y,zc])
cut=[ex(ch,H,FLOOR),cyl(-lead-DEEP-1,-lead+.01,SOCK),cyl(L2+lead-.01,L2+lead+DEEP+1,SOCK,Y2)]
ax=-lead-3; arrow=Polygon([(ax-6,0),(ax,-3.5),(ax,3.5)]);  # easy direction = -x
cut.append(ex(arrow,1,T-.6))
m=trimesh.boolean.difference([ex(body,T,0)]+cut,engine='manifold')
assert m.is_watertight and len(m.split())==1
m.export(sys.argv[1])
half=trimesh.boolean.intersection([m,trimesh.creation.box(bounds=[[-999,-999,-9],[999,999,FLOOR+H-.01]])],engine='manifold'); assert half.is_watertight; half.export(sys.argv[2])
print('size mm',m.extents.round(1),'volume cm3',round(m.volume/1000,1),'length per stage mm',L/4)
print('thinnest island/wall check: islands',[round(Polygon(i).area,1) for i in ch.interiors])
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from shapely.plotting import plot_polygon
f,a=plt.subplots(figsize=(11,4.5)); plot_polygon(body,a,add_points=False,fc='#d8dde3',ec='#444'); plot_polygon(ch,a,add_points=False,fc='#2a78d6',ec='none')
for x,y in((-lead-DEEP,0),(L2+lead,Y2)): a.add_patch(plt.Rectangle((x,y-SOCK/2),DEEP,SOCK,fc='#2a78d6'))
a.annotate('',(-32,0),(-22,0),arrowprops=dict(arrowstyle='->',color='green',lw=2)); a.text(-41,4,'easy way out',color='green'); a.set_xlim(-46,L2+24)
a.annotate('',(-22,-9),(-32,-9),arrowprops=dict(arrowstyle='->',color='#c33',lw=2)); a.text(-41,-14,'blocked way in',color='#c33')
a.set_ylim(-17,19); a.set_aspect('equal'); a.set_xlabel('mm'); a.set_title('Inside of the test valve, seen from above'); f.tight_layout(); f.savefig(sys.argv[3],dpi=130)
