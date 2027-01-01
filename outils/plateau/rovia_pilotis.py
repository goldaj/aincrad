"""Charpente assemblée sur le fil de l'eau. Repère de jeu et mètres."""
from fabrique_blender import *

ACAJOU="80523b"
CIRE="bd8858"
SABLE="eac490"
TECK=["a86c41","99623f","b98354","ba7844","a46844","906144","ac734b","af794f","bc8956"]


def rondin(o,p,axe,longueur,r,ton,bout=True,n=10):
    """Tranche claire, cernes alignés sur le fil du bois et fissure du cœur."""
    a,b=p-axe*longueur*.5,p+axe*longueur*.5
    o.fut(a,b,r,r*.973,ton,TRONC,n)
    if not bout: return
    u=axe.cross(Y)
    if u.length<.05: u=axe.cross(X)
    u.normalize()
    v=u.cross(axe)
    for s in (-1,1):
        q=p+axe*s*(longueur*.5+.002)
        disque(o,q,axe,r*.877,.011,SABLE,BOIS,n)
        for k in (.491,.693):
            anneau(o,q+axe*.011*s,u,v,r*k,.005,CIRE,BOIS,n)
        o.poutre(q+axe*s*.012+u*r*.134,q+axe*s*.012+u*r*.741+v*r*.216,.009,ACAJOU,TRONC)


def pieu(o,p,haut=1.137,r=.131,ton=ACAJOU,prof=1.091,lien=True,dore=False):
    a=p+Y*haut
    o.fut(p-Y*prof,a,r*1.127,r,ton,TRONC,11)
    disque(o,a+Y*.006,Y,r*.849,.019,SABLE,BOIS,11)
    for t in (.191,.733):
        anneau(o,a+Y*.016,X,Z,r*t,.005,CIRE,BOIS,10)
    if lien:
        for i in range(5):
            anneau(o,a-Y*(.127+.037*i),X,Z,r*1.092,.022,CORDAGE,BOIS,12)
    if dore:
        for y in (.059,.352):
            disque(o,a-Y*y,Y,r*1.14,.043,OR,LAITON,10)
    return a


def passerelle(o,c,a,b,largeur,r,arche=.0,liens=True,pas=2.76,bordure=True,piquets=True,ton=None,
               tasseau=.251,profond=1.416,*,depart_partage=False):
    """Passerelle courbe entre deux cotes. La surface d'appui interpole la
    ligne haute des planches, y compris au sommet et sur les accostages.
    """
    v=(b-a)
    v.y=0.
    l=v.length
    v.normalize()
    u=Y.cross(v)
    n=max(1,int(round(l/tasseau)))
    nb=max(1,int(round(l/pas)))
    def centre(t):
        return a.lerp(b,t)+Y*(sin(pi*t)*arche)
    def cote(t,s):
        return centre(t)+u*s*(largeur*.5-.089)
    for i in range(n):
        q=centre(i/n)
        q1=centre((i+1)/n)
        axe=(q1-q).normalized()
        normal=axe.cross(u)
        o.bloc((q+q1)*.5-normal*.06,(largeur+r.uniform(.0,.082),.12,(q1-q).length-.011),
               r.choice(ton or TECK),BOIS,(u,normal,axe))
        if i%2==0:
            for s in (-1.,1.):
                disque(o,(q+q1)*.5+u*s*(largeur*.5-.247),normal,.016,.009,FER_NOIR,FER,6)
    for i in range(nb*3):
        q=centre(i/(nb*3))
        q1=centre((i+1)/(nb*3))
        ruban(c,q,q1,u,largeur,ACAJOU,PLEIN)
        for s in (1.,-1.):
            e=u*s*(largeur*.5-.291)-Y*.228
            o.poutre(q+e,q1+e,.232,FONCE,BOIS,.18)
            if bordure:
                t=u*s*(largeur*.5-.062)+Y*.065
                o.poutre(q+t,q1+t,.129,ACAJOU,BOIS,.121)
                c.poutre(q+t,q1+t,.142,ACAJOU,PLEIN,.113)
    if piquets:
        for s in (-1.,1.):
            for i in range(nb+1):
                q=cote(i/nb,s)
                h=1.138+r.uniform(-.041,.046)
                # Au raccord, un seul pieu et un seul fond. Les deux hauteurs
                # de contact et le tirage des piquets suivants restent intacts.
                nouveau = i>0 or not depart_partage
                if nouveau:
                    pieu(o,q,h,.131,prof=profond)
                c.fut(q-Y*.352,q+Y*h,.15,.142,FONCE,PLEIN,9,fermer_debut=nouveau)
                if i<nb and liens:
                    q1=cote((i+1)/nb,s)
                    cable(o,q+Y*(h-.228),q1+Y*.918,.224,.036,CORDAGE,13)
                    c.poutre(q+Y*.757,q1+Y*.757,.267,FONCE,PLEIN,.072)
    return u


def radeau(o,p,u,w,d,r,front=False):
    """Double train de grumes et platelage rapporté. La cote p correspond
    à la face supérieure, les troncs inférieurs traversent le plan d'eau.
    """
    v=u.cross(Y)
    n=round(w/.546)
    for j in range(n):
        q=p+u*w*((j+.5)/n-.5)
        taille=d+r.uniform(.12,.527)
        rondin(o,q-Y*.484,v,taille,w/n*.5,r.choice(TECK),j%3==0 or front)
    for s in (-1,1):
        q=p+u*s*(w*.5-.066)
        rondin(o,q-Y*.287,v,d+.571,.201,r.choice(TECK))
        for j in range(6):
            a=p+v*s*(d*.5-.118)
            h=.296 if j!=5 else .267
            if j==0:
                rondin(o,a-Y*.274,u,w+.168,.174,ACAJOU)
                continue
            b=a+u*(j-3)*w*.193
            for k in (-1,0,1):
                anneau(o,b-Y*h+u*(.044*k),v,Y,.201,.024,CORDAGE,BOIS,12)
        for k in range(5):
            b=q+v*d*.218*(k-2)
            pieu(o,b,.214,.164,prof=.877)
    n=round(d/.286)
    for j in range(n):
        q=p+v*d*((j+.5)/n-.5)-Y*.063
        a=r.uniform(-.163,.176)
        for s in (-1.,1.):
            longueur=w*(.5-s*a)-.331
            t=q+u*(w*a+s*longueur*.5)
            o.bloc(t,(longueur-.014,.126,d/n-.012),r.choice(TECK),BOIS,(u,Y,v))
            if j%3==0:
                for k in (-1.,1.):
                    disque(o,t+u*k*(longueur*.5-.096)+Y*.062,Y,.016,.012,FER_NOIR,FER,6)
    # Quatre pieux d'amarrage. Les attaches sont visibles au ras de la coque.
    for s in (-1.,1.):
        for j in (-1.,1.):
            a=p+u*s*(w*.5-.181)+v*j*(d*.5-.327)
            pieu(o,a,1.087,.174,ACAJOU)
            for i in range(3):
                anneau(o,a-Y*(.143+.054*i),X,Z,.304,.033,CORDAGE,BOIS,12)


def bassin(c,p,u,w,d):
    c.bloc(p-Y*.363,(w,.726,d),FONCE,PLEIN,equerre(u))
