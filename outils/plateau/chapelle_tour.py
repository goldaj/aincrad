"""Le retour de la chapelle basse derrière le trône du premier plateau.

Les assises de la nef et le passage oriental restent à leur place. Les cotes
du degré, la courbe du nez et les relevés des entrelacs sont locaux. Les
routines de taille utilisent les mêmes faces et appuis que les ailes.
"""

from math import cos
from maillage import V, X, Y, Z, ARDOISE, GRÈS, ÉMAIL, LAITON, BLOC, melange

H = 1.8
COUPE = -54.245
# début et fin en profondeur, bords gauche et droit en bas puis en haut,
# dévers du nez inférieur et supérieur (mètres de recul sur un mètre).
VOLEES = (
    (-46.399, -43.605, -5.872, -3.251, -5.872, -3.251, 0.0, 0.0),
    (-52.033, COUPE, -5.663, -2.428, -5.663, -4.031, -0.293, 0.0),
)
PANS = (
    # x0, x1, z avant, z arrière. Haut du contournement, retombées et palier.
    (-6.542, 9.9925, -42.0, -43.605),
    (-2.319, 9.9925, -43.605, -49.997),
    (-1.184, 9.9925, -49.997, -52.076),
    (0.095, 9.9925, -52.076, -52.889),
    (-9.9925, -5.651, -51.47, COUPE),
    (-3.309, 9.9925, -52.889, COUPE),
    (-9.9925, 9.9925, COUPE, -57.0),
)


def v(x, y, z):
    return V((x, y, z))


def degre(spec, i, u, y):
    """Coordonnées communes aux marches sculptées et au ruban de marche."""
    z, fin, a, b, c, d, k, l = spec
    t = i / 10
    x = (1 - u) * (a + (c - a) * t) + u * (b + (d - b) * t)
    # Sur la volée haute les marches s’évasent vers la droite en descendant.
    retour = (k + (l - k) * t) * (u - 1) * (b - a)
    return v(x, y, z + (fin - z) * t + retour)


def montee(g, o, spec):
    z0, z1 = spec[:2]
    sens = 1 if z1 < z0 else -1
    for i in range(10):
        bas, haut = H * 0.1 * i, H * 0.1 * (i + 1)

        def p(j, u, y):
            return degre(spec, j, u, y)

        # Chaque appui suit le même biais que le nez, sans marche verticale à franchir.
        a, b, c, d = (p(i, 0, bas), p(i, 1, bas), p(i + 1, 1, haut), p(i + 1, 0, haut))
        g.contact.face([a, b, c][::sens])
        g.contact.face([c, d, a][::sens])
        centre = (bas + haut) * 0.5
        h = centre + 0.072
        tranche = (
            (i, h - 0.245),
            (i, h - 0.037),
            (i + 0.041, h - 0.012),
            (i + 0.116, h),
            (i + 0.241, h - 0.004),
            (i + 1.013, h - 0.004),
        )
        for j, ((l0, y0), (l1, y1)) in enumerate(zip(tranche, tranche[1:])):
            teint = ("33334b", "707795", "a3b6d6", "7586a2", "545974")[j]
            o.face(
                [p(l0, 0, y0), p(l0, 1, y0), p(l1, 1, y1), p(l1, 0, y1)][::sens],
                melange(teint, 0.983 + 0.052 * cos(i * 11.37)),
                GRÈS,
            )
        for u in (0, 1):
            face = [p(i, u, -0.008), p(i + 1, u, -0.008), p(i + 1, u, h - 0.004), p(i, u, h - 0.004)]
            o.face(face[:: sens * (2 * u - 1)], "383b53", BLOC)
            contact = [p(i, u, 0), p(i + 1, u, 0), p(i + 1, u, haut)]
            if i:
                contact.append(p(i, u, bas))
            g.contact.face(contact[:: sens * (2 * u - 1)])


# Demi-course des bandes de basalte. Leur compagnon est retourné d'un demi-tour.
# Les tronçons qui passent dessous laissent le fil supérieur entier.
RUBANS = (
    (
        (0.764, 0.805),
        (0.837, 0.839),
        (0.932, 0.862),
        (0.932, -0.856),
        (0.807, -0.826),
        (0.657, -0.706),
        (0.426, -0.424),
    ),
    ((0.767, -0.586), (0.793, -0.086), (0.657, -0.117), (0.527, -0.182), (0.397, -0.311), (0.253, -0.586)),
    (
        (0.231, 0.746),
        (0.405, 0.819),
        (0.568, 0.844),
        (0.638, 0.822),
        (0.721, 0.619),
        (0.772, 0.393),
        (0.794, 0.171),
        (0.606, 0.196),
        (0.451, 0.272),
    ),
    ((-0.123, 0.783), (-0.029, 0.864), (0.040, 0.873), (0.118, 0.763), (0.328, 0.407)),
    ((0.611, 0.68), (0.48, 0.498), (0.353, 0.263), (0.269, 0.073)),
    ((0.044, 0.32), (0.151, 0.1), (0.26, -0.136), (0.344, -0.286)),
    ((0.059, -0.514), (0.188, -0.65), (0.294, -0.728), (0.421, -0.802), (0.578, -0.878)),
)


def marbre(o, centre, u, axe, l, h, traces):
    """Taille un filet biseauté sur une surface locale verticale de largeur l et hauteur h."""

    def point(p):
        return centre + u * (l * 0.5 * p[0]) + Y * (h * 0.5 * p[1])

    for trace in traces:
        pts = [point(q) for q in trace]
        rives = []
        for i, p in enumerate(pts):
            base = (pts[i] - pts[i - 1]).normalized() if i else (pts[1] - pts[0]).normalized()
            fin = (pts[i + 1] - pts[i]).normalized() if i + 1 < len(pts) else base
            normale = axe.cross((base + fin).normalized())
            demi = 0.028 / max(0.53, normale.dot(axe.cross(base)))
            rives.append(
                [
                    p + normale * (k * demi) + axe * z
                    for k, z in ((-1.0, -0.003), (-0.79, 0.011), (0.79, 0.011), (1.0, -0.003))
                ]
            )
        for a, b in zip(rives, rives[1:]):
            for j in range(3):
                o.face([a[j], b[j], b[j + 1], a[j + 1]], ("363650", "09091a", "232238")[j], LAITON)


def panneau(o, x, z, l, u=X, axe=Z):
    base = v(x, 0.846, z)
    repere = (u, Y, axe)
    o.taille_douce(base + axe * 0.011, (l, 1.306, 0.065), "393952", ARDOISE, repere, k=2, coupe=0.035)
    o.taille_douce(base + axe * 0.039, (l - 0.109, 1.202, 0.042), "8995b2", GRÈS, repere, k=2, coupe=0.027)
    t = base + axe * 0.061
    for s in (-1, 1):
        marbre(o, t, u, axe, l - 0.142, 1.155, [[(s * a, s * b) for a, b in trait] for trait in RUBANS])
    for y, h, prof, c in ((0.09, 0.135, 0.089, "38354d"), (1.528, 0.063, 0.078, "494f69")):
        o.bloc(v(x, y, z) + axe * 0.026, (l + 0.018, h, prof), c, ARDOISE, repere)
    for i in (-1, 0, 1):
        q = v(x, 1.68, z) + u * i * l / 3
        o.bloc(q + axe * 0.04, (l / 3 - 0.008, 0.24, 0.087), "646985", GRÈS, repere)
        o.bloc(q + axe * 0.086, (0.027, 0.239, 0.009), "509098", ÉMAIL, repere)


def galerie(g, o):
    for x0, x1, z0, z1 in PANS:
        p = v((x0 + x1) * 0.5, 0.897, (z0 + z1) * 0.5)
        taille = (x1 - x0, 1.806, z0 - z1)
        o.bloc(p, taille, "7b819a", BLOC)
        g.contact.bloc(p, taille, "ffffff")
    for spec in VOLEES:
        montee(g, o, spec)
    # Les frises et médaillons sont rapportés sur le massif porteur.
    # Le fût repose sur le palier, jamais sur sa parure verticale.
    o = g.decor
    for i in range(2):
        panneau(o, -5.651, -52.166 - i * 1.361, 1.303, -Z, X)
    for x in (-7.845, -6.412):
        panneau(o, x, -51.47, 1.386)
    for x in (-2.458, -0.871, 0.716):
        panneau(o, x, -52.889, 1.542)
    # Le retour porte des médaillons plus discrets, au rythme des dés de marbre.
    for i in range(4):
        t = v(-2.319, 0.811, -44.407 - i * 1.592)
        o.taille_douce(t - X * 0.049, (0.104, 1.41, 1.564), "474a65", ARDOISE, k=0, coupe=0.054)
        for k, r, teinte in ((0, 0.557, "677095"), (1, 0.486, "313148"), (2, 0.331, "555975")):
            o.fut(t - X * (0.089 + 0.019 * k), t - X * (0.115 + 0.019 * k), r, r - 0.017, teinte, GRÈS, n=8)
        o.fut(t - X * 0.149, t - X * 0.163, 0.146, 0.119, "72969c", ÉMAIL, n=4)
    for x, z, d in ((-1.184, -49.997, 2.079), (0.095, -52.076, 0.813)):
        norme = 1 if x < -4 else -1
        for i in range(4):
            q = v(x, 0.86, z - (i + 0.5) * d / 4)
            o.taille_douce(
                q + X * norme * 0.009, (0.041, 1.566, d / 4 - 0.014), "4d526b", BLOC, k=0, coupe=0.021
            )
