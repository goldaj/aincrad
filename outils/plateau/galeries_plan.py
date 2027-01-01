"""Profils métriques des cinq galeries du 006. Aucune dépendance à Blender.

L'axe est une suite [X,Y,Z] suivant chaque sommet d'origine des voies X,Z.
Les tailles réservent les enveloppes des maçonneries, avant mise en détail.
"""
from itertools import pairwise
from math import dist

VOIES=(1,3,5,16,17)
BOUCHES=((1,0),(1,-1),(3,0),(3,-1),(5,0),(5,-1),(16,0))
RACCORDS=((5,179,16,-1),(5,327,17,0))
GOSKAI=(212,269)
# Chaînages en mètres. Les valeurs négatives partent de la fin de la voie.
# Au plus fort de chaque pente, la traversée reste à moins de 20 %.
PENTES={
    1:((0,12),(7,12),(156,-6),(291,-6),(-7,13),(None,13)),
    3:((0,8.5),(7,8.5),(152,-8),(343,-8),(-7,9),(None,9)),
    5:((0,13),(7,13),(357,-36),(632,-36),(859,-27),(1186,-27),
       (1481,-39),(1669,-39),(1884,-36),(4049,-36),(4357,-28),
       (4531,-28),(4770,-36),(-8,11.5),(None,11.5)),
    16:((0,18),(7,18),(401,-36),(666,-36),(933,-29),(1178,-29),
        (1503,-40),(1662,-40),(1894,-36),(None,-36)),
    17:((0,-36),(126,-36),(338,-30),(444,-30),(672,-23),(None,-23)),
}
# Centre, demi-longueur du palier, demi-largeur extérieure et hauteur maximale.
SALLES={
    1:((102,11,7.8,9.3),(240,24,12.,14.),(337,11,7.4,9.)),
    3:((119,15,8.6,10.),(272,29,11.,13.),(384,12,8.5,9.4)),
    5:((166,21,9.8,12.),(330,28,12.,15.),(557,25,11.,13.),
       (826,20,10.,11.),(1109,41,16.,18.),(1302,17,10.,12.),
       (1553,25,12.5,15.),(1773,16,9.,11.),(1957,13,9.,10.),
       (2144,55,35.,26.),(2325,23,11.,14.),(2453,14,9.,11.),
       (3281,23,10.,13.),(3504,26,13.,16.),(3722,19,9.,11.),
       (3917,36,19.,17.),(4145,21,11.,13.),(4402,36,13.,15.),
       (4635,14,10.,11.),(4826,22,10.,12.),(4990,31,13.,14.)),
    16:((176,17,8.,9.2),(354,22,9.,11.),(553,31,13.,16.),
        (774,15,9.,10.),(927,13,9.,10.),(1197,46,16.,21.),
        (1391,14,10.,11.),(1617,22,11.,13.),(1815,19,9.6,12.),
        (1962,15,9.,11.),(2157,52,35.,26.)),
    17:((0,36,19.,17.),(174,19,9.5,11.),(389,28,12.,15.),
        (642,19,9.,11.),(826,43,24.,19.)),
}


def abscisses(ligne):
    s=[0.]
    for a,b in pairwise(ligne):
        s.append(s[-1]+dist(a,b))
    return s


def profil(ligne,paliers):
    """Raccord continu. Adoucir les deux bouts des pentes en conservant le palier."""
    chainage=abscisses(ligne)
    longueur=chainage[-1]
    cles=[(x if x>=0. else longueur+x,y) for x,y in paliers[:-1]]+[(longueur,paliers[-1][1])]
    if any(a>=b for (a,_),(b,_) in pairwise(cles)):
        raise ValueError("Paliers incompatibles avec la longueur du tracé")
    def hauteur(s):
        for (a,y),(b,h) in pairwise(cles):
            if s<=b:
                t=(s-a)/(b-a)
                # Transition parabolique sur 15 % de part et d'autre.
                k=.15
                f=t*t/(2*k) if t<k else 1-k-(1-t)**2/(2*k) if t>1-k else t-k*.5
                return round(y+(h-y)*f/(1-k),5)
        raise ValueError(s)
    return [[x,hauteur(s),z] for (x,z),s in zip(ligne,chainage)]


def axes(voies):
    """Accepte la liste stachion.voies ou les traces X,Z de la carte."""
    resultat={n:profil(voies[n],PENTES[n]) for n in VOIES}
    for a,j,b,k in RACCORDS:
        if resultat[a][j]!=resultat[b][k]:
            raise ValueError(f"{a} et {b} · vérifier la jonction")
    if any(resultat[5][i][1]!=-36. for i in GOSKAI):
        raise ValueError("Vérifier les seuils de Goskai")
    return resultat


def bouches(voies):
    """(voie, indice, x, y, z, ux, uz). La direction pointe vers l'intérieur."""
    lignes=axes(voies)
    sorties=[]
    for n,i in BOUCHES:
        a=lignes[n][i]
        b=lignes[n][1 if i==0 else -2]
        longueur=dist(a[::2],b[::2])
        sorties.append((n,i,*a,(b[0]-a[0])/longueur,(b[2]-a[2])/longueur))
    return sorties


def emprise(n,s):
    """Demi-largeur et hauteur du parement à l'abscisse curviligne en mètres."""
    r,h=5.5,7.
    for centre,demi,largeur,haut in SALLES[n]:
        t=max(0.,min(1.,1.-(abs(s-centre)-demi)/max(22.,largeur*1.14)))
        t=t*t*(3.-2.*t)
        r=max(r,5.5+t*(largeur-5.5))
        h=max(h,7.+t*(haut-7.))
    return round(r,5),round(h,5)


def gabarits(voies):
    """Listes [x,y,z,demi-largeur,hauteur]. L'emprise de Goskai est à part."""
    return {n:[[*p,*emprise(n,s)] for p,s in zip(ligne,abscisses(voies[n]))]
            for n,ligne in axes(voies).items()}
