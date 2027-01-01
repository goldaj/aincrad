"""Départs et trajets propres à la réalisation 3D, en complément des points de l'atlas."""
from __future__ import annotations

import json
from math import cos, sin, pi, dist
from pathlib import Path



MEULE=[
    (-773.,1.14,-3680.),(-774.,1.734,-3690.),(-779.,2.071,-3701.),
    (-779.,2.109,-3713.),(-775.,1.778,-3724.4),(-772.,1.453,-3734.817),
    (-768.,1.453,-3736.38),(-761.,1.453,-3736.38),(-756.,1.453,-3734.87),
    (-752.,1.49,-3730.),(-748.71,1.719,-3725.73),(-748.2,1.719,-3718.43),
    (-750.27,1.719,-3713.29),(-750.27,1.72,-3709.744)]

USCO=(-2030.,1.58,1610.)


def maison_usco(i):
    t=(i%12)*pi/6.
    return round(USCO[0]+43.2*cos(t),2),USCO[1],round(USCO[2]+43.2*sin(t),2),t+pi*.5


def flotter(i,dx,dz,cote=1.58):
    x,h,z,a=maison_usco(i)
    return (x+dx*cos(a)-dz*sin(a),cote,z+dx*sin(a)+dz*cos(a))


def rives_usco(i):
    return flotter(i,6.961,5.811),flotter(i+1,-6.961,5.811)


def amarres_usco():
    return [(flotter(i,.0,7.172),flotter(i,.0,43.2-(12.553 if i%2==0 else 10.221)))
            for i in [0,3,6,9]]


def trace(points):
    return [[round(x,4),round(z,4)] for x,y,z in points]


def quai_usco(d):
    # Le trait de liaison de la V1 se termine au centre du hameau. Le
    # cheminement précis passe par le flanc de la cabane du nord-est.
    v=d["voies"][7]
    n=v.index([-1974.73,1583.27])
    d["voies"][7]=v[:n+1]+trace([flotter(11,5.364,z) for z in (-16.642,-13.471,-7.172,5.811)]+[
            *rives_usco(11),flotter(0,0.,5.811),*amarres_usco()[0],USCO])
    d["detours"]["usco"]=trace([q for i in range(12) for q in
        [flotter(i,.0,5.811),*rives_usco(i)]]+[flotter(0,.0,5.811)])
    for i,(a,b) in enumerate(amarres_usco()[1:],1):
        d["detours"]["flottant%d"%i]=trace([flotter(i*3,.0,5.811),a,b,USCO])


def vire(t):
    angle=(114.-59.*t)*pi/180.
    h=1.145+14.726*max(.0,min(1.,(t-.046)/.843))
    s=max(.0,min(1.,(t-.638)/.36))
    rayon=30.83+2.55*sin(pi*t)+3.71*s*s*(3.-2.*s)
    return (rayon*cos(angle)-1080.,h,rayon*sin(angle)-4140.)


# La cible visée et l'appui sont enregistrés séparément. Les indices restent
# permanents, même si les groupes de la carte changent d'ordre.
def au_bord():
    x,y,z=vire(1.)
    a=55.*pi/180
    return (x-1.826*cos(a),y,z-1.826*sin(a))


VIRE=au_bord()
DETOURS=[
    ("vire","Balcon des embruns","Une corniche monte entre la nappe et la pierre. Le passage redescend jusqu’à la barque, au sud de l’îlot.",
     (*VIRE,-1080.,-4141.,-.343)),
    ("gondoles","Arc des gondoles","Les proues encadrent la grande arche. Derrière elle, le campanile marque l’approche du bassin.",
     (1040.46,1.,-3029.081,1039.518,-2987.,.185)),
    ("palan","Sous le palan","Une barque d’ivoire attend au fond de la cale. Les marches de l’atelier remontent vers les quais.",
     (967.394,1.48,-2691.67,963.316,-2692.281,-.391)),
    ("entree_nord","La ville sur l’eau","Depuis la rivière, le canal passe entre les débarcadères et rejoint la place de transfert.",
     (1040.,1.,-3243.,1040.73,-3185.,.124)),
    ("joncs","L’anse des roseaux","Contre le jour, les amarres et les toits de chaume découpent les chutes du croissant.",
     (*flotter(9,6.669,5.121),-1989.,1596.,.044)),
    ("cuisine","La table d’Usco","Au centre de l’anneau, la salle du restaurant reste ouverte sur les quatre pontons.",
     (-2030.36,1.58,1617.325,-2027.7,1608.758,-.064)),
    ("terrasse","Blocs de granit","Passé le ponton, les volées du jardin montent vers les verrières et la porte du château.",
     (2610.,2.511,2846.74,2610.,2682.,.153)),
    ("bains","Bains du couchant","La plage du bord ouest se devine entre les colonnes. Un escalier donne sur ce balcon depuis le jardin.",
     (2518.773,16.716,2690.273,1891.,2730.,-.073)),
    ("citrons","Quai des citrons","Au bout de la rampe, un appontement donne sur le pont fleuri et le campanile. Une voie reste libre entre les deux files de bateaux.",
     (1047.153,1.286,-3017.194,1037.9,-2987.,.139)),
    ("rideau","Sous la chute","Le platelage rase la paroi et passe entre la roche et la cascade des Aulnes. L’autre rive mène à un reposoir sous les glycines.",
     (-767.35,1.453,-3736.38,-792.17,-3694.184,.084)),
    ("noria","Roue des Aulnes","Une roue à godets élève l’eau dans la rigole de pierre. En longeant les pieux à l’est, on atteint les passerelles derrière la chute.",
     (-813.71,1.,-3681.446,-791.94,-3692.51,.224)),
    ("pluies","Passerelle des pluies","Au creux du tablier, entre deux pylônes de cuivre, le sentier surplombe la première vasque de l’oratoire.",
     (-3894.67,15.774,-102.77,-3883.84,2.77,.066)),
    ("pluvium","Vasque de cuivre","Dans l’oratoire, douze chaînes de pluie conduisent l’eau de la corniche aux bassins. Le cuivre est percé au sommet du toit.",
     (-3870.469,19.057,75.471,-3870.,70.,.106)),
]


class Ligne:
    """Lire les distances en mètres le long d'un tracé de la carte."""
    def __init__(self,points):
        from itertools import accumulate,pairwise
        self.xy=points
        self.s=list(accumulate((dist(a,b) for a,b in pairwise(points)),initial=0.))

    def point(self,d):
        from bisect import bisect_right
        i=max(0,min(len(self.xy)-2,bisect_right(self.s,d)-1))
        t=(d-self.s[i])/max(.001,self.s[i+1]-self.s[i])
        return tuple(v*(1-t)+w*t for v,w in zip(self.xy[i],self.xy[i+1]))

    def travers(self,d,largeur=.0,longueur=.0,base=9.):
        x,z=self.point(d)
        a,b=self.point(d-base)
        h,k=self.point(d+base)
        l=dist((a,b),(h,k))
        ux,uz=(k-b)/l,(a-h)/l
        return (round(x+largeur*ux-longueur*uz,4),round(z+largeur*uz+longueur*ux,4))

    def visee(self,d,s,h,x,z,tangage):
        a,b=self.travers(d,s)
        return a,h,b,*self.travers(d,x,z),tangage


def sous_le_lac(d):
    t=Ligne(d["voies"][11])
    # Accostages et repères du jeu. Les regards ne sont pas des points de
    # la V1. La première bouche s'écarte progressivement du méandre.
    d["poses"][19]=list(t.visee(55.,-.83,1.,.0,29.,.164))
    d["sous_roche"]=[]
    d["detours_couverts"]=["alidade"]
    d["detours"]["alidade"]=[list(t.travers(1560.,z,-x)) for x,z in
        [(0.,1.24),(0.,5.42),(0.,7.86),(0.,9.2),(0.,13.276),(0.,17.37),(0.,20.743),
         (-7.791,20.743),(-8.728,21.492),(-8.728,28.569),(-8.728,38.91),(0.,38.91)]]
    prises=[
        ("puits","Le puits de cristal","Des aiguilles de calcite font une couronne sous la coupole bleue.",
         t.visee(677.,-.94,1.,.49,18.,.391)),
        ("geode","La géode ouverte","Les deux rives se répondent par des gerbes de quartz violet. Entre elles passe le fil d’eau.",
         t.visee(1102.,1.54,1.,4.69,13.,.114)),
        ("marees","La chambre des marées","Dans le bras gauche, un escalier mène à une sphère suspendue au-dessus du bassin.",
         t.visee(1560.,-.42,1.,25.,.0,.141)),
        ("crocs","Les crocs de givre","La lumière du lac traverse la calcite suspendue.",
         t.visee(2038.,-.37,1.,.81,15.5,.331)),
        ("carriere","L’ancienne carrière","Le feu des lanternes balise un passage entre les étais des carriers.",
         t.visee(2282.,-.718,1.,.0,9.,.236)),
        ("alidade","La sphère de cuivre","Les dents du grand cercle tournent entre les deux galeries. La volée centrale redescend vers le canal.",
         t.visee(1560.,17.956,3.376,29.78,.0,.271)),
    ]
    for ident,nom,description,pose in prises:
        x,h,z,a,b,p=pose
        d["stations"].append([nom,round(x,3),round(z,3),description,ident,"Extrapolation"])
        d["poses"].append([round(v,4) for v in pose])
        d["sous_roche"].append(len(d["stations"])+500)


ESCALES=[
    ("fort_lac","Au pied des remparts","Les écus de cuivre signalent le départ des quatre volées dans la saignée du rocher.",
     (-2861.63,1.,2692.3,-2900.,2919.,.163)),
    ("cour_sylve","Les chênes de la cour","À l’abri des créneaux, cherche la montée sur la gauche en entrant.",
     (-2941.,21.424,2931.69,-2898.,2922.,.161)),
    ("guet_sylve","Au-dessus de la herse","Entre les tours, suis la ligne des lanternes jusqu’à la rive opposée.",
     (-2901.243,32.706,2911.93,-2901.,2784.,-.246)),
    ("donjon","Donjon des trois vannes","Les dents de cuivre de trois rouets battent l’eau derrière la balustrade.",
     (-2900.29,22.64,2997.71,-2899.83,3013.831,.17)),
    ("vannes","Le balcon des vannes","L’escalier ouvert à l’est du donjon rejoint la galerie des relevés de crue.",
     (-2889.868,29.472,3002.411,-2904.661,3014.121,-.204)),
    ("parvis_sylve","Les écailles de cuivre","Sous la flèche verte, la porte du donjon s’ouvre sur trois grandes roues de cuivre.",
     (-2902.83,21.424,2952.269,-2899.07,2996.68,.277)),
    ("souffle","Rue des verriers","Les bouteilles suspendues aux enseignes signalent les ateliers entre les deux places.",
     (-3385.3,20.522,-1829.174,-3383.78,-1858.62,.178)),
    ("ouest_cour","Sous les poiriers","Des dessertes passent derrière les façades et mènent aux greniers de la rue haute.",
     (-3336.1,20.5,-1795.1,-3299.,-1786.1,.143)),
    ("souffleur","Four du souffleur","Au bout de la rue des verriers, la lumière du four baigne les cannes, le banc du maître et le marbre à rouler.",
     (-3385.2538,20.542,-1855.7824,-3382.743,-1860.7827,-.058)),
    ("maitre_verrier","Atelier du vitrail","Les pièces découpées attendent sur le patron. Deux roses s’alignent près des fenêtres ouvertes sur la place.",
     (-3413.8982,20.542,-1848.638,-3414.416,-1853.994,-.081)),
    ("auberge_ouest","À la poire dorée","Le comptoir donne sur le foyer et la salle commune, sous le balcon fleuri du côté sud.",
     (-3390.44,20.542,-1785.144,-3388.031,-1780.,-.084)),
    ("kiosque_ouest","Kiosque des larmes","Des guirlandes de verre bleu entourent un abri ouvert sur quatre allées au nord du village.",
     (-3384.613,20.522,-1917.36,-3387.43,-1931.92,.231)),
]


def profil_aqueduc(d):
    t=Ligne(d["voies"][6])
    def q(x,z,h=1.146):
        a,b=t.travers(265.56,x,z)
        return a,h,b
    return q


def spirale_eau(q):
    # La tangente est alignée sur le quai au départ et sur la galerie
    # à l'arrivée, trois tours et demi plus haut.
    return [q(18.+4.21*cos(-pi*.5+7*pi*j/154),4.21*sin(-pi*.5+7*pi*j/154),
              1.146+29.226*j/154) for j in range(155)]


def fil_de_leau(d):
    q=profil_aqueduc(d)
    d["detours"]["jauges"]=trace([q(18.,-22.,1.),q(18.,-17.449),q(18.,-12.14),q(18.,-6.561),
                                 *spirale_eau(q),q(12.,4.21,30.372),q(-9.7,4.21,30.372),
                                 q(-17.981,4.21,30.372),q(-17.981,7.982,30.372)])
    # Le dernier départ est une terrasse à hauteur de la rigole.
    for ident,nom,description,pose,cible in [
        ("aqueduc","Les eaux hautes","Deux rangs d’arches tiennent la conduite. À gauche, le débarcadère donne accès à l’escalier enroulé autour de la pile.",q(-4.614,-61.97,1.),q(-1.,1.,.251)),
        ("jauges","La rigole haute","Le canal de pierre alimente les jardins au-dessus du fleuve. La galerie longe le courant jusqu’à la terrasse des jauges.",q(9.294,3.911,30.372),q(-18.,2.214,-.068))]:
        a,h,b=pose
        x,tangage,z=cible
        d["stations"].append([nom,a,b,description,ident,"Extrapolation"])
        d["poses"].append([a,h,b,x,z,tangage])


def repere_entaille(d):
    x,z=d["voies"][12][0]
    a,b=d["voies"][12][3]
    l=dist((x,z),(a,b))
    u,v=(b-z)/l,(a-x)/l
    def q(m,s,h):
        return x+m*u+s*v,h,z-m*v+s*u
    return q


def halte(d,ident,nom,description,pose,cible,source="Extrapolation"):
    a,h,b=pose
    x,tangage,z=cible
    d["stations"].append([nom,round(a,4),round(b,4),description,ident,source])
    d["poses"].append([round(v,5) for v in (a,h,b,x,z,tangage)])


def vers_le_granit(d):
    q=repere_entaille(d)
    halte(d,"dernier_virage","Le dernier virage",
          "Passé le coude du chenal, on voit en même temps les anneaux du quai et les étages de la tour.",
          q(-6.105,-41.338,1.),q(2.714,38.,.237),"Cadrage du projet")
    halte(d,"front_taille","Front de taille",
          "La corde du treuil fait le tour de deux poulies. Plus haut, les traverses gagnent le front de taille.",
          q(4.913,9.852,1.939),q(9.717,15.355,.329))
    x,z=d["voies"][12][6]
    a,b=d["voies"][12][5]
    halte(d,"vigies","Les deux vigies",
          "Au dernier tournant, les feux du sémaphore jalonnent l’approche du portail de granit.",
          (.72*x+.28*a,5.196,.72*z+.28*b),(-170.921,.307,4365.762))
    d["detours"]["front_taille"]=trace([q(0.,17.197,1.939),q(4.893,17.196,1.939),
                                q(4.819,12.363,1.939),q(9.521,11.741,1.939),
                                q(14.316,11.226,1.939),q(14.424,18.547,1.939)])
    d["sondes"]["front_taille"]=2.613


def salons_du_lac(d):
    def p(x,z,y=10.16):return 2610.+x,y,2690.+z
    halte(d,"loggia","Les salons du lac",
          "Deux galeries encadrent la montée au jardin. Sous les voûtes, la porcelaine et les lanternes bleues prennent les couleurs du lac.",
          p(47.714,116.294),p(51.517,120.827,.054))
    for nom,s in [("porcelaine",1),("saphir",-1)]:
        d["detours"][nom]=trace([p(0.,106.432),p(14.*s,106.432),p(24.551*s,106.432),
                                 p(28.68*s,106.432),p(32.116*s,108.27),p(33.714*s,111.422),
                                 p(42.476*s,114.331),p(42.476*s,123.641),p(42.476*s,128.118),
                                 p(42.476*s,136.274),p(39.711*s,142.941),p(32.718*s,142.941)])
        d["sondes"][nom]=11.08


def escalier_de_yofel(d):
    def p(x,z,y=33.708):
        return 2610.+x,y,2690.+z
    halte(d,"tableau_lac","Le grand escalier",
          "Le tapis rouge rejoint les deux portes de la galerie. La toile du lac est suspendue entre elles. Le passage latéral revient vers la jetée.",
          p(0.,-46.551),p(.0,-54.39,.264),"Progressive 3 · L029 et extrapolation")
    d["detours"]["grand_escalier"]=trace([p(.0,z) for z in (
        10.461,1.671,-4.918,-7.411,-12.178,-19.515,-21.055,-28.392,-29.932,
        -37.269,-38.809,-46.146,-46.551,-49.74,-52.25)])
    d["sondes"]["grand_escalier"]=19.403
    d["detours"]["tableau_lac"]=trace([p(x,z) for x,z in (
        (0.,-48.717),(6.756,-48.717),(6.756,-52.195),(6.756,-55.13),
        (6.756,-59.616),(0.,-59.616),(-6.756,-59.616),(-6.756,-54.112),
        (-6.756,-48.719),(.0,-48.717))])
    d["sondes"]["tableau_lac"]=34.513
    d["detours"]["tour_galerie"]=trace([p(x,z) for x,z in (
        (.0,-48.717),(13.69,-48.717),(13.69,-34.922),(13.69,-26.231),
        (13.69,-8.32),(0.,-8.32),(0.,-5.973),(0.,-8.32),(-13.69,-8.32),
        (-13.69,-21.79),(-13.69,-28.356),(-15.775,-28.356),(-13.69,-28.356),
        (-13.69,-48.717),(.0,-48.717))])
    d["sondes"]["tour_galerie"]=34.486
    d["cotes_marche"]={}
    cotes(d,"grand_escalier",{0:18.41,3:18.448,5:22.263,7:26.078,9:29.893,
                              11:33.708,12:33.708,14:33.708})
    cotes(d,"tableau_lac",33.708)
    cotes(d,"tour_galerie",33.708)
    d["detours"]["cabinet"]=trace([p(x,z) for x,z in (
        (6.756,-54.863),(6.756,-59.616),(9.728,-59.616),(10.576,-59.616),
        (11.946,-59.616),(13.914,-59.214),(13.89,-59.484),(13.92,-59.123),
        (15.556,-59.772),(15.541,-59.308),(13.876,-59.399),(6.756,-59.616),
        (-11.149,-59.616),(-11.149,-57.646),(-14.351,-57.646),(-14.397,-58.327))])
    d["sondes"]["cabinet"]=34.588
    cotes(d,"cabinet",33.708)


def cotes(d,nom,hauteurs):
    """Appuis visés sur des itinéraires dont les niveaux se superposent."""
    chemin=d["detours"][nom]
    n=len(d["voies"])+list(d["detours"]).index(nom)
    valeurs=hauteurs if isinstance(hauteurs,dict) else dict.fromkeys(range(len(chemin)),hauteurs)
    if not valeurs or min(valeurs)<0 or max(valeurs)>=len(chemin):
        raise ValueError(f"Sonde hors parcours · {nom}")
    d["cotes_marche"][str(n)]={str(i):float(h) for i,h in valeurs.items()}


PALIERS_EST=[(84.534,120.,10.14),(130.,140.,9.161),(148.,154.,7.534),
             (164.,173.,5.617),(183.,194.116,3.542)]


def miroirs(d):
    def p(x,z,y):return 2610.+x,y,2690.+z
    halte(d,"miroirs","Miroirs du levant",
          "Deux toits de cuivre marquent l’embarcadère. Les nénuphars colorent les cinq bassins de l’aile orientale.",
          p(211.28,.0,1.281),p(96.,.0,.141))
    trajet=[p(x,81.714,10.14) for x in (39.724,48.,65.,79.154,87.43)]
    trajet.extend(p(87.43,z,10.14) for z in (74.113,62.386,51.42,42.115,30.,17.811,9.137))
    for j,(a,b,y) in enumerate(PALIERS_EST):
        if j:trajet.append(p(a,9.137,y))
        trajet.append(p(b,9.137,y))
    trajet.extend([p(205.9,9.137,1.281),p(211.28,9.137,1.281),
                    p(211.28,.0,1.281),p(211.28,-9.137,1.281),p(205.9,-9.137,1.281)])
    trajet.extend((x,y,2690.-9.137) for x,y,z in reversed(trajet[11:21]))
    trajet.extend([p(87.43,.0,10.14),p(91.113,.0,10.14)])
    d["detours"]["miroirs"]=trace(trajet)
    d["sondes"]["miroirs"]=11.05
    cotes(d,"miroirs",dict(enumerate(y for x,y,z in trajet)))
    d["detours"]["gloriette"]=trace([p(x,-9.137,.0) for x in
                                      (226.,219.995,217.75,216.487,215.28,211.28)])
    cotes(d,"gloriette",{0:1.,1:1.,2:1.134,3:1.281,4:1.281,5:1.281})


# Les douze adresses du plan occupent un dodécagone. La seule coupure
# dans le chemin de service est le passage de la barque au sud-ouest.
PÊCHERIE=(3510.,-1120.)
QUAI_VIVIERS=1.714
PORCHE_VIVIERS=1.36
RAYON_VIVIERS=33.12
ANGLE_PASSE=pi*.75
PLANCHER_FUMOIR=5.478
ESCALIER_FUMOIR=((-6.512,-4.132,PORCHE_VIVIERS),(2.176,-4.132,PLANCHER_FUMOIR))


def claie(i,x,z,h=QUAI_VIVIERS):
    """Repère des façades tournées vers l'auberge. z avance vers le centre."""
    a=i*pi/6.
    return (PÊCHERIE[0]+cos(a)*(RAYON_VIVIERS-z)-sin(a)*x,
            h,PÊCHERIE[1]+sin(a)*(RAYON_VIVIERS-z)+cos(a)*x)


def bassin_central(x,z,h=PORCHE_VIVIERS):
    return PÊCHERIE[0]+x,h,PÊCHERIE[1]+z


def ponts_des_viviers():
    for i,dist0 in [(0,11.233),(3,9.568),(6,11.233),(9,9.568)]:
        yield i,claie(i,0.,RAYON_VIVIERS-dist0,PORCHE_VIVIERS),claie(i,.0,8.018)


def vers_viviers(d):
    def passe(r,h=1.): return bassin_central(cos(ANGLE_PASSE)*r,sin(ANGLE_PASSE)*r,h)
    voie=d["voies"][16]
    # Arriver sur la bissectrice. Ne pas couper les flotteurs de l'une
    # ou l'autre cabane en approchant obliquement depuis le méandre.
    voie[:]=voie[:voie.index([3457.84,-1074.06])+1]+trace(
        [passe(r) for r in (55.,43.,34.5,26.1,19.422)]
        +[bassin_central(-10.079,13.251,1.),bassin_central(-10.079,11.47,1.122),
          bassin_central(-10.079,9.576),bassin_central(-9.061,8.29),
          bassin_central(-9.061,.0),bassin_central(.0,.0)])
    d["poses"][32]=[3510.,1.36,-1120.,3544.357,-1120.,.071]
    halte(d,"passe_filets","À fleur d’eau",
          "Entre les deux maisons, la passe sud-ouest laisse juste assez d’eau pour une barque. Une cale basse donne sur la table commune.",
          passe(53.149),bassin_central(5.41,-5.41,.109))
    halte(d,"croisillons","Les carrelets",
          "La grande perche monte au-dessus des nasses. Des câbles tendus entre les potences soutiennent les filets carrés.",
          claie(7,7.437,-20.264,3.246),claie(7,-.107,-21.529,-.151))
    halte(d,"douze_toits","Douze toits",
          "De ce côté de l’auberge, les pignons de la rive donnent leur couleur aux reflets. Une passerelle conduit aux viviers.",
          bassin_central(-7.037,-7.612),claie(10,.0,-3.,.076))
    # Au pied de chaque pignon, vérifier les deux extrémités du platelage.
    rue=[]
    for i in list(range(5,12))+list(range(5)):
        for x in (-4.882,.0,4.882): rue.append(claie(i,x,6.326))
    d["detours"]["douze_toits"]=trace(rue)
    cotes(d,"douze_toits",QUAI_VIVIERS)
    for i,a,b in ponts_des_viviers():
        nom="cale_%02d"%i
        u,v=(a[0]-3510.)*.65,(a[2]+1120.)*.65
        d["detours"][nom]=trace([bassin_central(0.,0.),bassin_central(u,v),a,b,claie(i,0.,6.326)])
        cotes(d,nom,{0:PORCHE_VIVIERS,1:PORCHE_VIVIERS,2:PORCHE_VIVIERS,
                     3:QUAI_VIVIERS,4:QUAI_VIVIERS})
    for i in (1,7,10):
        nom="carrelet_%02d"%i
        d["detours"][nom]=trace([claie(i,x,z) for x,z in (
            (.0,6.326),(.0,4.217),(.0,2.77),(.0,.0),(.0,-3.982),(.0,-5.918),
            (.0,-9.278),(.0,-12.293),(1.187,-14.876),(1.187,-16.418))])
        cotes(d,nom,{0:QUAI_VIVIERS,1:QUAI_VIVIERS,3:QUAI_VIVIERS,4:QUAI_VIVIERS,
                     8:QUAI_VIVIERS,9:QUAI_VIVIERS})
        if i==7:
            d["detours"][nom].extend(trace([claie(7,x,z,haut) for x,z,haut in [
                (1.041,-13.927,1.714),(3.177,-13.927,1.714),(6.14,-13.927,3.246),
                (7.874,-13.927,3.246),(7.833,-17.937,3.246),(7.437,-20.264,3.246)]]))
            cotes(d,nom,{j:1.714 if j<12 else 3.246 for j in (0,1,3,4,8,9,10,11,12,13,14,15)})
    d["detours"]["hall_fumoir"]=trace([bassin_central(x,z) for x,z in (
        (-9.061,.0),(-9.061,-6.414),(-7.037,-7.612),(.0,-7.612),(8.934,-7.612),
        (9.267,.0),(9.267,7.297),(.0,7.534),(-9.061,7.534),(-9.061,.0))])
    cotes(d,"hall_fumoir",PORCHE_VIVIERS)

    a,b=ESCALIER_FUMOIR
    d["detours"]["balcon_des_bouees"]=trace([bassin_central(-9.061,.0),bassin_central(-9.061,-4.132),
        bassin_central(*a),bassin_central(*b),bassin_central(4.567,b[1]),
        bassin_central(4.567,-1.741),bassin_central(1.158,-1.741),
        bassin_central(-3.571,-1.741),bassin_central(-5.914,-1.741),
        bassin_central(-5.914,3.966),bassin_central(-1.618,4.269)])
    cotes(d,"balcon_des_bouees",{i:PORCHE_VIVIERS if i<3 else PLANCHER_FUMOIR for i in range(11)})
    halte(d,"bouees","La tribune aux bouées",
          "Au-dessus de la table, les flotteurs de verre filtrent la lumière. Une rampe ajourée borde la tribune.",
          bassin_central(-1.618,4.269,PLANCHER_FUMOIR),claie(4,-4.53,3.668,-.071))
    d["detours"]["passe_des_viviers"]=voie[-13:]
    cotes(d,"passe_des_viviers",{0:1.,4:1.,6:1.,10:PORCHE_VIVIERS,11:PORCHE_VIVIERS,12:PORCHE_VIVIERS})



# Un seul relevé pour la rampe, ses marches, le jour de la galerie et la coupe.
FEU=(3790.,790.)
DALLE_FEU=33.524
MARCHES_FEU=96
TOURS_FEU=3
PAS_FEU=.151
RAYON_FEU=6.618
COTE_FEU=DALLE_FEU+TOURS_FEU*MARCHES_FEU*PAS_FEU
OUVERTURE_FEU=29
FUT_FEU=4.993
EXTERIEUR_FEU=8.273
BALCON_FEU=10.886
CABINE_FEU=3.221
TRAJET_FEU=[(2960.,850.),(3018.,885.),(3057.,891.),(3109.,912.),(3154.,908.),
            (3210.,881.),(3270.,858.),(3332.,847.),(3397.,871.),(3449.,868.),
            (3518.,848.),(3584.,838.),(3636.,868.),(3692.,896.),(3733.,911.),
            (3794.,912.),(3837.,892.),(3857.,864.)]


def fanal(x,z,y=DALLE_FEU):
    return FEU[0]+x,y,FEU[1]+z


def tour_de_feu(k,rayon=RAYON_FEU,haut=False):
    a=pi+2*pi*k/MARCHES_FEU
    return fanal(rayon*cos(a),rayon*sin(a),COTE_FEU if haut else DALLE_FEU+PAS_FEU*k)



JETEE_FEU=(3857.,851.438)
QUAI_FEU=1.382
VOUTES_FEU=8
TRAVEE_FEU=12.184
PALIER_FEU=2.314


def sur_pile(i,z=0.):
    return (JETEE_FEU[0]-i*TRAVEE_FEU,QUAI_FEU+(DALLE_FEU-QUAI_FEU)*i/VOUTES_FEU,
            JETEE_FEU[1]+z)


def paliers_du_feu():
    r=[(3857.,1.,864.),(3857.,QUAI_FEU,858.4),(3857.,QUAI_FEU,854.4),sur_pile(0)]
    for i in range(VOUTES_FEU):
        a,b=sur_pile(i),sur_pile(i+1)
        r.extend([(a[0]-PALIER_FEU*.5,a[1],a[2]),(b[0]+PALIER_FEU*.5,b[1],b[2]),b])
    x=sur_pile(VOUTES_FEU)[0]-1.991
    r.append((x,DALLE_FEU,JETEE_FEU[1]))
    r.extend([(x,DALLE_FEU,z) for z in (845.,838.,833.,826.,822.,816.)])
    r.extend([fanal(-27.97,z) for z in (19.8,13.418,6.037,.0)])
    return r


def vers_fanal(d):
    # Quitter la rive par la piste existante ou le bras aveugle au sud.
    nom="spirale_des_vents"
    nb=TOURS_FEU*MARCHES_FEU
    montee=[fanal(x,z) for x,z in [(-27.97,.0),(-22.376,.0),(-15.283,.0),(-11.,.0),
                                    (-9.771,2.218),(-6.618,2.218)]]
    premier=len(montee)
    montee.extend(tour_de_feu(k) for k in range(0,nb+1,3))
    montee.extend(tour_de_feu(k,RAYON_FEU,True) for k in (3,6,9,12,15,18,21,24,27))
    montee.extend([tour_de_feu(27,4.876,True),tour_de_feu(27,4.064,True)])
    d["detours"][nom]=trace(montee)
    cotes(d,nom,{i:y for i,(_,y,_) in enumerate(montee)})
    d["sondes"][nom]=DALLE_FEU+.735
    # Redescendre dans le même colimaçon après l'arrêt au garde-corps.
    d["vis_fanal"]=[*FEU, DALLE_FEU, COTE_FEU, RAYON_FEU, MARCHES_FEU, OUVERTURE_FEU,
                     TOURS_FEU,FUT_FEU,EXTERIEUR_FEU,BALCON_FEU,CABINE_FEU]
    tour=[tour_de_feu(k,9.428,True) for k in range(0,97,3)]
    d["detours"]["balcon_du_feu"]=trace(tour)
    cotes(d,"balcon_du_feu",COTE_FEU)
    d["sondes"]["balcon_du_feu"]=COTE_FEU+.921
    d["detours"]["anse_du_feu"]=[list(xz) for xz in TRAJET_FEU]
    cotes(d,"anse_du_feu",1.)
    paliers=paliers_du_feu()
    d["detours"]["port_des_vents"]=trace(paliers)
    d["sondes"]["port_des_vents"]=1.183
    cotes(d,"port_des_vents",{i:y for i,(_,y,_) in enumerate(paliers)})

    # Au pied, cadrer le signal entier depuis la montée du nord-ouest.
    d["poses"][33]=[3715.421,33.46,757.571,3790.,790.,.252]
    halte(d,"lampe_fanal","Le cœur du feu",
          "Trois tours de marches débouchent sur le chemin de ronde. Autour du feu, le verre et le cuivre glissent dans une cage ajourée.",
          tour_de_feu(27,10.085,True),fanal(.362,.0,.368))
    halte(d,"crique_fanal","L’anse du fanal",
          "Au pied du signal, une volée d’arches suit la falaise jusqu’à la jetée.",
          (3794.,1.,912.),fanal(-11.,24.,.25))


# Après la clairière des Ours, la ligne des souches fait le coude entre
# les deux à-pics. Les racines, les affleurements et les haltes partagent
# cet axe avec le banc de marche.
NEF_DES_BOIS=[[2230,-1760],[2230,-1766],[2229.6,-1771.9],[2230.144,-1777.1],
             [2230.611,-1784],[2231.7,-1789],[2230.1,-1796],[2229.6,-1801.8],
             [2231,-1809],[2231.1,-1814.54],[2236.782,-1814.91],[2242.135,-1814.53],
             [2251,-1814],[2258,-1813],[2271,-1816],[2278,-1817],
             [2283,-1821],[2292,-1828],[2301,-1831],[2309,-1824],
             [2315,-1820],[2325,-1819],[2331,-1815],[2335,-1805],
             [2347,-1802],[2350.65,-1798.377],[2352.297,-1794.236],[2354.798,-1795.969],
             [2357.13,-1796.198]]
# Cotes du terrain aux 29 repères. La dernière trouée passe entre le
# hêtre et la dalle sommitale de la falaise au lieu de heurter son front.
HAUTEURS_NEF=(47.,47.,47.,47.,47.,46.98,47.01,47.01,47.14,47.03,47.1,47.18,47.19,
              47.4,47.67,47.53,47.48,47.26,47.31,46.62,46.15,46.45,46.64,46.76,
              47.,47.,47.,47.,47.)
SUR_LE_FUT=[[2251,-1814],[2257.7,-1818.6],[2259.3,-1823.6],[2258.6,-1830.1],[2258.5,-1835.5],[2258.11,-1839.2],[2258,-1844.7]]
HAUTEURS_FUT=(47.19,47.305,47.183,48.361,48.834,49.332,49.716)


def taillis(d):
    d["poses"][13]=[2230.,47.,-1760.,2230.,-1795.,.126]
    d["detours"]["nef_des_bois"]=NEF_DES_BOIS
    d["sondes"]["nef_des_bois"]=47.85
    cotes(d,"nef_des_bois",dict(enumerate(HAUTEURS_NEF)))
    d["detours"]["sur_le_fut"]=SUR_LE_FUT
    d["sondes"]["sur_le_fut"]=48.18
    cotes(d,"sur_le_fut",dict(enumerate(HAUTEURS_FUT)))
    halte(d,"sur_le_fut","Le hêtre couché",
          "Le tronc se prolonge au-delà de la falaise nord. Des nappes d’eau tombent de part et d’autre dans le ravin.",
          (2258.,49.716,-1844.7),(2236.,-.221,-1911.11))
    halte(d,"sous_les_branches","Les racines hautes",
          "Les hêtres ont poussé sur un arbre disparu. Sous les racines qui se rejoignent, le chemin tourne vers la rivière.",
          (2230.276,47.,-1779.05),(2231.,.136,-1807.))


def anse_des_vents(d):
    halte(d,"arche_percee","La roche percée",
          "Le vent passe entre les deux cloches. Sous la grande arche, le mât d’une barque dépasse du récif.",
          (3270.,1.,858.),(3364.,.214,859.))
    # Le retour autour de l'épave rejoint le chenal par la rive abritée.
    chemin="etrave_du_recif"
    d["detours"][chemin]=[[3270.,858.],[3292.,865.],[3313.,871.],[3324.,877.],
                           [3334.,879.],[3347.,877.],[3359.,872.],[3375.,868.],
                           [3397.,871.],[3423.,867.],[3449.,868.]]
    cotes(d,chemin,1.)
    d["sondes"][chemin]=1.64


def ailes_du_lac(d):
    def p(s,x,z,y):
        return 2610.+s*x,y,2690.+z
    halte(d,"verriere_du_lac","La baie du séjour",
          "Le salon relie deux chambres au quatrième niveau de l’aile est. La table est dressée de l’autre côté du jardin, au deuxième niveau.",
          p(1,63.996,.041,23.436),p(1,93.997,.041,-.137),"Progressive 3 · L018 et extrapolation")
    for s,nom in [(-1,"couvert"),(1,"chambres_du_lac")]:
        ligne=[(.0,81.714),(20.41,81.714),(39.724,81.714),(39.724,60.),
               (39.724,34.162),(39.724,28.8015),(44.99,28.8015),(46.866,28.8015),
               (50.,28.8015),(54.,28.8015),(54.,26.581),(54.,16.743)]
        h={i:10.14 for i in range(11)}
        if s>0:
            ligne.extend([(54.,14.924),(60.387,14.924),(60.387,16.743),(60.387,26.581),
                          (60.387,28.417),(54.,28.417),(54.,26.581),(54.,16.743)])
            h.update(dict.fromkeys(range(11,15),14.572))
            h.update(dict.fromkeys(range(15,19),19.004))
        debut=len(ligne)-1
        ligne.extend([(54.,13.4),(54.,10.729),(54.,7.14)])
        if s<0:
            ligne.extend([(54.,.0),(54.,-9.),(54.,-21.832),(54.,-27.76),
                          (57.4,-30.58),(60.615,-30.58),(60.615,-21.93),
                          (60.615,-11.71),(60.615,-4.59),(60.615,3.876),(57.4,4.267)])
        else:
            ligne.extend([(54.,-3.617),(54.,-8.178),(52.27,-8.178),(52.27,-13.674),
                          (52.27,-18.988),(52.27,-25.23),(52.27,-30.),(52.27,-8.178),
                          (61.794,-8.178),(61.794,-13.674),(61.794,-18.988),(61.794,-25.23),
                          (61.794,-30.),(61.794,-8.178),(64.78,-8.178),(64.78,.364),(63.996,.041)])
        h.update(dict.fromkeys(range(debut,len(ligne)),14.572 if s<0 else 23.436))
        d["detours"][nom]=trace([p(s,x,z,h[i]) for i,(x,z) in enumerate(ligne)])
        d["sondes"][nom]=11.172
        cotes(d,nom,h)
    d["detours"]["sejour"]=trace([p(1,x,z,23.436) for x,z in (
        (63.996,.041),(64.255,5.213),(61.387,5.638),(56.233,5.684),
        (54.964,1.161),(54.981,-3.583),(59.877,-4.178),(63.816,-4.178),(63.996,.041))])
    d["sondes"]["sejour"]=24.168
    cotes(d,"sejour",23.436)


def au_village(d):
    # Le chemin de la carte passe par le centre du puits. Dans le jeu
    # les dalles le contournent par le sud en suivant le bord de la margelle.
    voie=d["voies"][15]
    debut=next(i for i,(x,z) in enumerate(voie) if x==-3384.56 and abs(z+1820.)<5.)
    fin=voie.index([-3398.87,-1817.25])
    d["voies"][15]=voie[:debut]+[[-3384.56,-1817.16],[-3387.62,-1816.08],
        [-3390.,-1815.72],[-3393.12,-1816.07],[-3395.66,-1817.059]]+voie[fin:]
    d["poses"][14]=[-3394.36,20.522,-1810.38,-3385.1,-1826.7,.117]
    def q(u,v):
        return [round(x+cos(a)*u-sin(a)*v,4),round(z+sin(a)*u+cos(a)*v,4)]
    for k,i in enumerate((419,415,412)):
        usage,x,z,w,l,a=d["batiments"][i]
        cle="verrier%d"%k
        d["detours"][cle]=[q(0.,l*.5+7.),q(0.,l*.5+.91),q(0.,l*.5-.26),q(0.,.0)]
        d["sondes"][cle]=21.26
    d["detours"]["puits"]=[[-3394.36,-1810.38],[-3393.22,-1812.],[-3392.75,-1816.11],
                             [-3390.,-1815.72],[-3386.,-1816.6],[-3383.,-1819.],[-3384.11,-1826.01],
                             [-3386.46,-1833.79],d["detours"]["verrier0"][0]]
    d["sondes"]["puits"]=21.26
    # Rejoindre entre les meubles les autres côtés des trois pièces,
    # puis le carrefour sous le lanternon du kiosque.
    for cle,i,points in [
        ("marbre",419,[(0.,4.8),(.0,1.22),(-1.763,.137),(-5.238,.0),(-5.233,-1.547),
                       (-5.276,-.197),(-.044,-.277),(1.593,-1.666),(1.32,1.22),
                       (2.841,1.46),(5.834,.645),(5.734,-1.667),(3.86,-1.66)]),
        ("verriere",415,[(0.,3.929),(-.761,1.176),(-1.49,-.231),(-2.234,-1.435),(-4.561,-1.457),
                         (-2.23,-1.448),(-.06,-.909),(.536,1.154),(3.911,1.068),
                         (5.554,.073),(5.924,-1.287),(6.07,-1.063)]),
        ("repas",412,[(0.,4.918),(0.,2.34),(-1.118,1.164),(-1.195,-1.606),
                      (-3.841,-1.821),(-1.481,-1.673),(1.132,-1.691),(2.271,-2.62),
                      (4.442,-2.629),(2.027,-2.571),(1.293,-1.314),(1.267,2.733)]),
        ("kiosque",470,[(.0,12.441),(.0,4.951),(.0,3.221),(.0,.0),(-3.384,.0),(-6.878,.0)])]:
        _,x,z,_,_,a=d["batiments"][i]
        d["detours"][cle]=[q(u,v) for u,v in points]
        d["sondes"][cle]=21.26


class Detours(dict):
    """Le numéro d'un chemin dépend de sa place dans l'ordre des relevés."""
    def __setitem__(self,cle,valeur):
        if cle in self: raise ValueError(f"Nom de détour déjà employé · {cle}")
        super().__setitem__(cle,valeur)


def completer(d):
    d["stations"]=d["stations"][:35]
    d["poses"]=d["poses"][:35]
    d["poses"][2]=[-1101.,1.,-4129.,-1117.35,-4106.,.163]
    d["poses"][4]=[-830.,1.,-3680.,-753.,-3678.13,.124]
    d["poses"][5]=[1026.217,3.,-3220.773,1042.29,-3175.113,.069]
    d["poses"][6]=[1040.,3.,-2902.061,1040.,-2920.,.132]
    d["poses"][8]=[1271.183,5.882,-3145.47,1270.3,-3168.4,-.131]
    d["poses"][10]=[811.864,3.,-2669.672,812.,-2698.,.171]
    d["poses"][15]=[-3160.,1.,-1460.,-3170.06,-1481.37,.102]
    # À 60 cm de l'ancien départ, sous le long pan, à distance du
    # poteau et de la croupe trop raide pour une pose après un vol.
    d["poses"][18]=[-2038.52,1.58,1604.8,-2035.52,1596.,.081]
    d["poses"][29]=[-158.018,8.054,4401.26,-158.60448,4404.14051,.133]
    d["poses"][31]=[-3870.,18.62,89.868,-3870.,70.,.188]
    d["poses"][28]=[-236.34,1.14,4313.,-204.,4334.,.108]
    # La V1 pose le petit pont en travers de la cale. Les deux culées
    # sont déportées de huit mètres sur la rive est du chenal.
    def pont_cale(ligne):
        if ligne==[[963,-2775.8],[963,-2756.2]]: return [[971.,-2775.8],[971.,-2756.2]]
        return ligne
    for cle in ["passerelles","annexes"]:
        d[cle]=[pont_cale(ligne) for ligne in d[cle]]
    d["voies"][12]=[*d["voies"][12][:10],[-159.04,4386.],[-157.69,4394.53],[-158.018,4401.26]]
    d["axe"]=sum((d["voies"][k][:-1] for k in (0,1,4,5,6)),[])+d["voies"][12]
    d["longueur"]=round(sum(dist(a,b) for a,b in zip(d["axe"],d["axe"][1:])),2)
    for ident,nom,description,pose in DETOURS:
        x,h,z,a,b,p=pose
        d["stations"].append([nom,round(x,3),round(z,3),description,ident,"Extrapolation"])
        d["poses"].append([round(v,4) for v in pose])
    # Les débarcadères de la porte orientale laissent le fil d'eau libre.
    if d["voies"][14][0]==[1348,-2920]:
        d["voies"][14]=[[1342.,-2912.], [1348.,-2912.], [1357.,-2912.], [1365.,-2912.],
                        *d["voies"][14][4:]]
    # La gondole de l'atelier est tenue à tribord. Accoster à bâbord.
    # L'angle du quai sud-est se prend depuis le sol pavé. L'axe du
    # platelage est encore au-dessus du canal à la hauteur du dernier mur.
    v=d["voies"][14]
    d["voies"][14]=[[1342.,-2908.427],[1347.793,-2910.49],[1349.47,-2911.797],*v[v.index([1357.,-2912.]):]]
    d["voies"][20]=[[963.,-2766.],[963.,-2722.],[963.,-2707.],[961.81,-2699.],
                    [961.81,-2694.],[961.81,-2688.69],[961.81,-2685.],[961.81,-2683.]]
    d["detours"]=Detours(balcon=[[round(x,4),round(z,4)] for x,y,z in
                             [vire(j/72.) for j in range(73)]+[VIRE]])
    quai_usco(d)
    d["poses"][25]=[2610.,10.14,2759.562,2610.,2682.,.267]
    d["poses"][26]=[2610.,1.431,2911.863,2610.,2687.,.06]
    # Le haubanage laisse une rampe de 3,60 m avant le ponton.
    v=d["voies"][9]
    d["voies"][9]=v[:v.index([2598.86,2940.23])+1]+[[2604.86,2938.1],[2606.93,2931.86],
                     [2609.149,2925.159],[2610.,2922.67],[2610.,2920.]]
    d["detours"]["bains"]=[[2610.,2781.],[2610.,2772.],[2568.39,2772.],
            [2528.,2772.],[2519.,2767.],[2519.,2735.],[2519.,2709.614],
            [2519.,2706.37],[2526.06,2706.37],[2526.06,2690.17],[2514.28,2690.17]]
    d["detours"]["citrons"]=[[1050.19,-3025.29],[1047.693,-3025.29],[1047.692,-3018.48],[1047.153,-3017.194]]
    d["detours"]["aulnes"]=trace(MEULE)
    d["detours"]["oratoire"]=[[-3870.,96.],[-3870.,81.9],[-3870.,73.675],[-3871.552,73.001],
                               [-3872.833,71.754],[-3873.572,70.],[-3881.,70.],[-3904.,70.]]
    # Altitude de départ du rayon vertical, pour distinguer une passerelle
    # de la nappe d'eau en dessous et un escalier d'une voûte au-dessus.
    d["sondes"]={"14":3.456,"bains":12.413,"citrons":3.528,"aulnes":1.604,"oratoire":20.3}
    sous_le_lac(d)
    d["poses"][20]=[-2900.,21.424,2897.,-2900.,2918.,.251]
    d["detours"]["portes"]=[[-2900.,2897.],[-2900.,2915.],[-2900.,2931.48],[-2900.,2957.],[-2900.,2984.]]
    d["detours"]["guet"]=[[-2900.,2931.48],[-2945.98,2931.48],[-2945.98,2924.01],[-2944.,2924.01],
                           [-2931.944,2924.01],[-2920.,2924.01],[-2905.76,2924.01],[-2905.76,2915.91],
                           [-2901.243,2913.693],[-2901.243,2911.93]]
    d["sondes"].update(portes=22.11,guet=22.11)
    d["detours"]["donjon"]=[[-2900.,2978.],[-2900.,2984.],[-2900.,2990.],[-2900.,2999.],
                              [-2900.,3003.6],[-2900.,3008.61],[-2900.,3003.6],[-2909.6,3003.6],
                              [-2909.6,3008.31]]
    d["detours"]["balcon_fort"]=[[-2900.,2977.319],[-2881.633,2977.319],[-2881.633,2979.79],
                                  [-2881.633,2989.],[-2881.633,3001.614],[-2881.633,3006.788],
                                  [-2888.414,3006.788],[-2888.414,3000.388],[-2888.414,2993.86]]
    d["sondes"].update(donjon=22.191,balcon_fort=22.19)
    au_village(d)
    for ident,nom,description,pose in ESCALES:
        x,h,z,a,b,p=pose
        d["stations"].append([nom,round(x,3),round(z,3),description,ident,"Extrapolation"])
        d["poses"].append([round(v,4) for v in pose])
    fil_de_leau(d)
    vers_le_granit(d)
    salons_du_lac(d)
    d["detours"]["greve"]=[[1892.25,float(z)] for z in range(2631,2830,9)]
    d["sondes"]["greve"]=2.199
    escalier_de_yofel(d)
    ailes_du_lac(d)
    miroirs(d)
    vers_viviers(d)
    vers_fanal(d)
    anse_des_vents(d)
    taillis(d)
    import rovia_voiles_plan as sud
    for _,nom,points,hauteurs in sud.entrees(d):
        d["detours"][nom]=points
        d["sondes"][nom]=sud.PLANCHER+.837
        cotes(d,nom,dict(enumerate(hauteurs)))
    for vue in sud.vues(d): halte(d,*vue)
    rue=Ligne(d["voies"][13])
    x,z=rue.travers(246.64,-.361)
    a,b=rue.travers(258.43,6.212)
    halte(d,"corderie","La corderie",
          "Au-dessus des rails, trois torons se rejoignent dans le guide en bois. En remontant la piste, les toits du village prennent la forme de coques renversées.",
          (x,19.86,z),(a,.068,b))
    from rovia_calfat_plan import venelles, pont
    for nom,points in venelles():
        d["detours"][nom]=[[x,z] for x,y,z in points]
        d["sondes"][nom]=points[0][1]+.871
        cotes(d,nom,{i:y for i,(_,y,_) in enumerate(points)})
    x,y,z=pont(963.874)
    halte(d,"calfats","Le pont des calfats",
          "De part et d’autre du passage des barques, les logis de bois encadrent une coque en chantier. Sur l’autre rive, les rames sèchent à l’abri des balcons.",
          (x,y,z-.426),(961.74,.067,-2749.23))
    from rovia_cadran_plan import axes,poste
    for nom,points in axes():
        d["detours"][nom]=[[x,z] for x,y,z in points]
        d["sondes"][nom]=points[0][1]+.871
        cotes(d,nom,{i:y for i,(_,y,_) in enumerate(points)})
    halte(d,*poste())
    from rovia_semences_plan import axes as jardin, postes
    for nom,points in jardin():
        d["detours"][nom]=[[x,z] for x,y,z in points]
        d["sondes"][nom]=points[0][1]+.871
        cotes(d,nom,{i:y for i,(_,y,_) in enumerate(points)})
    for endroit in postes():
        halte(d,*endroit)
    for k in (0,4):
        vus=set()
        for station in d["stations"]:
            cle=station[k].strip().casefold()
            if not cle or cle in vus: raise ValueError(f"Nom ou identifiant en double · {station[k]}")
            vus.add(cle)


if __name__=="__main__":
    fichier=Path(__file__).resolve().parents[2]/"jeu/monde/rovia.json"
    d=json.loads(fichier.read_text(encoding="utf-8"))
    completer(d)
    fichier.write_text(json.dumps(d,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
    print(len(d["stations"]),"départs et",len(d["detours"]),"détours du jeu")
