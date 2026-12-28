"""Menuiseries, ferrures et palissage. Toutes les cotes sont en mètres."""

from math import cos, sin, pi, tau
import random

from maillage import (
    V,
    X,
    Y,
    Z,
    melange,
    BOIS,
    CHAUX,
    VITRE,
    LAITON,
    FLEUR,
    GLYCINE,
    LIERRE,
    GRÈS,
    GRAVURE,
    CUIVRE,
    ÉMAIL,
    TERRE,
    BLANC,
    Lot,
)

N = "663933"
BRUN = "955637"
PAIN = "c18551"
CREME = "ffedbf"
OR = "e9ad49"
FONTE = "3b3e4b"
BLEU = "2f6d73"
BLANC_CHAUD = "fff0cf"


def meche(v, p, a, descente, ton, typ=LIERRE, vent=0.045):
    """Le haut est pris dans le treillis, la pointe est libre au vent."""
    v.face(
        [p - a * 0.5, p + a * 0.5, p + a * 0.5 + descente, p - a * 0.5 + descente],
        ton,
        typ,
        [(0, 0), (1, 0), (1, 1), (0, 1)],
        [0, 0, vent, vent],
    )


def grappe(v, p, u, t, rng, taille=1.0, lilas=False):
    """Une nappe suit la structure, les autres retombent hors de son aplomb."""
    p = V(p)
    for i in range(3):
        a = rng.uniform(-0.42, 0.42)
        larg = (u * cos(a) + t * sin(a)) * taille
        base = p + taille * (
            u * (i - 1) * 0.349 + t * rng.uniform(-0.11, 0.16) + Y * rng.uniform(-0.12, 0.071)
        )
        biais = u * rng.uniform(-0.21, 0.23) + t * rng.uniform(0.012, 0.29)
        chute = taille * (biais - Y * rng.uniform(0.657, 1.24))
        couleur = rng.choice([BLANC, "feffe4", "eaffdb", "f2ffe1"])
        meche(v, base, larg, chute, couleur, GLYCINE if lilas and i != 0 else LIERRE, taille * 0.066)


def cep(m, v, p, f, h, rng, lilas=True):
    """Vieux bois tordu puis sarments qui rejoignent les entretoises."""
    t = Z * f
    p = V(p)
    for s in (-1, 1):
        depart = p + 0.106 * s * X
        coude = depart + Y * h * 0.72 + 0.096 * s * X
        fin = p + h * Y + 0.35 * s * X
        m.courbe(
            [
                depart,
                depart - 0.11 * s * X + 0.18 * t + 0.42 * Y,
                p + 0.091 * t + h * 0.46 * Y,
                coude,
                fin,
                fin + X * 0.71 * s,
            ],
            [0.088, 0.067, 0.057, 0.043, 0.039, 0.011],
            N,
            BOIS,
            7,
        )
        for i in range(5):
            q = depart.lerp(coude, 0.27 + 0.184 * i)
            grappe(v, q, X, t, rng, rng.uniform(0.31, 0.67), lilas and i > 1 and s == 1)
        grappe(v, fin, X, t, rng, 1.17, lilas)


def arc(m, p, f, r, rise, section, ton, mat=GRAVURE, segments=12):
    pts = [
        p + X * (r * cos(pi * i / segments)) + Y * (rise * sin(pi * i / segments))
        for i in range(segments + 1)
    ]
    m.courbe(pts, section, ton, mat, 7)


def baie(m, p, f, r=0.78, haut=1.09, montee=0.69, ton=BRUN, verre="487078", dore=False):
    """L'appui de la baie est l'origine. Rayons divergents en imposte."""
    t = Z * f
    p = V(p)
    centre = p + haut * Y
    carreau = [p + t * 0.132 - X * f * r, p + t * 0.132 + X * f * r]
    carreau.extend(
        centre + t * 0.132 + X * f * (r * cos(pi * i / 14)) + Y * (montee * sin(pi * i / 14))
        for i in range(15)
    )
    if getattr(m, "logis", None):
        m.logis.arcade(m, p, f, r, haut, montee)
    else:
        m.face(carreau, verre, VITRE)
    arc(m, centre + 0.125 * t, f, r + 0.06, montee + 0.039, 0.118, ton)
    arc(m, centre + 0.182 * t, f, r - 0.016, montee - 0.014, 0.033, CREME)
    arc(m, centre + 0.202 * t, f, r * 0.49, montee * 0.6, 0.027, OR if dore else PAIN)
    m.bloc(p + 0.121 * t, (2 * r + 0.371, 0.137, 0.377), ton, GRAVURE)
    m.bloc(centre + 0.19 * t, (2 * r + 0.097, 0.074, 0.059), CREME, BOIS)
    for s in (-1, 1):
        q = p + X * s * (r + 0.054) + t * 0.11
        m.bloc(q + Y * 0.5 * haut, (0.218, haut + 0.11, 0.224), ton, GRAVURE)
        m.bloc(q + Y * haut, (0.334, 0.134, 0.294), PAIN, GRAVURE)
        m.bloc(q + Y * 0.102, (0.278, 0.14, 0.278), PAIN, GRAVURE)
    for i in range(-2, 3):
        angle = i * pi / 6
        m.poutre(
            centre + t * 0.194,
            centre + t * 0.194 + X * r * sin(angle) + Y * montee * cos(angle),
            0.037,
            CREME,
            BOIS,
        )
        m.bloc(
            p + t * 0.177 + X * i * r * 0.478 + Y * haut * 0.5,
            (0.047 if i % 2 else 0.074, haut, 0.076),
            CREME,
            BOIS,
        )
    if dore:
        m.bloc(
            centre + t * 0.231,
            (0.172, 0.172, 0.037),
            OR,
            LAITON,
            ((X + Y).normalized(), (Y - X).normalized(), Z),
        )
        for s in (-1, 1):
            m.bloc(centre + t * 0.231 + X * s * r * 0.89, (0.085, 0.134, 0.04), OR, LAITON)


def garde_corps(m, p, f, largeur, hauteur=0.914, galbe=0.06, sombre=False):
    """Petits balustres tournés et double main courante, légèrement cintrée."""
    t = Z * f
    demi = largeur * 0.5

    def point(u, y=0):
        return p + demi * u * X + Y * y + t * galbe * (1.0 - u * u)

    n = 2 * round(largeur / 0.62)
    for y, rayon, ton in [(0.115, 0.046, N), (hauteur, 0.067, BRUN), (hauteur - 0.092, 0.031, OR)]:
        m.courbe(
            [point(i * 2 / n - 1, y) for i in range(n + 1)], rayon, ton, GRAVURE if ton != OR else LAITON, 8
        )
    for i in range(n + 1):
        q = point(i * 2 / n - 1)
        if i % 6 == 0 or i == n:
            m.bloc(q + Y * 0.51 * hauteur, (0.124, hauteur * 1.076, 0.124), N, BOIS)
            m.bloc(q + Y * (hauteur + 0.12), (0.191, 0.075, 0.191), PAIN, BOIS)
            m.boule(q + Y * (hauteur + 0.212), (0.069, 0.09, 0.069), OR, LAITON, 8, 4)
        else:
            couleur = BRUN if sombre else "e5b16a"
            m.courbe(
                [q + Y * hauteur * y for y in (0.072, 0.331, 0.462, 0.538, 0.711, 0.978)],
                [0.049, 0.032, 0.069, 0.069, 0.03, 0.044],
                couleur,
                GRAVURE,
                7,
            )


def bardeaux(m, plan, w, d, rng):
    """Une rive en relief suit chaque pente, avec des longueurs de débord inégales."""
    hauteur = plan["egout"]
    profondeur, largeur = d / 2, w / 2
    delta = plan["faite"] - hauteur
    teinte = {
        "pots": "ad5833",
        "pale": "b2a288",
        "ardoise": "4a5368",
        "pailles": "ad7541",
        "rouge": "b53d22",
    }[plan["toit"]]
    n = 0 if plan["toit"] == "pailles" else round(w / 0.321)
    for sens in (-1, 1):
        t = sens * Z
        pente = (Y * delta - t * profondeur).normalized()
        normale = (t * delta + Y * profondeur).normalized()
        for i in range(n):
            x = -largeur + (i + 0.5) * w / n
            p = X * x + Y * hauteur + t * profondeur + normale * 0.046
            longueur = rng.uniform(0.216, 0.337)
            bas = p - pente * longueur
            haut = p + pente * rng.uniform(0.142, 0.262)
            a = X * (w / n * 0.488)
            ton = melange(teinte, rng.uniform(0.79, 1.29))
            facette = normale * rng.uniform(0.028, 0.059)
            m.face([bas - a, bas + facette, haut + facette, haut - a], ton, TERRE)
            m.face([bas + facette, bas + a, haut + a, haut + facette], melange(ton, 1.12), TERRE)
            m.face(
                [bas - a, bas + facette, bas + a, bas + a - 0.054 * normale, bas - a - 0.054 * normale],
                melange(ton, 0.647),
                TERRE,
            )
            if i % 3 == 0:
                q = p + t * 0.095 - Y * 0.321
                m.poutre(q, q - 0.142 * t + 0.21 * Y, 0.093, BRUN)
        # Gouttière patinée et ses attaches.
        if plan["type"] not in ("etable", "maison"):
            p = Y * (hauteur - 0.191) + t * (profondeur + 0.201)
            m.fut(p - X * (largeur + 0.07), p + X * (largeur + 0.07), 0.077, 0.077, "975844", CUIVRE, 9)
            x = largeur - 0.538 if sens == plan["facade"] else -largeur + 0.592
            q = p + X * x
            a = q - 0.184 * Y - 0.134 * t
            b = a - 0.271 * Y - 0.454 * t
            c = V((b.x, 0.312, b.z))
            m.courbe(
                [q, a, b, c, c - 0.116 * Y + 0.126 * t, c - 0.146 * Y + 0.235 * t],
                0.071,
                "a86740",
                CUIVRE,
                9,
            )
            for h in (0.48, 2.4, hauteur - 0.879):
                q = V((c.x, h, c.z))
                m.fut(q - 0.041 * Y, q + 0.04 * Y, 0.09, 0.09, FONTE, n=8)


def versant_pignon(c, demi, hauteur, s):
    bord = c + X * s * (demi + 0.341) - Y * 0.228
    return [
        bord + X * s * 0.156 + Y * 0.066,
        bord - X * s * demi * 0.27 + Y * 0.251,
        c + X * s * demi * 0.539 + Y * hauteur * 0.427,
        c + Y * (hauteur + 0.097),
    ]


def pignon(m, centre, f, demi, hauteur, profondeur, ton, mat, rive, couleur=CREME):
    """Un fronton en charpente qui pénètre le grand comble. Les consoles s'écartent aux pieds."""
    c = V(centre)
    t = f * Z
    a, b = c - X * demi, c + X * demi
    sommet = c + hauteur * Y
    m.face([a, b, sommet], couleur, CHAUX)
    m.bloc(c, (demi * 2 + 0.442, 0.181, 0.254), N, GRAVURE)
    m.bloc(c + 0.134 * Y, (demi * 2 + 0.182, 0.071, 0.276), PAIN, BOIS)
    retrait = t * profondeur
    for s in (-1, 1):
        g = c + X * s * demi * 0.798
        h = c + X * s * demi * 0.454 + Y * hauteur * 0.526
        m.poutre(g, h, 0.157, BRUN)
        m.poutre(g, g + Y * hauteur * 0.196, 0.131, PAIN)
        m.poutre(g - X * s * demi * 0.345, h, 0.157, BRUN)
        m.bloc(h, (0.24, 0.24, 0.21), PAIN, GRAVURE)
        bord = c + X * s * (demi + 0.341) - Y * 0.228
        points = versant_pignon(c, demi, hauteur, s)
        for j in range(len(points) - 1):
            u, v = points[j], points[j + 1]
            m.face(
                [u - retrait, u + 0.477 * t, v + 0.477 * t, v - retrait],
                ton,
                mat,
                [
                    (0, (sommet.y - u.y) * 0.512),
                    (profondeur * 0.41, (sommet.y - u.y) * 0.512),
                    (profondeur * 0.41, (sommet.y - v.y) * 0.512),
                    (0, (sommet.y - v.y) * 0.512),
                ],
            )
            m.poutre(u + t * 0.446, v + t * 0.446, 0.237, N, GRAVURE, 0.237)
            m.poutre(u + t * 0.54 + 0.087 * Y, v + t * 0.54 + 0.087 * Y, 0.079, rive, BOIS)
            m.poutre(u + t * 0.582 - 0.067 * Y, v + t * 0.582 - 0.067 * Y, 0.046, "e9ae69", GRAVURE)
            for k in range(1, 5):
                p = u.lerp(v, k / 4.5)
                m.fut(p + 0.551 * t, p + 0.581 * t, 0.032, 0.031, OR, LAITON, 6)
            m.poutre(u - 0.062 * Y, v - 0.062 * Y, 0.163, BRUN, BOIS)
            m.poutre(u + 0.16 * t - 0.091 * Y, u + 0.479 * t - 0.091 * Y, 0.124, PAIN)
        q = points[0] + t * 0.463
        m.fut(q + 0.13 * Y, q - 0.306 * Y, 0.101, 0.049, rive, BOIS, 9)
        m.boule(q - 0.353 * Y, (0.078, 0.119, 0.078), OR, LAITON, 8)
        m.fut(bord + 0.469 * t, bord - retrait, 0.126, 0.126, rive, BOIS, 8)
    m.fut(sommet + 0.14 * Y + 0.639 * t, sommet + 0.14 * Y - retrait, 0.137, 0.137, rive, BOIS, 10)
    p = sommet + 0.195 * Y + 0.21 * t
    m.courbe(
        [p + Y * h for h in (0.0, 0.128, 0.162, 0.312, 0.626)],
        [0.143, 0.136, 0.181, 0.067, 0.018],
        OR,
        CUIVRE,
        9,
    )
    m.boule(p + 0.612 * Y, (0.094, 0.12, 0.094), OR, LAITON, 8)
    return p


def pomme(m, centre):
    """Insigne en repoussé du verger. Pomme, feuilles et deux épis sous le faîte."""
    p = V(centre)
    for z, r, couleur, mat in [
        (0.15, 1.067, N, GRAVURE),
        (0.182, 0.939, "bf7736", CUIVRE),
        (0.224, 0.896, OR, LAITON),
        (0.252, 0.816, "2d5354", ÉMAIL),
    ]:
        m.fut(p + 0.015 * Z, p + Z * z, r, r, couleur, mat, 32)
    for i in range(16):
        q = p + 0.243 * Z + 0.867 * (sin(i * tau / 16) * X + cos(i * tau / 16) * Y)
        m.boule(q, (0.029, 0.029, 0.026), N, GRAVURE, 6, 3)
    p += Z * 0.277
    for s in (-1, 1):
        m.boule(p + X * s * 0.136 - 0.091 * Y, (0.226, 0.297, 0.093), "e1532d", ÉMAIL, 11, 7)
        m.boule(p + X * s * 0.182 + Y * 0.45, (0.145, 0.077, 0.037), "adc958", ÉMAIL)
        points = [
            p + s * X * 0.067 - Y * 0.622,
            p + s * X * 0.346 - Y * 0.524,
            p + s * 0.547 * X - 0.306 * Y,
            p + 0.623 * s * X - 0.017 * Y,
            p + 0.577 * X * s + 0.247 * Y,
        ]
        m.courbe(points, [0.036, 0.025, 0.023, 0.019, 0.012], OR, LAITON, 6)
        for i in range(6):
            a = i * 0.5 + 0.67
            q = points[int(a)].lerp(points[int(a) + 1], a % 1.0)
            u = (points[int(a) + 1] - points[int(a)]).normalized()
            k = V((u.y * s, -u.x * s, 0.0))
            for j in (-1, 1):
                m.fut(q, q + 0.117 * u + 0.091 * j * k, 0.057, 0.0, OR, LAITON, 6)
    m.courbe(
        [p + 0.082 * Y, p + 0.26 * Y, p + 0.326 * Y + 0.059 * X, p + 0.495 * Y + 0.032 * X],
        0.031,
        OR,
        LAITON,
        6,
    )
    m.boule(p + 0.123 * Z + 0.072 * Y - 0.217 * X, (0.037, 0.053, 0.019), CREME, ÉMAIL)


def restaurant(m, v, b, rng, tons):
    """Le pignon couleur de pomme domine la terrasse, la tonnelle protège une seule table."""
    face = b + 0.901
    # Avant-corps au-dessus des portes, traverses et encorbellements.
    if getattr(m, "logis", None):
        # Tableau traversant de la baie en encorbellement au-dessus du restaurant.
        for s in (-1,1):
            m.bloc((s*2.0075,5.19,b+0.453),(2.045,3.051,0.906),"fff2d6",CHAUX)
        m.bloc((0,3.838,b+0.453),(1.97,0.348,0.906),"fff2d6",CHAUX)
        m.bloc((0,6.463,b+0.453),(1.97,0.506,0.906),"fff2d6",CHAUX)
        m.bloc((0,4.004,b+0.291),(2.073,0.118,1.193),PAIN,GRAVURE)
    else:
        m.bloc((0, 5.19, b + 0.327), (6.06, 3.051, 1.159), "fff2d6", CHAUX)
    m.bloc((0, 3.701, b + 0.772), (6.426, 0.217, 1.004), N, BOIS)
    m.bloc((0, 3.878, b + 0.821), (6.239, 0.156, 1.168), PAIN, GRAVURE)
    for s in (-1, 1):
        for x in (2.932, 1.297):
            m.bloc((x * s, 5.22, face), (0.212, 2.967, 0.245), N, BOIS)
        for z in (0.096, 0.779):
            m.poutre((s * 2.9, 3.27, b + 0.095), (s * 2.9, 3.704, b + z + 0.116), 0.194, BRUN)
        m.poutre((s * 1.35, 6.53, face), (s * 2.895, 4.228, face), 0.137, BRUN)
        m.poutre((s * 2.93, 6.51, face), (s * 1.515, 4.756, face), 0.108, BRUN)
        m.bloc(
            (s * 2.125, 5.575, face + 0.137),
            (0.412, 0.412, 0.12),
            OR,
            CUIVRE,
            ((X + Y).normalized(), (Y - X).normalized(), Z),
        )
        m.bloc(
            (s * 2.125, 5.575, face + 0.199),
            (0.218, 0.218, 0.083),
            BLEU,
            ÉMAIL,
            ((X + Y).normalized(), (Y - X).normalized(), Z),
        )
    pignon(m, (0, 6.674, face + 0.048), 1, 3.241, 3.349, 5.87, *tons)
    pomme(m, (0, 7.991, face + 0.065))
    baie(m, (0, 4.012, face), 1, 0.985, 1.264, 0.934, BRUN, dore=True)
    garde_corps(m, V((0, 3.912, face + 0.616)), 1, 4.104, 0.879, 0.193)
    m.bloc((0, 3.876, face + 0.366), (4.33, 0.142, 0.962), N, BOIS)
    for s in (-1, 1):
        p = V((s * 2.07, 3.937, face + 0.615))
        m.poutre(p + 0.889 * Y, p + 0.889 * Y - 0.622 * Z, 0.113, BRUN)
        m.bloc(p + Z * 0.156 + 0.092 * Y, (1.278, 0.244, 0.384), "ad5940", TERRE)
        m.bloc(p + Z * 0.156 + 0.201 * Y, (1.343, 0.081, 0.43), "e0a46e", TERRE)
        for i in range(4):
            q = p + X * (i - 1.5) * 0.291 + Z * 0.317 + Y * 0.415
            for j in (-1, 1):
                v.panneau(
                    q,
                    X * 0.557 + j * Z * 0.244,
                    Y * 0.488,
                    ("ff8d8a", "ffcf88", "ffac8c", "fff0e2")[i],
                    FLEUR,
                    0.04,
                    True,
                )
        grappe(v, p + Z * 0.294 + Y * 0.31, X, Z, rng, 0.68, s == 1)
    # Tonnelle asymétrique. Des lianes passent réellement d'une traverse à l'autre.
    a = V((-5.892, 0, b + 3.455))
    for s in (-1, 1):
        q = a + X * 2.43 * s
        m.bloc(q + 1.482 * Y, (0.221, 3.036, 0.229), BRUN, GRAVURE)
        m.taille_douce(q + 0.273 * Y, (0.392, 0.62, 0.374), "d9b48d", GRÈS)
        m.obstacle(q + Y * 1.465, (0.339, 2.98, 0.342))
        for h in (0.552, 2.26, 2.859):
            m.bloc(q + h * Y, (0.283, 0.126, 0.287), PAIN, BOIS)
            m.bloc(q + (h - 0.087) * Y, (0.252, 0.039, 0.266), FONTE)
        m.poutre(q + 2.128 * Y, q + 2.98 * Y - X * s * 0.824, 0.133, BRUN)
        m.poutre(q + 2.29 * Y, q + 3.163 * Y - 0.753 * Z, 0.154, BRUN)
        if s == -1:
            cep(m, v, q + 0.123 * Z, 1, 3.08, rng)
    for i in range(4):
        q = a + Y * (3.014 + i * 0.147) - Z * i * 0.982
        m.bloc(q, (5.497, 0.176, 0.173), N, GRAVURE)
        m.courbe(
            [
                q + 2.72 * s * 0.5 * X + Z * 0.08 + Y * (0.115 + 0.067 * sin(3 * s + i))
                for s in range(-2, 3)
            ],
            0.052,
            BRUN,
            BOIS,
            6,
        )
        for j in range(-3, 4):
            if rng.random() < 0.196:
                continue
            grappe(
                v,
                q + X * 0.783 * j + 0.304 * Y + 0.15 * Z,
                X,
                Z,
                rng,
                rng.uniform(0.661, 1.204),
                rng.random() < 0.73,
            )
    for i in range(-4, 5):
        h = a + 0.642 * X * i
        m.poutre(h + 2.993 * Y + 0.591 * Z, h + 3.569 * Y - 3.42 * Z, 0.108, BRUN)
        m.poutre(h + 3.074 * Y + 0.39 * Z, h + 3.739 * Y - 3.42 * Z, 0.071, PAIN)
        m.boule(h + 0.58 * Z + 2.984 * Y, (0.038, 0.047, 0.061), OR, LAITON, 6, 3)
    cep(m, v, V((9.687, 0, b + 0.285)), 1, 6.323, rng, False)
    for j in (0.23, 0.93, 1.54, 2.36):
        grappe(v, V((9.615 - j, 6.353, b + 0.724)), X, Z, rng, rng.uniform(0.865, 1.659), False)


def menuiserie(m, v, plan, nuancier, materiaux):
    x, z, w, d, angle = plan["plan"]
    nom = plan["id"]
    rng = random.Random("bardeaux-" + nom)
    f = plan["facade"]
    a, b = w / 2 - 0.62, d / 2 - plan.get("retrait", 0.68)
    e = plan["egout"]
    mat, ton, rive = nuancier[plan["toit"]]
    bardeaux(m, plan, w, d, rng)
    # Sommier de pierre, claveaux d'angle et têtes de cheville.
    n = Lot("Patine_" + nom, m.centre, angle, "Menuiserie")
    for s in (-1, 1):
        for i in (-1, 1):
            q = V((s * a, 0, i * b))
            for j in range(5 if plan["type"] != "etable" else 3):
                r = 0.132 * (j % 2)
                n.taille_douce(
                    q + Y * (0.115 + j * 0.236),
                    (0.594 - r, 0.218, 0.476 + r),
                    rng.choice(["e1ba91", "d1b795", "f3d9b7", "caaf9d"]),
                    GRÈS,
                    coupe=0.047,
                )
            n.bloc(q + Y * 1.22, (0.308, 0.115, 0.319), BRUN, BOIS)
        for j in range(round(w / 0.69)):
            u = (j + 0.5) / round(w / 0.69)
            x = a * (2 * u - 1.0)
            if s == f and abs(x) < 1.76:
                continue
            if rng.random() < 0.563:
                n.taille_douce(
                    (x, 0.36, s * (b + 0.141)),
                    (rng.uniform(0.441, 0.614), rng.uniform(0.228, 0.344), 0.09),
                    rng.choice(["e5c7a6", "dfc4a4", "cdae8c"]),
                    GRÈS,
                    k=2,
                    coupe=0.061,
                )
    if nom == "restaurant":
        restaurant(m, v, b, rng, (ton, mat, rive))
    elif nom == "auberge-h":
        baie(m, (0, 3.966, f * b), f, 1.024, 1.474, 0.97, dore=True)
        for s in (-1, 1):
            cep(n, v, (s * (a - 0.091), 0, f * (b + 0.27)), f, e - 0.32, rng, s > 0)
    elif nom in ("maison-ouest", "maison-verger", "logement", "objets-h"):
        s = -1 if nom in ("maison-ouest", "logement") else 1
        cep(n, v, (s * (a - 0.12), 0, f * (b + 0.214)), f, e - 0.33, rng, nom != "objets-h")
        for i in range(3):
            grappe(
                v,
                (s * (a - 0.712 - i * 0.963), e - 0.26, f * (b + 0.774)),
                X,
                Z * f,
                rng,
                0.944 + i * 0.223,
                False,
            )
    n.finir(materiaux)
