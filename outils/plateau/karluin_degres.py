"""Cinq volées tournant autour du vieux guet de la place de Karluin.

Les coins indiquent le centre des paliers, jamais le sommet d'une marche.
Le jeu, les plans de contrôle et les limons partagent ces cotes en mètres.
"""
from math import dist

COINS=((663.91,3741.202),(679.584,3741.202),(679.584,3755.873),(663.91,3755.873))
PALIER=1.799
HAUTEUR=.171
NOMBRES=(36,33,36,33,36)
MARCHE=19.+sum(NOMBRES)*HAUTEUR
TERRASSE=(673.911,3748.668)


def tours():
    y=19.
    for k,n in enumerate(NOMBRES):
        a,b=COINS[k%4],COINS[(k+1)%4]
        l=dist(a,b)
        assert .27<(l-2*PALIER)/n<.39
        assert n*HAUTEUR/(l-2*PALIER)<.53
        u,w=(b[0]-a[0])/l,(b[1]-a[1])/l
        d=(a[0]+u*PALIER,y,a[1]+w*PALIER)
        y=round(y+n*HAUTEUR,5)
        f=(b[0]-u*PALIER,y,b[1]-w*PALIER)
        yield k,d,f,n
    assert abs(y-MARCHE)<.00001


def itineraire():
    p=[(657.618,19.,3742.117),(663.91,19.,3742.117)]
    for k,d,f,n in tours():
        x,z=COINS[k%4]
        p.extend([(x,d[1],z),d,f])
    p.extend([(679.584,MARCHE,3741.202),(679.584,MARCHE,3748.668),
              (TERRASSE[0],MARCHE,TERRASSE[1])])
    return [[round(v,5) for v in q] for q in p]


def marche(d,ajouter):
    ajouter("gradins",19.775,[(x,z) for x,_,z in itineraire()])
    ajouter("etals",19.773,[(731.25,3739.1),(758.49,3739.761),(776.88,3740.1),(822.5,3741.13)])
    ajouter("cuirs",19.719,[(742.133,3712.865),(742.133,3719.76),(742.133,3730.)])
    ajouter("fruits",19.713,[(786.132,3750.),(786.132,3756.251),(786.132,3761.989)])
    ajouter("teintures",19.775,[(731.25,3710.04),(770.38,3710.04)])
    ajouter("loges",19.772,[(776.88,3764.941),(815.,3764.941)])
