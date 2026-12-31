"""Narrow V3 correction: skein cords distinct 3D lanes, no duplicate faces."""
from math import tau,cos,sin
import commerce_v3 as V3
import commerce_v1 as C
from interieurs_001_batch_tronc import ÉTOFFE

def stock_v3_1(m,k,s=1.):
    if C.P['stock']!='skeins':return V3._v31_base_stock(m,k,s)
    for j in (-1,1):
        x=j*.062
        for i in range(8):
            a=tau*i/8;dx=.038*cos(a);dz=.025*sin(a)
            m.courbe([((x+dx)*s,.017*s,(-.12+dz)*s),((x+dx)*s,(.087+.010*sin(a))*s,dz*s),((x+dx)*s,.020*s,(.12+dz)*s)],.007*s,C.ACC if j<0 else C.IVORY,ÉTOFFE,7)
        C.plank(m,x*s,.061*s,0,.103*s,.032*s,.048*s,C.WARM,ÉTOFFE,.006*s)

def construire(row,profile,cle=None):
    old=V3.stock_v3;V3._v31_base_stock=old;V3.stock_v3=stock_v3_1
    try:return V3.construire(row,profile,cle)
    finally:V3.stock_v3=old;del V3._v31_base_stock
