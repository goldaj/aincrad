"""Couvertures au pureau métrique, côtés ajustés aux croupes et terminaisons sur le faîte."""

from math import ceil, cos, sin, pi
import random

from maillage import Lot, TUILE, ARDOISE, CHAUME, TERRE, GRÈS, BLANC, X, Y, Z, V, melange
from instances import Serie
from maisons import PALETTE
from ornements import versant_pignon


def couverture_modele(materiaux, mat):
    """Le larmier arrondi de la tuile dépasse le rang inférieur."""
    tuile = mat == TUILE
    m = Lot("Modele_" + ("Losange" if tuile else "Ecaille"), groupe="Pépinière")
    uvs = (12, 8) if tuile else (24, 25)

    def toit(points, ton, normales=None):
        uv = [((x * 0.901 + 0.5) / uvs[0], (0.041 + max(0.0, z) * 0.914) / uvs[1]) for x, y, z in points]
        m.face(points, ton, mat, uv, 8.0, normales=normales)

    if tuile:
        # Deux bourrelets et une rigole qui parcourent tout le pureau.
        courbe = [
            (-0.499, 0.009, 0.956),
            (-0.443, 0.019, 0.997),
            (-0.341, 0.021, 1.016),
            (-0.19, 0.004, 1.021),
            (0.252, 0.002, 1.02),
            (0.383, 0.011, 1.016),
            (0.468, 0.012, 0.985),
            (0.498, 0.002, 0.957),
        ]
    else:
        courbe = [
            (-0.496, 0, 0.857),
            (-0.419, 0.001, 0.954),
            (-0.21, 0.002, 0.988),
            (-0.06, 0.002, 0.959),
            (0.061, 0.003, 1.018),
            (0.347, 0.002, 1.011),
            (0.5, -0.001, 0.911),
        ]
    pieds = [V((x, 0.004 + y, -0.183)) for x, y, t in courbe]
    bords = [V((x, 0.057 + y, t - 0.028)) for x, y, t in courbe]
    traces = [V((x, 0.048 + y, t)) for x, y, t in courbe]
    bas = [V((x, 0.017 + y, t - 0.004)) for x, y, t in courbe]
    for i in range(len(pieds) - 1):
        for a, b, nuance in [(pieds, bords, 1.0), (bords, traces, 1.13), (traces, bas, 0.514)]:
            toit([a[i], b[i], b[i + 1], a[i + 1]], melange(BLANC, nuance))
    for i in (0, -1):
        toit([pieds[i], bords[i], traces[i], bas[i]], "cda78e" if tuile else "c3c4d2")
    m.finir(materiaux)


def meules(materiaux):
    """Plaques de chaume inégales avec une retombée de brins posés sur la tranche."""
    m = Lot("Modele_Botte", groupe="Pépinière")
    rng = random.Random("bottes de la grange")
    dessus = []
    for i in range(10):
        w = i / 9 - 0.5
        h = 0.049 + cos(w * pi) * 0.013 + rng.uniform(-0.011, 0.012)
        q = 1.0 + rng.uniform(-0.067, 0.096)
        ligne = [V((w, 0.025, -0.31)), V((w, 0.885 * h, 0.521)), V((w, h, q)), V((w, 0.013, q + 0.123))]
        if i:
            for j in range(3):
                pts = [dessus[j], dessus[j + 1], ligne[j + 1], ligne[j]]
                m.face(
                    pts,
                    melange("fff1cb", rng.uniform(0.784, 1.05) if j < 2 else 0.578),
                    CHAUME,
                    [((x + 0.5) * 0.136, 0.126 * z) for x, y, z in pts],
                    8.0,
                )
        dessus = ligne
    m.finir(materiaux)
    m = Lot("Modele_Franges", groupe="Pépinière")
    for j in range(77):
        w = rng.uniform(-0.533, 0.538)
        e = rng.uniform(0.003, 0.013)
        q = rng.uniform(0.962, 1.418)
        h = rng.uniform(0.054, 0.083)
        teinte = rng.choice(["ae7944", "b06f38", "f1bc64", "e3a65b", "ffcf7e", "ffa95b", "e8c769"])
        debut = V((w, h * 0.64, 0.22))
        coude = V((w + rng.uniform(-0.04, 0.04), h, 0.867))
        bout = V((w + rng.uniform(-0.066, 0.066), h - rng.uniform(0.018, 0.09), q))
        u = X * e
        m.face([debut - u, coude - u, coude + u, debut + u], teinte)
        m.face([coude - u, bout, coude + u], melange(teinte, 0.807))
    m.finir(materiaux)


def chapiteaux(materiaux):
    """Demi-tuiles de faîtage et d'arêtier. Rebord à emboîtement."""
    m = Lot("Modele_Faitiere", groupe="Pépinière")
    anneaux = []
    for z, r in [
        (-0.15, 0.85),
        (0.69, 1.0),
        (0.74, 1.079),
        (0.903, 1.102),
        (0.96, 1.09),
        (1.0, 1.014),
        (1.0, 0.876),
        (0.748, 0.856),
    ]:
        anneaux.append([V((sin(t) * r, cos(t) * r, z)) for t in (i * pi / 16 for i in range(-9, 10))])
    for j, (aa, bb) in enumerate(zip(anneaux, anneaux[1:])):
        for i in range(len(aa) - 1):
            t = BLANC if j <= 4 else "bd957e"
            mat = TERRE if j != 4 else GRÈS
            m.face(
                [aa[i], bb[i], bb[i + 1], aa[i + 1]],
                t,
                mat,
                [(i * 0.023, 0.0), (i * 0.023, 0.24), ((i + 1) * 0.023, 0.24), ((i + 1) * 0.023, 0.0)],
            )
    m.finir(materiaux)


def versant(lot, franges, sommet, base, gauche, demi_sommet, demi_base, mat, ton, rng, debord=None):
    """Pose depuis le faîte vers l'égout, étrécissant chaque rang aux deux arêtiers."""
    delta = base - sommet
    bas = delta.normalized()
    normale = bas.cross(gauche).normalized()
    assert normale.y > 0.0
    largeur, pas, cols, lignes = {
        TUILE: (0.273, 0.34, 12, 8),
        ARDOISE: (0.229, 0.277, 24, 25),
        CHAUME: (0.485, 0.576, 6, 6),
    }[mat]
    haut = delta.length
    avance = 0.226 if mat != CHAUME else 0.251
    if debord is not None:
        avance = debord
    rangs = max(1, ceil((haut + avance) / pas))
    pas = (haut + avance) / rangs
    for j in range(rangs):
        d = j * pas
        k = min(1.0, (d + pas * 0.812) / haut)
        demi = demi_sommet * (1 - k) + demi_base * k
        if demi_sommet != demi_base:
            demi -= 0.042
        if demi < 0.032:
            continue
        n = max(1, round(2 * demi / largeur))
        w = 2 * demi / n
        joint = 0.5 if j % 2 == 0 and mat != TUILE and n > 2 else 0.0
        # Une demi-pièce à un bord et l'autre morceau au bord opposé.
        for i in range(n + int(joint > 0.0)):
            u0 = max(-demi, -demi + (i - joint) * w)
            u1 = min(demi, -demi + (i + 1 - joint) * w)
            x = (u0 + u1) * 0.5
            largeur_piece = u1 - u0
            ancre = sommet + gauche * x + bas * d
            y = 0.032 + 0.006 * sin(1.05 * x) + 0.004 * cos(d * 4.102) + rng.uniform(-0.0038, 0.0038)
            if mat == CHAUME:
                ancre += bas * (0.044 * sin(x * 0.872 + d * 2.7) + rng.uniform(-0.041, 0.051))
            p = ancre + y * normale
            r = melange(ton, rng.uniform(0.774, 1.103))
            if rng.random() < 0.033:
                r = melange(r, 0.692)
            decal = (rng.randrange(cols) / cols, rng.randrange(lignes) / lignes, 0.0, 0.0)
            glisse = pas * rng.uniform(0.993, 1.026)
            lot.poser(p, gauche * (largeur_piece * 0.997), normale, bas * glisse, r, decal)
            if mat == CHAUME and (j == rangs - 1 or rng.random() < 0.782):
                franges.poser(p, gauche * largeur_piece, normale, bas * glisse, "e0c58d")
                if j == rangs - 1:
                    franges.poser(
                        p - 0.042 * normale + 0.051 * bas,
                        gauche * largeur_piece,
                        normale * 1.14,
                        bas * glisse,
                        "d7a97b",
                    )


def faitage(lot, p, q, normale, r, teinte, rng):
    v = q - p
    n = ceil(v.length / 0.473)
    axe = v.normalized()
    u = normale.cross(axe).normalized()
    w = axe.cross(u)
    for i in range(n):
        pos = p + v * (i / n)
        ton = melange(teinte, rng.uniform(0.764, 1.204))
        lot.poser(pos, u * r, w * r, v / n, ton)


def toitures(plans, materiaux, depot):
    for mat in [TUILE, ARDOISE]:
        couverture_modele(materiaux, mat)
    chapiteaux(materiaux)
    meules(materiaux)
    for plan in plans:
        x, z, w, d, angle = plan["plan"]
        nom = plan["id"]
        rng = random.Random("toiture: " + nom)
        mat, ton, rive = PALETTE[plan["toit"]]
        modele = {TUILE: "Losange", ARDOISE: "Ecaille", CHAUME: "Botte"}[mat]

        def lot(proto, famille="toit", nom=nom, centre=(x, plan["sol"], z), angle=angle):
            return Serie(depot, proto, nom, famille, centre, angle)

        pans = lot(modele)
        franges = lot("Franges")
        crete = lot("Faitiere", "crete")
        a, b = w / 2, d / 2
        y, h = plan["egout"], plan["faite"]
        retrait = min(w * 0.29, d * 0.39) if plan["croupe"] else 0.0
        fa = a - retrait
        for s in (-1, 1):
            versant(pans, franges, h * Y, y * Y + b * s * Z, s * X, fa, a, mat, ton, rng)
            if retrait:
                versant(pans, franges, h * Y + s * fa * X, y * Y + s * a * X, -s * Z, 0.0, b, mat, ton, rng)
            for t in (-1, 1):
                p = V((s * fa, h + 0.088, 0.0))
                q = V((s * (a + 0.048), y + 0.025, b * t))
                n = Y + 0.747 * t * Z + 0.595 * s * X
                faitage(crete, p, q + (q - p).normalized() * 0.259, n, 0.193, rive, rng)
        if nom == "restaurant":
            profondeur = 5.87
            face = b - 0.68 + 0.949
            c = V((0.0, 6.674, face + 0.477 - (profondeur + 0.477) * 0.5))
            largeur = (profondeur + 0.477) * 0.5
            for s in (-1, 1):
                points = versant_pignon(c, 3.241, 3.349, s)
                for j in range(3):
                    versant(
                        pans,
                        franges,
                        points[j + 1],
                        points[j],
                        -s * Z,
                        largeur,
                        largeur,
                        mat,
                        ton,
                        rng,
                        0.034 if not j else 0.0,
                    )
            faitage(
                crete,
                V((0.0, 10.199, face - profondeur)),
                V((0.0, 10.199, face + 0.47)),
                Y,
                0.169,
                rive,
                rng,
            )
        faitage(crete, V((-fa - 0.218, h + 0.077, 0)), V((fa + 0.214, h + 0.077, 0)), Y, 0.236, rive, rng)
