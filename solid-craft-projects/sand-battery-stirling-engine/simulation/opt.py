from stirling import *
import itertools
b=Eng(rpm=420)
def s(**k): 
    o=run(replace(b,**k),n=360); return o
print('base',[round(s()[k],2) for k in('Pshaft','Qin','eta','Ploss','Qcond','Qreg','Vdead')])
for k,v in [('Lr',[.06,.07,.08,.1]),('por',[.85,.9,.94]),('dw',[.0001,.00025]),('nslot',[72,80]),('wslot',[.0025,.003]),('dslot',[.006,.01]),('Lh',[.06,.1]),('Lc',[.05,.08]),('Dp',[.063,.07,.1]),('Sp',[.05,.07]),('phase',[80,100])]:
    for x in v:
        o=s(**{k:x}); print(k,x,[round(o[q],3) for q in('Pshaft','Qin','eta','Ploss','Qcond','Qreg','Vdead')])
