"""Petite salle de Min, au dernier coude de la ruelle. Cotes locales en mètres.

X va du garde-manger à la porte orientale. Le comptoir est au nord.
La fenêtre donne au sud sur les plantes aromatiques de la galerie.
"""
from math import sin, cos, tau, pi
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, equerre, radial, disque, anneau, lanterne, melange, PLEIN, BOIS, FER, LAITON, ÉTOFFE, GRÈS, ÉMAIL, TERRE, CHAUX, BLOC, TRONC, FRUIT, corolle, feuille,
)
from karluin_rue import pot, gerbe, baril, vantail, jardiniere
from karluin_verger import brassee
from stachion_auberge import meuble, siege, tasse, bouquet
from lexio_ville_atelier import (
    solide, rosace, etoile, croisee, NOIX, BRUN, MIEL, JAUNE, ACAJOU, ROUGE,
    POMME, VERT, MER, BLEU, NUIT, OR, CRAIE, LAIT, LIN, GRIS, PIERRE, BRONZE, toit,
)
from lexio_ville_plan import TABLE, SOL

PLANCHER = SOL+.047
PATINE = "8d5035"
SAUGE = "608667"
VANILLE = "edd6ae"
CERISE = "a43244"


def local(x, y, z):
    return p(TABLE[0]+x, PLANCHER+y, TABLE[1]+z)


def enseigne(o, d, q):
    """Médaillon de planches, incrustations, bol fumant et lettres en laiton."""
    u = -Z
    v = X
    disque(o, q, v, 1.046, .156, NOIX, BOIS, 40)
    for i in range(-5, 6):
        h = i*.163
        a = (1.-(.083+abs(h))**2)**.5
        o.bloc(q+Y*h+v*.071, (2*a, .154, .067), melange(PATINE, .911+.047*(i%4)),
               BOIS, equerre(u))
    b = q+v*.11
    for rayon, ep, ton in ((1.046, .068, BRONZE), (.977, .047, OR), (.895, .021, LIN)):
        anneau(o, b, u, Y, rayon, ep, ton, LAITON, 36)
    for i in range(16):
        a = i*tau/16
        disque(d, b+(u*cos(a)+Y*sin(a))*1.033+v*.061, v, .033, .031, OR, LAITON, 7)
    a = b+v*.036-Y*.163
    for i in range(18):
        x, y = (pi+pi*j/18 for j in (i, i+1))
        o.face([a, a+u*(.594*cos(x))+Y*(.428*sin(x)),
                a+u*(.594*cos(y))+Y*(.428*sin(y))], LAIT, ÉMAIL)
    o.bloc(a-Y*.019, (1.285, .084, .081), OR, LAITON, equerre(u))
    d.bloc(a-Y*.433, (.544, .072, .059), OR, LAITON, equerre(u))
    for j in (-1, 0, 1):
        t = a+u*j*.291+Y*.044
        d.courbe([t+Y*i*.052+u*(.039*sin(1.37*i)) for i in range(6)],
                 (.013, .021, .023, .017, .011, .005), LIN, ÉMAIL, 5)
    alphabet = (((0, 0), (0, 1), (.5, .314), (1, 1), (1, 0)),
                ((.5, 0), (.5, 1)), ((0, 0), (0, 1), (1, 0), (1, 1)),
                ((.311, .643), (.549, 1.)), ((1, 1), (.08, 1), (0, .537),
                                             (.941, .421), (1, .069), (0, 0)))
    for k, trait in enumerate(alphabet):
        x = (-.553, -.311, -.138, .093, .289)[k]
        y = (.244, .327, .372, .326, .262)[k]
        lettres = [b+v*.061+u*(x+.193*s)+Y*(y+.302*t) for s, t in trait]
        for x0, x1 in zip(lettres, lettres[1:]):
            d.poutre(x0, x1, .049, OR, LAITON)
        for point in lettres:
            disque(d, point, v, .028, .05, OR, LAITON, 6)


def devanture(o, d):
    """Soubassement et le petit tableau de cuivre gravé du plat du jour."""
    for s, centre, longueur in ((-1, -4.227, 4.049), (1, 1.382, 2.598)):
        t = local(9.827, .0, centre)
        o.bloc(t+Y*.213, (.149, .447, longueur), PIERRE, GRÈS)
        o.bloc(t+Y*.473, (.194, .106, longueur+.042), BRUN, BOIS)
        b = t+Z*(longueur*.467*s)
        o.taille_douce(b+Y*1.832, (.267, 3.739, .249), NOIX, BOIS, coupe=.042)
        o.poutre(b+Y*2.519, b+Y*3.584-Z*s*.793, .151, BRUN)
        for j in range(7):
            a = t+Z*(longueur*(j/7-.4286))+Y*.235
            d.bloc(a+X*.087, (.063, .277, longueur*.134), GRIS if j%2 else CRAIE, GRÈS)
    t = local(9.831, 1.752, -4.457)
    o.taille_douce(t, (.14, 1.734, 1.443), BRUN, BOIS, coupe=.064)
    o.bloc(t+X*.096, (.078, 1.546, 1.283), NUIT, ÉMAIL)
    t += X*.142
    a = t+Y*.113
    d.face([a+Z*.455, a-Z*.455, a-Z*.289-Y*.276, a+Z*.289-Y*.276], LIN, ÉMAIL)
    d.bloc(a+Y*.033, (.033, .061, 1.026), OR, LAITON)
    for i in (-1, 0, 1):
        q = a-Z*i*.229+Y*.127
        d.courbe([q+Y*j*.077+Z*sin(j*1.213)*.053 for j in range(6)], .019, LIN, ÉMAIL, 6)
        d.bloc(t-Y*(.316+.11*i+.166), (.011, .027, .526+.316*i), LIN, ÉMAIL)
    for i in (-1, 1):
        q = t-Z*i*.491-Y*.411
        disque(d, q, X, .047, .029, OR, LAITON, 8)
    # Une petite vigne relie la galerie à la lampe sans masquer l'enseigne.
    q = local(9.921, .617, 2.038)
    d.courbe([q, q+Y*.84+Z*.076, q+Y*1.916-Z*.073, q+Y*2.537-Z*.198],
             (.046, .044, .037, .019), BRUN, TRONC, 6)
    for k in range(19):
        t = q+Y*(.127*k)+Z*(.112*sin(k*.324)-k*.006)
        s = 1 if k%2 else -1
        feuille(d, t+X*.043, Z*s*.264+Y*.243+X*.064, Y*.116-Z*s*.068, VERT if s>0 else POMME)
        if k%4==0:
            corolle(d, t+X*.149+Z*.112, -Z, Y, .133, ROUGE)


def parois(g, o, d, c):
    def mur(x, y, z, w, h, e, teinte=VANILLE, mat=CHAUX):
        solide(o, c, local(x, y, z), (w, h, e), teinte, mat)
    mur(.0, -.1835, .0, 19.738, .365, 13.419, PIERRE, GRÈS)
    # La salle fait 7,05 m entre parements, le passage utile entre
    # les tabourets et les tables est plus étroit.
    mur(-6.224, 1.786, -.244, 7.146, 3.726, 12.446, PIERRE, BLOC)
    mur(3.433, 1.769, -5.517, 12.231, 3.759, 1.496)
    mur(3.43, 3.618, -1.058, 12.551, .236, 7.775, MIEL, BOIS)
    for j in range(31):
        a = local(3.41, -.013, -4.611+.226*j)
        o.bloc(a, (12.274, .026, .219), melange(MIEL, .874+.089*sin(j*4.113)), BOIS)
    for a0, a1 in ((-6.273, -2.189), (.073, 2.682)):
        mur(9.618, 1.758, .5*(a0+a1), .301, 3.857, a1-a0)
    mur(9.618, 3.178, -1.058, .301, .986, 2.262)
    # Vantail ouvert sur la joue intérieure, sans franchir la ligne de rue.
    vantail(o, local(8.352, .031, -2.311), X, 2.086, 2.54, SAUGE, OR, 9)
    c.bloc(local(8.352, 1.297, -2.303), (2.126, 2.533, .231), LIN)
    for s in (-1, 1):
        q = local(9.742, .002, -1.058+1.246*s)
        solide(o, c, q+Y*1.347, (.326, 2.741, .253), BRUN, BOIS)
        for h in (.271, 2.573):
            o.bloc(q+Y*h, (.375, .152, .314), LIN, GRÈS)
    o.bloc(local(9.802, 2.748, -1.058), (.319, .269, 3.012), NOIX, BOIS)
    for a, b in ((-2.67, .647), (6.223, 9.685)):
        mur(.5*(a+b), 1.74, 2.511, b-a, 3.721, .274)
    mur(3.435, .417, 2.511, 5.576, 1.013, .274)
    mur(3.435, 3.182, 2.511, 5.576, 1.166, .274)
    for x in (.669, 3.433, 6.201):
        mur(x, 1.786, 2.51, .171, 1.949, .298, BRUN, BOIS)
    for y in (.976, 2.594):
        mur(3.435, y, 2.531, 5.841, .116, .572, BRUN, BOIS)
    for j in range(6):
        x = -2.351+2.271*j
        o.bloc(local(x, 3.407, -1.184), (.192, .249, 7.356), NOIX, BOIS)
        for s in (-1, 1):
            t = local(x, 3.281, -1.184+3.459*s)
            o.poutre(t-Z*s*.541, t-Y*.661, .111, BRUN)
            o.bloc(t-Y*1.651, (.193, 3.369, .187), NOIX, BOIS)
    for z in (-4.753, 2.299):
        o.bloc(local(3.389, .128, z), (12.236, .241, .123), BRUN, BOIS)
    for x in (1.816, 5.301):
        jardiniere(d, local(x, .692, 2.652), X, Random(846+int(x)))
    # Console cintrée, planches apparentes, enseigne en retrait de la route.
    enseigne(o, d, local(9.857, 4.152, -1.058))
    for s in (-1, 1):
        a = local(9.862, 2.317, -1.058+1.981*s)
        o.poutre(a+Y*.341, a+X*.418+Y*.341, .091, NOIX)
        lanterne(o, a+X*.354, -Z, 1.128)
        g.eclairer(a+X*.602, "ffca78", 5.736, 1.497)


def etage(o, d, c):
    q = local(.037, 3.651, -1.824)
    solide(o, c, q+Y*1.586, (19.336, 3.267, 9.168), LAIT, CHAUX)
    for h in (.0, 3.119):
        o.bloc(q+Y*h, (19.613, .194, 9.281), NOIX, BOIS)
    for s in (-1, 1):
        a = q+Z*s*4.596
        for i in (-2, -1, 0, 1, 2):
            t = a+X*i*3.667
            croisee(o, d, t+Y*1.503, X*s, 1.736, 1.599, SAUGE, 1)
            for x in (-1, 1):
                b = t+X*x*1.698+Z*s*.078
                o.bloc(b+Y*1.55, (.158, 3.068, .167), BRUN, BOIS)
                o.poutre(b+Y*3.118-X*x*.698, b+Y*2.293, .134, BRUN)
        a = q+X*s*9.671
        for i in (-1, 1):
            t = a+Z*(i*2.822+.211)
            croisee(o, d, t+Y*1.611, -Z*s, 1.251, 1.391, SAUGE, 2)
            jardiniere(d, t+Y*.64+X*s*.123, -Z*s, Random(185+i+s))
            b = a+Z*i*4.397
            o.bloc(b+Y*1.51, (.192, 3.074, .161), NOIX, BOIS)
            o.poutre(b+Y*1.777, b-Z*i*1.117+Y*3.178, .12, BRUN)
        for z in (-1.239, 1.467):
            o.bloc(a+Y*1.531+Z*z, (.151, 3.114, .179), NOIX, BOIS)
    toit(o, d, c, q+Y*3.224, X, 20.392, 10.214, 3.641, "b64f38")
    rosace(o, q+X*10.369+Y*4.891, -Z, .996, SAUGE)
    for z in (-1, 1):
        a = q+X*10.247+Y*3.271
        o.poutre(a+Z*2.573*z, a+Z*.73*z+Y*2.878, .078, NOIX)
    for k in (-1, 1):
        t = q+X*k*5.177+Y*4.771+Z*3.614
        o.bloc(t, (3.349, 2.664, 2.547), VANILLE, CHAUX)
        croisee(o, d, t+Z*1.289+Y*.406, X, 1.568, 1.269, MER, 1)
        toit(o, d, c, t+Y*1.223, Z, 3.151, 3.762, 1.478, SAUGE)
    t = q-X*6.92-Z*1.036+Y*5.92
    o.bloc(t, (1.363, 5.643, 1.37), PIERRE, BLOC)
    for i in (-1, 1):
        a = t+X*i*.319+Y*2.983
        disque(o, a, Y, .281, .754, ACAJOU, TERRE, 9)
        disque(d, a+Y*.376, Y, .19, .013, NOIX, TERRE, 9)


def bouteille(d, q, h, ton):
    d.fut(q, q+Y*h*.713, .074, .069, ton, ÉMAIL, 8)
    d.fut(q+Y*h*.713, q+Y*h*.858, .068, .033, ton, ÉMAIL, 8)
    d.fut(q+Y*h*.858, q+Y*h, .03, .028, ton, ÉMAIL, 8)
    disque(d, q+Y*h*.977, Y, .036, .033, OR, LAITON, 8)
    disque(d, q+Y*h*.366, Y, .076, h*.236, LIN, ÉTOFFE, 8)


def couvert(d, q, u, co):
    v = u.cross(Y)
    axes = equerre(u)
    d.bloc(q, (.641, .01, .421), co, ÉTOFFE, axes)
    a = q+Y*.013
    disque(d, a, Y, .176, .022, LAIT, ÉMAIL, 18)
    anneau(d, a+Y*.018, X, Z, .162, .012, MER, ÉMAIL, 18)
    if int(q.x*10)%3==0:
        d.fut(a, a+Y*.111, .078, .132, LAIT, ÉMAIL, 11)
        disque(d, a+Y*.11, Y, .119, .014, "ad572d", TERRE, 12)
    elif int(q.x*10)%3==1:
        for i in range(7):
            b = radial(i*2.39)
            d.boule(a+Y*.044+b*.077, (.044, .031, .057), (POMME, ROUGE, JAUNE)[i%3], FRUIT, 6, 3)
    else:
        d.boule(a+Y*.049+u*.026, (.083, .044, .111), "ce8838", FRUIT, 8, 4)
    for i in (-1, 1):
        d.bloc(a-u*.199+v*i*.085, (.026, .016, .144), BRONZE if i>0 else GRIS, LAITON, axes)
        d.bloc(a+u*(.235+i*.017), (.009, .011, .318), MIEL, BOIS, axes)
    tasse(d, a-u*.327-v*.146, co)


def clients(o, d, c):
    # Six places le long du meuble. Le siège est aligné sur son couvert.
    a = local(3.008, .0, -3.091)
    solide(o, c, a+Y*.51, (7.702, .994, .812), PATINE, BOIS)
    o.taille_douce(a+Y*1.031, (7.959, .134, 1.049), MIEL, BOIS, k=0, coupe=.044)
    c.bloc(a+Y*1.031, (7.946, .134, 1.011), LIN)
    for s in (-1, 1):
        d.bloc(a+Z*s*.423+Y*.888, (7.682, .054, .049), OR, LAITON)
    d.fut(a-X*3.617+Y*.212+Z*.597, a+X*3.617+Y*.212+Z*.597, .042, .042, OR, LAITON, 8)
    for i in range(6):
        b = a+X*(i-2.5)*1.193
        co = SAUGE if i%2 else CERISE
        couvert(d, b+Y*1.106+Z*.136, X, co)
        t = b+Z*.915
        o.fut(t, t+Y*.742, .193, .073, BRUN, BOIS, 8)
        disque(c, t+Y*.39, Y, .266, .792, PIERRE, PLEIN, 9)
        for y, h, r, teinte, mat in ((.047, .084, .252, BRONZE, LAITON),
                (.638, .136, .214, MIEL, BOIS), (.743, .116, .276, co, ÉTOFFE)):
            disque(o, t+Y*y, Y, r, h, teinte, mat, 12)
        anneau(d, t+Y*.206, X, Z, .221, .021, OR, LAITON, 12)
        d.bloc(b+Y*.459+Z*.427, (1.077, .662, .061), MIEL, BOIS)
        for j in range(5):
            d.bloc(b+X*(j-2)*.204+Y*.463+Z*.469, (.181, .603, .03), BRUN, BOIS)
        d.poutre(b+Y*.211+Z*.422, b+Y*.211+Z*.608, .032, OR, LAITON)
    for i, x in enumerate((1.142, 5.846)):
        q = local(x, .0, 1.329)
        plateau = meuble(o, c, q, X, 1.461, .786, 1.054, MIEL)
        o.bloc(plateau+Y*.007, (.316, .015, 1.041), SAUGE, ÉTOFFE)
        for s in (-1, 1):
            siege(o, d, c, q+X*s*1.081, -Z*s, CERISE if i else SAUGE)
            couvert(d, plateau+X*s*.435+Y*.01, -Z*s, MER if i else ROUGE)
        bouquet(o, d, plateau+Y*.012-Z*.161, .469)


def cuisine(g, o, d, c):
    """Le détail des étagères reste distinct des dix places de la salle."""
    t = local(3.018, 1.391, -4.556)
    r = Random(7743)
    for i in range(-1, 2):
        a = t+X*i*2.276
        d.bloc(a+Y*.736-Z*.098, (2.189, 1.612, .121), NOIX, BOIS)
        for s in (-1, 1):
            o.bloc(a+Y*.736+X*s*1.065, (.106, 1.628, .394), BRUN, BOIS)
        for j in range(3):
            b = a+Y*j*.699
            o.bloc(b, (2.161, .088, .427), MIEL, BOIS)
            for k in range(7):
                q = b+Y*.052+X*(k-3)*.253+Z*.048
                if j==0 and i==1:
                    tasse(d, q, LIN)
                elif (i+j+k)%4:
                    bouteille(d, q, r.uniform(.276, .541), (SAUGE, MER, ACAJOU, BLEU)[(k+2*j)%4])
                else:
                    for m in range(4):
                        d.fut(q+Y*.061*m, q+Y*(.061*m+.068), .067, .113, LAIT, ÉMAIL, 9)
    # Le passe-plat fait face à l'entrée, sur le petit côté de la salle.
    a = local(-2.218, 0., -1.087)
    planche = meuble(o, c, a, -Z, 4.528, .974, .951, BRUN)
    for i in (-1, 0, 1):
        q = planche+Z*i*1.391
        disque(o, q+Y*.029, Y, .387, .091, NUIT, FER, 12)
        pot(o, q+Y*.062, .329, .477, PATINE, True, 12)
        disque(d, q+Y*.503, Y, .281, .033, "d88b38", TERRE, 12)
        for s in (-1, 1):
            anneau(d, q+Y*.348+Z*s*.314, Z, Y, .119, .024, OR, LAITON, 12)
    o.bloc(a+Y*2.661, (1.232, .416, 4.767), BRONZE, LAITON)
    o.bloc(a+Y*3.118-X*.136, (.741, .642, 4.144), NOIX, BLOC)
    for j in range(7):
        q = a+Y*2.462+Z*(j-3)*.629
        o.poutre(q-X*.313, q+X*.468, .07, OR, FER)
        t = q-Y*r.uniform(.477, .707)+X*.149
        d.poutre(q+X*.149, t, .043, MIEL)
        disque(d, t, X, .134, .057, BRONZE, LAITON, 10)
    # Dessous du passe-plat, bûches de service et piles de bols.
    solide(o, c, a+Y*.133, (.842, .256, 4.147), PIERRE)
    for i in range(-7, 8):
        b = a+Z*(i*.246)+Y*.348
        if abs(i)<4:
            for j in range(5):
                d.fut(b+Y*(.089*j-.08), b+Y*.089*j, .079, .123, LIN, ÉMAIL, 8)
        else:
            for j in range(2):
                t = b+Y*(.218*j)+Z*.048*j+X*r.uniform(-.041, .043)
                o.fut(t-X*.266, t+X*.296, .091, .114, NOIX, TRONC, 7)
                disque(d, t+X*.296, X, .088, .019, LIN, BOIS, 7)
    for x in (2.189, 4.498, 6.891):
        q = local(x, .008, -.929)
        d.bloc(q, (2.29, .011, 1.078), SAUGE, ÉTOFFE)
        for s in (-1, 1):
            d.bloc(q+Z*s*.446+Y*.008, (2.288, .006, .054), LIN, ÉTOFFE)
        for j in range(-2, 3):
            etoile(d, q+Y*.009+X*j*.437, X, -Z, .144, LIN, 6)
    # Panneaux sur chaque joue de l'entrée, vus depuis le fond.
    for z in (-3.738, 1.143):
        q = local(9.444, 1.754, z)
        o.bloc(q, (.078, 1.299, 1.017), NOIX, BOIS)
        d.bloc(q-X*.048, (.033, 1.152, .871), MER, ÉMAIL)
        rosace(d, q-X*.071, Z, .372, SAUGE, 7)
    for x in (.141, 2.612, 5.036, 7.041):
        t = local(x, 2.846, -.853)
        o.fut(t+Y*.238, t+Y*.693, .031, .031, NOIX, FER, 7)
        lanterne(o, t, X, 1.092)
        g.eclairer(t-Y*.231, "ffdeaf", 5.742, 1.414)
    for i in (-1, 1):
        q = local(3.431+1.433*i, 1.809, 2.454)
        g.eclairer(q-Z*.141, "fff6da", 4.282, .97)


def aromates(g, o, d, c):
    """Petite galerie ouverte au sud. La porte de l'office reste fermée."""
    for x in (-1.991, 3.64, 9.079):
        t = local(x, .0, 6.066)
        solide(o, c, t+Y*1.728, (.235, 3.517, .239), BRUN, BOIS)
        o.poutre(t+Y*3.083, t+Y*3.719-Z*3.489, .149, BRUN)
        o.poutre(t+Y*2.381, t+Y*3.279-Z*.79, .106, MIEL)
        lanterne(o, t+Y*2.012-Z*.251, X, .889)
        g.eclairer(t+Y*1.94-Z*.381, "ffc680", 4.641, 1.011)
    o.bloc(local(3.548, 3.229, 6.074), (11.596, .194, .183), NOIX, BOIS)
    r = Random(34707)
    for i in range(24):
        t = local(-2.097+i*.484, 3.314, 6.29)
        o.poutre(t, t+Y*.435-Z*3.697, .173, MIEL)
        if i%2==0:
            s = t-Z*r.uniform(.148, 1.687)
            brassee(o, s, .852, ("467347", "749b47", "99a946"), r, .39, 16)
            for j in range(4):
                q = s+X*(j-2)*.164-Y*.21
                d.fut(q, q-Y*.221, .027, .014, SAUGE, TRONC, 5)
                for k in range(5):
                    a = radial(k*2.399)
                    d.boule(q-Y*(.134+.054*k)+a*.059, (.061, .082, .061), "683c59", FRUIT, 5, 3)
    for j in range(6):
        t = local(-.854+j*1.701, .0, 5.863)
        pot(o, t, .421, .723, (SAUGE, PATINE, MER)[j%3], True)
        disque(c, t+Y*.339, Y, .402, .732, NOIX, PLEIN, 8)
        gerbe(d, t+Y*.655, r, 1.841, True, n=19)
    for i in range(3):
        q = local(-8.387+i*1.634, .012, 6.211)
        baril(o, q, h=1.437, r=.479, nb=13)
        disque(c, q+Y*.719, Y, .446, 1.418, PIERRE, PLEIN, 9)
    vantail(o, local(-4.413, .03, 5.991), X, 1.673, 2.521, SAUGE, OR, 11)
    for s in (-1, 1):
        croisee(o, d, local(-6.221, 1.661, -6.469) + X*s*1.817, -X, 1.65, 1.51, MER, 1)
        croisee(o, d, local(-9.813, 1.677, -1.173)+Z*s*3.041, Z, 1.443, 1.618, SAUGE, 1)
        croisee(o, d, local(3.491, 1.771, -6.278)+X*s*2.981, -X, 1.729, 1.541, SAUGE, 1)


def construire(g):
    cle = "lexio_enseigne_ronde"
    o, d = (g.lot(cle, a+"MaisonDeMin") for a in ("", "Proche"))
    c = g.contact(cle, "MaisonDeMin")
    parois(g, o, d, c)
    devanture(o, d)
    etage(o, d, c)
    clients(o, d, c)
    cuisine(g, o, d, c)
    aromates(g, o, d, c)
    g.ajouter(cle, o, d, c)
