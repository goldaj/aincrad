"""Les dix maisons du plan. Tout détail de façade est une proposition du projet."""

import math
from math import sin, cos, pi, tau
import random

from ornements import baie, menuiserie
from maillage import (
    ÉTOFFE,
    CHAUME,
    X,
    Y,
    Z,
    V,
    Lot,
    BOIS,
    TUILE,
    ARDOISE,
    LAITON,
    PLEIN,
    BLOC,
    VITRE,
    LAMPE,
    CHAUX,
    BRANCHE,
    FLEUR,
    POMMIER,
    HETRE_VERT,
    rotation,
    BLANC,
    melange,
)

CHEVRON = "915a42"
CHENE = "b0744e"
NOYER = "6a3e34"
OMBRE = "402932"
LIN = "ffecbf"
OR = "edb553"
FONTE = "433e43"
BOIS_BLOND = "cea175"
POTERIE = "ba5741"
VOLETS = ["467b78", "579178", "728853", "8e5240", "427c84", "8c503d"]
PALETTE = {
    "rouge": (TUILE, "ffc4af", "b4442e"),
    "pots": (TUILE, "ffedbf", "b76039"),
    "pailles": (CHAUME, "fdda87", "97633a"),
    "pale": (ARDOISE, "e3dabe", "987257"),
    "ardoise": (ARDOISE, "64829b", "454960"),
}
BANNIERES = {"restaurant": "c4382e", "armes": "324c67", "objets": "168a83", "auberge": "3e8567"}


LANTERNES = []


def lampe(m, p, taille=1):
    p = V(p)
    # Repère du verre en mètres. Le moteur peut éteindre la lumière sans cacher la lanterne.
    LANTERNES.append([round(v, 4) for v in (*m.monde(p), taille)])

    def cone(y0, y1, r0, r1, ton, mat=PLEIN):
        m.fut(p + Y * y0 * taille, p + Y * y1 * taille, r0 * taille, r1 * taille, ton, mat, n=6)

    cone(-0.3, -0.16, 0.055, 0.185, FONTE)
    cone(-0.16, 0.15, 0.143, 0.18, "ffd584", LAMPE)
    cone(0.15, 0.31, 0.224, 0.05, FONTE)
    cone(0.31, 0.38, 0.046, 0.044, OR, LAITON)
    for i in range(6):
        offset = X * cos(tau * i / 6) + Z * sin(tau * i / 6)
        m.poutre(
            p + (offset * 0.144 - Y * 0.17) * taille,
            p + (offset * 0.181 + Y * 0.16) * taille,
            0.019 * taille,
            FONTE,
            PLEIN,
        )
    cone(-0.34, -0.28, 0.04, 0.045, OR, LAITON)


def jardiniere(m, v, p, f, rng):
    p = V(p)
    m.bloc(p, (1.36, 0.21, 0.29), CHENE, BOIS)
    m.bloc(p + 0.088 * Y, (1.45, 0.074, 0.34), BOIS_BLOND, BOIS)
    m.bloc(p + 0.13 * Y, (1.34, 0.018, 0.27), OMBRE)
    for s in (-1, 1):
        m.bloc(p + s * 0.5 * X, (0.076, 0.27, 0.347), FONTE)
    for i in range(5):
        c = p + (i - 2) * 0.253 * X + 0.18 * Y
        for k in range(5):
            u, _, z = rotation(k * 2.399 + i)
            v.panneau(
                c + u * 0.064 + Y * 0.037,
                z * 0.337,
                u * 0.347 + Y * rng.uniform(0.187, 0.252),
                "e1f4b4",
                POMMIER if k % 2 else HETRE_VERT,
                0.019,
                True,
            )
        v.panneau(
            c + 0.088 * Y + f * 0.092 * Z,
            0.51 * X + Z * rng.uniform(-0.13, 0.13),
            Y * rng.uniform(0.34, 0.51),
            rng.choice([LIN, BLANC, "ffb39e"]),
            FLEUR,
            0.022,
            True,
        )
        if i % 2:
            v.panneau(
                c + f * 0.24 * Z - 0.028 * Y, 0.52 * X, -0.45 * Y + 0.13 * Z * f, "ddff99", BRANCHE, 0.025
            )


def fenetre(m, v, centre, f, volet, rng, riche, plantes=False, etage=False):
    p = V(centre)
    face = Z * f
    # Appui, embrasure, vitraux et linteau légèrement débordants.
    m.bloc(p + 0.052 * face, (1.34, 1.63, 0.14), NOYER, BOIS)
    m.bloc(
        p + 0.135 * face, (1.1, 1.34, 0.049), rng.choice(["416473", "477380", "557785", "516a72"]), VITRE
    )
    ton = LIN if riche else BOIS_BLOND
    for x in (-0.545, 0, 0.545):
        m.bloc(p + X * x + 0.18 * face, (0.062, 1.4, 0.061), ton, BOIS)
    for y in (-0.67, 0.117, 0.67):
        m.bloc(p + Y * y + 0.18 * face, (1.138, 0.06, 0.066), ton, BOIS)
    m.bloc(p - 0.783 * Y + 0.124 * face, (1.58, 0.12, 0.32), CHENE, BOIS)
    m.bloc(p + 0.792 * Y + 0.121 * face, (1.55, 0.116, 0.248), CHENE, BOIS)
    if riche:
        for i in (-1, 1):
            q = p + X * 0.866 * i + 0.095 * face
            m.bloc(q, (0.368, 1.45, 0.089), volet, BOIS)
            m.bloc(q + face * 0.05, (0.019, 1.415, 0.023), melange(volet, 0.65), BOIS)
            for s in (-1, 1):
                m.bloc(q + Y * 0.47 * s + 0.062 * face, (0.397, 0.09, 0.064), melange(volet, 1.22), BOIS)
            m.poutre(
                q - X * 0.137 * i - 0.442 * Y + 0.064 * face,
                q + X * 0.137 * i + 0.442 * Y + 0.064 * face,
                0.07,
                volet,
                BOIS,
                0.048,
            )
            if not etage:
                m.bloc(p + X * 0.677 * i - 0.897 * Y + 0.088 * face, (0.103, 0.235, 0.179), NOYER, BOIS)
    if plantes:
        jardiniere(m, v, p - 0.71 * Y + 0.355 * face, f, rng)


def entree(m, typ, f, flanc, largeur, volet, boutique):
    devant = Z * f
    p = devant * flanc
    m.bloc(p + 1.55 * Y + 0.089 * devant, (largeur + 0.37, 2.834, 0.246), NOYER, BOIS)
    m.bloc(p + 1.63 * Y + 0.221 * devant, (largeur + 0.08, 2.49, 0.04), OMBRE)
    couleur = "995134" if boutique else volet
    n = 12 if largeur > 2 else 8
    for j in range(n):
        q = p + X * ((j + 0.5) / n - 0.5) * largeur + 1.615 * Y + 0.26 * devant
        m.bloc(q, (largeur / n - 0.011, 2.404, 0.062), melange(couleur, 1 + 0.08 * sin(j * 27)), BOIS)
    for s in (-1, 1):
        m.bloc(
            p + X * s * (largeur / 2 + 0.102) + 1.55 * Y + 0.197 * devant, (0.203, 2.89, 0.195), CHENE, BOIS
        )
        for h in (0.48, 2.8):
            m.bloc(
                p + X * s * (largeur / 2 + 0.11) + h * Y + 0.23 * devant,
                (0.278, 0.21, 0.218),
                BOIS_BLOND,
                BOIS,
            )
        for h in (0.76, 2.45):
            m.bloc(
                p + X * s * largeur * 0.324 + h * Y + 0.307 * devant, (largeur * 0.36, 0.081, 0.046), FONTE
            )
            for r in (0.19, 0.45):
                m.fut(
                    p + X * s * r * largeur + h * Y + 0.326 * devant,
                    p + X * s * r * largeur + h * Y + 0.345 * devant,
                    0.025,
                    0.02,
                    OR,
                    LAITON,
                    n=6,
                )
        if typ != "etable":
            q = p + X * s * largeur * 0.245 + 2.065 * Y + 0.322 * devant
            m.bloc(q, (0.403, 0.403, 0.062), NOYER, BOIS, (X + Y, Y - X, Z))
            m.bloc(q + 0.037 * devant, (0.303, 0.303, 0.046), "648c92", VITRE, (X + Y, Y - X, Z))
            for a in (X, Y):
                m.bloc(q + 0.065 * devant, 0.032 * V((1, 1, 1)) + 0.552 * a, OR, LAITON)
        q = p + 0.124 * s * X + 1.38 * Y + 0.321 * devant
        m.bloc(q, (0.118, 0.273, 0.062), FONTE)
        m.boule(q + 0.081 * devant, (0.072, 0.072, 0.072), OR, LAITON)
    m.bloc(p + 2.947 * Y + 0.154 * devant, (largeur + 0.692, 0.195, 0.392), CHENE, BOIS)
    for j in range(3):
        h = 0.45 - 0.15 * j
        centre = p + (h * 0.5 - 0.013) * Y + (0.39 + j * 0.37) * devant
        m.bloc(centre, (largeur + 0.85, h + 0.026, 0.41), "eedabb", BLOC, dessous=False)
        m.bloc(centre + Y * (h / 2 - 0.022), (largeur + 0.91, 0.062, 0.444), "edd5ae", CHAUX)
        m.obstacle(centre, (largeur + 0.88, h + 0.026, 0.39), etiquette=m.nom + "-marche")
    m.obstacle(p + Y * 1.52 + 0.215 * devant, (largeur + 0.43, 3.04, 0.326), etiquette=m.nom + "-porte")


def enseigne(m, p, typ, tissu):
    """Petit blason ajouré, lisible des deux côtés d'une rue."""
    p = V(p)
    m.bloc(p, (0.112, 0.85, 1.06), NOYER, BOIS)
    m.bloc(p, (0.143, 0.732, 0.942), tissu, BOIS)
    for i in (-1, 1):
        m.bloc(p + 0.395 * i * Y, (0.161, 0.046, 1.073), OR, LAITON)
        m.bloc(p + 0.489 * i * Z, (0.161, 0.794, 0.046), OR, LAITON)
        m.bloc(p + 0.507 * Y + i * 0.327 * Z, (0.047, 0.28, 0.049), FONTE)
    if typ == "armes":
        for s in (-1, 1):
            m.poutre(p - 0.28 * Z - 0.25 * Y * s, p + 0.28 * Z + 0.25 * Y * s, 0.072, LIN, PLEIN, 0.18)
            m.poutre(p - 0.28 * Z - 0.06 * Y * s, p - 0.055 * Z - 0.26 * Y * s, 0.046, OR, LAITON, 0.184)
    elif typ == "restaurant":
        m.bloc(p - 0.04 * Y, (0.169, 0.387, 0.38), OR, LAITON)
        m.bloc(p + 0.159 * Y, (0.171, 0.098, 0.408), LIN)
        for h in (-0.14, 0.059):
            m.bloc(p + 0.249 * Z + h * Y, (0.175, 0.058, 0.168), LIN)
        m.bloc(p + 0.312 * Z - 0.046 * Y, (0.177, 0.226, 0.048), LIN)
        for z in (-0.1, 0, 0.1):
            m.bloc(p - 0.059 * Y + z * Z, (0.176, 0.267, 0.016), CHENE)
    elif typ == "objets":
        m.fut(p - 0.12 * X - 0.065 * Y, p + 0.12 * X - 0.065 * Y, 0.21, 0.21, "85f6de", VITRE, n=12)
        m.bloc(p + 0.138 * Y, (0.174, 0.169, 0.144), LIN)
        m.bloc(p + 0.226 * Y, (0.183, 0.079, 0.204), OR, LAITON)
    else:
        m.fut(p - 0.107 * X, p + 0.107 * X, 0.264, 0.264, OR, LAITON, n=16)
        m.fut(
            p - 0.116 * X + 0.115 * Z + 0.08 * Y,
            p + 0.116 * X + 0.115 * Z + 0.08 * Y,
            0.235,
            0.235,
            tissu,
            n=16,
        )


def auvent(m, typ, f, flanc):
    ton = BANNIERES[typ]
    s = Z * f
    p = s * flanc
    for i in range(-4, 5):
        c = ton if i % 2 == 0 else LIN
        q = p + X * i * 0.558
        for j in range(5):

            def bord(r):
                return q + (3.582 - 0.449 * r - 0.134 * sin(pi * r)) * Y + (1.93 * r) * s

            a, b = bord(j / 5), bord((j + 1) / 5)
            if f == 1:
                a, b = b, a
            prise = [0.033 * sin(pi * j / 5)] * 2 + [0.033 * sin(pi * (j + 1) / 5)] * 2
            m.face(
                [a - X * 0.279, a + X * 0.279, b + X * 0.279, b - X * 0.279], c, ÉTOFFE, vent=prise[::-f]
            )
        bout = q + 3.137 * Y + s * 1.93
        frange = [bout + X * 0.279, bout - X * 0.279]
        for j in range(9):
            a = pi * j / 8
            frange.append(bout - X * 0.279 * cos(a) - (0.131 + 0.157 * sin(a)) * Y)
        poids = [0, 0] + [0.047 + 0.029 * sin(pi * j / 8) for j in range(9)]
        m.face(frange[::f], c, ÉTOFFE, vent=poids[::f])
        m.poutre(bout - 0.277 * X - 0.047 * Y, bout + 0.277 * X - 0.047 * Y, 0.024, OR, PLEIN)
    m.poutre(p - 2.612 * X + 3.041 * Y + s * 1.835, p + 2.612 * X + 3.041 * Y + s * 1.835, 0.123, NOYER)
    for i in (-1, 1):
        a = p + 2.237 * i * X + s * 1.774
        m.bloc(a + 1.513 * Y, (0.148, 3.08, 0.148), CHENE, BOIS)
        m.obstacle(a + 1.5 * Y, (0.166, 3, 0.166), etiquette=m.nom + "-auvent")
        m.bloc(a + 0.203 * Y, (0.262, 0.438, 0.262), "c2ad92", BLOC)
        for h in (0.427, 0.51, 2.45, 2.856):
            m.bloc(a + h * Y, (0.195, 0.087, 0.195), FONTE)
        m.poutre(a + 2.43 * Y, a - 0.557 * i * X + 3.037 * Y, 0.117, CHENE)
        m.poutre(a + 2.519 * Y, a - 0.805 * s + 3.172 * Y, 0.089, CHENE)
        lampe(m, a + 2.579 * Y - s * 0.398, 0.84)
        m.poutre(a + 2.771 * Y - 0.4 * s, a + 2.771 * Y, 0.058, FONTE, PLEIN)
    accroche = p + (-3.094 if typ == "armes" else 3.094) * X
    m.poutre(accroche + 3.126 * Y, accroche + 3.126 * Y + 1.79 * s, 0.121, NOYER)
    m.poutre(accroche + 2.54 * Y, accroche + 3.13 * Y + 0.573 * s, 0.087, CHENE)
    enseigne(m, accroche + 2.556 * Y + 1.155 * s, typ, ton)


def couverture(m, plan, w, d):
    b = d / 2
    a = w / 2
    y, h = plan["egout"], plan["faite"]
    mat, ton, rive = PALETTE[plan["toit"]]
    retrait = min(w * 0.29, d * 0.39) if plan["croupe"] else 0
    fa = a - retrait
    pente = math.hypot(b, h - y)
    m.bloc((0, y - 0.104, 0), (w, 0.224, d), NOYER, BOIS)
    for s in (-1, 1):
        coins = [(-a, y, b * s), (a, y, b * s), (fa, h, 0), (-fa, h, 0)]
        uv = [((x + a) / 2.9, (h - alt) / (h - y) * pente / 2.5) for x, alt, z in coins]
        m.face(coins[::s], ton, mat, uv[::s])
        m.bloc((0, y - 0.055, s * b), (w + 0.06, 0.27, 0.146), rive, BOIS)
        m.bloc((0, y + 0.018, s * b), (w + 0.223, 0.092, 0.27), melange(rive, 1.37), BOIS)
        # Chevrons saillants et arêtiers de terre cuite.
        n = round(w / 0.915)
        for i in range(n):
            x = w * ((i + 0.5) / n - 0.5)
            m.poutre((x, y - 0.38, s * (b - 0.75)), (x, y - 0.195, s * (b + 0.123)), 0.126, CHENE)
        for t in (-1, 1):
            m.fut((s * (a + 0.028), y, t * b), (s * fa, h + 0.062, 0), 0.14, 0.139, rive, BOIS, 8)
        if retrait:
            longueur = math.hypot(retrait, h - y)
            m.face(
                [(s * a, y, s * b), (s * a, y, -s * b), (s * fa, h, 0)],
                ton,
                mat,
                [(0, longueur / 2.5), (d / 2.9, longueur / 2.5), (b / 2.9, 0)],
            )
        else:
            m.face([(s * a, y, s * b), (s * a, y, -s * b), (s * a, h, 0)], LIN, CHAUX)
            for i in range(-2, 3):
                z = i * b * 0.292
                m.poutre((s * a, y, z), (s * a, h - abs(z) * (h - y) / b, z), 0.127, CHENE)
            m.bloc((s * a, y + 0.91, 0), (0.19, 0.163, b * 1.52), NOYER, BOIS)
            m.fut((s * a, y + 1.446, 0), (s * (a + 0.133), y + 1.446, 0), 0.683, 0.683, CHENE, BOIS, 12)
            m.fut(
                (s * (a + 0.135), y + 1.446, 0),
                (s * (a + 0.151), y + 1.446, 0),
                0.521,
                0.521,
                "466073",
                VITRE,
                12,
            )
            m.bloc((s * (a + 0.17), y + 1.446, 0), (0.061, 1.1, 0.069), LIN)
            m.bloc((s * (a + 0.17), y + 1.446, 0), (0.061, 0.07, 1.1), LIN)
    m.fut((-fa - 0.21, h + 0.058, 0), (fa + 0.21, h + 0.058, 0), 0.191, 0.191, rive, BOIS, 10)
    for i in range(int(2 * fa / 0.57) + 1):
        x = i * 0.57 - fa
        m.fut(
            (x - 0.027, h + 0.058, 0),
            (x + 0.027, h + 0.058, 0),
            0.213,
            0.213,
            melange(rive, 1.18),
            BOIS,
            8,
            False,
        )
    lucarnes = {
        "auberge-h": (-1.33, 1.33),
        "logement": (-1.27,),
        "maison-verger": (1.47,),
        "maison-sud": (-0.997, 0.997),
        "maison-est": (-1.31,),
    }
    if plan["id"] in lucarnes:
        for i in lucarnes[plan["id"]]:
            f = plan["facade"]
            x, cy, z = w * i * 0.16, y + (h - y) * 0.51, b * 0.48 * f
            m.bloc((x, cy - 0.026, z), (2.12, 1.57, 1.847), LIN, CHAUX)
            m.bloc((x, cy + 0.66, z), (2.318, 0.157, 2.053), NOYER, BOIS)
            m.bloc((x, cy, z + f * 0.947), (1.593, 1.115, 0.149), CHENE, BOIS)
            m.bloc((x, cy, z + f * 1.044), (1.334, 0.903, 0.088), "5c8899", VITRE)
            for sens in (-1, 1):
                m.bloc((x + 0.227 * sens, cy, z + f * 1.103), (0.077, 0.951, 0.057), LIN)
                m.poutre(
                    (x + 1.218 * sens, cy + 0.73, z + f * 1.133),
                    (x, cy + 1.493, z + f * 1.133),
                    0.136,
                    CHENE,
                )
                m.face(
                    [
                        (x + sens * 1.27, cy + 0.762, z + sens * 1.19),
                        (x + sens * 1.27, cy + 0.762, z - sens * 1.19),
                        (x, cy + 1.54, z - sens * 1.19),
                        (x, cy + 1.54, z + sens * 1.19),
                    ],
                    ton,
                    mat,
                )
            m.face(
                [
                    (x - 1.11 * f, cy + 0.73, z + f * 1.01),
                    (x + 1.11 * f, cy + 0.73, z + f * 1.01),
                    (x, cy + 1.415, z + f * 1.01),
                ],
                LIN,
                CHAUX,
            )
    if plan["type"] != "etable":
        x = plan["cheminee"] * w * 0.237
        z = -plan["facade"] * b * 0.368
        m.bloc((x, h - 0.38, z), (0.947, 3.82, 0.988), "e6cdc0", BLOC)
        for j, t in enumerate([1.13, 1.52]):
            m.bloc((x, h + t, z), (1.179, 0.165, 1.207), CHENE, BLOC)
        m.bloc((x, h + 1.607, z), (0.83, 0.029, 0.836), OMBRE)
        for s in (-1, 1):
            m.fut((x + s * 0.219, h + 1.53, z), (x + s * 0.219, h + 1.971, z), 0.187, 0.164, POTERIE, BOIS)
            m.fut((x + s * 0.219, h + 1.94, z), (x + s * 0.219, h + 2.04, z), 0.201, 0.199, CHENE, BOIS)
            m.fut((x + s * 0.219, h + 2.04, z), (x + s * 0.219, h + 2.047, z), 0.139, 0.149, OMBRE)


def maison(plan, materiaux):
    x, z, w, d, angle = plan["plan"]
    nom = plan["id"]
    m = Lot("Maison_" + nom, (x, plan["sol"], z), angle, "Maisons")
    v = Lot("Fleurs_" + nom, m.centre, angle, "Jardinières")
    rng = random.Random(nom)
    f = plan["facade"]
    e = plan["egout"]
    a, b = w / 2 - 0.62, d / 2 - plan.get("retrait", 0.68)
    haut = e > 5.5
    typ = plan["type"]
    m.vitrine = {"restaurant": 0, "armes": 1, "objets": 2, "etable": 5}.get(typ, 3)
    annexe = typ == "etable"
    boutique = typ in BANNIERES
    volet = BANNIERES.get(typ, rng.choice(VOLETS))
    if typ == "restaurant":
        volet = "508579"
    enduit = "bd8051" if annexe else "ffecc9" if boutique else rng.choice(["ffe3af", "ffe5bb", "f9d5a5"])
    soubassement = 0.77 if typ == "auberge" else 0.62
    m.bloc((0, e * 0.5, 0), (a * 2, e, b * 2), enduit, BOIS if annexe else CHAUX)
    m.obstacle((0, e * 0.5, 0), (a * 2 + 0.38, e, b * 2 + 0.38))
    m.bloc((0, 0.243, 0), (a * 2 + 0.325, 0.805, b * 2 + 0.325), "dfc6aa", BLOC, dessous=False)
    m.bloc((0, 0.064, 0), (a * 2 + 0.384, 0.178, b * 2 + 0.384), "9b8c80", BLOC, dessous=False)
    for h in [soubassement, e - 0.27] + ([e * 0.51] if haut else []):
        m.bloc((0, h, 0), (a * 2 + 0.241, 0.198, b * 2 + 0.241), CHEVRON, BOIS)
        m.bloc((0, h + 0.091, 0), (a * 2 + 0.29, 0.046, b * 2 + 0.29), CHENE, BOIS)
    largeur = 2.3 if annexe or boutique else 1.65
    champs = 7 if w > 18 else 5
    pas = a * 2 / champs
    for s in (-1, 1):
        for j in range(champs + 1):
            u = -a + j * pas
            m.bloc((u, e / 2, s * b), (0.222, e, 0.224), CHEVRON, BOIS)
            if j == 0 or j == champs:
                for h in (0.48, 0.79):
                    m.bloc((u, h, s * b), (0.368, 0.236, 0.366), BOIS_BLOND, BLOC)
        for j in range(champs):
            u = -a + (j + 0.5) * pas
            for k, yy in enumerate(([1.794, e * 0.51 + 1.348] if haut else [1.894])):
                if not k and abs(u) < 0.02 and s == f:
                    continue
                if annexe and j % 2 == 0:
                    continue
                milieu = j - champs // 2
                if s == f and typ == "restaurant":
                    if k and abs(milieu) <= 1:
                        continue
                    if not k:
                        baie(m, (u, 0.849, s * b), s, 0.925, 1.349, 0.61, "87452e", dore=milieu > 0)
                        continue
                if s == f and typ == "auberge" and k and not milieu:
                    continue
                if s == f and typ in ("objets", "auberge", "armes") and not k and abs(milieu) == 1:
                    baie(m, (u, 0.862, s * b), s, 0.851, 1.258, 0.644, volet)
                    continue
                if (s != f or not boutique) and (j * 5 + k + int(w)) % 4 == 0 and abs(milieu) > 0:
                    for signe in (-1, 1):
                        m.poutre(
                            (u - 0.43 * pas, yy - 0.942 * signe, s * (b + 0.041)),
                            (u + 0.43 * pas, yy + 0.942 * signe, s * (b + 0.041)),
                            0.135,
                            CHEVRON,
                        )
                    continue
                plantes = (
                    s == f
                    and not annexe
                    and ((k and j % 3 != 0) or j % 2 == 1)
                    and not (k and abs(u) < 0.1 and boutique)
                )
                fenetre(m, v, (u, yy, s * b), s, volet, rng, s == f and (j + int(w)) % 4 != 3, plantes, k)
                if plantes and not k:
                    m.obstacle(
                        (u, 0.89, s * (b + 0.27)), (1.417, 1.26, 0.466), etiquette=m.nom + "-jardiniere"
                    )
            for t in (-1, 1):
                m.poutre(
                    (u + t * pas * 0.481, e - 0.981, s * (b + 0.027)),
                    (u + t * (pas * 0.481 - 0.656), e - 0.259, s * (b + 0.027)),
                    0.138,
                    CHEVRON,
                )
        for j in range(1, 4):
            m.bloc((s * a, e / 2, -b + j * b * 0.5), (0.232, e, 0.182), CHEVRON, BOIS)
        for j in range(4):
            dz = -b + (j + 0.5) * b * 0.5
            m.bloc((s * (a + 0.048), 1.845, dz), (0.137, 1.61, 1.179), NOYER, BOIS)
            m.bloc((s * (a + 0.152), 1.845, dz), (0.078, 1.329, 0.919), "416776", VITRE)
            m.bloc((s * (a + 0.21), 1.845, dz), (0.057, 1.36, 0.061), LIN, BOIS)
            m.bloc((s * (a + 0.21), 1.973, dz), (0.056, 0.073, 0.973), LIN, BOIS)
            m.bloc((s * (a + 0.118), 1.048, dz), (0.333, 0.128, 1.358), CHENE, BOIS)
            if haut:
                di = 1 if j % 2 else -1
                m.poutre(
                    (s * (a + 0.037), e * 0.51, dz - b * di / 4),
                    (s * (a + 0.037), e - 0.22, dz + b * di / 4),
                    0.179,
                    CHEVRON,
                )
    entree(m, typ, f, b, largeur, volet, boutique)
    if boutique and typ != "auberge":
        auvent(m, typ, f, b)
    elif not boutique:
        lampe(m, (1.398, 2.36, f * (b + 0.428)), 0.83)
        m.poutre((1.398, 2.676, f * b), (1.398, 2.676, f * (b + 0.449)), 0.062, FONTE)
    couverture(m, plan, w, d)
    menuiserie(m, v, plan, PALETTE, materiaux)
    # Plantes sur les coins, sans géométrie plane tournée vers la caméra.
    for s in (-1, 1):
        j = rng.choice([-1, 1])
        for i in range(rng.randrange(5, 11)):
            p = (a * j - j * rng.uniform(-0.067, 0.313), e - 0.56 - i * 0.332, s * (b + 0.228))
            v.panneau(
                p,
                (0.962, 0.253 * sin(i), 0.352 * j * s),
                (0.05, -0.815, 0.04),
                rng.choice(["bbd878", "aaca77", "d8e29b"]),
                BRANCHE,
                0.03,
            )
    m.finir(materiaux)
    v.finir(materiaux)
