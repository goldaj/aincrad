"""Pierre de taille et serrurerie. Le fer se découpe sur un vitrage ou le vide.

Chaque croisée reçoit son propre demi-profil. Les fils et les plats sont des
sections dans l'espace. Seul le deuxième relais les remplace par la silhouette.
"""

from math import cos, sin, pi, tau

from maillage import GRÈS, FER, PATE, ÉMAIL, melange
from profils import voussure

PATINE = "393e38"
ENDUIT = "c9c4a4"


def coupe(m, w, h, haut):
    r = 0.5 * w
    if haut == "pointe":
        return [(r, 0.0), (r, h), (0.0, h + r * 1.07)]
    if haut == "ogive":
        # Petit fleuron en retrait par rapport au rectangle.
        return [(r, 0.0), (r, h), (r * 0.57, h + 0.026)] + [
            (r * 0.57 * cos(pi * i / 16), h + 0.026 + r * 0.99 * sin(pi * i / 16)) for i in range(1, 9)
        ]
    if haut == "lobe":
        return [(r, 0.0), (r, h)] + [
            (r * cos(pi * i / 20), h + r * 1.16 * sin(pi * i / 20)) for i in range(1, 11)
        ]
    return [(r, 0.0), (r, h), (0.0, h)]


def barreaudage(m, w, h, genre, ton=PATINE, z=0.0, ep=0.009, plein=True):
    """Rosace sur ovale, fer à losanges, meneau double ou petite croisée."""
    r = 0.5 * w

    def fil(x, y, a, b, j=0.0, rond=False):
        if rond:
            m.fut((x, y, z + j), (a, b, z + j), ep, ep, ton, FER, 6, cap=False)
        else:
            m.poutre((x, y, z + j), (a, b, z + j), 1.71 * ep, ton, FER, 1.56 * ep)

    def ligne(pts):
        if len(pts) == 5:
            # L'angle du losange peut retourner la section d'un tube lissé.
            # Quatre plats forgés conservent les arêtes à chaque sommet.
            for (x, y), (a, b) in zip(pts, pts[1:]):
                fil(x, y, a, b, ep * 1.14)
            return
        m.courbe([(x, y, z + ep * 0.96) for x, y in pts], ep, ton, FER, n=5, cap=False, lisser=True)

    if not m.pres:
        if m.lisible:
            fil(0.0, 0.0, 0.0, h)
            fil(-r, h * 0.526, r, h * 0.526)
        return
    if genre in ("losange", "ovale"):
        for s in (-1, 1):
            x = s * (r - 1.42 * ep)
            fil(x, 0.0, x, h)
        for t in (1.36 * ep, h - 1.42 * ep):
            fil(-r, t, r, t)
    if genre == "losange":
        for i in range(1, 4):
            x = (i - 2) * 0.5 * r
            fil(x, 0, x, h, ep * 0.67)
        for i in range(1, 6):
            y = (0.063, 0.284, 0.5, 0.716, 0.937)[i - 1] * h
            fil(-r, y, r, y)
        ligne([(0, 0.937 * h), (r * 0.94, h * 0.5), (0.0, 0.063 * h), (-r * 0.94, h * 0.5), (0.0, 0.937 * h)])
        if plein:
            ligne(
                [(0, 0.792 * h), (0.663 * r, h * 0.5), (0.0, h * 0.208), (-0.663 * r, h * 0.5), (0, 0.792 * h)]
            )
    elif genre == "ovale":
        for i in (-1, 1):
            fil(r * i * 0.333, 0.0, r * i * 0.333, 0.911 * h, 0.75 * ep, True)
            ligne(
                [
                    (r * i * 0.5 * (1 + cos(pi * j / 10)), h * 0.869 + 0.437 * r * sin(pi * j / 10))
                    for j in range(11)
                ]
            )
        for y in (0.057, 0.248, 0.418, 0.615, 0.868):
            fil(-r, y * h, r, y * h)
        ligne([(r * 0.712 * cos(tau * j / 40), h * (0.436 + 0.335 * sin(tau * j / 40))) for j in range(41)])
        for i in (-1, 0, 1):
            l = 0.55 * i
            ligne([(0.0, h), (l * r * 0.83, h + r * 0.36), (l * r, h + r * 0.791)])
        fil(-r * 0.94, h * 0.982, r * 0.94, h * 0.982, 0.0, True)
    elif genre == "petite":
        fil(0, 0, 0, h)
        for t in (0.333, 0.666):
            fil(-r, h * t, r, h * t)
    else:
        fil(0, 0, 0, h)
        fil(-r, h * 0.724, r, h * 0.724)
        if genre == "lancette":
            for s in (-1, 1):
                fil(r * s, h * 0.936, 0.0, h + r * 0.312)
            fil(-r, h * 0.936, r, h * 0.936)


def baie(m, x, y, w, h, forme="ogive", genre="losange", ton=ENDUIT, profondeur=0.113, plein=True, fer=None):
    """Ébrasement borné par un seuil et un profil, cordon dans le tableau."""
    faces = coupe(m, w, h, forme)
    v = profondeur
    with m.repere(x, y, 0.0):
        col = "77877b" if genre == "ovale" else "66766b" if genre else "1b201d"
        mat = ÉMAIL if genre else PATE
        for (u, Y), (a, H) in zip(faces, faces[1:]):
            if H > Y + 0.0001:
                sommets = [(-u, Y, 0.021), (u, Y, 0.021), (a, H, 0.021)]
                if a > 1e-5:
                    sommets.append((-a, H, 0.021))
                m.face(sommets, col if m.lisible else "404538", mat)
            if not m.lisible:
                continue
            for s in (-1, 1):
                pts = [(s * u, Y, 0.017), (s * u, Y, v), (s * a, H, v), (s * a, H, 0.017)]
                if not (m.pres and H - Y > 0.43):
                    m.face(pts[::s], melange(ton, 0.343 if s < 0 else 0.54), GRÈS)
                if m.pres and (H - Y) > 0.43:
                    m.bloc(
                        (s * (u + 0.016), 0.5 * (Y + H), 0.5 * (v + 0.017)),
                        (0.032, H - Y, v - 0.017),
                        melange(ton, 0.551),
                        GRÈS,
                    )
        if not m.lisible:
            return
        m.bloc((0, -0.027, v * 0.55), (w + 0.086, 0.052, v * 1.33), melange(ton, 0.926), GRÈS)
        voussure(m, faces, v, 0.017 if genre else 0.013, melange(ton, 0.717), GRÈS, n=5)
        if genre:
            if m.pres:
                voussure(m, faces, 0.039, 0.013, "3a4039", FER, n=5)
                if forme == "ogive" and genre == "losange":
                    if plein:
                        m.bloc((0.0, h - 0.021, 0.088), (w + 0.034, 0.027, 0.169), "948e74", GRÈS)
                    else:
                        # Le fer remonte jusqu'au jour arrondi sous le larmier.
                        m.bloc((0.0, h - 0.009, 0.047), (w + 0.025, 0.024, 0.038), "857960", GRÈS)
            barreaudage(
                m,
                w,
                h,
                genre,
                "818578" if genre == "losange" else PATINE,
                min(0.093, v * 0.84),
                fer or (0.009 if w > 0.4 else 0.0074),
                plein,
            )


def assises(m, w, h, ton, g, *, bas=-0.072, creux=0.012, largeur=0.51, haut=0.242):
    """Joints irréguliers. Une légère poussière plus claire remonte avec le mur."""
    if not m.pres:
        return
    y = bas
    while y < h - 0.028:
        b = min(y + haut * g.uniform(0.861, 1.139), h)
        x = -0.5 * w
        while x < 0.5 * w - 0.021:
            d = min(x + largeur * g.uniform(0.557 if x == -0.5 * w else 0.763, 1.341), 0.5 * w)
            v = g.uniform(0.004, 0.012)
            i, j = x + creux * g.uniform(0.32, 0.68), d - creux * g.uniform(0.26, 0.64)
            a, c = y + 0.42 * creux, b - 0.54 * creux
            k = g.uniform(-0.0058, 0.0058)
            l = g.uniform(-0.0029, 0.006)
            couleur = melange(
                g.choice((ton, ton, ton, "dfcead", "c7bc99", "c4b998", "d3c9b2", "ccc5ac", "c5c2a8")),
                g.uniform(0.852, 1.04) + 0.034 * y / h,
            )
            pts = [(i, a, v), (j, a + k, v), (j - l, c, v), (i + k, c + l, v)]
            if j - i > 0.088 and c - a > 0.079 and v > 0.008:
                e = 0.008 + 0.047 * (v - 0.008) / 0.004
                pts[-1:] = [(i + k + e, c + l, v), (i + k, c + l - 0.51 * e, v)]
                # Liseré sur le chant, éclat irrégulier au coin supérieur.
                m.face(
                    [pts[3], pts[2], (j - l, c + 0.003, 0.001), (i + k + e, c + l + 0.005, 0.002)],
                    melange(couleur, 1.21),
                    GRÈS,
                )
                m.face([pts[4], pts[3], (i + k, c + l, 0.002)], melange(couleur, 0.476), GRÈS)
            m.face(pts, couleur, GRÈS, [(p / 2.7, q / 2.7) for p, q, _ in pts])
            x = d
        y = b


def creneaux(m, w, h, ton=ENDUIT, *, pointe=False, pas=0.652, grandeur=0.718):
    """Petits merlons à bâtière ou garde-corps à pointes de diamant."""
    m.bloc((0.0, h - 0.073, 0.0), (w + 0.063, 0.146, 0.551), melange(ton, 0.953), GRÈS)
    if m.lisible:
        m.bloc((0.0, h - 0.205, 0.077), (w + 0.043, 0.042, 0.334), melange(ton, 0.741), GRÈS)
    nb = max(2, round(w / pas))
    r = w / nb * (0.137 if pointe else 0.327)
    t = 0.071 if pointe else 0.17
    for i in range(nb):
        x = w * ((i + 0.5) / nb - 0.5)
        p = grandeur * (0.642 if pointe else 0.792)
        m.bloc((x, h + p * 0.5, 0.0), (r * 2, p, t * 2), ton, GRÈS)
        haut = h + p
        sape = r * 1.784 if pointe else r
        for s in (-1, 1):
            m.face([(x - sape, haut, t * s), (x + sape, haut, t * s), (x, h + grandeur, t * s)][::s], ton, GRÈS)
            m.face(
                [
                    (x + sape * s, haut, t * s),
                    (x + sape * s, haut, -t * s),
                    (x, h + grandeur, -t * s),
                    (x, h + grandeur, t * s),
                ],
                melange(ton, 1.067),
                GRÈS,
            )
            if pointe and m.lisible:
                m.face(
                    [
                        (x + r * s, haut - 0.168, t * s),
                        (x + r * s, haut - 0.168, -t * s),
                        (x + sape * s, haut, -t * s),
                        (x + sape * s, haut, t * s),
                    ],
                    melange(ton, 0.77),
                    GRÈS,
                )
                for j in (-1, 1):
                    m.face(
                        [
                            (x + r * s, haut - 0.168, t * j),
                            (x + r * s, haut, t * j),
                            (x + sape * s, haut, t * j),
                        ][:: -s * j],
                        ton,
                        GRÈS,
                    )
