"""Coupe longitudinale de la graineterie et des passerelles flottantes d'Usco."""
from rovia_lieux import flotter

FLOT=9
ORIGINE=flotter(FLOT,.0,.0)
COTE=ORIGINE[1]
JARDIN=35.28
LARGEUR=16.95
PROFONDEUR=7.52
DEBUT=14.81
FIN=JARDIN-PROFONDEUR*.5


def ici(x,z):
    return tuple(round(t,4) for t in flotter(FLOT,x,z))


def axes():
    yield "usco_semences",[ici(x,z) for x,z in (
        (0.,5.811),(.0,4.637),(.0,2.799),(.0,1.63),
        (-1.428,1.04),(-1.424,-.312),(-.617,-.783),(.0,-1.546),
        (.0,-2.962),(.0,-5.844),(.0,-7.433),(.0,-10.754),(.0,-14.81),
        (.0,-16.416),(.0,-19.896),(.0,-23.314),(.0,-28.494),(.0,-31.443),
        (1.497,-33.16),(3.581,-33.559),(6.513,-33.361))]
    yield "usco_bambous",[ici(x,z) for x,z in (
        (6.513,-33.361),(6.183,-35.051),(4.376,-36.597),(2.149,-36.912),
        (-.478,-36.37),(-3.872,-35.757),(-5.674,-35.544),(-6.215,-33.453),
        (-3.848,-33.159),(-1.44,-33.447),(.0,-31.443))]


    def rampe(z):
        x,y,a=ici(.0,-z)
        t=max(0.,min(1.,(z-JARDIN-3.624)/(8.973-3.624)))
        return x,round(max(1.,y-t*.598),4),a
    yield "usco_eau",[rampe(z) for z in (36.4,38.812,41.214,43.273,45.706,49.39)]


def depuis_restaurant():
    """Reprendre les joints du tablier courbe du côté nord du restaurant."""
    from math import dist, sin, pi
    from rovia_lieux import USCO,amarres_usco
    a,b=amarres_usco()[3]
    n=3*max(1,round(dist(a,b)/2.76))
    return [USCO,*[(a[0],COTE+.644*sin(j*pi/n),a[2]+(b[2]-a[2])*j/n)
                  for j in range(n,-1,-1)],ici(0.,5.811)]


def postes():
    yield ("graineterie","La maison des semences",
           "Deux portes se font face. Sous la paille des combles, les graines sèchent entre les claies et les petits pots de terre.",
           ici(.0,.0),(-2032.76,-.118,1567.32))
    yield ("jardins_flottants","Les jardins flottants",
           "Les haricots grimpent aux arceaux de bambou. Des courges prennent le soleil sur des lits de roseaux au nord des douze maisons.",
           ici(6.513,-33.361),(-2031.46,.119,1567.32))


def coupe(batiment,lire):
    x,h,z=ORIGINE
    return batiment(lire,["usco_2","graineterie"],[x-4.468,z-3.34,x+4.468,z+3.34],
                    [(h,"Usco   ·   Maison des semences")],[])
