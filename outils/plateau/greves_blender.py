"""Galets des deux jetées et ceintures de végétation des rives de Rata."""
from functools import cache
from math import cos, sin, tau
from random import Random

from mathutils import Vector as V

from ensembles_blender import limbe, radial
from maillage import Y, GRÈS, PLEIN, melange
from placette_blender import UV, corolle
from terrain import ORIGINE, PAS, grille_exportee, triangle

relief = cache(grille_exportee)
PAILLE = ("a9ba54", "96ae4d", "c6bb66", "77a43f", "899d46", "a6ae6e")
FRAIS = ("548a47", "6e9844", "678634", "8ca348", "3e7946", "5a9153")


def rosette(o, p, taille, rosee, g):
    hauteur = taille*g.uniform(.41, .81)
    cap = g.uniform(0., tau)
    ton = g.choice(FRAIS if rosee else PAILLE)
    for i in range(g.randint(5, 11)):
        d = radial(cap+2.4*i)
        t = taille*g.uniform(.74, 1.31)
        q = p+d*(.013*t)
        b = d.cross(Y)*t*(.078 if rosee else .026)
        pointe = q+d*t*g.uniform(.25, .71)+Y*hauteur*g.uniform(.25, 1.12)
        milieu = q.lerp(pointe, .59)+Y*(.171*t)
        pied = q.lerp(milieu, .423)
        feuille = melange(ton, g.uniform(.746, 1.237))
        tons = (melange(feuille, .417), melange(feuille, .725), feuille,
                melange(feuille, 1.23), feuille, melange(feuille, .725))
        limbe(o, [q, pied+b*.67, milieu+b, pointe, milieu-b, pied-b*.67],
              feuille, uv=UV, tons=tons, souffle=14.)


def fleurs(o, p, e, lac, g):
    teinte = g.choice(("ffc633", "ffb71c", "ffdd54") if lac else ("c1b6ff", "9481df", "f7f1dc", "6962b8"))
    cap = g.uniform(0., tau)
    for i in range(g.randint(1, 3 if lac else 4)):
        t = e*g.uniform(.674, 1.053)
        d = radial(cap+i*2.421)
        debut = p+d*t*.072
        tete = debut+Y*t+d*(.462*t)
        o.courbe([debut, debut.lerp(tete, .51)-d*t*.093, tete], .0051, "7a8735", PLEIN, 5)
        corolle(o, tete, d, min(.078, .198*t) if lac else min(.064, .116*t), teinte, 5 if lac else 7, g)


def abords_jetee(o, ouvrage):
    lac = ouvrage["nom"] == "Peche"
    g = Random(30621 if lac else 51987)
    demi = ouvrage["largeur"]*.5
    c, s = cos(ouvrage["a"]), sin(ouvrage["a"])

    def appui(u, v):
        # La pente traverse deux mailles entre la première lame et l'eau.
        # Lire la diagonale du terrain visible avant de passer au pivot du pont.
        x = u-ouvrage["longueur"]*.5
        a = (ouvrage["x"]+x*c-v*s-ORIGINE[0])/PAS
        b = (ouvrage["z"]+x*s+v*c-ORIGINE[1])/PAS
        h = float(triangle(relief(), a, b))-ouvrage["profil"][0]
        return V((x, h, v))

    # Un seul côté fleuri en arrivant de la cabane. Au port, une trouée
    # devant la remise, puis des bouquets hauts sur le revers de la pente.
    massifs = [
        (-3.82, -2.72, .76, .454, 0), (-.18, -2.12, .49, .297, 0),
        (2.91, -3.08, .93, .788, 0), (6.12, -2.26, .566, .673, 0),
        (-6.22, 2.81, .841, .282, 1), (-1.84, 2.43, .582, .293, 1),
        (.84, 2.23, .592, .443, 1), (3.97, 2.97, 1.024, .537, 1),
        (5.74, 2.73, .648, .817, 0),
    ] if lac else [
        (-8.93, -3.36, .964, .379, 1), (-5.35, -2.38, .719, .276, 0),
        (-.41, -3.31, .495, .543, 1), (3.01, -3.28, .731, .312, 0),
        (6.91, -3.87, .942, .523, 1), (7.07, -5.57, .528, .733, 0),
        (-.22, 3.36, .599, .356, 0), (1.76, 4.65, .936, .615, 1),
        (5.12, 3.32, .673, .297, 0), (7.71, 3.87, .924, .648, 0),
    ]
    for u, v, rayon, h, floraison in massifs:
        for i in range(round(12+24*rayon)):
            a = g.uniform(0., tau)
            r = g.random()**.53
            x, z = u+cos(a)*r*rayon*1.35, v+sin(a)*r*rayon
            if abs(z) < (demi+.28 if x > -1.6 else 1.45 if lac else 1.97):
                continue
            t = h*(1.-r*.703)*g.uniform(.723, 1.17)
            q = appui(x, z)-Y*.009
            rosette(o, q, t, i % 4 == 0 or bool(floraison and i % 2), g)
            if floraison and r < .75 and g.random() < .32:
                fleurs(o, q, t*1.165+.143, lac, g)

    tons = ("d6b985", "bc9a6f", "a9a194", "998c7c") if lac else ("89818f", "917465", "b19e8e", "b2b1ab")
    for u, v, r, h, _ in massifs:
        for _ in range(g.randint(6, 14)):
            x, z = u+g.gauss(0., r), v+g.gauss(0., r*.741)
            if abs(z) < max(1.63, demi+.21) or (not lac and z > 1.92 and x < -2.34):
                continue
            t = g.uniform(.048, .214)
            ht = min(.098, t*g.uniform(.24, .542))
            o.boule(appui(x, z)-Y*(.184*ht), (t, ht, t*g.uniform(.53, 1.047)),
                    g.choice(tons), GRÈS, 7, 4)
    for _ in range(218 if lac else 284):
        # La bande de roulement admet seulement du gravier affleurant.
        x = g.uniform(-9.45 if lac else -11.93, -.094)
        d = min(1., -x/(11. if lac else 12.))
        axe = .79*d-.643*d*(1.-d)*4. if lac else -.393*4.*d*(1.-d)
        z = axe+g.choice((-1, 1))*g.uniform(.18, 1.32 if lac else 1.65)
        if abs(z) < .842 and g.random() < .521:
            continue
        t = g.uniform(.013, .073)
        h = t*g.uniform(.161, .318)
        o.boule(appui(x, z)-Y*.17*h, (t, h, t*g.uniform(.483, .977)), g.choice(tons), GRÈS, 5, 3)


def hampe(o, q, d, h, coton, g):
    """La hampe courbe et son épi prennent le même vent au même point."""
    debut = len(o.uv2)
    coude = q + h*(Y*.49+d*.029)
    sommet = q + h*(Y+d*g.uniform(.082, .319))
    teinte = g.choice(("85954b", "7c9941", "afaa68", "63884b"))
    o.courbe([q, coude, sommet], [.012, .008, .0057], teinte, PLEIN, 5)
    a = g.uniform(0., tau)
    if coton:
        # Un petit épi blanc, parfois dédoublé et retombant.
        t = g.uniform(.023, .039)
        o.boule(sommet+Y*t*.48, (t, t*1.61, t), g.choice(("fff6e3","fffef5","f2efd8")), PLEIN, 6, 4)
        for k in range(g.randint(1, 3)):
            v = radial(a+2.4*k)
            p = sommet+v*t*.73-Y*t*.33
            o.boule(p, (t*.54, t*1.15, t*.54), "fff7dd", PLEIN, 5, 3)
    else:
        # Une tête ramifiée de petits grains cuivrés au-dessus des lames.
        base = sommet.lerp(coude, .231)
        for k in range(g.randint(3, 5)):
            v = radial(a+2.4*k)
            r = g.uniform(.043, .103)
            p = base+v*r+Y*g.uniform(.026, .116)
            o.courbe([base, p], .004, "bf9a46", PLEIN, 4)
            o.boule(p, (.017, .032, .017), g.choice(("efb64c","c28731","ffc974","b06a27")), PLEIN, 5, 3)
    # Hauteur au-dessus de l'attache, cohérente au raccord des nervures.
    # Les sommets sont déjà exprimés dans le repère Z vertical de Blender.
    for i in range(debut, len(o.uv2)):
        o.uv2[i] = (PLEIN, 1.-(32.+max(0., o.sommets[i][2]-q.y)))


def jonc(o, q, h, coton, g):
    cap = g.uniform(0., tau)
    ton = g.choice(("499467","5a976c","729946","79a061","5c873c") if coton
                   else ("759d36","829641","9ca342","c2ac4f","8eae49"))
    for i in range(g.randint(6, 11)):
        d = radial(cap+2.4*i)
        t = h*g.uniform(.36, 1.078)
        p = q+d*.013*t
        base = p+(d*.045+Y*.23)*t
        pli = p+(d*.191+Y*.65)*t
        pointe = p+(d*g.uniform(.166,.59)+Y*g.uniform(.697,1.14))*t
        b = d.cross(Y)*min(.033, .031*t+.004)
        f = melange(ton, g.uniform(.76, 1.24))
        tons = (melange(f,.38), melange(f,.557), f, melange(f,1.34), f, melange(f,.557))
        limbe(o, [p,base+b*.78,pli+b,pointe,pli-b,base-b*.78], f, uv=UV, tons=tons, souffle=14.)
    if h>.475 and g.random() < (.68 if coton else .51):
        for i in range(g.randint(1, 3 if coton else 2)):
            hampe(o, q, radial(cap+2.4*i), h*g.uniform(.985,1.421), coton, g)


def marais(o, ouvrage):
    """Deux ceintures discontinues. Longer la vraie ligne d'eau, hors du tablier."""
    coton = ouvrage["nom"] == "Brumes"
    g = Random(48923 if coton else 27901)
    c, s = cos(ouvrage["a"]), sin(ouvrage["a"])
    nappe = ouvrage["flotteurs"][0][2]
    h0 = ouvrage["profil"][0]

    def altitude(u, v):
        a = (ouvrage["x"]+u*c-v*s-ORIGINE[0])/PAS
        b = (ouvrage["z"]+u*s+v*c-ORIGINE[1])/PAS
        return float(triangle(relief(), a, b))

    # Sens de franchissement, déport de la touffe, étendue, hauteur.
    # L'entrée de Brumes est fleurie à gauche. Ouvrir la vue sur les
    # nymphéas au centre, regrouper les ombelles à la sortie des Joncs.
    bouquets = [
        (-1,-3.85,1.33,.81), (-1,-7.41,1.779,1.14), (-1,-11.1,1.14,.432),
        (-1,4.97,1.37,.57), (-1,8.48,1.142,.86), (-1,12.41,2.1,.94),
        (1,-4.32,1.47,.64), (1,-9.6,1.871,1.23), (1,-14.5,1.81,.754),
        (1,3.8,1.152,.729), (1,6.42,1.23,.539), (1,10.5,1.88,.96),
    ] if coton else [
        (-1,-4.68,1.754,.627), (-1,-7.73,1.32,.428), (-1,-12.3,1.324,.942),
        (-1,3.881,1.135,.738), (-1,6.91,1.717,1.124), (-1,12.652,1.671,.595),
        (1,-4.3,1.421,1.116), (1,-7.36,1.416,.874), (1,-11.486,1.789,1.392),
        (1,4.65,1.671,.588), (1,8.45,1.384,1.216), (1,13.7,2.23,1.173),
    ]
    for sens, centre, rayon, haut in bouquets:
        for i in range(round(14*rayon)):
            a = g.uniform(0., tau)
            r = g.random()**.563
            v = centre+rayon*r*sin(a)
            if abs(v) < ouvrage["largeur"]*.5+.64:
                continue
            cible = nappe-.062+.235*r*cos(a)
            proche, loin = 0., 22.
            if altitude(0.,v)>=cible or altitude(sens*loin,v)<=cible:
                continue
            for _ in range(13):
                m = (proche+loin)*.5
                if altitude(sens*m,v)<cible:
                    proche = m
                else:
                    loin = m
            u = sens*loin
            if any((u-x)**2+(v-z)**2 < (t+.452)**2 for x,z,_,t,_ in ouvrage["flotteurs"]):
                continue
            q = V((u, altitude(u,v)-h0-.011, v))
            h = max(.14, nappe-cible+.138, haut*(1.-r*.58)*g.uniform(.66,1.28))
            if cible > nappe+.011 and i%3==0:
                rosette(o, q, h*.724, True, g)
            else:
                jonc(o, q, h, coton, g)


    # Dans les trouées entre les grands joncs, une ligne incomplète
    # de petites laîches et de graviers humides sur la rive exondée.
    teintes = ("7f7971","857d69","5d6b64","75775a") if coton else ("afa070","988360","877565","948573")
    g = Random(48924 if coton else 27902)
    for sens, cote in ((-1,-1), (-1,1), (1,-1), (1,1)):
        for indice, v0 in enumerate([3.62, 5.12, g.uniform(5.96,7.23), g.uniform(9.4,11.86)]):
            v0 *= cote
            cible = nappe+g.uniform(.052,.182)
            u0 = min((sens*u*.2 for u in range(24,103)),key=lambda u:abs(altitude(u,v0)-cible))
            force = g.uniform(.64, 1.029) if indice!=1 else 1.247
            if indice==3 and g.random()<.54:
                continue
            for i in range(round(22*force)):
                a = g.uniform(0., tau)
                r = g.random()**.63
                u,v = u0+r*cos(a)*1.684*force, v0+r*sin(a)*.924*force
                if abs(v)<ouvrage["largeur"]*.5+.32 or u*u+v*v>25.*25.:
                    continue
                q = V((u, altitude(u,v)-h0, v))
                if q.y+h0<nappe-.036:
                    continue
                if i%3==0:
                    t = (.046+.119*g.random()**2)*force
                    if i==0 and indice>0:
                        t = g.uniform(.213,.395)
                    h = t*g.uniform(.213,.54)
                    o.boule(q-Y*h*.21, (t,h,t*g.uniform(.58,1.173)),g.choice(teintes),GRÈS,7,4)
                else:
                    t = (.119+.475*(1.-r)*force)*g.uniform(.61,1.166)
                    rosette(o, q-Y*.01, t, i%4==0, g)
