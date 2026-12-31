"""Original, non-functional ornamental board and token geometries (metric Y up)."""
from math import sin,cos,pi,tau,sqrt,isfinite
import random

def grille_hexagonale(r,anneaux,jeu):
    if not (isfinite(r) and isfinite(jeu) and .02<=r<=.5 and 0<jeu<r*.25 and type(anneaux) is int and 1<=anneaux<=5):raise ValueError("Grille hors domaine")
    # Axial hex grid; six vertices rotated point-up. Centers retain gap jeu.
    points=[];pas=r+jeu/sqrt(3)
    for q in range(-anneaux,anneaux+1):
      for s in range(-anneaux,anneaux+1):
        if max(abs(q),abs(s),abs(q+s))>anneaux:continue
        x=sqrt(3)*pas*(q+s/2);z=1.5*pas*s
        points.append((q,s,x,z,[(x+r*cos(pi/6+tau*i/6),z+r*sin(pi/6+tau*i/6)) for i in range(6)]))
    return points

def palets_origines(r,h,*,lobes=3,phase=0,n=48):
    if not (all(isfinite(v) for v in (r,h,phase)) and .015<=r<=.20 and .006<=h<=.20 and type(lobes) is int and 3<=lobes<=9 and type(n) is int and 24<=n<=96 and n%4==0):raise ValueError("Palet hors domaine")
    v=[];f=[]
    for y,k in ((0,.91),(.15*h,1),(.72*h,1),(h,.84)):
       for i in range(n):
        a=tau*i/n;d=k*r*(1+.07*cos(lobes*a+phase));v.append((d*cos(a),y,d*sin(a)))
    for j in range(3):
      for i in range(n):
       k=(i+1)%n;f.append([j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k])
    b=len(v);v.append((0,0,0));t=len(v);v.append((0,h,0))
    for i in range(n):
      k=(i+1)%n;f.extend(([b,i,k],[t,3*n+k,3*n+i]))
    return v,f

def ajouter_palet(m,o,r,h,ton,mat,**kw):
    v,f=palets_origines(r,h,**kw);x,y,z=o
    for face in f:m.face([(x+v[i][0],y+v[i][1],z+v[i][2]) for i in face],ton,mat)
