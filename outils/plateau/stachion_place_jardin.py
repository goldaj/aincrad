"""Le portique du nord, ses deux terrasses traversantes et les ateliers ouverts."""
from math import cos, sin, tau, pi
from random import Random

from fabrique_blender import (
    X, Y, Z, radial, equerre, disque, cintre, feuille, corolle,
    melange, lanterne, BOIS, LAITON, ÉMAIL, GRÈS, TRONC, TERRE,
)
from gradins_blender import gradins
from stachion_place_bati import (
    CRAIE, MIEL, GREGE, NOIX, CHENE, OR, LAIT, LAGON, JADE, FRAISE, BLE,
    taille, montant, auvent, balustrade, pot,
)

VERTS = ("4b652e", "729338", "67963e", "8ba935", "80a943", "375f3c")
ROSES = ("ffcb96", "ffeabc", "ed5654", "e7837e", "ffdbc6")


def arcade(o, d, c, p):
    """Le cintre porte un linteau droit. Chaque tympan rejoint l'extrados."""
    largeur, rayon, naissance, sommet = 7.59, 5.267, 7.145, 14.33
    a = p + Y * naissance
    for s in (-1, 1):
        m = p + X * ((largeur + rayon) * .5 * s)
        f = largeur - rayon
        taille(o, m + Y * (naissance * .5), (f, naissance, 3.891), CRAIE)
        taille(o, m + Y * ((naissance + sommet) * .5),
               (f, sommet - naissance, 3.891), CRAIE)
        c.bloc(m + Y * (sommet * .5), (f, sommet, 3.891), CRAIE)
        for h, e, r, teinte in ((.33, .686, .49, GREGE), (.972, .313, .327, MIEL),
                                 (6.663, .129, .182, MIEL), (6.938, .387, .386, CRAIE)):
            taille(o, m + Y * h, (f + r, e, 3.89 + r), teinte)
        for t in (-1, 1):
            v = Z * t
            q = m + v * 1.975
            taille(o, q + Y * 3.872, (1.01, 4.664, .144), MIEL)
            taille(o, q + v * .087 + Y * 3.872, (.828, 4.397, .144), LAGON, ÉMAIL)
            for k in range(9):
                b = q + v * .179 + Y * (2.212 + k * .413)
                for x in (-1, 1):
                    d.poutre(b + X * (.292 * x), b + Y * .173, .037, OR, LAITON)
                    d.poutre(b + X * (.292 * x), b - Y * .173, .037, OR, LAITON)
                disque(d, b, v, .077 if k % 3 else .132, .057, LAIT, ÉMAIL, 8)
    # Naissances entières au contact des piles et fermeture jusqu'à la dalle.
    n = 30
    bord = Z * 1.946
    pts = [a + X * (rayon * cos(pi * j / n)) + Y * (rayon * sin(pi * j / n)) for j in range(n + 1)]
    for q, r in zip(pts, pts[1:]):
        s = r + Y * (p.y + sommet - r.y)
        t = q + Y * (p.y + sommet - q.y)
        for lot in (o, c):
            lot.face([q - bord, q + bord, r + bord, r - bord], GREGE, GRÈS)
            lot.face([r + bord, q + bord, t + bord, s + bord], CRAIE, GRÈS)
            lot.face([q - bord, r - bord, s - bord, t - bord], CRAIE, GRÈS)
    for t in (-1, 1):
        v = Z * t
        q = a + v * 1.989
        cintre(o, q, X, v, rayon - .041, rayon - .041, .523, .292, MIEL,
               n=31, claveaux=True, cle=.105)
        cintre(d, q + v * .012, X, v, rayon + .49, rayon + .49, .067, .263, OR, LAITON, 36)
        for j in range(-4, 5):
            z = q + X * (j * 1.267) + Y * 6.291
            disque(o, z, v, .337 if j == 0 else .203, .144, OR, LAITON, 4)
            disque(d, z + v * .093, v, .197 if j == 0 else .127, .092, LAGON, ÉMAIL, 4)
    for y, h, dep, ton in ((sommet, .242, 4.373, MIEL), (sommet + .411, .627, 3.851, CRAIE)):
        taille(o, p + Y * y, (15.672, h, dep), ton, GRÈS, X, 0)
    c.bloc(p + Y * (sommet + .352), (15.672, .741, 4.173), CRAIE)
    for j in (-1, 1):
        b = p + X * (j * 6.449) + Y * (sommet + .777)
        taille(o, b + Y * .414, (1.832, .847, 2.488), CRAIE)
        taille(o, b + Y * .839, (2.203, .168, 2.731), MIEL)


def arbrisseau(o, d, p, r, e, clair):
    """Chaque masse conserve ses branches et ses deux épaisseurs de feuillage."""
    cime = p + Y * (e * 2.741) + X * r.uniform(-.381, .381)
    coude = p + Y * (1.72 * e) - Z * (e * .146)
    o.courbe([p, p + Y * (e * .289), coude, cime], [e * .317, e * .208, e * .142, e * .061],
             NOIX, TRONC, 8, lisser=True)
    for j in range(10):
        u = radial(j * 2.381 + r.uniform(-.142, .142))
        a = coude.lerp(cime, j * .098)
        b = a + (Y * r.uniform(.382, .723) + u * r.uniform(.694, 1.057)) * e
        t = b + (Y * r.uniform(.456, 1.09) + u * r.uniform(.24, .792)) * e
        o.courbe([a, b, t], [e * .098, e * .067, e * .026], NOIX, TRONC, 6)
        for i in range(4):
            q = t + radial(i * 1.571 + j) * (.413 * e) + Y * r.uniform(-.112, .271) * e
            o.poutre(t, q, .039 * e, NOIX, TRONC)
            teinte = r.choice(VERTS[1:5] if clair else VERTS)
            for z in range(19):
                v = radial(z * 2.41 + i * .357)
                h = r.uniform(-.356, .577)
                taille_feuille = e * r.uniform(.438, .82)
                feuille(o, q, (v + Y * h) * taille_feuille, v.cross(Y) * (e * .193),
                         melange(teinte, 1. + h * .821), 13.)
                if z % 3 == 0:
                    t0 = q.lerp(b, .361)
                    feuille(d, t0, (v + Y * (h + .189)) * (taille_feuille * .61),
                             v.cross(Y) * (.092 * e), teinte, 14.)
    for j in range(5):
        u = radial(j * tau / 5)
        o.courbe([p + Y * (.411 * e), p + u * (.281 * e), p + u * (.492 * e) - Y * .038],
                 [.064 * e, .091 * e, .015 * e], NOIX, TRONC, 6)


def jardiniere(o, d, c, p, u, l, e, r, arbre=False):
    a = equerre(u)
    v = u.cross(Y)
    h = .643
    c.bloc(p + Y * (h * .5), (l, h, e), CRAIE, axes=a)
    taille(o, p + Y * .281, (l, .583, e), GREGE, GRÈS, u)
    taille(o, p + Y * .586, (l + .098, .117, e + .098), CRAIE, GRÈS, u)
    o.bloc(p + Y * .642, (l - .219, .052, e - .219), "644635", TERRE, a)
    if arbre:
        z = p + Y * .629
        arbrisseau(o, d, z, r, r.uniform(1.46, 1.94), r.random() < .51)
        c.fut(z, z + Y * 3.583, .371, .22, NOIX, n=8)
    rose = r.choice(ROSES)
    for i in range(round(2.84 * l)):
        q = p + Y * .641 + u * r.uniform(-.431 * l, .431 * l) + v * r.uniform(-.36 * e, .36 * e)
        for j in range(6):
            w = radial(j * 2.645 + i)
            feuille(o, q, w * r.uniform(.178, .412) + Y * r.uniform(.114, .52),
                     w.cross(Y) * r.uniform(.077, .139), r.choice(VERTS), 15.)
        t = q + Y * r.uniform(.351, .647) + u * r.uniform(-.133, .133)
        d.fut(q, t, .013, .007, "557735", n=4)
        corolle(d, t, u, -v + Y * .57, r.uniform(.061, .104), rose if i % 4 else "eeedcc",
                nb=5, relief=(i % 5 == 0))


def banc(o, d, c, p, u, ton):
    v = u.cross(Y)
    a = equerre(u)
    c.bloc(p + Y * .243, (2.37, .486, .601), NOIX, axes=a)
    c.bloc(p + Y * .709 - v * .282, (2.371, .558, .101), NOIX, axes=a)
    for s in (-1, 1):
        m = p + u * (.91 * s)
        taille(o, m + Y * .21, (.237, .418, .508), GREGE, GRÈS, u)
        o.poutre(m - v * .222 + Y * .253, m - v * .313 + Y * 1.029, .104, NOIX)
        d.boule(m - v * .313 + Y * 1.014, (.063, .063, .063), OR, LAITON, 7, 4)
    for j in range(3):
        taille(o, p + Y * .443 + v * ((j - 1) * .194), (2.392, .086, .185), CHENE, BOIS, u, 0)
    for j in range(2):
        taille(o, p + Y * (.698 + j * .186) - v * (.193 + j * .026), (2.383, .171, .078), ton, BOIS, u, 0)
    for j in (-1, 0, 1):
        disque(d, p + Y * .873 - v * .181 + u * (j * .416), v, .076, .024, OR, LAITON, 4)


def terrasse(g, o, d, c, p, r, s):
    a = p + Y * 1.361
    taille(o, p + Y * .612, (10.441, 1.249, 10.461), GREGE)
    taille(o, p + Y * 1.262, (10.611, .198, 10.611), CRAIE)
    c.bloc(p + Y * .673, (10.611, 1.376, 10.611), CRAIE)
    for signe in (-1, 1):
        v = Z * signe
        pied = p + v * 9.881
        haut = a + v * 5.3055
        gradins(o, c, [pied, haut], 4.221, teinte=CRAIE, socle=GREGE, nez=MIEL, bas=p.y - .047)
        for k in (-1, 1):
            t = a + v * 5.079 + X * (3.761 * k)
            balustrade(o, d, c, t, X, 2.719, CRAIE)
            pied1, haut1 = [q + X * (2.232 * k) for q in (pied, haut)]
            # Deux lisses inclinées sur plots et des ferrures de reprise.
            for j in range(4):
                b = pied1.lerp(haut1, j / 3)
                montant(o, c, b, X, .962, .291, .293, CRAIE)
                if j == 0:
                    lanterne(d, b + Y * 1.369, X, 1.051, LAIT)
                    g.eclairer(b + Y * 1.369, LAIT, 4.517, .741)
            for h, e, col in ((1.02, .129, NOIX), (.62, .046, OR)):
                o.poutre(pied1 + Y * h, haut1 + Y * h, e, col, BOIS)
            c.poutre(pied1 + Y * .551, haut1 + Y * .551, 1.124, GREGE, largeur=.145)
    for k in (-1, 1):
        balustrade(o, d, c, a + X * (5.147 * k), Z, 10.163, CRAIE)
    jardiniere(o, d, c, a + X * (3.691 * s), Z, 6.781, 2.096, r, True)
    banc(o, d, c, a - X * (3.992 * s), Z * -s, JADE)
    for k in (-1, 1):
        pot(d, a - X * (4.031 * s) + Z * (2.032 * k), .729, LAGON)


def loge(g, o, d, c, p, u, k, r):
    # Un seul comptoir de pierre, mais deux accès entre quatre appuis.
    v = u.cross(Y)
    t = equerre(u)
    col = (JADE, FRAISE, LAGON)[k]
    for j in (-1, 1):
        for s in (-1, 1):
            montant(o, c, p + u * (4.04 * s) + v * (2.78 * j), u, 4.17, .417, .484)
        taille(o, p + v * (2.78 * j) + Y * 4.301, (8.781, .39, .741), MIEL, GRÈS, u, 0)
        taille(o, p + u * (4.04 * j) + Y * 4.31, (.584, .385, 5.486), CRAIE, GRÈS, u, 2)
        banc(o, d, c, p - v * 2.319 + u * (1.822 * j), u, col)
        f = p + u * (3.081 * j) + v * 2.656 + Y * 3.287
        o.poutre(f + Y * .331, f + Y * .939, .029, OR, LAITON)
        lanterne(d, f, u, 1.39, LAIT)
        g.eclairer(f, LAIT, 5.12, .979)
    c.bloc(p + Y * 4.44, (8.761, .679, 6.26), CRAIE, axes=t)
    for j in range(14):
        taille(o, p + Y * 4.592 + u * ((j - 6.5) * .622), (.302, .289, 6.427), NOIX, BOIS, u, 2)
    auvent(o, d, p + Y * 4.623 + v * 3.169, u, 7.858, 1.727, col)
    comptoir = p + v * 1.427 - u * .891
    taille(o, comptoir + Y * .456, (4.624, .934, 1.218), GREGE, GRÈS, u)
    taille(o, comptoir + Y * .967, (4.803, .125, 1.352), CHENE, BOIS, u, 0)
    c.bloc(comptoir + Y * .616, (4.803, 1.243, 1.352), GREGE, axes=t)
    for j in range(7):
        a = comptoir + u * ((j - 3) * .637) + Y * 1.032
        if k == 0:
            pot(d, a + v * r.uniform(-.272, .123), r.uniform(.416, .762), (JADE, BLE, COL_ORANGE)[j % 3])
        elif k == 1:
            for i in range(3):
                taille(d, a + Y * (.042 + i * .086), (.506, .083, .621 - i * .103),
                       (NOIX, FRAISE, MIEL, JADE)[(i + j) % 4], BOIS, u, 0)
        else:
            disque(d, a + Y * .038, Y, .279, .069, MIEL, GRÈS, 12)
            for b in range(5):
                d.boule(a + Y * .148 + radial(tau * b / 5) * .154,
                        (.091, .092, .088), (FRAISE, BLE, COL_ORANGE)[j % 3], ÉMAIL, 7, 4)
    # Les traverses de l'arrière sont chargées de feuillage.
    jardiniere(o, d, c, p - v * 3.592, u, 7.72, 1.183, r)
    for i in range(17):
        b = p + u * r.uniform(-3.71, 3.71) - v * r.uniform(1.724, 3.04) + Y * 4.718
        # Fixer chaque départ de lierre à la traverse la plus proche.
        centre = round((b - p).dot(u) / .622 + 6.5) - 6.5
        a = b + u * (.622 * centre - (b - p).dot(u))
        if (b - a).length > .079:
            o.poutre(a, b, .053, "5f6233", TRONC)
        for j in range(9):
            normal = radial(j * 2.4 + i)
            feuille(o, b, normal * r.uniform(.38, .71) + Y * r.uniform(.06, .48),
                     normal.cross(Y) * .188, r.choice(VERTS), 14.)


COL_ORANGE = "e78b32"


def jardin(g, centre):
    r = Random(606039)
    cle = "portique"
    o = g.lot(cle, "JardinDesNeuf")
    d = g.lot(cle, "ProchePortique")
    c = g.contact(cle, "Portique")
    from stachion_place_ornements import vigne, ombres
    arcade(o, d, c, centre - Z * 35.2)
    for s in (-1, 1):
        for t in (-1, 1):
            q = centre + X * (s * 6.449) + Y * 16.308 - Z * (35.2 + t * 1.447)
            vigne(o, d, q, -t * X, r, 2.718 if s < 0 else 1.632, 5)
    for s in (-1, 1):
        terrasse(g, o, d, c, centre + X * (16.631 * s) - Z * 35.54, r, s)
    g.ajouter(cle, o, d, c)
    cle = "loges_stachion"
    o = g.lot(cle, "LogesDesNeuf")
    d = g.lot(cle, "ProcheLoges")
    c = g.contact(cle, "Loges")
    ombres(g, o, d, c, centre)
    for k, (x, z, u) in enumerate(((-34., -17.496, -Z), (33.754, -14.664, Z), (33.435, 14.197, Z))):
        loge(g, o, d, c, centre + X * x + Z * z, u, k, r)
    # Suivre le coude de la voie oblique. Les jardinières du sud sont
    # décalées vers l'est, au-delà de sa rive à 3,50 m de l'axe.
    for x, z, u, l, arbre in (
        (-26.558, -16.724, Z, 7.82, True), (26.416, -15.29, Z, 8.327, True),
        (26.728, 13.354, Z, 9.117, True), (-28.88, 29.8, X, 6.569, True),
        (22.445, 32.465, Z, 7.03, True), (-36., 36.95, Z, 6.352, False),
        (-22.286, -26.171, X, 3.59, False), (22.286, -26.171, X, 3.59, False),
    ):
        jardiniere(o, d, c, centre + X * x + Z * z, u, l, 1.672, r, arbre)
    for x, z, u in ((-28.68, 34.04, X), (-28.68, 36.12, -X), (21.041, 32.33, Z)):
        banc(o, d, c, centre + X * x + Z * z, u, LAGON)
    g.ajouter(cle, o, d, c)
