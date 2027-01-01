"""Rampes, marches, plinthes et mains courantes sur une ligne 3D mesurée."""
from fabrique_blender import *


def parcours(points):
    """Tangentes aux nœuds, joint par bissectrice entre deux tronçons."""
    sens=[]
    for a,b in zip(points,points[1:]):
        v=b-a
        v.y=0.
        if v.length<.004: raise ValueError(f"Tronçon horizontal trop court en {a}")
        sens.append(v.normalized())
    for i,p in enumerate(points):
        u=sens[min(i,len(sens)-1)]
        v=(sens[max(0,i-1)]+u).normalized()
        if u.dot(v)<.646: raise ValueError(f"Palier nécessaire au tournant {p}")
        yield p,Y.cross(v)/u.dot(v),v


def gradins(o,c,points,largeur,*,teinte="99a8af",socle="5c727c",nez="e0d4b8",
            bas=-1.98,hauteur=.156,pente=.037,bord=.27,dalles=2.43,revers=True,fermer_debut=True):
    """Une surface de contact jointive et de vraies marches pour l'image.

    Le nez le plus proche est à mi-hauteur de la capsule. La garde de sol
    est la même dans les deux sens et la même ligne sert au test de marche.
    """
    r=largeur*.5
    trajet=list(parcours(points))
    for (a,u,t),(b,v,w) in zip(trajet,trajet[1:]):
        centre=(b-a).length
        denivele=abs(b.y-a.y)
        if denivele/centre>.386: raise ValueError("Volée trop courte")
        escalier=denivele/centre>=pente
        nb=ceil(denivele/hauteur) if escalier else max(1,ceil(centre/dalles))
        def p(t,x):
            return a.lerp(b,t)+u.lerp(v,t)*x
        c.face([a-u*r,b-v*r,b+v*r,a+u*r],teinte)
        for i in range(nb):
            t0=i/nb
            t1=(i+1)/nb
            h=.5*(p(t0,0.).y+p(t1,0.).y)
            A,B,C,D=[p(t,x) for t,x in ((t0,-r),(t1,-r),(t1,r),(t0,r))]
            if escalier:
                for x in A,B,C,D: x.y=h
            ton=melange(teinte,1.+.117*sin(i*3.624)+.039*sin(t0*15.026))
            o.face([A,B,C,D],ton,BLOC)
            if escalier:
                a1,b1=(A,D) if a.y<b.y else (C,B)
                partie=Y*(denivele/nb+.006)
                o.face([a1,b1,b1-partie,a1-partie],melange(ton,.72),GRÈS)
                o.poutre(a1,b1,.023,nez,GRÈS,.042)
            for x1,x2,s in ((A,B,-1),(C,D,1)):
                a1,b1=x1.copy(),x2.copy()
                if bas is None:
                    a1-=Y*.466
                    b1-=Y*.466
                else:
                    a1.y=b1.y=bas
                o.face([x1,x2,b1,a1],socle,CHAUX)
                if revers:c.face([x1,x2,b1,a1],socle)
                if bord:
                    o.poutre(x1+Y*.006,x2+Y*.006,.107,nez,GRÈS,bord)
                    o.poutre(x1-Y*.162,x2-Y*.162,.109,socle,BLOC,bord*.741)
            if bas is None:o.face([v-Y*.46 for v in [A,D,C,B]],socle,GRÈS)
    if bas is not None:
        extremites=(trajet[0],trajet[-1]) if fermer_debut else (trajet[-1],)
        for a,u,_ in extremites:
            b=a-Y*(a.y-bas)
            for lot in (c,o):lot.face([a-u*r,a+u*r,b+u*r,b-u*r],socle,CHAUX)
    return trajet


def balustrade(o,c,trajet,x,*,pierre="7e929c",metal="88583b",main="bd8f59",hauteur=.948,rythme=3.12,
               colonnes=True,bornes=True,fixe=True):
    poses=[]
    for i,((a,u,t),(b,v,w)) in enumerate(zip(trajet,trajet[1:])):
        p0,p1=a+u*x,b+v*x
        h=Y*hauteur
        if fixe: c.face([p0+Y*1.082,p1+Y*1.082,p1-Y*.211,p0-Y*.211],pierre)
        o.poutre(p0+h,p1+h,.112,main,LAITON,.143)
        o.poutre(p0+Y*.215,p1+Y*.215,.141,pierre,BLOC,.219)
        nb=ceil((p0-p1).length/rythme)
        for j in range(nb):
            s=j/nb
            p=p0.lerp(p1,s)
            d=t.lerp(w,s).normalized()
            axes=equerre(d)
            poses.append((p,d))
            if bornes:
                o.bloc(p+Y*.478,(.251,1.121,.264),pierre,BLOC,axes)
                o.bloc(p+Y*1.062,(.366,.148,.366),main,GRÈS,axes)
                o.bloc(p+Y*.184,(.331,.374,.331),pierre,GRÈS,axes)
                o.bloc(p+Y*.96,(.309,.045,.308),metal,LAITON,axes)
            if colonnes:
                n=max(1,int((p0-p1).length/nb/.387))
                for k in range(1,n):
                    colonne=p0.lerp(p1,s+k/nb/n)
                    o.fut(colonne+Y*.216,colonne+Y*.886,.057,.05,metal,FER,6)
                    o.fut(colonne+Y*.296,colonne+Y*.496,.104,.049,pierre,GRÈS,6)
                    if k%2:
                        disque(o,colonne+Y*.784,Y,.072,.089,main,LAITON,6)
        if not colonnes:o.poutre(p0+Y*.603,p1+Y*.603,.051,metal,FER)
    if bornes:
        o.bloc(p1+Y*.486,(.256,1.222,.256),pierre,BLOC,equerre(w))
        o.bloc(p1+Y*1.073,(.324,.151,.323),main,GRÈS,equerre(w))
    return poses
