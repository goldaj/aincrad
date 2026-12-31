"""Original relief medallion geometry; no real-world seals or logos.
Metric, Y up. Closed oblate profile with bounded radial variation.
"""
from math import sin,cos,tau,isfinite

def disque_medaillon(r,h,*,lobes=5,irreg=.04,phase=0.,n=64,galbe=.15):
    if not (type(n) is int and 24<=n<=128 and n%4==0 and type(lobes) is int and 3<=lobes<=14 and all(isfinite(x) for x in (r,h,irreg,phase,galbe)) and 0<r<=1. and 0<h<=.3 and 0<=irreg<=.12 and 0<=galbe<=.3):raise ValueError('medaillon hors domaine')
    v=[];f=[]
    for y,k in ((0,.91),(.14*h,.98),(.66*h,1),(.90*h,.95),(h,.84)):
      for i in range(n):
        a=i*tau/n;b=r*k*(1+irreg*(.73*cos(lobes*a+phase)+.27*sin((lobes+2)*a-phase)))
        v.append((b*cos(a),y+galbe*h*(1-k)*cos(2*a+phase),b*sin(a)))
    for j in range(4):
        for i in range(n):
            k=(i+1)%n;f.append([j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k])
    bot=len(v);v.append((0,0,0));top=len(v);v.append((0,h+galbe*h*.05,0))
    for i in range(n):
        k=(i+1)%n;f.append([bot,i,k]);f.append([top,4*n+k,4*n+i])
    return v,f

def poser_medaillon(m,origin,r,h,ton,mat,**kw):
    v,f=disque_medaillon(r,h,**kw);x,y,z=origin
    for q in f:m.face([(x+v[i][0],y+v[i][1],z+v[i][2]) for i in q],ton,mat)
