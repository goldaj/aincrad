"""Petits jets en chute libre, de la vasque de bronze aux robinets du bain.

Le paramètre de hauteur est quadratique. L'abscisse longitudinale suit
le temps de chute. L'évasement final est donné en mètres sur l'axe v.
"""
from fabrique_blender import Y,PLEIN,tau,cos,sin


def jet(eau,a,b,v,r=1.,*,portee=None,ton="6ad5d5"):
    """Ruban en chute libre. Les abscisses sont angulaires, v suit la chute."""
    u=Y.cross(v)
    if portee is None: portee=2.171*r
    if r<=0. or portee<0. or a.y<=b.y: raise ValueError("Chute d'eau impossible")
    n=12
    for j in range(n):
        def sommet(k,i):
            t=k/n
            p=a.lerp(b,t*t)+v*(portee*t)
            rho=r*(.14-.057*t)
            return p+(v*cos(tau*i/6.)+u*sin(tau*i/6.))*rho
        for i in range(6):
            pts=[sommet(j,i),sommet(j,i+1),sommet(j+1,i+1),sommet(j+1,i)]
            uv=[(x/6.,y/n) for x,y in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
            eau.face(pts,ton,PLEIN,uv=uv,vent=2.)
