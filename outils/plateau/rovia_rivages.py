"""Appuis, stations au fil de l'eau et bouquets sur les rives du 004."""
from bisect import bisect_right
from fabrique_blender import *
from relief_jeu import Relief
from rovia_corniches import groupe, rideau
from rovia_ramees import ramee, couleur, arbre, poterie

CALCAIRES=("b6b6a7","c7cabd","b8bec3","d4cfb9","acb4b1")
ECORCES=("76533c","795944","674b40","91613a")
FEUILLES=("708737","859f3e","489444","5b8f31","789735","82ad32")


def angle(u):
    return atan2(u.z,u.x)


def avancer(t,p,u,cote=1.,maxi=140.,debut=0.):
    """Intersection réelle d'un rayon horizontal avec le maillage du jeu."""
    a=t.rive(p.x,p.z,u.x,u.z,maxi,cote,debut)
    if a is None:
        raise ValueError(f"Rive introuvable depuis {p} vers {u} à {cote} m")
    return point(a[0],cote,a[1])


class Bief:
    def __init__(self,t,k):
        self.t=t
        self.ligne=[point(x,1.,z) for x,z in t.plan["voies"][k]]
        self.s=[0.]
        for p,q in zip(self.ligne,self.ligne[1:]):
            self.s.append(self.s[-1]+(p-q).length)
        self.longueur=self.s[-1]

    def position(self,d):
        j=min(len(self.s)-2,max(0,bisect_right(self.s,d)-1))
        m=(d-self.s[j])/max(.001,self.s[j+1]-self.s[j])
        return self.ligne[j].lerp(self.ligne[j+1],m)

    def au(self,d,sens=1.):
        """Bord choisi en regardant dans le sens du trajet, +1 à gauche."""
        v=(self.position(d+1.25)-self.position(d-1.25)).normalized()
        return self.position(d),v,Y.cross(v)*sens

    def bord(self,d,sens=1.,cote=1.,rayon=138.):
        """Rend le point de contact puis la tangente et la normale vers l'eau."""
        p,v,u=self.au(d,sens)
        return avancer(self.t,p,u,cote,rayon),v,-u


def touffe(g,p,r,e=1.,a=None,fleuri=False):
    a=r.uniform(.0,tau) if a is None else a
    g.pose("fougeres","Palmure%d"%r.randrange(3),p-Y*.043,a,e,116)
    if fleuri:
        couleur(g,p-Y*.106,a,r,e*.739,r.choice([1,2,3,4,5]))
    elif e>.718:
        g.pose("frondes","CanopTapis%d"%r.randrange(4),p-Y*.043,a,e*.818,185)


def calotte(g,p,u,w,d,r,taille=1.,fleuri=False,portee=184,*,humide=False):
    """Dôme affleurant et fougères au nez d'une strate, normale +Z vers l'eau."""
    v=Y.cross(u)
    a=angle(v)
    n=max(1,int(round(w/2.016)))
    for i in range(n):
        t=p+v*w*((i+.5)/n-.5)
        e=taille*r.uniform(.747,1.123)
        z=t-u*d*r.uniform(.004,.163)
        modele="VireHumide%d" if humide else "Vire%d"
        g.pose("fougeres",modele%r.randrange(4),z,a+r.uniform(-.24,.24),
               (w/(2.07*n),e*r.uniform(.77,1.436),e),portee)
        if r.random()<.673:
            touffe(g,z+v*.189-u*d*.026,r,e,angle(u)+.243,fleuri)
        if r.random()<.494:
            g.pose("frondes","Canop%d"%r.randrange(6),z-u*d*.147,a,
                   (e*.868,e*.496,e*.846),portee*2)


def banquette(g,p,u,w,h,d,r,fleuri=False,sombre=False,nu=False,*,humide=False):
    """p en haut sur la lèvre, u tourné vers l'eau, d vers l'intérieur."""
    a=angle(u)
    q=p-Y*(h*.957)-u*d*.383
    g.pose("pierres","Falaise%d"%r.randrange(6 if sombre else 0,9 if sombre else 6),
           q,a-pi*.5,(w,h,d))
    if not nu:
        calotte(g,p,u,w*.861,d,r,min(1.37,max(.37,w*.214)),fleuri,humide=humide)


def projetee(g,p,a,h,largeur,jet,r,son=True):
    """Seuil en porte-à-faux et gradation des embruns à l'impact."""
    avant=radial(a)
    droit=Y.cross(avant)
    origine=p+Y*h
    w=max(2.4,largeur*.659)
    banquette(g,origine-avant*.38-Y*.22,avant,largeur*1.14,w,w*1.417,r,nu=True)
    for s in (-1,1):
        q=origine+droit*s*largeur*.681
        banquette(g,q+Y*r.uniform(-.618,.373),avant,w*.734,w*1.81,w*1.47,r)
    rideau(g,p,a,h,largeur,jet,r,son)


def pousse(g,o,p,u,r,e=1.,c=None):
    """Un tronc latéral, avec une cassure souvent visible depuis la barque."""
    v=Y.cross(u)
    couleur=r.choice(ECORCES)
    depart=p-u*e*.332-Y*e*.161
    pied=p+u*.396*e
    fourche=pied+u*e*.291+Y*e*.972
    o.courbe([depart,pied,fourche],[.183*e,.132*e,.112*e],couleur,TRONC,8,lisser=True)
    if c: c.fut(depart,fourche,.156*e,.12*e,couleur,PLEIN,7)
    for i in range(4):
        b=r.uniform(.163,.981)
        t=(i-1.36)*.629
        q=fourche+(u*b+v*t+Y*(1.021+r.uniform(-.418,.579)))*e
        j=fourche.lerp(q,.51)+u*e*.164-Y*e*.314
        o.courbe([fourche-Y*e*.045,j,q],[.087*e,.06*e,.014*e],couleur,TRONC,6,lisser=True)
        s=e*r.uniform(.931,1.36)
        g.pose("frondes","Canop%d"%r.randrange(5),q,r.uniform(.0,tau),(s,s*.68,s*.911),491)
        if i%2==1:
            z=j+v*e*t*.562+Y*e*.234
            o.courbe([j,z],.024*e,couleur,TRONC,5)
            g.pose("frondes","Canop%d"%r.randrange(5),z,r.uniform(.0,tau),(s*.748,s*.419,s*.709),331)


def jetee(g,o,c,p,v,l,w,r,liens=True):
    """Rampe basse de mise à l'eau, platelage élevé et extrémité accostable."""
    from rovia_pilotis import passerelle
    u=Y.cross(v)
    t=p+v*3.23+Y*.116
    passerelle(o,c,p,t,w,r,liens=False,bordure=False,piquets=False)
    fin=p+v*l+Y*.116
    passerelle(o,c,t,fin,w,r,liens=liens,bordure=liens,pas=3.116)
    return fin
