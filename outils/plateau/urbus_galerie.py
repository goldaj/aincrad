"""Maison abandonnée, galerie et puits de la crête. Repère local d'Urbus."""

from math import cos, pi
from random import Random

from ensembles_blender import anneau
from maillage import (
    X,
    Y,
    Z,
    V,
    BOIS,
    BLOC,
    GRÈS,
    LAITON,
    FER,
    CUIVRE,
    ÉMAIL,
    CHAUX,
    LAMPE,
    ROC,
    rotation,
    melange,
)
from urbus_plan import lire, local


def _porte(o, p, sens):
    # Deux parements du même battant, l'un sur la rue, l'autre côté maison.
    n = X * sens
    for s in (-1, 1):
        o.bloc(p + Z * s * 1.014 + Y * 1.279, (0.316, 2.597, 0.227), "b79266", GRÈS)
        for h in (0.18, 2.38):
            o.bloc(p + Z * s * 1.014 + Y * h, (0.394, 0.31, 0.327), "cea47b", BLOC)
    o.bloc(p + Y * 2.636, (0.354, 0.257, 2.567), "764432", BOIS)
    o.bloc(p + Y * 2.81, (0.527, 0.135, 2.654), "d8a678", GRÈS)
    for i in range(-4, 5):
        h = 2.57 - 0.016 * i * i
        o.bloc(
            p + Z * 0.198 * i + Y * h * 0.5,
            (0.126, h, 0.192),
            melange("793f2a", 1.0 + 0.129 * cos(13 * i)),
            BOIS,
        )
    for h in (0.38, 1.98):
        o.bloc(p + Y * h + n * 0.091, (0.063, 0.104, 1.794), "3d3a32", FER)
        for j in range(-3, 4):
            q = p + Y * h + Z * j * 0.247 + n * 0.109
            o.fut(q, q + n * 0.047, 0.034, 0.029, "bb8254", CUIVRE, 7)
    for i in (-1, 1):
        o.poutre(
            p + n * 0.124 + Y * 1.13,
            p + Z * 0.712 * i + n * 0.124 + Y * 1.863,
            0.122,
            "975c36",
            BOIS,
        )
    q = p + n * 0.135 + Y * 1.066 + Z * 0.528
    o.fut(q, q + n * 0.074, 0.107, 0.079, "b68438", LAITON, 8)
    anneau(o, q + n * 0.091 - Y * 0.109, Z, Y, 0.119, 0.022, "ca9544", LAITON, 16)
    q = p + n * 0.211 + Y * 2.596
    o.bloc(
        q,
        (0.088, 0.368, 0.368),
        "396a63",
        ÉMAIL,
        (X, (Y + Z).normalized(), (Z - Y).normalized()),
    )
    anneau(o, q + n * 0.054, Y, Z, 0.122, 0.019, "d7ad56", LAITON, 7)


def _maison(g, o, a):
    r = Random(718104)

    def mur(p, t):
        o.bloc(p, t, "d8b778", CHAUX)
        a.bloc(p, t, "ffffff")

    # L'entrée de la galerie est ménagée dans la cloison nord. Les deux
    # joues laissent une ouverture de 80 cm, le linteau commence à +1 m.
    for x in (-55.66, -46.34):
        mur(V((x, 4.876, -92.5)), (0.29, 3.8, 8.2))
    mur(V((-51, 4.876, -88.54)), (9.5, 3.8, 0.29))
    mur(V((-53.075, 4.876, -95.12)), (5.35, 3.8, 0.24))
    mur(V((-47.925, 4.876, -95.12)), (3.35, 3.8, 0.24))
    mur(V((-50, 5.388, -95.12)), (0.802, 2.776, 0.24))
    for j in range(24):
        p = V((-55.56 + j * 0.397, 2.912, -91.87))
        o.bloc(
            p, (0.388, 0.176, 6.286), melange("916443", r.uniform(0.814, 1.202)), BOIS
        )
        for z in (-94.815, -91.77, -88.957):
            q = V((p.x, 3.0, z))
            o.fut(q, q + Y * 0.006, 0.025, 0.021, "4d372b", FER, 6)
    a.bloc(V((-51.0, 2.856, -91.85)), (9.54, 0.288, 6.30), "ffffff")
    plafond = V((-51, 6.728, -91.8))
    o.bloc(plafond, (9.61, 0.21, 6.772), "664231", BOIS)
    a.bloc(plafond, (9.61, 0.21, 6.772), "ffffff")
    for x in (-55.336, -52.715, -48.67, -46.682):
        o.bloc(V((x, 6.47, -91.81)), (0.219, 0.343, 6.632), "533422", BOIS)
        for z in (-94.828, -88.81):
            p = V((x, 3.0, z))
            o.bloc(p + Y * 1.725, (0.212, 3.61, 0.218), "5d351e", BOIS)
            o.poutre(
                p + Y * 2.69,
                p + Y * 3.402 + Z * (0.878 if z < -92 else -0.878),
                0.146,
                "69462b",
                BOIS,
            )
    _porte(o, V((-46.582, 3.0, -92.0)), -1)
    # Poussière, pierres et petites lattes d'un volet tombé.
    for i in range(74):
        q = V((r.uniform(-55.34, -51.77), 3.0, r.uniform(-94.74, -88.969)))
        e = r.uniform(0.037, 0.184)
        o.boule(
            q,
            (e, 0.453 * e, 0.881 * e),
            r.choice(("94684c", "bc9568", "99604b")),
            BLOC,
            6,
            3,
            0.18,
        )
    for i in range(9):
        q = V((-54.264 + r.uniform(-0.581, 0.581), 3.051 + i * 0.035, -90.24))
        o.bloc(
            q,
            (0.188, 0.044, 2.12),
            "785538",
            BOIS,
            rotation(0.49 + r.uniform(-0.24, 0.511)),
        )
    for s in (-1, 1):
        p = V((-50 + s * 0.799, 3.0, -94.855))
        for i in range(9):
            o.bloc(
                p + Y * (0.17 + 0.349 * i),
                (0.741, 0.339, 0.146),
                melange("b49162", r.uniform(0.872, 1.134)),
                GRÈS,
            )
    for i in range(7):
        o.bloc(
            V((-50.0, 4.183 + 0.325 * i, -94.89)), (0.834, 0.316, 0.172), "ac8358", BLOC
        )
    cache = g.lot("GalerieCache", "Passage de la maison")
    for i in range(3):
        q = V((-50.0, 3.167 + 0.33 * i, -94.816))
        cache.bloc(q, (0.843, 0.323, 0.126), melange("987351", 1.0 + i * 0.074), GRÈS)
    cache.bloc(
        V((-50.0, 3.51, -94.747)), (0.334, 0.334, 0.036), "356663", ÉMAIL, rotation(0)
    )
    anneau(cache, V((-50.0, 3.51, -94.719)), X, Y, 0.125, 0.02, "cfa452", LAITON, 7)
    g.lot("AppuisGalerieCache", "Contacts").bloc(
        V((-50.0, 3.5, -94.825)), (0.84, 1.0, 0.165), "ffffff"
    )


def _escaliers(o, a):
    # Marche de 20 cm, giron de 30. Le volume de marche suit le plan incliné.
    depart = V((-50.0, 3.0, -95.0))
    for i in range(20):
        q = depart - Z * (0.15 + 0.30 * i) - Y * (0.197 + i * 0.2)
        o.bloc(
            q,
            (1.563, 0.213, 0.305),
            melange("967960", 1.01 + 0.12 * cos(i * 0.95)),
            BLOC,
        )
        o.bloc(q + Y * 0.101 + Z * 0.114, (1.583, 0.032, 0.066), "d4ad7e", GRÈS)
    bas = depart - Y * 4 - Z * 6
    # La tangence de la capsule sur une pente à 2/3 laisse ses pieds
    # environ 6 cm au-dessus de la rampe. Finir sur un nez plat, avant
    # le virage à angle droit, comme la dernière marche visible.
    palier = bas + Z*.244
    a.face([depart-X*.78,depart+X*.78,palier+X*.78,palier-X*.78])
    for s in (-1, 1):
        t = depart + X * 0.91 * s
        o.bloc(t - Y * 0.791 - Z * 2.61, (0.276, 7.12, 5.231), "917158", BLOC)
        a.bloc(t - Y * 0.791 - Z * 2.61, (0.276, 7.12, 5.23), "ffffff")
        for i in range(4):
            p = t - Y * (0.445 + 0.604 * i) - X * s * 0.159
            o.poutre(p, p - Y * 3.48 - Z * 5.22, 0.144, "ba9663", GRÈS)
    o.poutre(depart + Y * 2.628, bas + Y * 2.628, 0.244, "795c48", BLOC, 1.859)


def _galerie(o, a, axe):
    # Union de sept segments sur une grille d'un mètre. Les tronçons se
    # recouvrent aux coudes, sans face de contact en travers du couloir.
    r = Random(209775)
    cases = set()
    for p, q in zip(axe, axe[1:]):
        d = round((q - p).length)
        assert abs((q - p).length - d) < 0.001 and d > 0
        for i in range(d + 1):
            t = p.lerp(q, i / d)
            cases.add((round(t.x), round(t.z)))
    assert len(cases) == 67
    for x, z in sorted(cases):
        if z == -139 and x < -48:
            continue
        p = V((x, -1.0, z))
        extents = []
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            extents.append(0.5 if (x + dx, z + dz) in cases else 0.775)
        e, w, s, nord = extents
        centre = p + X * (e - w) * 0.5 + Z * (s - nord) * 0.5
        o.bloc(centre - Y * 0.102, (e + w, 0.167, s + nord), "5b443b", BLOC)
        a.bloc(centre - Y * 0.108, (e + w, 0.216, s + nord), "ffffff")
        for k in (-1, 1):
            o.bloc(
                centre + X * (e + w) * 0.25 * k - Y * 0.039,
                ((e + w) * 0.5 - 0.016, 0.077, s + nord - 0.016),
                melange("967660", r.uniform(0.87, 1.26)),
                GRÈS,
            )
        for u, n in ((X, Z), (Z, -X), (-X, -Z), (-Z, X)):
            voisin = (x + round(u.x), z + round(u.z))
            if voisin in cases or (z == -101 and x == -50 and u == Z):
                continue
            plus, moins = (
                (e, w)
                if n == X
                else ((w, e) if n == -X else ((s, nord) if n == Z else (nord, s)))
            )
            longueur = plus + moins
            q = p + u * 0.927 + Y * 1.278 + n * (plus - moins) * 0.5
            a.bloc(q, (0.305, 2.72, longueur), "ffffff", axes=(u, Y, n))
            o.bloc(q + u * 0.045, (0.302, 2.72, longueur), "5b443b", ROC, (u, Y, n))
            for j in range(6):
                b = q - Y * 1.063 + Y * (0.435 * j) - u * 0.122
                ton = melange(
                    r.choice(("845944", "8a7062", "805d4f", "865348")),
                    r.uniform(0.74, 1.18),
                )
                o.bloc(b, (0.111, 0.411, longueur - 0.012), ton, BLOC, (u, Y, n))
                if j == 0 or j == 5:
                    o.bloc(
                        b - u * 0.062,
                        (0.063, 0.11, longueur),
                        "b58c69",
                        GRÈS,
                        (u, Y, n),
                    )
        q = p + Y * 2.59
        o.bloc(centre + Y * 2.59, (e + w, 0.19, s + nord), "644233", BLOC)
        a.bloc(centre + Y * 2.59, (e + w, 0.191, s + nord), "ffffff")
        if (x + z) % 4 == 0 and (e == w == 0.5 or s == nord == 0.5):
            u, n = (X, Z) if (x + 1, z) in cases else (Z, -X)
            o.bloc(q - Y * 0.222, (0.243, 0.199, 1.613), "674333", BOIS, (u, Y, n))
            for s in (-1, 1):
                b = p + n * 0.693 * s
                o.bloc(b + Y * 1.182, (0.162, 2.374, 0.144), "71462c", BOIS, (u, Y, n))
                o.poutre(
                    b + Y * 1.99, b + Y * 2.361 - n * 0.414 * s, 0.116, "886043", BOIS
                )
            o.bloc(q - Y * 0.359, (0.168, 0.121, 0.386), "e7a958", LAMPE, (u, Y, n))


def _puits(o, a):
    r = Random(9678)
    base = V((-50.0, -1.0, -139.0))

    def poser(q, taille, ton, mat):
        o.bloc(q, taille, ton, mat)
        a.bloc(q, taille, "ffffff")

    poser(base - Y * 0.122, (3.81, 0.244, 3.53), "926f54", GRÈS)
    for s in (-1, 1):
        poser(base + Z * s * 1.78 + Y * 21.57, (4.0, 43.34, 0.174), "91664b", BLOC)
    poser(base - X * 1.922 + Y * 21.57, (0.222, 43.32, 3.57), "916349", BLOC)
    poser(base + X * 1.922 + Y * 22.893, (0.222, 40.804, 3.57), "986f4f", BLOC)
    for s in (-1, 1):
        poser(
            base + X * 1.922 + Z * s * 1.259 + Y * 1.265,
            (0.222, 2.573, 0.951),
            "775246",
            BLOC,
        )
    for i in range(13):
        p = base + Y * (1.147 + 3.377 * i)
        for s in (-1, 1):
            o.bloc(p + X * s * 1.743, (0.217, 0.257, 3.452), "68402a", BOIS)
            o.bloc(p + Z * s * 1.589, (3.621, 0.247, 0.204), "734829", BOIS)
            for k in (-1, 1):
                q = p + X * s * 1.6 + Z * k * 1.446
                o.bloc(q, (0.227, 0.34, 0.22), "454347", FER)
                o.poutre(q - X * s * 0.71, q - Z * k * 0.706, 0.153, "92704f", BOIS)
        if i % 2 == 1:
            for k in range(2):
                o.bloc(
                    p - Z * 1.68 + X * (k * 0.297 - 0.153) + Y * 0.792,
                    (0.235, 1.202, 0.144),
                    "98cddb",
                    LAMPE,
                )
            o.bloc(p - Z * 1.492 + Y * 0.172, (0.808, 0.142, 0.452), "b59569", GRÈS)
    # Longs montants aboutés, renforts chevillés, barreaux composés
    # sur 41 m de hauteur. Le visiteur reste sur l'axe du puits.
    for s in (-1, 1):
        for i in range(10):
            q = base + X * s * 0.389 - Z * 0.536 + Y * i * 4.1
            o.bloc(q + Y * 2.05, (0.11, 4.099, 0.129), "925729", BOIS)
            for k in (-1, 1):
                o.bloc(q + Y * 0.109 * k, (0.13, 0.089, 0.148), "584535", FER)
                o.fut(
                    q + Y * 0.103 * k + Z * 0.057,
                    q + Y * 0.103 * k + Z * 0.092,
                    0.025,
                    0.02,
                    "bd8659",
                    CUIVRE,
                    6,
                )
            o.bloc(q + Y * 0.199 - Z * 0.579, (0.142, 0.137, 1.096), "784a2b", BOIS)
    for i in range(128):
        p = base + Y * ((i + 0.77) * 41.0 / 128) - Z * 0.531
        o.fut(
            p - X * 0.469,
            p + X * 0.469,
            0.049,
            0.048,
            melange("b5773c", r.uniform(0.82, 1.11)),
            BOIS,
            10,
        )
    a.bloc(base - Z * 0.583 + Y * 20.52, (0.874, 41.041, 0.182), "ffffff")
    poser(base + Y * 43.054, (3.82, 0.31, 3.522), "ebedbe", LAMPE)


def installer(g):
    plan = lire("interieurs.json")["interiors"]["galerie"]
    axe = [V((local(x, z)[0], y, local(x, z)[1])) for x, z, y in plan["spine"]]
    assert plan["stairs"] == [[2, 3, 20]] and plan["width"] == 1.55
    assert axe[2] == V((-50.0, 3.0, -95.0)) and axe[-2] == V((-50.0, -1.0, -139.0))
    assert axe[-1] - axe[-2] == Y * 41 and len(axe) == 12
    g.plan["galerie"] = {"axe": [list(p) for p in axe], "largeur": plan["width"]}
    o = g.lot("GalerieNord", "Passage de la maison")
    a = g.lot("AppuisGalerie", "Contacts")
    _maison(g, o, a)
    _escaliers(o, a)
    _galerie(o, a, axe[3:-1])
    _puits(o, a)
    # Repères extérieurs. Le franchissement se fait avec la commande
    # habituelle de passage, au même emplacement dans les deux scènes.
    ext = g.lot("SeuilNord", "Place")
    _porte(ext, V((-45.841, 3.0, -92.0)), 1)
    p = axe[-1] + Y * 0.047
    for i in range(-4, 5):
        ext.bloc(p + Z * 0.158 * i, (1.338, 0.065, 0.154), "9d713c", BOIS)
    for s in (-1, 1):
        ext.bloc(p + X * 0.534 * s + Y * 0.037, (0.099, 0.042, 1.433), "573c2b", FER)
    anneau(ext, p + Y * 0.069, X, Z, 0.332, 0.031, "d9b056", LAITON, 7)
    ext.bloc(p + Y * 0.047, (0.251, 0.036, 0.251), "438578", ÉMAIL, rotation(pi / 4))
