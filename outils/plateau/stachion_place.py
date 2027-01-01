"""Stachion, le portail des neuf clefs et le damier de la place du 006.

Dessin : docs/cartes/006-v1, D87. Le centre du premier pavé est à
24,20 m de chaque axe. Les groupes sont une option de composition.
Les diaphragmes, l'arc du jardin et les activités de rue sont inventés.
"""
from math import cos, sin, tau

from fabrique_blender import (
    Fabrique, X, Y, Z, point, equerre, pale, disque, anneau, melange,
    GRÈS, ÉMAIL, LAITON, LAMPE, FER, PLEIN,
)

CENTRE = point(2200., 15., -2420.)
DESSUS = .052
ARDOISE = "495473"
CIMENT = "979ea7"
BRONZE = "b57a38"
LUMIERE = "ffe6a3"
LAITON_CLAIR = "efbe62"
BLEU = "225574"
NUIT = "212d41"
AZUR = "28d4ff"
GLACE = "b4faff"


def pavement(g, cle, o, d, c):
    """Quatre grandes tables de pierre, une vraie lacune centrale et sa plinthe."""
    p = CENTRE + Y * DESSUS
    damier = g.lot(cle, "DamierStachion")
    o.bloc(p - Y * .097, (50., .16, 50.), ARDOISE, GRÈS)
    c.bloc(p - Y * .09, (50., .18, 50.), CIMENT, PLEIN)
    # Quatre faces, sans joint doublé. Les pas de 20 cm et les chiffres
    # sont filtrés dans le matériau, indépendamment de la portée de vue.
    for s in (-1, 1):
        pale(damier, p + Z * (12.6 * s), X, -Z, 48.6, 23.4, CIMENT)
        pale(damier, p + X * (12.6 * s), X, -Z, 23.4, 1.8, CIMENT)
    g.ajouter(cle, damier)
    for u in (X, Z, -X, -Z):
        v = u.cross(Y)
        a = p + v * 24.65
        for j in range(27):
            b = a + u * ((j - 13) * 1.8)
            o.bloc(b - Y * .055, (1.794, .11, .700), melange(ARDOISE, 1.16 + .117 * cos(j)), GRÈS, equerre(u))
            for s in (-1, 1):
                d.bloc(b + v * (.249 * s) - Y * .004, (1.785, .014, .025), BRONZE, LAITON, equerre(u))
            for k in (-1, 0, 1):
                t = b + u * (.171 * k)
                e = .088 if k == 0 else .038
                d.face([t - u * e + Y * .005, t + v * e + Y * .005,
                        t + u * e + Y * .005, t - v * e + Y * .005],
                       LAITON_CLAIR if (j + k) % 3 else GLACE, ÉMAIL)
        o.bloc(a + u * 24.65 - Y * .055, (.698, .11, .698), BLEU, GRÈS)
        anneau(d, a + u * 24.65 + Y * .002, X, Z, .218, .013, LAITON_CLAIR, LAITON, 16)
    # Le repère du portail est enchâssé dans l'unique module de 1,80 m.
    o.bloc(p - Y * .021, (1.80, .054, 1.80), NUIT, FER)
    for j in range(3):
        disque(o, p + Y * (.007 + j * .005), Y, .845 - .258 * j, .012,
               (LAITON_CLAIR, BLEU, AZUR)[j], (LAITON, ÉMAIL, LAMPE)[j], 36)
    for j in range(36):
        u = X * cos(tau * j / 36) + Z * sin(tau * j / 36)
        l = .172 if j % 4 == 0 else .083
        d.bloc(p + u * .711 + Y * .014, (l, .009, .036), NUIT, FER, equerre(u))
    for j in range(2):
        anneau(o, p + Y * .019, X, Z, .391 + .135 * j, .011, AZUR, LAMPE, 36)
    c.bloc(p + Y * .009, (1.8, .018, 1.8), CIMENT, PLEIN)


def prisme(o, p, u, hauteur, r, teinte, mat):
    """Taille longue, ceinture à quatre pans, deux pointes."""
    v = u.cross(Y)
    h = hauteur * .5
    b = [p + e * r for e in (u, v, -u, -v)]
    for j in range(4):
        a, t = b[j], b[(j + 1) % 4]
        o.face([p + Y * h, t, a], melange(teinte, 1.11 if j % 2 else .81), mat)
        o.face([p - Y * h, a, t], melange(teinte, .82 if j % 2 else .59), mat)


def portail(g, cle, o, d, c):
    """Dix-huit prismes au-dessus des axes libres. Deux peaux de lumière."""
    p = CENTRE + Y * DESSUS
    # Les bords de cuivre ne portent rien sous 2,62 m. Le voile bleu est
    # franchissable du nord au sud, d'est en ouest et par le chemin oblique.
    for s in (-1, 1):
        u = X * s
        a = p + u * 2.532
        for h, w, l, e, col, mat in (
            (3.607, .507, 1.226, .682, BLEU, ÉMAIL),
            (3.198, .665, .146, .831, LAITON_CLAIR, LAITON),
            (4.265, .756, .298, .905, BRONZE, LAITON),
            (4.956, .647, 1.168, .887, NUIT, FER),
            (5.483, .731, .132, .956, LAITON_CLAIR, LAITON),
            (5.764, .746, .431, .983, ARDOISE, GRÈS),
        ):
            o.taille_douce(a + Y * h, (w, l, e), col, mat, coupe=.065)
        c.bloc(a + Y * 4.491, (.647, 2.996, .882), CIMENT)
        prisme(o, a + Y * 3.022, X, .806, .301, AZUR, LAMPE)
        prisme(c, a + Y * 3.022, X, .806, .301, CIMENT, PLEIN)
        for t in (-1, 1):
            v = Z * t
            q = a + v * .466
            o.bloc(q + Y * 4.909, (.193, .871, .063), AZUR, LAMPE)
            for x in (-.187, .187):
                d.bloc(q + X * x + Y * 4.912, (.034, .989, .113), LAITON_CLAIR, LAITON)
            for h in (3.463, 3.759, 4.055):
                d.bloc(a + v * .356 + Y * h, (.438, .051, .027), BRONZE, LAITON)
                d.boule(a + v * .393 + Y * h, (.071, .071, .042), GLACE, ÉMAIL, 8, 4)
            # Une console en escalier, suspendue à la traverse métallique.
            for j in range(4):
                t0 = a + v * .688 - u * (j * .234) + Y * (4.984 + j * .246)
                o.taille_douce(t0, (.281, .754, .325), BLEU if j % 2 else BRONZE, ÉMAIL, coupe=.037)
                d.bloc(t0 + v * .167, (.207, .408, .018), LAITON_CLAIR, LAITON)
                d.bloc(t0 + v * .186, (.127, .271, .027), AZUR, LAMPE)
        q = a + Y * 6.136
        disque(o, q, Y, .443, .328, BRONZE, LAITON, 8)
        prisme(o, q + Y * .683, X, 1.326, .337, AZUR, LAMPE)
        prisme(c, q + Y * .683, X, 1.326, .337, CIMENT, PLEIN)
    for h, w, e, b, ton, mat in (
        (5.823, 4.374, .291, .836, BLEU, ÉMAIL),
        (6.012, 5.966, .136, 1.158, LAITON_CLAIR, LAITON),
        (6.191, 4.078, .257, 1.016, ARDOISE, GRÈS),
        (6.389, 3.121, .141, .898, BRONZE, LAITON),
    ):
        o.taille_douce(p + Y * h, (w, e, b), ton, mat, k=0, coupe=.067)
    c.bloc(p + Y * 6.037, (4.51, .642, 1.091), CIMENT)
    for s in (-1, 1):
        # Deux claviers de neuf clefs, l'une des deux faces se lit à rebours.
        v = Z * s
        for j in range(9):
            b = p + X * (.364 * (j - 4)) + v * .628
            h = (.541, .681, .713, .868, 1.067, .578, .928, .649, .436)[j]
            o.taille_douce(b + Y * (5.965 - h * .5), (.31, h, .215),
                           BLEU if j % 3 else LAITON_CLAIR, ÉMAIL, coupe=.023)
            d.bloc(b + v * .112 + Y * (5.918 - h * .5),
                   (.184, h * .629, .037), NUIT, FER)
            prisme(d, b + v * .15 + Y * (5.983 - h * .5), X, .27, .069, GLACE, LAMPE)
        o.bloc(p + v * .567 + Y * 6.226, (3.811, .049, .074), AZUR, LAMPE)
    q = p + Y * 7.058
    prisme(o, q, X, 1.326, .526, AZUR, LAMPE)
    prisme(c, q, X, 1.326, .526, CIMENT, PLEIN)
    for j in range(4):
        u = (X, Z, -X, -Z)[j]
        o.poutre(q + u * .804, q + Y * .804, .094, LAITON_CLAIR, LAITON)
        o.poutre(q + u * .804, q - Y * .804, .094, LAITON_CLAIR, LAITON)
    halo = g.lot(cle, "HaloStachion")
    for niveau in (0, 1):
        anneaux = []
        for h, a, b in ((.044, .661, .568), (.77, 1.10, .524), (3.25, 2.261, .624),
                        (4.946, 2.374, .647)):
            # Discrète seconde peau, avec des facettes décalées d'un demi-pan.
            v = []
            for j in range(24):
                t = tau * (j + .5 * niveau) / 24
                v.append(p + Y * h + (1. - niveau * .23) * (X * (cos(t) * a) + Z * (sin(t) * b)))
            anneaux.append(v)
        for a, b in zip(anneaux, anneaux[1:]):
            for j in range(24):
                halo.face([a[j - 1], b[j - 1], b[j], a[j]], AZUR)
    g.ajouter(cle, halo)
    g.eclairer(p + Y * 2.787, "47b4ff", 7.317, 2.23)
    g.eclairer(p + Y * .786, "229aff", 3.541, 1.38)


def construire(racine, nom="PlaceStachion"):
    g = Fabrique(nom, "stachion", racine)
    cle = "damier"
    o = g.lot(cle, "CadreStachion")
    d = g.lot(cle, "ProcheNeufClefs")
    c = g.contact(cle, "Place")
    pavement(g, cle, o, d, c)
    portail(g, cle, o, d, c)
    g.ajouter(cle, o, d, c)
    from stachion_place_bati import BATI, maison
    for k in range(len(BATI)):
        maison(g, CENTRE, k)
    from stachion_place_jardin import jardin
    jardin(g, CENTRE)
    g.finir(CENTRE + Y * 5., 62.)
