"""Dernier village. Paramètres des logis du plan et trajets en mètres.

Le puits (482) termine la piste du débarcadère. Aucune fabrication
Blender n'est nécessaire pour retrouver la position d'une porte.
"""
from math import cos, sin

GROUPES=((483,491),(491,499),(499,506),(506,512))
PUITS=(-850.,4160.)
DALLES=19.884
PLANCHER=19.923
VOILERIE=486
FOURNIL=490
RELAIS=483
OUVERTS=(VOILERIE,FOURNIL,RELAIS)
ARBRES=(497,504,505)
GRENIERS=(488,492,509,510)
MAISONS=tuple(i for i in range(483,512) if i not in ARBRES)
TOITS_RONDS=GRENIERS+(VOILERIE,487,498,501,506)
GUET=(485,491,494,503,511)


def coque(i):
    indice=next(k for k,(a,b) in enumerate(GROUPES) if a<=i<b)
    return "coques_du_village_%d"%indice


def adresse(plan,i):
    motif,x,z,w,l,a=plan["batiments"][i]
    attendu="arbre" if i in ARBRES else "grenier" if i in GRENIERS else "toit"
    if motif!=attendu or not (482<i<=511 and abs(x-PUITS[0])<100. and abs(z-PUITS[1])<100.):
        raise ValueError(f"Vérifier l'adresse du dernier village · {i} {motif}")
    return x,z,w,l,a


def ici(plan,i,droite=0.,avant=0.):
    """Coordonnées depuis le milieu de la façade. L'avant donne sur la rue."""
    x,z,_,l,a=adresse(plan,i)
    return [round(x+cos(a)*droite-sin(a)*(l*.5+avant),4),
            round(z+sin(a)*droite+cos(a)*(l*.5+avant),4)]


def dehors(x,z):
    return [round(PUITS[0]+x,4),round(PUITS[1]+z,4)]

def salle(plan,i,x,z):
    return ici(plan,i,x,z-adresse(plan,i)[3]*.5)


def cheminee(w,l):
    """Le tuyau du four suit l'aplomb du conduit, jusque sous le toit."""
    return -w*.237,-l*.284


def entrees(d):
    # Le perron et la première latte appartiennent tous deux au parcours.
    # Les trois départs rejoignent la voie du débarcadère, sans saut entre les contrôles.
    for i,nom,approche,interieur in (
        (VOILERIE,"voilerie",[(-2.01,2.38),(-5.3,5.02),(-9.84,8.77)],
                           [(.0,3.54),(-2.7,2.788),(-4.6,1.119),(-6.619,-.366),(-6.161,-2.36)]),
        (FOURNIL,"fournil",[(.0,-15.),(1.,-18.33)],
                           [(.0,3.484),(-.978,1.901),(-1.162,.078),(-.024,-1.873),(1.24,-3.04)]),
        (RELAIS,"relais",[(-2.224,2.685),(.8,4.16),(3.3,5.219),(6.782,5.812),(10.981,7.282)],
                           [(.0,3.59),(-.388,1.938),(.0,.22),(1.12,-1.954),(1.106,-3.176)])):
        dehors0=[dehors(*p) for p in approche]+[ici(d,i,.0,av) for av in (5.,2.,.514)]
        dedans=[ici(d,i,.0,-.418)]+[salle(d,i,*p) for p in interieur]
        if i==FOURNIL:
            debut=[d["voies"][13][-3],dehors(3.136,-10.761)]
            cotes=[DALLES]*2
        else:
            debut=[d["voies"][13][-1],dehors(-1.309,1.511)]
            cotes=[DALLES+.101]*2
        yield i,nom,debut+dehors0+dedans,cotes+[DALLES]*len(dehors0)+[PLANCHER]*len(dedans)


def vues(d):
    for i,nom,titre,texte,debut,cible,lever in [
        (VOILERIE,"voilerie","La voilerie",
         "Au sol, les traits de craie donnent la coupe. Le patron se poursuit sous les lés du dernier triangle rouge.",
         (-4.6,1.119),(3.64,-1.892),-.184),
        (FOURNIL,"fournil","Le fournil",
         "Les pains refroidissent sur les claies. Sous le conduit des deux cheminées, la sole a gardé sa chaleur.",
         (-.978,1.901),(-2.741,-3.322),-.014),
        (RELAIS,"relais","Le relais des pilotes",
         "Des chevilles de couleur gardent la trace des caps suivis pendant la traversée. Une carte occupe la table sous les fenêtres.",
         (.0,3.59),(.0,-4.601),.024)]:
        x,z=salle(d,i,*debut)
        a,b=salle(d,i,*cible)
        yield nom,titre,texte,(x,PLANCHER,z),(a,lever,b)
