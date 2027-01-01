"""Chemin des saumures et courbe de marée. Les hauteurs se lisent sur les triangles du jeu."""
from functools import lru_cache
from math import ceil,cos,hypot,pi,radians,sin
from lexio_seuil_plan import Parcours

EAU=.55
SABLE=(325.,3950.)
AXE=(565.,3885.)
VUE=(770.,4280.)
SITE=(2180.,3250.)
SEL=17.676
DIGUE=1.872
ÉPAULE=15.956
CŒUR=(2180.,3248.)
RAYONS=((21.784,26.197),(38.663,42.68),(58.88,62.957),(76.736,80.882),(95.816,100.))
BORD=radians(52.)
LARGEUR=4.66
LACET=4.32
MERIDIAN=3899.7
COUTURE=4031.36
RACINE=3902.38
RAMPE=((770.,DIGUE,MERIDIAN-LARGEUR*.5+.047),(770.,8.876,3876.52),
       (770.,8.876,3873.47),(770.,ÉPAULE,3853.5))
BELVÉDÈRE=RAMPE+((770.,ÉPAULE,3847.98),(777.538,ÉPAULE,3847.98),(777.538,ÉPAULE,3852.287))
AMORCE=(678.,DIGUE+.013,RACINE-LARGEUR*.5+.047)
GRÈVE=(SABLE,(332.,3964.),(350.,3963.),(377.,3964.),(397.,3944.),(422.,3912.),(444.,3886.),
       (472.,3881.),(499.,3873.),(527.,3877.),AXE,(597.,3876.),(647.,3877.),(676.,3881.))
OUVERTURES=(884.,1104.,1304.,1524.,1734.,1934.,2054.)
PALIERS=(10,20,31,43,50)


def interpolation(a,b,t):
    return tuple(x+t*(y-x) for x,y in zip(a,b))


def point(sol,x,z):return x,sol.hauteur(x,z),z


@lru_cache(maxsize=2048)
def rive(sol,x):
    """Dernière ligne de sable avant l'eau libre, sans interpolation entre nappes."""
    a,b=3841.,4144.
    if not sol.hauteur(x,a)>EAU>=sol.hauteur(x,b):raise ValueError(("anse",x))
    for _ in range(14):
        z=.5*(a+b)
        if sol.hauteur(x,z)>EAU:a=z
        else:b=z
    return .5*(a+b)


def plateau(x):
    for t in (678.,770.,*OUVERTURES,2180.):
        if abs(x-t)<=10.:return t


def z_digue(sol,x):
    # La chaussée sort sur l'eau aux abords des caps. Paliers droits aux jonctions.
    def crête(x):
        return rive(sol,x)+3.44+1.23*sin(.025*x)+.474*cos(.061*x)
    t=min((678.,770.,*OUVERTURES,2180.),key=lambda i:abs(x-i))
    if abs(x-t)>23.:return crête(x)
    q={678.:RACINE,770.:MERIDIAN,2180.:COUTURE}.get(t)
    if q is None:q=crête(t)
    f=max(.0,min(1.,(abs(x-t)-10.)/13.))
    return q+(crête(x)-q)*f*f*(3.-2.*f)


def digue(sol):
    xs=sorted(set((675.,2183.,*range(678,2181,5),*OUVERTURES,770.,2180.)))
    return [(x,DIGUE,z_digue(sol,x)) for x in xs]


def départ(sol):
    x,y,z=AMORCE
    return [(x,y-.122,3879.411),(x,y,3888.121),AMORCE]


def éventail(angle,r,h=SEL):
    return CŒUR[0]+sin(angle)*r,h,CŒUR[1]+cos(angle)*r


def accès(sol):
    return [(2180.,sol.hauteur(2180.,3252.523)-.037,3252.523),
            (2180.,SEL,3248.+RAYONS[0][0]+.041)]


def boucle():
    # Deux rayons et deux anneaux se parcourent en continu.
    t=radians(26.)
    def arc(r,a,b):
        n=ceil(abs(b-a)*r/3.1)
        return [éventail(a+(b-a)*i/n,r) for i in range(n+1)]
    return arc(60.917,0.,t)+arc(96.904,t,-t)+arc(60.917,-t,0.)


def caniveau(x,z):
    return x+sin((z-3348.)*pi/682.)**2*(10.42*sin((z-3372.)*.026)+4.67*cos(.056*z))


def relever(sol,points,rayon,pente,marge=.32):
    """Rehausser à la pente admissible en mesurant toute la largeur de chacun des tronçons.

    Les deux extrémités sont imposées. Les nœuds intermédiaires peuvent monter. Les
    traverses à chaque demi-mètre suivent les changements d'inclinaison du terrain.
    """
    p=[list(t) for t in points]
    écarts=[]
    for a,b in zip(p,p[1:]):
        x,z=b[0]-a[0],b[2]-a[2]
        l=hypot(x,z)
        n=ceil(l/.615)
        écarts.append(pente*l)
        précédent=0.
        for j in range(n+1):
            t=j/n
            u,v=a[0]+t*x,a[2]+t*z
            haut=max(sol.hauteur(u+z*q/l,v-x*q/l) for q in (-rayon,-rayon*.5,0.,rayon*.5,rayon))
            suivant=(1.-t)*a[1]+t*b[1]
            précédent=max(précédent,haut+marge-suivant)
        if précédent>0:
            a[1]+=précédent
            b[1]+=précédent
    for indices in (range(1,len(p)),range(len(p)-2,-1,-1)):
        j=0 if indices.start==1 else len(p)-1
        for i in indices:
            p[i][1]=max(p[i][1],p[j][1]-écarts[min(i,j)])
            j=i
    for i in (0,-1):
        if abs(p[i][1]-points[i][1])>.001:raise ValueError(("Accès surélevé",i,p[i],points[i]))
    return list(map(tuple,p))


def saumure(sol):
    # D'une extrémité de l'éventail au raccord du ponton sur le rivage.
    p=[(2180.,SEL,3347.947),(2180.,13.686,3367.)]
    for z in range(3379,3980,12):
        x=caniveau(2180.,z)
        p.append((x,sol.hauteur(x,z)+.526,z))
    for z in (3985.,3991.,3999.,4007.,4016.,4021.):
        p.append((2180.,sol.hauteur(2180.,z)+.462,z))
    p.append((2180.,DIGUE,COUTURE-LARGEUR*.5+.051))
    for k in PALIERS:
        x,y,z=p[k]
        p[k+1]=(x,p[k+1][1],p[k+1][2])
    haut=list(relever(sol,p,2.421,.342,.26))
    for j,k in enumerate(PALIERS):
        x,y,z=haut[k]
        s=1 if not j%2 else -1
        h=max(sol.hauteur(x+s*i,z+t) for i in range(2,12) for t in range(1,12))+.477
        y=max(h,y,haut[k+1][1])
        haut[k:k+2]=[(x,y,z),(x,y,z+12.)]
    for k in range(1,len(haut)-1):
        for i in (k-1,k+1):
            if abs(haut[k][1]-haut[i][1])>.35*(abs(haut[k][2]-haut[i][2]))+.001:
                raise ValueError(("Débord de terrasse",k))
    return haut


def terrasses(chemin):
    for j,k in enumerate(PALIERS):
        x,y,z=chemin[k]
        s=1 if not j%2 else -1
        yield j,(x+s*6.643,y+.037,z+6.),s


def sel(sol):
    return accès(sol)+[éventail(0.,99.91)]


def pistes(sol):
    for k,i,nom in ((18,SABLE,"plage"),(19,VUE,"mer"),(31,SITE,"salines")):
        t=sol.plan["stations"][k]
        if tuple(t[1:3])!=i or t[4]!=nom:raise ValueError((k,nom))
    if abs(sol.plan["niveau_eau"]-EAU)>.001:raise ValueError("Marée du 007")
    return Parcours({"trace":sol.plan["voies"][10]})


ÉTALS=(79.,172.,293.,377.,509.,639.)


def étals(sol):
    route=pistes(sol)
    for i,s in enumerate(ÉTALS):
        sens=1 if i%2 else -1
        (x,z),(ux,uz),(vx,vz)=route.repère(s)
        a,b=vx*sens,vz*sens
        def poser(m,n,h=None):
            xx,zz=x+a*m-b*(n-8.371),z+b*m+a*(n-8.371)
            return xx,sol.hauteur(xx,zz) if h is None else h,zz
        # Le bord externe du sentier est très raide. Accès longitudinal par le côté.
        h=max(poser(m,n)[1] for m in (-4.2,0.,4.2) for n in (-2.133,0.,2.211))+.131
        y=min(poser(10.571,j)[1] for j in (2.173,3.415,4.637))-.071
        if abs(h-y)>.351*12.112:raise ValueError(("Pente de l'étal",i))
        yield i,poser(0.,0.,h),(a,b),[poser(10.571,3.415,y),poser(-1.541,3.415,h),
                                          poser(-2.87,3.415,h),poser(-2.87,1.411,h)]


TOUR=30.388
PERRON=40.667


def poste(s,t,r=PERRON,h=SEL):
    x,y,z=éventail(s*BORD,r,h)
    return x+s*t*cos(s*BORD),y,z-s*t*sin(s*BORD)


def visite():
    return [poste(-1,t,r,h) for t,r,h in (
        (-.033,PERRON,SEL),(19.17,PERRON,24.305),(21.944,PERRON,24.305),
        (39.391,PERRON,TOUR),(43.32,PERRON,TOUR),(43.32,44.683,TOUR),(40.41,44.683,TOUR))]
