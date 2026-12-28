"""Plantations du premier plateau à partir des prés du dessin V2.

Les positions déterminées sont en mètres atlas. Les taches sont développées
de part et d'autre des passages. Un seul tirage dans chaque repère permet de
reprendre les plantations d'un lieu sans décaler celles de ses voisins.
"""
from math import atan2, cos, sin, tau
import random

import numpy as np

from flore_especes import ARBRES, SOL
from terrain import local, voies


# Portées de charpentes non représentées par le rectangle des colonnes et
# cinq passages sous les arches. Les longs rameaux voisins sont écartés
# eux aussi de l'aqueduc. Conserver essence, proportions et azimut
# des anciens arbres en ne déplaçant que le pied sur son propre versant.
RETRAITS = {
    (2540., 1098.6): (2544.1, 1091.4),
    (2538.5, 1105.4): (2539.5, 1109.5),
    (2527.8, 1097.8): (2523.3, 1098.9),
    (2527.3, 1104.9): (2525.9, 1106.7),
    (-1731.1, -1826.4): (-1732.04, -1830.25),
    (-1727.7, -1820.0): (-1726.53, -1815.2),
    (-1726.1, -1828.8): (-1726.77, -1831.54),
    (-1714.6, -1822.5): (-1713.19, -1816.72),
    (-1696.9, -1831.5): (-1698.22, -1836.9),
    (-1694.1, -1824.5): (-1693.79, -1823.25),
    (-1675.2, -1831.0): (-1673.68, -1824.76),
    (-1660.4, -1833.9): (-1659.39, -1829.77),
    (-1658.7, -1844.1): (-1659.34, -1848.77),
    (-1655.3, -1835.4): (-1654.5, -1832.12),
    (-1648.9, -1841.7): (-1647.68, -1836.69),
    (-1634.4, -1842.1): (-1633.39, -1837.95),
    (-1630.2, -1849.5): (-1630.63, -1857.34),
    (-1623.1, -1854.8): (-1624.09, -1858.88),
    (-1619.3, -1840.4): (-1618.77, -1838.23),
    (-1615.2, -1849.5): (-1613.8, -1843.76),
    (-1610.8, -1859.5): (-1611.05, -1860.51),
    (-1595.6, -1859.9): (-1596.48, -1863.51),
    (-1591.4, -1859.2): (-1592.46, -1863.56),
    (-1577.4, -1864.2): (-1578.89, -1870.33),
    (-1574.2, -1859.7): (-1573.95, -1850.74),
    (-1559.4, -1862.5): (-1558.05, -1856.96),
    (-1558.9, -1859.4): (-1557.55, -1853.86),
    (-1538.8, -1872.3): (-1539.86, -1876.64),
    (-1537.9, -1861.6): (-1537.45, -1859.75),
    (-1524.0, -1877.1): (-1524.59, -1879.51),
    (-1520.6, -1868.2): (-1520.06, -1865.99),
    (-1518.0, -1869.6): (-1516.63, -1863.98),
    (-1498.2, -1881.9): (-1499.93, -1887.75),
    (-159.89, 4047.09): (-159.89, 4036.75),
    (-1580.5, -1859.6): (-1580.5, -1867.65),
    (-1531.9, -1872.5): (-1531.9, -1879.46),
    (-1503.2, -1876.2): (-1503.2, -1869.04),
}


# Couronnes du registre V2 trop proches des allées et parvis. Conserver
# les branches des promenades en retrait de la bande de circulation.
RETRAITS_PARCS = {
    (-2215.65, 3713.68): (-2214.37, 3724.64),
    (-2146.1, 3362.74): (-2154.77, 3372.64),
    (-2137.9, 3321.19): (-2140.3, 3326.9),
    (-2112.39, 3693.45): (-2102.49, 3689.51),
    (-1855.36, 3957.97): (-1854.1, 3952.38),
    (-1827.02, 3979.4): (-1818.37, 3983.09),
    (-1813.02, 3974.17): (-1815.19, 3991.47),
    (-1806.74, 3939.79): (-1810.78, 3933.35),
    (-1796.22, 3967.89): (-1816.91, 3985.16),
    (-1780.94, 3962.17): (-1769.35, 3959.28),
    (-1777.57, 3928.88): (-1784.86, 3928.19),
    (-1767.06, 3956.98): (-1749.43, 3944.96),
    (-1486.62, 2958.98): (-1475.1, 2964.64),
    (-1482.82, 2989.89): (-1474.17, 2993.58),
    (-1480.66, 3020.07): (-1487.59, 3023.61),
    (-1131.51, 2146.5): (-1133.64, 2140.56),
    (384.9, 3122.25): (394.38, 3129.8),
    (388.38, 3129.79): (389.29, 3129.79),
    (394.15, 3028.66): (411.17, 3042.12),
    (419.21, 3010.89): (430.26, 2998.59),
    (449.04, 4312.15): (451.42, 4321.47),
    (686.47, 2336.96): (689.46, 2344.34),
    (1440.24, 3079.32): (1439.14, 3080.33),
    (1444.07, 3109.08): (1443.83, 3114.29),
    (1986.57, 3565.25): (1998.16, 3562.36),
    (2012.4, 3599.49): (2009.52, 3608.29),
    (2098.42, 3612.5): (2103.15, 3621.9),
    (2133.35, 2905.34): (2130.76, 2909.02),
    (2148.45, 2945.52): (2143.85, 2948.72),
    (2195.01, 2982.08): (2191.63, 2983.47),
    (2203.12, 2893.08): (2194.73, 2885.82),
    (2209.11, 2980.27): (2212.78, 2983.37),
    (2229.76, 2976.96): (2228.97, 2979.88),
}


def eloigner_des_toits(x, z):
    if (2524 < x < 2544 and 1094 < z < 1109 or -164 < x < -149 and 4043 < z < 4051 or
            -1734 < x < -1496 and -1890 < z < -1818):
        return RETRAITS.get((round(x, 2), round(z, 2)), (x, z))
    if z>1850:
        return RETRAITS_PARCS.get((round(x,2),round(z,2)), (x,z))
    return x, z


# (Est, sud, sens de la voie, palette des groupes secondaires).
# Ni les axes de marche ni les orientations des vues n'interviennent en jeu.
PRES = {
    "rata": (-244., 820., -.5670, -.8237, (21, 21, 21, 20, 20, 13, 15, 10)),
    "joncs": (-278.6, -77.8, -.3202, -.9473, (22, 22, 7, 7, 8, 13, 8, 4)),
    "marais": (-410.96, -312., -.0599, -.9982, (7, 22, 22, 8, 22, 7, 22, 4)),
    "col": (110.6, -2382.7, -.6369, -.7710, (9, 9, 9, 13, 10, 13, 15, 16)),
    "patures": (1589.3, 972.2, -.9178, -.3971, (23, 23, 23, 11, 11, 12, 14, 15)),
    "hauts": (1153.7, -877.6, .8616, -.5076, (14, 14, 14, 14, 5, 12, 16, 9)),
    "lacs": (1860.1, -1082.8, .8264, -.5631, (8, 8, 8, 5, 5, 4, 4, 10)),
}


# Arbres en recul, cépées basses et grands rameaux. Coordonnées transversale
# et longitudinale, rayon, essence. Les trouées gardent leurs vues lointaines.
BOSQUETS = {
    "rata": [(-29., 48., 4.1, 1), (-38., 51., 3.2, 1), (-41., 46., 2.4, 19),
             (-23., 49., 1.9, 19), (37., 96., 3.9, 13), (49., 101., 4.7, 12)],
    "joncs": [(-22., 22., 5.3, 11), (-28., 24., 3.4, 12), (-30., 28., 4.6, 11),
              (17., 64., 3.3, 11), (21., 66., 4.1, 12), (31., 69., 5.3, 18)],
    "marais": [(-19., 7., 2.6, 11), (21., 34., 3.9, 11), (26., 33., 3.5, 11),
               (31., 39., 5.4, 13), (38., 41., 2.9, 12), (-36., 63., 4.4, 12)],
    "col": [(15., 26., 7.07, 2), (23., 21.7, 2.02, 19), (10.3, 30., 2.39, 19),
            (-39., 69., 5.4, 5), (-51., 67., 3.3, 15)],
    "patures": [(-10., 19., 4.2, 15), (-16., 21., 2.89, 15), (-12., 24., 2.3, 19),
                (-23., 23., 3.19, 5), (24., 43., 3.6, 15), (30., 48., 4.12, 15),
                (34., 54., 1.9, 19), (46., 59., 6.1, 2)],
    "hauts": [(-18., 23., 4.9, 9), (-14., 32., 3.6, 9), (-9., 34., 4.5, 10),
              (-26., 29., 5.7, 8), (-35., 34., 3.1, 8), (49., 91., 5.6, 9)],
    "lacs": [(12., 14., 3.4, 13), (8.5, 21., 2.6, 13), (15., 23., 4.8, 11),
             (-18., 19., 3.9, 13), (-21., 22., 4.8, 12), (-9., 39., 3.7, 13)],
}


# Appuis discontinus des affleurements. Les plus grands naissent derrière
# les pieds de talus et les plus petits émergent sur leurs bords.
ROCHES = {
    "col": [(10.5, 30., 1.3, 1), (12., 31., .83, 1), (16., 31.7, .56, 1),
            (-15., 11., .8, 2), (-16., 10., .6, 2)],
    "hauts": [(-9., 15., 2.46, 0), (-7.3, 13., .94, 0), (-11.6, 16.4, 1.91, 0),
              (-12., 19., 1.26, 0), (-14.6, 18., 2.57, 0), (-16., 16., .843, 0),
              (-18., 19., 1.962, 3), (-7., 10., .74, 0), (-5.9, 9., .48, 0),
              (17., 45., .93, 0), (19., 47., 1.13, 0), (23., 47., 1.6, 0)],
}


# Principales bandes de couleur. Largeur, profondeur et inflexion varient
# ensemble pour que les franges soient plus légères que le cœur des îlots.
MASSIFS = {
    # Une seule coulée d'avoine part du bord gauche et file vers les trembles.
    # Les achillées sont en retrait dans le pré, les pavots sont clairsemés.
    "rata": [(-5.6, 6., 11, 6), (-6.7, 8.6, 21, 14), (-9.3, 10.1, 21, 24),
             (-12., 11.6, 21, 23), (-14.4, 13., 20, 27), (-17., 15., 21, 29),
             (-20., 18., 21, 22), (-21., 22., 21, 23), (-24., 27., 11, 13),
             (9.94, 8.1, 15, 11), (11.4, 7.6, 11, 6), (7., 26., 20, 16),
             (11., 27., 21, 25), (15., 28., 21, 19), (17., 32., 20, 28)],
    "joncs": [(-6., 8., 22, 18), (6., 13., 8, 12), (-13., 17., 7, 26),
              (-9., 19., 7, 18), (15., 22., 22, 33), (9., 22., 22, 26)],
    "marais": [(5.9, 6., 22, 33), (11., 7.4, 22, 32), (14., 9., 7, 16),
               (20., 12., 8, 22), (-5.6, 8., 7, 19), (-10., 9., 7, 26), (-20., 12., 22, 27)],
    "col": [(-7., 10., 9, 17), (-11., 11., 9, 15), (-6.1, 8., 13, 22),
            (8., 13., 9, 9), (15., 20., 9, 14), (9.1, 24., 13, 21)],
    # Les épilobes se concentrent derrière les granites, avec des vides
    # devant les pierres. L'avant-plan est dominé par le trèfle bas.
    "patures": [(5.5, 6.7, 15, 12), (4.4, 19., 23, 13), (6.4, 17.4, 23, 31),
                (8.7, 16.9, 23, 20), (10.4, 18.1, 14, 15), (5.8, 14.6, 12, 8),
                (-10.9, 7.3, 23, 16), (-12.9, 8.7, 23, 12), (-9.1, 6.6, 14, 7),
                (-4.2, 8., 15, 14), (-7., 22.8, 11, 9), (-14., 36., 23, 23)],
    "hauts": [(6., 8., 14, 23), (9., 13., 14, 18), (-7., 12., 14, 24),
              (-9., 8., 12, 16), (-11., 19., 16, 18), (-7., 24., 14, 33)],
    "lacs": [(-6., 8., 8, 17), (-9., 9., 8, 17), (-13., 11., 4, 17), (6., 14., 8, 18),
             (9., 16., 4, 17), (14., 16., 5, 12), (-7., 19., 5, 16)],
}


def bosquets(semis):
    for lieu, (cx, cz, fx, fz, palette) in PRES.items():
        def point(a, b):
            return cx + fx*b - fz*a, cz + fz*b + fx*a

        rng = random.Random(round(5743*cx+6156*cz))
        arbres = [(*point(a,b), r, k) for a,b,r,k in BOSQUETS[lieu]]
        semis.arbres(np.asarray(arbres), "lisiere-" + lieu)
        roches = [(*point(a,b), r, k, .291 + .123*cos(.7*a+b)) for a,b,r,k in ROCHES.get(lieu, ())]
        semis.installer_plantes(roches, ("filon-" if lieu == "hauts" else "pierrier-") + lieu)
        graines = []
        massifs = MASSIFS[lieu].copy()
        for a,b,r,k in BOSQUETS[lieu]:
            massifs.append((a+r*.76, b-r*.322, rng.choice(palette), rng.randint(8, 19)))
        for _ in range(52):
            a = rng.uniform(-56., 56.)
            b = rng.uniform(-51., 124.)
            if abs(a)<7.:
                continue
            massifs.append((a,b,rng.choice(palette),rng.randint(6,19)))
        for a,b,dominante,n in massifs:
            angle = rng.uniform(-1.3,1.3)
            taille = rng.uniform(.882,1.313)
            for k in range(n):
                t = (k+.03)/n
                d = 2.4*k + angle
                largeur = (1.+.117*n)*rng.uniform(.61,1.31)
                u = cos(d)*t**.63*largeur
                v = sin(d)*t**.63*largeur*.434 + sin(1.031*u)*.39
                x,z = point(a + u*cos(angle)-v*sin(angle), b+u*sin(angle)+v*cos(angle))
                g = dominante if rng.random()>.249 else rng.choice(palette)
                r = taille*rng.uniform(.826,1.208)*(1.13-.319*t)
                if lieu=="patures" and dominante==15:
                    g, r = 15, .658*r
                if lieu=="rata" and dominante in (11,15):
                    r *= .709
                if lieu in ("joncs", "marais") and g==7:
                    r *= .768
                graines.append((x,z,r,g,rng.random()*tau))
        semis.installer_plantes(graines, "herbage-" + lieu)


def clairsemer(semis):
    """Prolonger les caractères des pâtures jusqu'aux routes qui les desservent."""
    rng = random.Random(202612)
    graines = []
    for ligne, largeur, est_pave in voies():
        if est_pave:
            continue
        avance = rng.uniform(.1,27.)
        for (x,z),(u,v) in zip(ligne,ligne[1:]):
            d = ((u-x)**2+(v-z)**2)**.5
            if d<.01:
                continue
            while avance<d:
                t = avance/d
                avance += rng.uniform(27.,81.)
                a,b = x+t*(u-x), z+t*(v-z)
                milieu = None
                if ((a+310.)/452.)**2 + ((b+338.)/291.)**2 < 1:
                    milieu = "marais"
                elif -775. < a < 679. and -20. < b < 1520.:
                    milieu = "rata"
                elif ((a-1630.)/513.)**2 + ((b-850.)/749.)**2 < 1:
                    milieu = "patures"
                elif ((a-108.)/641.)**2 + ((b+2333.)/725.)**2 < 1:
                    milieu = "col"
                elif ((a-1860.)/522.)**2 + ((b+1010.)/450.)**2 < 1:
                    milieu = "lacs"
                elif ((a-870.)/711.)**2 + ((b+926.)/732.)**2 < 1:
                    milieu = "hauts"
                if milieu is None:
                    continue
                palette = PRES[milieu][4]
                essence = rng.choice(palette)
                r = rng.choice((-1,1))*(.5*largeur+rng.uniform(1.65,14.4))
                a,b = a-r*(v-z)/d,b+r*(u-x)/d
                phi = rng.uniform(.0,tau)
                for k in range(rng.randint(9,24)):
                    du = (.31+.47*rng.random())*k
                    dv = rng.gauss(.0,.948)
                    g = essence if k%4 else rng.choice(palette)
                    graines.append((a+du*cos(phi)-dv*sin(phi), b+du*sin(phi)+dv*cos(phi),
                                    rng.uniform(.743,1.248),g,rng.random()*tau))
            avance -= d
    semis.installer_plantes(graines, "franges-des-pres")


def voute(semis):
    """La haie de la voie du quartier est 7, dans les vides des deux rangs V2."""
    for j, (avance, retrait) in enumerate(((-16., 10.), (-7., 9.6), (.6,9.3), (10.,9.2), (19.,9.6))):
        for cote in (-1,1):
            # Décaler les deux houppiers l'un par rapport à l'autre, en
            # laissant la voie libre autour des troncs et au-dessus du regard.
            t = avance + cote*(.761+sin(j*3.882))
            if j==2 and cote==-1:
                # L'accès étroit d'une maison rejoint les pavés à cet endroit.
                t -= 2.92
            x = 548. + .8439*t - .5364*retrait*cote
            z = 3847. + .5364*t + .8439*retrait*cote
            rayon = 5.41+.601*cos(t*2.091)
            accepte = semis.arbres(np.array([[x,z,rayon,16.]]), "voute")
            if not accepte:
                continue
            x, z, _, _, h = accepte[0]
            sens = atan2(-.8439*cote, .5364*cote) + .133*sin(t)
            cote_sol = semis.sol.altitude(*local(x,z))
            semis.placer(len(ARBRES)+SOL.index("Treille"), x, cote_sol, z, sens,
                          retrait/9.81, .997+.084*cos(t), .96+.17*sin(t*.463), "voute", greffe=h)


def carte_parvis(dossier):
    """Lire le masque R8 commun au rendu et aux appuis des places."""
    import zlib
    from parvis import LARGEUR, HAUTEUR
    return np.frombuffer(zlib.decompress((dossier/"parvis.bin").read_bytes()),
                         "u1").reshape(HAUTEUR, LARGEUR)


def densite_parvis(carte, x, z):
    """Texture bilinéaire des seuils. Mètres atlas, avant translation Godot."""
    from parvis import METRE, X0, Z0, ENCARTS
    x,z = np.asarray(x), np.asarray(z)
    i = np.clip(x-X0,0.,5758.)
    j = np.clip(z-Z0,0.,3838.)
    sur_plan = (x<X0)|(z<Z0)
    i = np.where(sur_plan, 0., i)
    j = np.where(sur_plan, 0., j)
    for k,(u,v) in enumerate(ENCARTS):
        encart = (abs(x-u)<191.) & (abs(z-v)<191.)
        i = np.where(encart, x-u+192.+384.*k, i)
        j = np.where(encart, z-v+4032., j)
    i = np.maximum(0., i/METRE-.5)
    j = np.maximum(0., j/METRE-.5)
    a, b = i.astype(int), j.astype(int)
    p,q = i-a, j-b
    haut = carte[b,a]*(1.-p)+carte[b,a+1]*p
    bas = carte[b+1,a]*(1.-p)+carte[b+1,a+1]*p
    return (haut*(1.-q)+bas*q)/255.


def recentrer(semis, x, z, r, tronc):
    """Choisir le premier pied libre en spirale autour du seuil d'origine.

    Les autres plantations ont la priorité. Le changement de seuil d'une
    façade ne modifie ni la taille ni l'orientation de son arbre de rue.
    """
    t = np.arange(1, 1501)
    theta = t*2.39996323
    rayon = .71*np.sqrt(t)
    a = x+np.cos(theta)*rayon
    b = z+np.sin(theta)*rayon
    u,v = local(a,b)
    parvis = densite_parvis(semis.parvis, a, b)
    masque = semis.sol.surface(u,v)
    bons = np.flatnonzero((parvis<.037) & (masque[:,3]<.117) & (masque[:,0]<.13))
    for k in bons:
        px,pz = float(a[k]),float(b[k])
        if (px*px+pz*pz > 4996**2 or abs(np.hypot(px,pz-4200.)-2852.05096)<21. or
                semis.exclusions.sur_voie(px,pz,tronc+.398) or
                semis.exclusions.sous_toit(px,pz,tronc+min(2.6,.247*r)) or
                semis.exclusions.sous_bloc(px,pz,tronc*1.162+.16)):
            continue
        if semis.prendre(px,pz,tronc*1.162):
            return px,pz
    raise ValueError(f"Aucun recul trouvé pour l'arbre de façade en {x:.2f} {z:.2f}")


def passages_bati():
    """Axes des traversées de la porte et de la galerie dans bati_essai.gd."""
    for nom,x,z,az,d in (("PNO",-2106.11,2276.86,-47.6,35.), ("PN",0.,1347.95,0.,47.),
                          ("PNE",1810.28,1996.12,39.4,38.)):
        a = az*tau/360.
        yield nom, [(x-k*sin(a), z+k*cos(a)) for k in (-d,d)]
    yield "Galerie", [(1790.114-k*27.65/(27.65**2 + 35.65**2)**.5,1970.119-k*35.65/(27.65**2 + 35.65**2)**.5) for k in (-33.,33.)]
    yield "Pointe sud", [(0.,4941.),(0.,4993.)]
    yield "Accès au moulin", [(198.084,-3079.),(198.084,-3055.)]
    yield "Culées", [(205.,-3083.),(275.,-3083.)]
    yield "Auberge de Tolbana", [(200.,-3181.),(200.,-3173.)]
    yield "Vitrines de Medai", [(842.+k,-451.48-k*.1066) for k in (-11.34,11.34)]
    yield "Parvis de Rēzeru", [(-k*cos(.59),k*sin(.59)) for k in (4835.,4991.)]
    yield "Perron du torrent", [(263.70753-k*sin(12.03*tau/360.), -3091.43891-k*cos(12.03*tau/360.))
                                for k in (0.,9.23)]


def placettes():
    """Libérer les fontaines, les quatre élargissements et les abris."""
    import json
    from parcs import plan, parterre, ANSE, rond, polar
    from terrain import MONDE
    mobilier = json.loads((MONDE/"parcs.json").read_text(encoding="utf-8"))["sites"]["Anse"]
    for dx, _, dz, _, _ in mobilier["assises"]:
        yield mobilier["centre"][0]-2834.+dx, mobilier["centre"][1]+218.+dz, 3.5, 0., 0.
    for i, (x,z,d,a) in enumerate(plan()):
        if i%3==0:
            rayon = 39. if i==ANSE else d*.2+8.37
            yield x,z,2.*rayon,0.,0.
        else:
            yield parterre(i, x, z, d, a)
        if i==ANSE:
            for j in range(4):
                u,v = polar(x, z, a+j*tau*.25, rond(i, d))
                yield u,v,16.5,0.,0.


def squares(semis):
    """Les parcs partagent les mêmes contrôles que le reste du plateau.

    L'index de chaque jardin est celui de la table V2. Les statistiques des
    secteurs rendent les essences et les motifs de refus vérifiables.
    """
    from parcs import plantations, plan
    arbres, tapis = (np.asarray(g) for g in plantations())
    for i, (x,z,d,_) in enumerate(plan()):
        selection = np.hypot(arbres[:,0]-x, arbres[:,1]-z)<d
        nom = f"parc-{i:02d}"
        if selection.any():
            semis.arbres(arbres[selection], nom)
        fleurs = np.hypot(tapis[:,0]-x, tapis[:,1]-z)<d
        semis.installer_plantes(tapis[fleurs].tolist(), nom, fixe=True)


def jardins_et_pres(semis):
    bosquets(semis)
    clairsemer(semis)
    voute(semis)
    squares(semis)
