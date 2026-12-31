"""Profil commun à la câblerie, au déplacement des bennes et au plan du 005.

Le tracé est une création du projet. Les portées sont en mètres horizontaux.
Chaque intervalle tendu suit une parabole raccordée aux galets aux appuis.
Le mouvement consomme la longueur dans l'espace, y compris les demi-tours.
"""
from math import cos, sin, pi, dist

BAS=(-5.923,36.768)
HAUT=(-32.470,284.28)
RAYON=2.847
LONGUEUR=dist(BAS,HAUT)
VX=(HAUT[0]-BAS[0])/LONGUEUR
VZ=(HAUT[1]-BAS[1])/LONGUEUR
AXES=(.0,63.839,150.45,LONGUEUR)
COTES=(30.188,39.212,49.636,59.6)
FLECHES=(1.614,2.658,2.93)
QUAI=53.4


def position(s,t=.0):
    return BAS[0]+s*VX+t*VZ,BAS[1]+s*VZ-t*VX


def intervalle(i,s):
    longueur=AXES[i+1]-AXES[i]
    t=(s-AXES[i])/longueur
    dy=COTES[i+1]-COTES[i]
    dh=FLECHES[i]*4.
    return COTES[i]+t*dy-dh*t*(1.-t),(dy+dh*(2*t-1.))/longueur


def courbe(y,a,z,b,x,longueur):
    t=x/longueur
    return y+(3.-2.*t)*t*t*(z-y)+t*(1.-t)*longueur*(a*(1.-t)-b*t)


def altitude(s):
    if s<=0.: return COTES[0]
    if s>=LONGUEUR: return COTES[-1]
    i=next(i for i in range(3) if AXES[i]<=s<AXES[i+1])
    debut=1.782 if i else 5.716
    fin=1.782 if i<2 else 6.884
    a,b=AXES[i],AXES[i+1]
    if s<a+debut:
        pente=.0 if not i else .5*(intervalle(i-1,a)[1]+intervalle(i,a)[1])
        return courbe(COTES[i],pente,*intervalle(i,a+debut),s-a,debut)
    if s>b-fin:
        pente=.0 if i==2 else .5*(intervalle(i,b)[1]+intervalle(i+1,b)[1])
        return courbe(*intervalle(i,b-fin),COTES[i+1],pente,s-b+fin,fin)
    return intervalle(i,s)[0]


def parcours():
    def pt(s,t,y=None):
        x,z=position(s,t)
        return tuple(round(v,5) for v in (x,altitude(s) if y is None else y,z))
    ligne=[]
    for i,(a,b) in enumerate(zip(AXES,AXES[1:])):
        ss={a+(b-a)*j/38. for j in range(38)}
        for j in range(1,11):
            ss.add(a+j*(.568 if not i else .181))
            ss.add(b-j*(.711 if i==2 else .181))
        # Un point doublé engendrerait un segment nul dans le tube Blender.
        for s in sorted(ss):
            if not ligne or s-ligne[-1]>.079: ligne.append(s)
    ligne.append(LONGUEUR)
    c=[pt(s,RAYON) for s in ligne]
    passage=[len(c)-1]
    def tourner(s,y,sens):
        for j in range(1,49):
            a=pi*j/48.
            c.append(pt(s+sens*RAYON*sin(a),sens*RAYON*cos(a),y))
        passage.append(len(c)-1)
    tourner(LONGUEUR,COTES[-1],1.)
    c.extend(pt(s,-RAYON) for s in reversed(ligne[:-1]))
    passage.append(len(c)-1)
    tourner(.0,COTES[0],-1.)
    assert c[0]==c[-1]
    d=[.0]
    for p,q in zip(c,c[1:]):
        assert .063<dist(p,q)<2.733
        d.append(d[-1]+dist(p,q))
    return dict(points=c,stations=[pt(s,0.) for s in (0.,LONGUEUR)],
                jalons=[round(d[j],6) for j in passage],rayon=RAYON,
                vitesse=2.461,compte=14)


def acces(d,ajouter):
    d["cable_005"]=parcours()
    d["levee_005"]=[position(s) for s in AXES]
    ajouter("quai",54.21,[(-7.3,287.25),(-7.3,280.97),(-10.492,280.97),
                          (-23.3,280.97),(-31.997,280.97),(-31.997,278.012)])
    ajouter("depot",54.21,[(-31.997,278.012),(-36.71,278.012),(-36.71,282.13),
                           (-36.71,284.864),(-33.167,284.864)])
    x,z=position(0.)
    ajouter("tambour",10.01,[(0.,46.),(-5.57,45.61),(x,40.44),(x-2.673,39.26),
                             (x-2.951,z),(x-2.424,34.536),(x,33.853),
                             (x+2.641,34.409),(x+2.923,z),(x+2.419,39.486),(x,40.44)])
