"""Plans locaux, trajets et gabarits des cinq détours du 008."""
from math import atan2,cos,sin,pi,tau,dist

CENTRES={11:(-1750.,695.),19:(1470.,-475.),20:(-1350.,-1780.),27:(2080.,260.),29:(-2470.,930.)}
RAYONS={11:63.,19:77.,20:71.,27:88.,29:76.}
SENTIERS={11:(6,7),19:(5,),20:(7,),27:(5,),29:(6,)}
ENTRÉE=atan2(-37.13,-25.08)
H=38.
SOMMET=83.462
R=11.888
TOUR=56
N=TOUR*2
P=38.056
HAUT=43.064
JARDIN=15.99
DALLE=28.74


def monde(i,x,y,z):
    a,b=CENTRES[i]
    if i==20:
        c,s=cos(ENTRÉE),sin(ENTRÉE)
        x,z=c*x-s*z,s*x+c*z
    return a+x,y,b+z


def degrés():
    """Un chemin double autour du même tronc et une traverse en S au sommet.

    Les deux volées se croisent en plan seulement. Les repos sont intercalés
    sur des demi-tours pour assurer une garde régulière d'une branche à l'autre.
    """
    repos={0,1,N-1,*range(14,N,14)}
    y=H-.028
    v=[]
    for j in range(N+1):
        a=j*tau/TOUR
        v.append((R*cos(a),y,R*sin(a)))
        if j==0:y=H+.103
        elif j<N and j not in repos:y+=(SOMMET-H-.103)/(N-len(repos))
    if abs(y-SOMMET)>.0001:raise ValueError("Nombre de marches")
    bout=[(R,SOMMET,1.462),(11.31,SOMMET,2.973),(10.063,SOMMET,3.988),
          (8.373,SOMMET,4.212),(5.579,SOMMET,3.421)]
    v+=bout
    return v+[(0.,SOMMET,0.)]+[(-x,h,-z) for x,h,z in reversed(v)]


def spirale():
    return [monde(20,*p) for p in degrés()]


def balcons(s):
    return [monde(19,s*x,y,z) for x,y,z in (
        (12.,P,-10.65),(21.,40.56,-10.65))]


def élévation(s):
    return [monde(19,s*24.,y,z) for z,y in ((-8.881,40.56),(.394,HAUT))]


def roc():
    return [monde(29,x,y,z) for x,y,z in ((-6.,16.039,0.),(-10.,16.659,0.),
        (-21.,20.082,0.),(-24.,20.082,0.),(-36.,23.747,0.),(-39.,23.747,0.),(-54.,DALLE,0.))]


def jardin():
    return [monde(27,x,y,0.) for x,y in ((5.,15.338),(11.,JARDIN))]



def galeries():
    def l(*points):return [monde(19,*t) for t in points]
    yield l((0.,P,-18.942),(0.,P,0.),(0.,P,18.942))
    yield l((0.,P,0.),(-11.,P,1.56),(-11.,P,7.26),(-19.,P,7.26),(-19.,P,5.298),
            (-24.,P,5.298),(-24.,P,0.),(-27.7,P,0.))
    yield l((0.,P,0.),(15.,P,0.),(15.,P,-6.76),(21.,P,-6.76),(24.,P,0.),(27.7,P,0.))
    for s in (-1,1):
        a,b=balcons(s),élévation(s)
        yield l((0.,P,-10.65))+a+l((24.*s,40.56,-10.65))+b+l((24.*s,HAUT,8.94),(22.489*s,HAUT,8.94))


def roseraie():
    a=jardin()
    yield a
    def point(x,z):return monde(27,x,JARDIN,z)
    yield [a[-1],point(30.,0.)]
    yield [point(36+6*cos(t*tau/32),6*sin(t*tau/32)) for t in range(33)]
    for j in (-1,0,1):
        a,b=cos(j*pi*.5),sin(j*pi*.5)
        yield [point(36+6*a,6*b),point(36+21.*a,21.*b)]


def sous_bois(sol):
    a=[(0.,0.),(8.,5.3),(8.,12.123)]
    a += [(8.+10.68*sin(t*tau/42),25.-10.68*cos(t*tau/42)) for t in range(43)]
    pts=[]
    for p,q in zip(a,a[1:]):
        n=int(dist(p,q)/.652)+1
        for j in range(n):
            x,z=[u+j*(v-u)/n for u,v in zip(p,q)]
            x,_,z=monde(11,x,0.,z)
            pts.append((x,sol.hauteur(x,z),z))
    x,_,z=monde(11,a[-1][0],0.,a[-1][1])
    pts.append((x,sol.hauteur(x,z),z))
    return pts
