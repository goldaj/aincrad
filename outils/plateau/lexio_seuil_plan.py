"""Coupe commune aux marches du 007 et à leur essai, dans le sens sortant de la voie 0."""
from math import hypot

SEUIL=(4192.,17.,-1056.)
VILLE=(3860.,180.)
DALLE=.025
ALTIER=5.965
PALIER=(ALTIER+DALLE)*.5
VOLÉE=((1.50,ALTIER),(9.45,PALIER),(11.31,PALIER),(19.26,DALLE))
AXE=6.26
LARGEUR=3.30
PAVAGE=(-11.2,11.2,-4.,22.4)


def direction(a,b):
    x,z=b[0]-a[0],b[1]-a[1]
    l=hypot(x,z)
    return x/l,z/l


SORTIE=direction(SEUIL[::2],(4189.47,-1050.96))
TRAVERS=(SORTIE[1],-SORTIE[0])


def monde(x,y,z):
    return (SEUIL[0]+x*TRAVERS[0]+z*SORTIE[0],SEUIL[1]+y,SEUIL[2]+x*TRAVERS[1]+z*SORTIE[1])


ARRIVÉE=monde(0.,0.,2.6)
REGARD=monde(0.,1.5,12.)
ARCADE=((12.46,0.,5.),(11.57,0.,5.),(11.2,DALLE,5.),(-11.2,DALLE,5.))
BELVÉDÈRE=(
    (0.,DALLE,2.60),(0.,DALLE,20.80),(-AXE,DALLE,20.80),
    *((-AXE,h,z) for z,h in reversed(VOLÉE)),
    (-AXE,ALTIER,.38),(0.,ALTIER,.38),(AXE,ALTIER,.38),
    *((AXE,h,z) for z,h in VOLÉE),(AXE,DALLE,20.85),(0.,DALLE,20.85),(0.,DALLE,2.60))



class Parcours:
    """Abscisse curviligne en mètres et côté signé de la route. Utilisable sans Blender."""
    def __init__(self,voie):
        self.trace=voie["trace"]
        if not self.trace or len(self.trace)<2:raise ValueError("Route sans portée")
        self.longueurs=[0.]
        self.rayons=[]
        for a,b in zip(self.trace,self.trace[1:]):
            self.longueurs.append(self.longueurs[-1]+hypot(b[0]-a[0],b[1]-a[1]))
            self.rayons.append(direction(a,b))
        self.distance=self.longueurs[-1]

    def repère(self,s):
        from bisect import bisect_right
        if s<0 or s>self.distance:raise ValueError(s)
        i=min(len(self.trace)-2,bisect_right(self.longueurs,s)-1)
        x,z=self.trace[i]
        t=s-self.longueurs[i]
        a,b=self.rayons[i]
        return (x+t*a,z+t*b),(b,-a),(a,b)

    def xy(self,s,x=0.):
        (a,b),(u,v),_=self.repère(s)
        return a+u*x,b+v*x

    def dernier(self,centre,rayon):
        # Intersection finale d'une voie aboutissant dans un bourg.
        def marge(s):
            x,z=self.xy(s)
            return hypot(x-centre[0],z-centre[1])-rayon
        a,b=0.,self.distance
        if marge(b)>0 or marge(a)<0:raise ValueError("Arrivée à reprendre")
        for t in range(32):
            h=(a+b)*.5
            if marge(h)>0:a=h
            else:b=h
        return a



VERDIA=(2810.,1720.)
VOLUPTA=(565.,3480.)
HALTES=(
    # Abscisse, rive, métier et couverture. Du côté droit, le front longe la route.
    ((112.,-1,0,1),(277.,1,1,2),(467.,-1,3,0),(675.,1,2,1),(866.,-1,4,2)),
    ((583.,1,3,2),(835.,-1,4,1),(1111.,-1,2,0),(1355.,1,0,2),
     (1587.,1,1,1),(1772.,-1,4,0),(2204.,-1,0,1),(3562.,1,2,2),
     (3821.,-1,3,1),(4029.,1,0,0),(4230.,-1,4,2),(4383.,1,1,1)))
PASSAGES=((186.,381.,776.),(504.,946.,1444.,2126.,2320.,3111.,3758.,4319.))
DÉTOUR=2710.


def voies(relief):
    a,b=(Parcours({"trace":relief.plan["voies"][i]}) for i in (0,1))
    inverse=Parcours({"trace":b.trace[::-1]})
    if a.trace[0]!=list(SEUIL[::2]) or a.rayons[0]!=SORTIE or b.trace[0]!=list(VILLE):
        raise ValueError("Aplombs ou angle du départ à revoir")
    if relief.plan["largeurs"][:2]!=[8.,8.]:raise ValueError("Largeur de rue à revoir")
    return ((a,53.,a.dernier(VILLE,330.)-8.),
            (b,b.distance-inverse.dernier(VILLE,330.)+8.,b.dernier(VOLUPTA,450.)-9.))


class Face:
    """Repère horizontal, x le long de la façade, z vers la route."""
    def __init__(self,relief,route,s,signe=1,écart=11.57):
        self.relief=relief
        (x,z),(ux,uz),(vx,vz)=route.repère(s)
        self.x=x+signe*ux*écart
        self.z=z+signe*uz*écart
        self.u=(vx*signe,vz*signe)
        self.v=(-ux*signe,-uz*signe)

    def xy(self,x,z):
        return self.x+x*self.u[0]+z*self.v[0],self.z+x*self.u[1]+z*self.v[1]

    def h(self,x,z):
        return self.relief.hauteur(*self.xy(x,z))

    def point(self,x,y,z):
        a,b=self.xy(x,z)
        return a,y,b


LAME=3.36
PIED=6.874
LARGES=(4.321,4.859,3.911,4.137,4.489)


def emprise(relief,route,halte):
    s,t,métier,couverture=halte
    rep=Face(relief,route,s,t)
    l=LARGES[métier]
    h=max(rep.h(x*l/4,z*LAME/3) for x in range(-4,5) for z in range(-3,4))+.163
    y=rep.h(0.,PIED)-.042
    if not -.01<h-y<1.297:raise ValueError(f"Accès de halte à reprendre à {s} m")
    return rep,l,h,y



# Passerelle des voiles, dans un repère transversal à la route.
ÉTAGE=15.81
AXE_PONT=25.77
PORTÉE=8.36
RIVE=11.64
DEMI_LARGEUR=1.652
TÊTE=22.74


def sites(relief):
    route=voies(relief)[1][0]
    i=route.trace.index(list(VERDIA))
    return (Face(relief,route,route.longueurs[i],1,0.),Face(relief,route,DÉTOUR,1,0.))


def escalier(rep,t):
    z=t*RIVE
    y=rep.h(z,-6.715)-.049
    p=(ÉTAGE+y)*.5
    return ((6.715,y,z),(14.023,p,z),(15.432,p,z),(TÊTE,ÉTAGE,z))


def suspension():
    return tuple((AXE_PONT,ÉTAGE-.798*(1.-(i/9)**2),PORTÉE*i/9) for i in range(-9,10))


def vent(rep):
    """Tracé dans le repère local de la passerelle."""
    return tuple(escalier(rep,-1))+((AXE_PONT,ÉTAGE,-RIVE),)+suspension()+(
        (AXE_PONT,ÉTAGE,RIVE),)+tuple(reversed(escalier(rep,1)))


def sol_local(rep,x,z):
    return rep.h(z,-x)


def position(rep,x,y,z):
    return rep.point(z,y,-x)



FLEUR=-21.44
SOUBASSEMENT=11.97
CYLINDRE=6.518
GRENIER=16.634


def corbeille(rep):
    return ((-6.913,sol_local(rep,-6.913,0.)-.036,0.),(FLEUR+CYLINDRE,SOUBASSEMENT,0.),
            (FLEUR-CYLINDRE,SOUBASSEMENT,0.),(-35.63,sol_local(rep,-35.63,0.)-.039,0.))


def meules(rep):
    def volée(t):
        return ((-4.763,sol_local(rep,-4.763,t*24.933)-.043,t*24.933),
                (-9.291,15.557,t*24.933),(-10.556,15.557,t*24.933),
                (-10.556,15.557,t*23.668),(-10.556,GRENIER,t*11.83))
    return volée(-1)+tuple(reversed(volée(1)))
