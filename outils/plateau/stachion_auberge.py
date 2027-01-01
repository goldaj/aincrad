"""Auberge orientale du 006. Un seul bâtiment continu de la rue au bureau.

Plan en mètres, X est, Z sud. Les quatre cotes de sols et de plafonds
gouvernent aussi les trémies, les contacts de la volée et les huisseries.
Le couloir du deuxième niveau et l'angle sud-est suivent L002 et L005.
Les pièces fermées de service ne reçoivent aucun aménagement fictif.
"""
from math import cos, sin
from random import Random

from fabrique_blender import (
    Fabrique, point, X, Y, Z, equerre, pale, disque, anneau,
    lanterne, melange, feuille, corolle, GRÈS, BOIS, FER, LAITON, ÉTOFFE,
    PLEIN, ÉMAIL, TERRE, VITRE, LAMPE, CHAUX,
)
from gradins_blender import gradins

NIVEAU = 4.
SALLE = 3.78
CHAMBRE = 3.02
TOIT = NIVEAU + CHAMBRE
MUR, CALCAIRE, SABLE = "aea39a", "dfcdab", "d3b797"
LAQUE, VERT, GRENAT, CIEL = "34626d", "49847a", "9c414b", "5a8897"
CRAIE, LIN, CIRE = "eadfca", "f9e3b9", "ffc869"
OMBRAGE, NOIX, MERISIER, MIEL = "3a2a2a", "744536", "994f39", "b67b50"
FERME, OR, BRONZE = "37313c", "edbd6c", "b38343"


def P(x=0., y=0., z=0.):
    return point(2420. + x, 15.06 + y, -2438. + z)


def relief(o, p, taille, ton, mat=BOIS, u=X, coupe=.016):
    k = max(range(3), key=taille.__getitem__)
    o.taille_douce(p, taille, ton, mat, equerre(u), k, min(coupe, .29 * min(taille)))


def solide(o, c, p, taille, ton, mat=GRÈS, u=X):
    o.bloc(p, taille, ton, mat, equerre(u))
    c.bloc(p, taille, ton, PLEIN, equerre(u))


def cadre(o, p, u, l, h, ton, ep=.083, e=.095, mat=BOIS):
    for s in (-1, 1):
        relief(o, p + Y * (h * .5 * s), (l + ep, ep, e), ton, mat, u)
        relief(o, p + u * (l * .5 * s), (ep, h - ep, e), ton, mat, u)


def vitrage(o, d, p, u, l, h, teinte=LAQUE):
    """Baie donnant sur une partie fermée du bâtiment."""
    v = u.cross(Y)
    pale(o, p + v * .015, u, Y, l, h, "abb5c2", VITRE)
    cadre(o, p + v * .079, u, l, h, CALCAIRE, .146, .193, GRÈS)
    relief(o, p + v * .046, (.081, h, .079), teinte, BOIS, u)
    relief(o, p + v * .094 + Y * (h * .167), (l, .083, .071), teinte, BOIS, u)
    relief(o, p - Y * (.5 * h + .058) + v * .116, (l + .479, .134, .361), SABLE, GRÈS, u)
    for s in (-1, 1):
        t = p + u * (s * (l * .5 + .319)) + v * .067
        o.bloc(t, (.273, h, .114), teinte, BOIS, equerre(u))
        for y in (-.311, .311):
            d.bloc(t + v * .077 + Y * (y * h), (.281, .052, .044), BRONZE, LAITON, equerre(u))


def embrasure(o, d, c, p, u, l, h, e, store):
    """Jambages et traverses en volume. Le jour n'est pas une fausse baie."""
    v = u.cross(Y)
    a = equerre(u)
    cadre(o, p, u, l, h, NOIX, .104, e + .056)
    for s in (-1, 1):
        t = p + v * ((.5 * e + .087) * s)
        cadre(o, t, u, l + .145, h + .154, CALCAIRE if s > 0 else MIEL, .113, .118, GRÈS if s > 0 else BOIS)
        relief(o, p - Y * (h * .5) + v * (.189 * s), (l + .352, .113, .294), MIEL, BOIS, u)
        x = p + u * (.5 * l + .316) * s + v * (.5 * e + .128)
        relief(o, x, (.39, h, .109), LAQUE, BOIS, u)
        for j in range(7):
            d.bloc(x + Y * ((j - 3) * h / 8) + v * .073, (.356, .061, .043), VERT, BOIS, a)
        for y in (-.32, .32):
            d.bloc(x + v * .094 + Y * (h * y), (.483, .049, .041), OR, LAITON, a)
    for s in (-1, 1):
        q = p + u * (s * l / 3.31)
        o.bloc(q, (.071, h, .127), NOIX, BOIS, a)
        c.bloc(q, (.071, h, .127), NOIX, PLEIN, a)
    o.bloc(p + Y * (.286 * h), (l, .086, .126), MIEL, BOIS, a)
    c.bloc(p + Y * (.286 * h), (l, .086, .126), MIEL, PLEIN, a)
    if store:
        # Deux pans tirés vers les cordons côté chambre, profils différents
        # au pied, à l'embrasse et au linteau pour garder de vrais plis.
        tringle = p - v * (.5 * e + .228) + Y * (h * .5 + .174)
        o.fut(tringle - u * (l * .5 + .196), tringle + u * (l * .5 + .196), .033, .033, OR, LAITON, 8)
        for s in (-1, 1):
            def pan(i, j):
                x, y = i / 20, j / 12
                pince = .152 + .457 * abs(y - .667) ** 1.32
                return (tringle + s * u * (.5 * l + .093 - x * pince)
                        - Y * ((h + .398) * y + .021 * sin(18.86 * x) * y)
                        + v * (.071 * sin(24.8 * x + y * .754) - .064 * cos(5.1 * y)))
            for i in range(20):
                for j in range(12):
                    t = OR if i == 17 or j == 10 else (LIN if i < 16 else LAQUE)
                    d.face([pan(i, j), pan(i + 1, j), pan(i + 1, j + 1), pan(i, j + 1)],
                           melange(t, .955 + .140 * cos(i * 1.238)), ÉTOFFE)
            anneau(d, pan(10, 8), u, v, .134, .019, BRONZE, LAITON, 12)


def facade(o, d, c, m, p, u, l, h, e, baies, portes, etage):
    """Allèges, linteaux et tableaux suivent le même découpage au contact."""
    v = u.cross(Y)
    debut = -l * .5

    def segment(a, b, y0, y1):
        if b <= a or y1 <= y0:
            return
        q = p + u * ((a + b) * .5) + Y * ((y0 + y1) * .5)
        solide(o, c, q, (b - a, y1 - y0, e), MUR if not etage else CALCAIRE, CHAUX, u)
        pale(m, q + v * (.5 * e + .004), u, Y, b - a, y1 - y0, CALCAIRE if etage else MUR, GRÈS)

    for x, w, bas, haut in sorted((*baies, *portes)):
        a, b = x - w * .5, x + w * .5
        assert a >= debut and haut < h
        segment(debut, a, .0, h)
        segment(a, b, .0, bas)
        segment(a, b, haut, h)
        debut = b
        if bas:
            embrasure(o, d, c, p + u * x + Y * ((bas + haut) * .5), u, w, haut - bas, e, etage and abs(x) > 3.)
    segment(debut, l * .5, 0., h)
    for y, t, ep in ((.189, SABLE, .358), (h - .146, CALCAIRE, .163)):
        a = -l * .5
        for x, w, _, _ in sorted(portes):
            b = x - w * .5
            taille = (b - a, ep, .143)
            relief(o, p + u * ((a + b) * .5) + v * (e * .5 + .037) + Y * y, taille, t, GRÈS, u)
            a = x + w * .5
        relief(o, p + u * ((a + l * .5) * .5) + v * (e * .5 + .037) + Y * y,
               (l * .5 - a, ep, .143), t, GRÈS, u)


def enveloppe(g):
    cle = "auberge_est"
    o, d = g.lot(cle, "PignonEst"), g.lot(cle, "ProchePignonEst")
    m, c = g.lot(cle, "DamierStachionAuberge"), g.contact(cle, "AubergeEst")
    solide(o, c, P(y=-.116), (24., .232, 16.32), "796667")
    # La trémie commence au pied de la volée. Aucun plancher dans le gabarit
    # de la tête, y compris au retour depuis la chambre.
    for x, z, l, e in ((0., -3.38, 24., 9.56), (0., 5.78, 24., 4.76),
                       (-10.7, 2.4, 2.6, 2.), (6.9, 2.4, 10.2, 2.)):
        solide(o, c, P(x, 3.89, z), (l, .22, e), NOIX, BOIS)
    solide(o, c, P(y=TOIT + .103), (24.388, .206, 16.716), CALCAIRE)
    for niveau, h in ((0., SALLE), (NIVEAU, CHAMBRE)):
        haut = niveau > 0.
        entree = [] if haut else [(0., 2.412, 0., 2.854)]
        est = [(-5.84, 2.64, .83, 2.486), (-2.4, 1.37, .912, 2.426)] if haut else [
            (-4.666, 2.18, 1.047, 2.847), (4.219, 2.36, 1.047, 2.847)]
        sud = [(9.547, 2.866, .83, 2.486)] if haut else [
            (x, 2.16, 1.078, 2.829) for x in (-5.778, -1.771, 2.734, 7.228)]
        facade(o, d, c, m, P(11.8, niveau, 0.), -Z, 15.6, h, .4, est, entree, haut)
        facade(o, d, c, m, P(0., niveau, 7.98), X, 24., h, .36, sud, [], haut)
        facade(o, d, c, m, P(-11.8, niveau, 0.), Z, 15.6, h, .4, [], [], haut)
        facade(o, d, c, m, P(0., niveau, -7.98), -X, 24., h, .36, [], [], haut)
        for x in (-9.8, -5.76, -1.81, 2.542, 6.513, 10.142):
            vitrage(o, d, P(x, niveau + 1.696, -8.16), -X, 1.446, 1.657)
        for z in (-5.822, -2.167, 1.687, 5.844):
            vitrage(o, d, P(-12., niveau + 1.613, z), Z, 1.524, 1.692)
        if haut:
            for z in (-5.83, -2.257):
                vitrage(o, d, P(12., niveau + 1.681, z), -Z, 1.51, 1.646)
            for x in (-9.724, -5.859, -1.793, 2.432, 5.834):
                vitrage(o, d, P(x, niveau + 1.672, 8.16), X, 1.564, 1.661)
        else:
            vitrage(o, d, P(-9.817, 1.753, 8.16), X, 1.419, 1.677)
    for niveau in (3.883, TOIT + .106):
        for v in (X, Z, -X, -Z):
            u = Y.cross(v)
            b, l = (8.16, 24.62) if v.x == 0 else (12., 16.256)
            q = P(y=niveau) + v * b
            relief(o, q, (l, .169, .631), CALCAIRE, GRÈS, u)
            relief(o, q - Y * .094, (l, .064, .397), LAQUE, ÉMAIL, u)
    for x in (-11.91, 11.91):
        for z in (-8.078, 8.078):
            relief(o, P(x, 3.51, z), (.486, 7.02, .486), SABLE, GRÈS)
            for i in range(9):
                relief(d, P(x, .41 + .768 * i, z), (.54, .203, .54), CALCAIRE, GRÈS)
    for v in (X, Z, -X, -Z):
        u = Y.cross(v)
        b, l = (7.944, 24.04) if v.x == 0 else (11.783, 15.61)
        t = P(y=TOIT + .511) + v * b
        solide(o, c, t, (l, .652, .39), MUR, GRÈS, u)
        relief(o, t + Y * .327, (l, .142, .446), CALCAIRE, GRÈS, u)
    a = P(-5., TOIT + 1.097, -3.72)
    solide(o, c, a, (6.3, 1.812, 3.931), CALCAIRE)
    relief(o, a + Y * .923, (6.728, .182, 4.318), LAQUE, GRÈS)
    for j in range(-2, 3):
        vitrage(o, d, a + X * (1.157 * j) + Z * 1.972, X, .374, .926)
    for j in range(3):
        q = a + X * (j - 1) + Y
        o.fut(q, q + Y * (.879 + .194 * j), .31, .224, NOIX, TERRE, 10)
        disque(o, q + Y * (.868 + .194 * j), Y, .339, .156, OR, LAITON, 10)
    g.ajouter(cle, o, d, m, c)


def panneau(o, p, u, l, h):
    """Battant en retrait des bandes de laiton, posé devant un mur plein."""
    v = u.cross(Y)
    a = equerre(u)
    cadre(o, p + Y * (.5 * h), u, l, h, NOIX, .113, .144)
    for i in range(7):
        x = l * ((i + .5) / 7 - .5)
        relief(o, p + u * x + Y * (h * .5), (l / 7 - .006, h - .059, .074),
               melange(MIEL, .797 + .16 * sin(i * 3.517)), BOIS, u)
    for y in (.22, h - .231):
        b = p + Y * y + v * .068
        o.bloc(b, (l - .144, .106, .052), FERME, FER, a)
        for s in (-1, 1):
            disque(o, b + v * .038 + u * ((l * .5 - .14) * s), v, .027, .019, OR, LAITON, 8)
    q = p + v * .108 + u * (l * .322) + Y * 1.012
    disque(o, q, v, .109, .156, BRONZE, LAITON, 10)
    anneau(o, q + v * .106 - Y * .073, u, Y, .085, .016, OR, LAITON, 12, rayon_v=.104)


def plaque(d, p, u):
    """Seize cases en relief, coins adoucis et guides à mi-fer."""
    v = u.cross(Y)
    a = equerre(u)
    relief(d, p, (.464, .464, .056), FERME, FER, u)
    cadre(d, p + v * .032, u, .443, .443, OR, .031, .051, LAITON)
    for i in range(4):
        for j in range(4):
            q = p + (u * (i - 1.5) + Y * (j - 1.5)) * .102 + v * .036
            relief(d, q, (.089, .089, .025), LAQUE if (i + j) % 3 else GRENAT, ÉMAIL, u)
            k = (3 * i + j) % 4
            if (i, j) != (3, 0):
                disque(d, q + v * .014, v, .027, .014, OR, LAITON, k + 4)
    for i in (-1, 0, 1):
        for axe in (u, Y):
            d.bloc(p + axe * (.102 * i) + v * .039,
                   (.408, .007, .016) if axe == Y else (.007, .408, .016), BRONZE, LAITON, a)


def numero(o, d, p, chiffre):
    """Les deux numéros se lisent sans texte en surimpression."""
    relief(o, p, (.841, .401, .083), LAQUE, ÉMAIL)
    cadre(d, p - Z * .046, -X, .837, .394, OR, .021, .034, LAITON)
    for j, k in enumerate((2, 0, chiffre)):
        q = p - X * ((j - 1) * .226) - Z * .053
        signes = ("abcdef", "bc", "abged")[k]
        for nom, x, y, vertical in (("a", 0, 1, False), ("b", 1, .5, True), ("c", 1, -.5, True),
                                    ("d", 0, -1, False), ("e", -1, -.5, True), ("f", -1, .5, True),
                                    ("g", 0, 0, False)):
            if nom in signes:
                t = q - X * (.059 * x) + Y * (.124 * y)
                d.bloc(t, (.023, .11, .024) if vertical else (.118, .022, .024), CIRE, LAMPE)


def lanterne_mur(g, o, d, p, u, ton=CIRE, e=1.):
    v = u.cross(Y)
    q = p + v * .303
    relief(o, p + v * .046, (.151, .419, .116), NOIX, BOIS, u)
    o.poutre(p + Y * .155, q + Y * .155, .044, FERME, FER)
    d.poutre(p - Y * .036, q - v * .067 + Y * .153, .029, OR, LAITON)
    f = q + Y * (.159 - .281 * e)
    lanterne(o, f, u, e, ton)
    g.eclairer(f, ton, 4.491, 1.093, .017)


def porche(g, o, d, c):
    # Deux battants ouverts vers les murs de l'entrée. Le contact ne
    # traverse pas le seuil entre les deux vantaux.
    p = P(12., 0., 0.)
    for s in (-1, 1):
        a = p + Z * (s * 1.136) - X * .975
        panneau(o, a, X * (-s), 1.149, 2.738)
        c.bloc(a + Y * 1.401, (1.273, 2.802, .241), NOIX)
        q = p + Z * (s * 1.285)
        solide(o, c, q + Y * 1.407, (.462, 2.854, .197), NOIX, BOIS)
        for h in (.172, 2.623):
            relief(o, q + Y * h, (.521, .271, .298), SABLE, GRÈS)
        lanterne_mur(g, o, d, p + Z * (2.071 * s) + Y * 2.378, -Z, CIRE, 1.272)
        o.poutre(q + Y * 2.841, q + Y * 3.247 + X * .932, .123, NOIX)
    relief(o, p + Y * 2.878, (.453, .206, 3.049), NOIX)
    relief(o, p + Y * 3.379 + X * .553, (1.651, .169, 3.916), LAQUE, BOIS)
    # La rue se tient six centimètres sous le plancher. Une pierre taillée
    # porte aussi la sortie, indépendamment du franchissement des marches.
    pied = p + X * .495 - Y * .06
    for lot in (o, c):
        lot.face([pied - Z * 1.12, p - Z * 1.12, p + Z * 1.12, pied + Z * 1.12], SABLE, GRÈS)
    for s in (-1, 1):
        a, b = p + Z * (1.12 * s), pied + Z * (1.12 * s)
        f = [a, a - Y * .06, b]
        o.face(f if s > 0 else f[::-1], SABLE, GRÈS)
        d.poutre(a - Z * (.089 * s), b - Z * (.089 * s), .011, BRONZE, LAITON, .033)
    # Trois clefs sur l'enseigne des chambres.
    t = p + X * .966 + Y * 2.912
    relief(o, t, (.097, .576, 1.132), NOIX)
    cadre(d, t + X * .068, -Z, 1.086, .523, OR, .029, .028, LAITON)
    for k in (-1, 0, 1):
        q = t + X * .081 + Z * (.287 * k) + Y * .121
        anneau(d, q, Z, Y, .069, .017, CIRE, LAITON, 12)
        d.bloc(q - Y * .172, (.024, .226, .034), OR, LAITON)
        d.bloc(q - Y * .24 + Z * .042, (.024, .047, .084), OR, LAITON)
    for s in (-1, 1):
        o.poutre(t + Z * (.416 * s), t + Z * (.416 * s) + Y * .413, .031, FERME, FER)


def volee(o, d, c, pied, haut, largeur, *, mur=NOIX, bois=MIEL, metal=OR):
    """Escalier droit entre murs. Les paliers et la trémie restent au plan.

    Deux repères au sol en mètres, n'importe quelle orientation, largeur
    libre entre les parois. Les fixations se terminent dans les parois.
    """
    direction = haut - pied
    direction.y = 0.
    if direction.length < .1 or haut.y <= pied.y or largeur < 1.:
        raise ValueError("Volée montante et largeur utile nécessaires")
    travers = direction.normalized().cross(Y)
    gradins(o, c, [pied, haut], largeur, teinte=bois, socle=mur, nez=metal,
            bas=pied.y - .076, bord=.097)
    nombre = max(2, round(direction.length / 1.88))
    for s in (-1, 1):
        decalage = travers * (s * (largeur * .5 - .075)) + Y * .917
        o.poutre(pied + decalage, haut + decalage, .089, mur)
        for i in range(nombre + 1):
            a = pied.lerp(haut, i / nombre) + decalage
            d.poutre(a - Y * .034, a - Y * .191 + travers * (.104 * s), .043, metal, LAITON)


def passages(g):
    cle = "galerie_est"
    o, d = g.lot(cle, "MonteeEst"), g.lot(cle, "ProcheMonteeEst")
    c = g.contact(cle, "MonteeEst")
    porche(g, o, d, c)
    # Quatre mètres de dénivelé. La rampe porteuse est livrée par le même
    # tracé que les 26 nez, du tapis de l'entrée aux joints de la galerie.
    pied, haut = P(-9.4, 0., 2.4), P(1.8, 4., 2.4)
    volee(o, d, c, pied, haut, 2.)
    for s in (-1, 1):
        z = 2.4 + s * 1.2
        solide(o, c, P(-3.8, 1.89, z), (11.2, SALLE, .4), SABLE, CHAUX)
        for x in (-7.963, -3.816, .336):
            a = P(x, 2.44, 2.4 + 1.4 * s)
            lanterne_mur(g, o, d, a, X * s)
    # Paroi nord et niche d'attente. La fin de la galerie est vitrée à l'est.
    solide(o, c, P(1.1, 1.89, -6.3), (21., SALLE, .348), CRAIE, CHAUX)
    solide(o, c, P(-10.51, 1.89, -6.3), (2.18, SALLE, .348), NOIX, BOIS)
    solide(o, c, P(1.1, 5.51, 1.2), (21., CHAMBRE, .4), CRAIE, CHAUX)
    # Fermer le fond au palier inférieur et la partie réservée aux pièces.
    solide(o, c, P(-9.584, 5.51, 2.4), (.368, CHAMBRE, 2.), LAQUE, BOIS)
    for x, l in ((-1.36, 20.48), (10.96, 1.28)):
        solide(o, c, P(x, 5.51, 3.6), (l, CHAMBRE, .4), CALCAIRE, CHAUX)
    solide(o, c, P(9.6, 6.784, 3.6), (1.44, .472, .4), CALCAIRE, CHAUX)
    solide(o, c, P(7.2, 5.51, 5.8), (.4, CHAMBRE, 4.), CRAIE, CHAUX)
    # 202 fermée, puis 201 ouverte. Le panneau coulissant est stationné
    # à gauche de la baie. La plaque reste intégralement visible du couloir.
    for x, n in ((4.8, 2), (8.066, 1)):
        p = P(x, 4.029, 3.348)
        panneau(o, p, -X, 1.407, 2.383)
        plaque(d, p + Y * 1.419 - Z * .088, -X)
        numero(o, d, P(x if n == 2 else 9.6, 6.737, 3.329), n)
    for x in (8.877, 10.323):
        relief(o, P(x, 5.236, 3.6), (.098, 2.482, .522), NOIX)
    relief(o, P(9.6, 6.469, 3.6), (1.547, .124, .538), NOIX)
    # Galerie nue, seules les lames du plancher accompagnent le regard.
    for j in range(10):
        q = P(6.7, 4.004, 1.5 + .2 * j)
        pale(o, q, X, -Z, 9.792, .196, melange("653f36", .926 + .104 * cos(j * 3.872)), BOIS)
    for x in (.678, 3.882, 9.67):
        q = P(x, 6.927, 2.4)
        o.bloc(q, (.181, .187, 2.041), NOIX, BOIS)
        d.bloc(q - Y * .097, (.042, .036, 1.971), BRONZE, LAITON)
    for x in (-7.977, -4.271, -.415, 3.385, 7.116, 10.78):
        if x < 0:
            aln = P(x, 4. + x * 4. / 11.2 + 1.8, 1.4)
        else:
            aln = P(x, 6.24, 1.4)
        lanterne_mur(g, o, d, aln, X, LIN, .821)
    g.ajouter(cle, o, d, c)


def meuble(o, c, p, u, l, h, e, ton=MIEL):
    """Structure ajourée, quatre pieds, ceinture et plateau en débord."""
    v = u.cross(Y)
    c.bloc(p + Y * (h / 2), (l, h, e), NOIX, PLEIN, equerre(u))
    relief(o, p + Y * (h - .034), (l, .068, e), ton, BOIS, u)
    relief(o, p + Y * (h - .103), (l - .092, .089, e - .092), NOIX, BOIS, u)
    for s in (-1, 1):
        for r in (-1, 1):
            t = p + u * ((l * .5 - .079) * s) + v * ((e * .5 - .079) * r)
            o.fut(t, t + Y * (h - .116), .032, .046, NOIX, BOIS, 8)
            disque(o, t + Y * .041, Y, .041, .057, BRONZE, LAITON, 8)
    return p + Y * h


def siege(o, d, c, p, u, tissu):
    v = u.cross(Y)
    t = meuble(o, c, p, u, .483, .426, .461)
    relief(o, t + Y * .037, (.44, .086, .419), tissu, ÉTOFFE, u, .029)
    b = t + v * .201
    c.bloc(b + Y * .248, (.471, .53, .076), NOIX, PLEIN, equerre(u))
    for i in range(-2, 3):
        q = b + u * (.1 * i)
        o.poutre(q, q + .472 * Y + .046 * v, .051 if abs(i) == 2 else .033, NOIX, BOIS)
    relief(o, b + .452 * Y + .043 * v, (.469, .124, .071), LAQUE, BOIS, u)
    for s in (-1, 1):
        disque(d, b + .45 * Y + .043 * v + v * (.034 * s), v, .046, .016, OR, LAITON, 4)


def tasse(d, p, ton):
    disque(d, p + Y * .009, Y, .094, .017, ton, ÉMAIL)
    d.fut(p + Y * .017, p + Y * .106, .043, .059, CRAIE, ÉMAIL, 12)
    disque(d, p + Y * .108, Y, .056, .005, NOIX, TERRE, 12)
    anneau(d, p + Y * .111, X, Z, .057, .005, OR, LAITON, 12)
    anneau(d, p + Y * .068 + X * .059, X, Y, .027, .009, CRAIE, ÉMAIL, 10)


def registre(d, p, u):
    v = u.cross(Y)
    relief(d, p + Y * .012, (.417, .024, .289), GRENAT, ÉTOFFE, u)
    for s in (-1, 1):
        t = p + u * (s * .101) + Y * .044
        relief(d, t, (.194, .041, .268), LIN, ÉTOFFE, u)
        for j in range(9):
            pale(d, t + Y * .021 + v * ((j - 4) * .023), u, -v, .101 + .039 * cos(j), .003, NOIX)
    d.bloc(p + v * .052 + Y * .068, (.019, .007, .387), LAQUE, ÉTOFFE, equerre(u))
    t = p - u * .305 - v * .093
    d.fut(t, t + Y * .077, .046, .033, FERME, ÉMAIL, 8)
    disque(d, t + Y * .079, Y, .037, .017, OR, LAITON, 8)
    axe = (-u * .583 + Y * .814).normalized()
    d.fut(t, t + axe * .363, .006, .004, MIEL, BOIS, 6)
    for s in (-1, 1):
        feuille(d, t + axe * .153, axe * .211, (u * .814 + Y * .583) * (s * .037), LIN, vent=0.)


def lit(o, d, c):
    t = P(8.179, 4., 7.335)
    meuble(o, c, t - Z, X, 1.25, .389, 2.117, NOIX)
    solide(o, c, t + Y * .554, (1.282, 1.107, .086), LAQUE, BOIS)
    relief(o, t + Y * 1.125, (1.314, .091, .105), MIEL)
    for i in range(-4, 5):
        q = t + Y * .917 + X * (i * .125) - Z * .046
        disque(d, q, Z, .065, .024, BRONZE, LAITON, 4)
    q = t - Z * 1.06 + Y * .51
    relief(o, q, (1.206, .249, 2.016), CRAIE, ÉTOFFE, X, .085)
    c.bloc(q, (1.206, .249, 2.016), CRAIE)
    relief(o, t - Z * .343 + Y * .708, (.842, .169, .437), LIN, ÉTOFFE, X, .059)
    for s in (-1, 1):
        for k, col in ((.346, MIEL), (.318, VERT)):
            relief(d, t + X * (s * k) + Y * .708 - Z * .343, (.018, .176, .444),
                   col, ÉTOFFE, X, .007)
    # Couverture tendue entre les angles, retombées souples sur les côtés.
    def point_couette(i, j):
        x, z = (i - 7) / 7, j / 18
        y = .71 - .389 * x ** 16 + .026 * cos(8.3 * x + 2.2 * z) + .011 * cos(18.9 * z)
        return t + X * (.878 * x - .206 * x ** 3) + Y * y - Z * (.636 + 1.396 * z + .029 * cos(6 * x))
    for i in range(14):
        for j in range(18):
            col = (VERT if (i // 2 + j // 2) % 2 else LAQUE)
            if j in (1, 15) or i in (0, 13):
                col = MIEL if i % 2 == 0 else OR
            if j == 0:
                col = LIN
            o.face([point_couette(i, j), point_couette(i + 1, j), point_couette(i + 1, j + 1),
                    point_couette(i, j + 1)], col, ÉTOFFE)
    for j in (0, 18):
        for i in range(14):
            a, b = point_couette(i, j), point_couette(i + 1, j)
            if j:
                a, b = b, a
            o.face([a, a - Y * .094, b - Y * .094, b], LIN if not j else LAQUE, ÉTOFFE)


def chambre(g):
    cle = "mansarde_201"
    o, d = g.lot(cle, "Chambre201"), g.lot(cle, "ProcheChambre201")
    c = g.contact(cle, "Chambre201")
    # Parquet sombre jointé, carrés de vingt centimètres à fil alterné.
    r = Random(201)
    for i in range(21):
        for j in range(20):
            q = P(7.5 + .2 * i, 4.005, 3.9 + .2 * j)
            clair = (i + j) % 2 == 1
            u = X if clair else Z
            pale(o, q, u, Y.cross(u), .197, .197,
                 melange("754839" if clair else "463035", r.uniform(.912, 1.09)), BOIS)
    for z in (4.031, 5.856, 7.66):
        relief(o, P(9.51, 6.937, z), (4.19, .171, .134), NOIX)
    for x in (7.46, 11.55):
        relief(o, P(x, 4.085, 5.8), (.107, .17, 4.), MIEL)
    relief(o, P(9.53, 4.085, 7.734), (4.18, .17, .124), MIEL)
    lit(o, d, c)
    # Malle ferrée et ferrures de fermeture au pied du lit.
    t = P(7.814, 4., 4.524)
    solide(o, c, t + Y * .292, (.641, .574, 1.038), NOIX, BOIS)
    relief(o, t + Y * .574, (.672, .126, 1.081), MIEL)
    for z in (-.433, .433):
        cadre(d, t + Y * .343 + Z * z, X, .631, .59, FERME, .036, .081, FER)
    disque(d, t + X * .329 + Y * .404, X, .109, .064, OR, LAITON, 4)
    anneau(d, t + X * .376 + Y * .365, Z, Y, .061, .016, OR, LAITON, 10)
    # Une étoile de marqueterie dans le panneau du chevet.
    q = P(7.429, 5.709, 6.612)
    relief(o, q, (.064, 1.116, 1.131), NOIX)
    cadre(d, q + X * .051, -Z, 1.092, 1.069, MIEL, .069, .056)
    for i in range(-2, 3):
        for j in range(-2, 3):
            a = q + X * .057 + .19 * (Z * i + Y * j)
            k = abs(i) + abs(j)
            disque(d, a, X, .134, .039, [CIRE, LAQUE, VERT, BRONZE, GRENAT][k], ÉMAIL, 4)
            if k in (0, 2):
                disque(d, a + X * .023, X, .068, .024, OR, LAITON, 8)
    # Bureau en regard du jour oriental, deux fauteuils au sud.
    table = meuble(o, c, P(11.13, 4., 5.372), Z, 1.354, .787, .643)
    registre(d, table, Z)
    # Une veilleuse basse ne coupe pas la vue par-dessus le bureau.
    q = table - Z * .514 - X * .147
    disque(o, q + Y * .024, Y, .114, .048, LAQUE, ÉMAIL)
    disque(o, q + Y * .059, Y, .076, .032, OR, LAITON)
    lanterne(o, q + Y * .298, Z, .626, CIRE)
    g.eclairer(q + Y * .27 - X * .137, CIRE, 2.95, .748, .022)
    tasse(d, table + Z * .471, LAQUE)
    siege(o, d, c, P(10.523, 4., 5.188), Z, GRENAT)
    for s in (-1, 1):
        siege(o, d, c, P(10.102 + .836 * s, 4., 6.925), -Z * s, VERT if s < 0 else GRENAT)
    t = meuble(o, c, P(10.109, 4., 6.928), X, .679, .515, .565)
    for s in (-1, 1):
        tasse(d, t + X * (.171 * s) - Z * (.062 * s), VERT)
    lanterne_mur(g, o, d, P(7.409, 6.249, 5.42), -Z, CIRE)
    lanterne_mur(g, o, d, P(10.868, 6.278, 3.801), X, LIN, .872)
    g.ajouter(cle, o, d, c)


def bouquet(o, d, p, e=1.):
    o.fut(p, p + Y * (.191 * e), .058 * e, .129 * e, LAQUE, ÉMAIL, 10)
    o.fut(p + Y * (.191 * e), p + Y * (.306 * e), .129 * e, .071 * e, VERT, ÉMAIL, 10)
    for h, r in ((.196, .129), (.305, .074)):
        disque(o, p + Y * (h * e), Y, r * e, .018 * e, OR, LAITON, 10)
    p = p + Y * (.287 * e)
    for i in range(7):
        a = i * 2.4
        u = X * cos(a) + Z * sin(a)
        t = p + e * (u * (.088 + .025 * i) + Y * (.247 + .077 * cos(i * 3.32)))
        d.fut(p, t, .006, .004, VERT, BOIS, 5)
        feuille(d, p.lerp(t, .36), (u * .135 + Y * .054) * e, u.cross(Y) * (.054 * e), VERT, vent=0.)
        corolle(d, t, Y.cross(u), (u - Y) * .704, .063 * e, (GRENAT, LIN, CIRE)[i % 3], nb=5)


def accueil(g, o, d, c):
    p = P(5.045, 0., -2.332)
    solide(o, c, p + Y * .548, (4.675, 1.09, .914), NOIX, BOIS)
    t = p + Y * 1.139
    relief(o, t - Y * .042, (4.814, .096, 1.073), MIEL)
    for y in (.109, .987):
        relief(o, p + Y * y, (4.702, .111, .978), BRONZE, LAITON)
    for j in range(-2, 3):
        q = p + X * (.926 * j) + Z * .453 + Y * .554
        relief(o, q, (.847, .711, .093), LAQUE)
        cadre(o, q + Z * .045, X, .806, .657, MIEL, .042, .059)
        for i in (-1, 0, 1):
            disque(d, q + X * (i * .228) + Z * .058, Z, .163 - abs(i) * .059,
                   .035, OR if not i else VERT, LAITON, 4)
    registre(d, t + Z * .238, X)
    bouquet(o, d, t + X * 1.738 - Z * .176, 1.322)
    # Timbre de réception en laiton et poussoir.
    q = t + X * .916 + Z * .229
    disque(o, q + Y * .028, Y, .146, .056, NOIX, BOIS)
    for i in range(4):
        o.fut(q + Y * (.058 + .025 * i), q + Y * (.083 + .025 * i),
              .126 - .005 * i * i, .126 - .005 * (i + 1) ** 2, OR, LAITON, 16)
    disque(o, q + Y * .176, Y, .012, .049, BRONZE, LAITON)
    disque(o, q + Y * .209, Y, .033, .018, BRONZE, LAITON)
    # Un casier par chambre devant le mur de service et clefs suspendues.
    q = P(4.989, 1.79, -6.056)
    relief(o, q, (4.116, 1.998, .144), NOIX)
    for i in range(-4, 5):
        relief(o, q + X * (.492 * i) + Z * .153, (.056, 1.812, .293), MIEL)
    for j in range(-2, 3):
        relief(o, q + Y * (.463 * j) + Z * .156, (4.062, .069, .304), MIEL)
    for i in range(8):
        for j in range(4):
            t = q + X * ((i - 3.5) * .492) + Y * ((j - 1.5) * .463) + Z * .12
            disque(d, t + Y * .109, Z, .021, .133, OR, LAITON, 8)
            if (i * 3 + j) % 5:
                anneau(d, t + Y * .059 + Z * .05, X, Y, .058, .011, OR, LAITON, 10)
                d.bloc(t - Y * .066 + Z * .049, (.029, .152, .027), BRONZE, LAITON)
                d.bloc(t - Y * .11 + Z * .049 + X * .036, (.068, .046, .022), OR, LAITON)
    for x in (2.281, 7.735):
        lanterne_mur(g, o, d, P(x, 2.653, -6.126), X)


def vestibule(g):
    cle = "accueil_est"
    o, d = g.lot(cle, "AccueilEst"), g.lot(cle, "ProcheAccueilEst")
    c = g.contact(cle, "AccueilEst")
    accueil(g, o, d, c)
    # Panneaux de chêne en retour sous les appliques et tableau en relief
    # au tournant. Les marches et la clef indiquent l'accès aux chambres.
    for i in range(-4, 5):
        t = P(-11.541, .534, 1.554 * i)
        relief(o, t, (.092, 1.066, 1.558), NOIX)
        cadre(o, t + X * .039, -Z, 1.341, .812, MIEL, .054, .069)
        for k in range(-2, 3):
            relief(d, t + X * .052 + Z * (k * .256), (.034, .72, .248),
                   melange("795038", 1. + .099 * cos(3.2 * i + k)))
    relief(o, P(-11.51, 1.082, 0.), (.242, .098, 13.971), MIEL)
    for z in (-3.877, 1.112, 5.418):
        lanterne_mur(g, o, d, P(-11.6, 2.539, z), -Z)
    t = P(-11.54, 2.06, -.074)
    relief(o, t, (.111, 1.117, 1.528), LAQUE)
    cadre(d, t + X * .061, -Z, 1.489, 1.079, OR, .041, .052, LAITON)
    for i in range(4):
        q = t + X * .082 + Z * (i * .24 - .319) + Y * (i * .141 - .318)
        relief(o, q, (.052, .061, .317), LIN, ÉMAIL)
        relief(o, q - Z * .121 - Y * .061, (.052, .146, .065), LIN, ÉMAIL)
    q = t + X * .085 - Z * .319 + Y * .229
    anneau(o, q, Z, Y, .12, .028, OR, LAITON, 12)
    relief(o, q + Z * .244, (.063, .052, .279), OR, LAITON)
    relief(o, q + Z * .347 - Y * .064, (.063, .125, .065), OR, LAITON)
    for z in (.429, 4.371):
        relief(o, P(-3.8, 3.642, z), (11.396, .276, .201), NOIX)
    for x in (-9.313, -5.718, -1.997, 1.713):
        for z, s in ((.979, -1), (3.821, 1)):
            t = P(x, 0., z)
            relief(o, t + Y * 1.879, (.186, 3.758, .146), NOIX)
            for y in (.22, 3.51):
                relief(o, t + Y * y, (.255, .241, .198), MIEL)
            o.poutre(t + Y * 3.084, t + Y * 3.689 + s * Z * .55, .082, NOIX, BOIS)
    for x in (3.616, 6.579):
        t = P(x, 2.648, -2.251)
        o.fut(t + Y * .202, t + Y * 1.117, .026, .026, FERME, FER, 6)
        lanterne(o, t, X, 1.284)
        g.eclairer(t - Y * .289, LIN, 4.18, 1.822, .013)
    # Tapis filé de la porte au tournant, incrustations aux deux seuils.
    pale(o, P(.243, .008, -.019), X, -Z, 22.537, 1.776, GRENAT, ÉTOFFE)
    for s in (-1, 1):
        for z, col in ((.755, CIRE), (.706, MERISIER), (.847, OR)):
            pale(o, P(.243, .011, -.019 + z * s), X, -Z, 22.504, .023, col, ÉTOFFE)
        for i in range(-20, 21):
            t = P(.248 + .541 * i, .013, -.019 + .492 * s)
            disque(d, t, Y, .116, .006, OR, ÉTOFFE, 4)
            disque(d, t + Y * .004, Y, .073, .006, LAQUE, ÉTOFFE, 4)
    # Bancs au nord, petite salle des petits déjeuners au sud.
    for x in (-7.878, -3.382, .124):
        p = P(x, 0., -5.51)
        meuble(o, c, p, X, 2.667, .455, .784)
        relief(o, p + Y * .491, (2.561, .103, .733), GRENAT, ÉTOFFE)
        relief(o, p + Y * .757 - Z * .347, (2.66, .731, .073), NOIX)
        cadre(o, p + Y * 1.927 - Z * .532, X, 1.911, .971, MIEL)
        for k in range(-2, 3):
            q = p + X * (.351 * k) + Y * 1.899 - Z * .578
            disque(o, q, Z, .363 - .079 * abs(k), .112, LAQUE, ÉMAIL, 4)
            disque(o, q + Z * .063, Z, .203 - .051 * abs(k), .027, OR, LAITON, 4)
        lanterne_mur(g, o, d, P(x - 1.283, 2.505, -6.126), X)
    for x, z in ((-8.546, -2.912), (-2.464, -2.826), (-8.223, 5.61),
                 (-3.38, 5.723), (2.726, 5.797), (8.3, 5.746)):
        t = meuble(o, c, P(x, 0., z), X, 1.502, .763, .824)
        for s in (-1, 1):
            siege(o, d, c, P(x + s * 1.011, 0., z), -Z * s, LAQUE if x < 0 else GRENAT)
            tasse(d, t + X * (.503 * s) + Z * (.184 * s), VERT)
            disque(d, t + X * (.454 * s) + Y * .022 - Z * (.084 * s), Y, .133, .036, LIN, ÉMAIL)
        bouquet(o, d, t)
    for x in (-10.696, -7.623, -4.25, -.277, 3.489, 6.821, 10.161):
        for z, l in ((-3.307, 7.665), (5.837, 3.951)):
            relief(o, P(x, 3.656, z), (.201, .256, l), NOIX)
        for z in (-.494, 4.712):
            if z < 0 and x in (-7.623, -.277, 6.821):
                continue
            t = P(x, 2.941, z)
            o.fut(t + Y * .277, t + Y * .687, .021, .021, FERME, FER, 6)
            lanterne(o, t)
            g.eclairer(t - Y * .154, CIRE, 5.99, 1.721, .018)
    g.ajouter(cle, o, d, c)


def construire(racine, nom="AubergeStachion"):
    g = Fabrique(nom, "stachion", racine)
    enveloppe(g)
    passages(g)
    chambre(g)
    vestibule(g)
    g.finir(P(y=3.), 24.)
