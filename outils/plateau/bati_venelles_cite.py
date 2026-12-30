"""Décors à parcourir de la première Cité. Les cinq modèles ont deux origines."""

from math import floor, pi
from random import Random

from bati_grilles import rideau, taverne
from baies_de_pierre import ENDUIT, assises, baie, creneaux
from maillage import GRÈS, BLOC, melange
from venelles_plan import VENELLE, SEUILS, PASSAGE, CENTRE, ARBRE, PAROIS


def pierres(m, x0, x1, z0, z1, *, axe=None):
    """Lit, deux caniveaux de pierre bleue puis dalles à rupture de joint."""

    def dalle(x, u, z, v, y, col, k=0.0):
        q = [(x, z), (x + k, v), (u, v - k * 0.431), (u - k, z + 0.279 * k)]
        m.face([(i, y - 0.00125 * j, j) for i, j in q], col, GRÈS, [(i / 2.7, j / 2.7) for i, j in q])

    g = Random(5137 + round(z0 * 3))
    dalle(x0, x1, z0, z1, 0.019, "685e4c" if m.pres else "b9b79e")
    if not m.pres:
        return
    usure = Random(2263)
    tranches = (x0, x1) if axe is None else (x0, axe - 2.025, axe - 1.583, axe + 1.583, axe + 2.025, x1)
    for i, (a, b) in enumerate(zip(tranches, tranches[1:])):
        rive = axe is not None and i in (1, 3)
        z = z0
        while z < z1 - 0.027:
            v = min(z + g.uniform(0.381, 0.538) * (1.39 if rive else 1.0), z1)
            x = a
            while x < b - 0.053:
                u = (
                    b
                    if rive
                    else min(x + g.uniform(0.555, 0.883) * (0.62 if x == a and g.random() < 0.5 else 1.0), b)
                )
                ton = g.choice(("aaa993", "bdbba1", "bcb79f", "c5bea8", "b1b097", "a2a795", "c7c1af"))
                if rive:
                    ton = g.choice(("7f8e82", "8d9982", "7a9488"))
                dalle(
                    x + 0.004,
                    u - 0.002,
                    z + 0.003,
                    v - 0.003,
                    0.026 + g.uniform(-0.002, 0.005),
                    melange(ton, g.uniform(0.892, 1.048)),
                    g.uniform(-0.003, 0.009),
                )
                if axe == 0.0 and -4.18 < z < 12.739 and -2.2 < x < 2.21 and u - x > 0.24:
                    # Éclats à la lèvre du joint. Le passage garde son plan de marche.
                    e = usure.uniform(0.012, 0.031)
                    f = usure.uniform(0.036, 0.143)
                    a1 = usure.uniform(x + 0.019, u - f - 0.019)
                    points = ((a1, z), (a1 + 0.21 * f, z + 0.48 * e), (a1 + 0.67 * f, z + e), (a1 + f, z))
                    m.face([(i, 0.033 - 0.00125 * j, j) for i, j in points], "645948", GRÈS)
                x = u
            z = v


def chainage(m, w, h, ton, g, cotes=(-1, 1)):
    for i in cotes:
        x = i * (w * 0.5 - 0.128)
        m.bloc((x, h * 0.5 - 0.046, 0.058), (0.243, h + 0.092, 0.118), melange(ton, 0.681), GRÈS)
        if m.pres:
            y = -0.03
            while y < h - 0.09:
                a = min(y + g.uniform(0.267, 0.392), h)
                m.bloc(
                    (x, (a + y) * 0.5, 0.108),
                    (0.24, a - y - 0.008, 0.034),
                    melange(ton, g.uniform(0.761, 0.985)),
                    GRÈS,
                )
                y = a


def attique(m, longueur, h, ton, i):
    """Les extrémités se rapprochent au-dessus de la rue. Pas de changement de l'appui au sol."""
    nord = i in (0, 4)
    saillie = {0: 0.602, 4: 0.444, 3: 0.466, 7: 0.529}[i]
    haut = {0: 10.461, 4: 10.468, 3: 11.386, 7: 11.931}[i]
    largeur = longueur - 0.064
    fond = 1.77 if nord else 1.535
    g = Random(52347 + i)
    n = 6 if nord else 5
    # Une travée de retrait préserve le jour au-dessus des merlons vus d'en bas.
    retrait = 2.682 if i == 0 else 0.0
    largeur -= retrait
    with m.repere(0.5 * retrait, 0, saillie):
        m.bloc(
            (0, (haut + h - 0.31) * 0.5, -fond * 0.5),
            (largeur, haut - h + 0.31, fond),
            melange(ton, 0.705),
            BLOC,
        )
        m.bloc((0, haut - 0.058, -fond * 0.5), (largeur + 0.16, 0.139, fond + 0.148), melange(ton, 0.876), GRÈS)
        if not m.lisible:
            return
        assises(m, largeur, haut - 0.109, ton, g, bas=h - 0.257, largeur=0.557, haut=0.246)
        for sens in (-1, 1):
            with m.repere(sens * largeur * 0.5, 0, -fond * 0.5, a=-sens * pi * 0.5):
                assises(m, fond, haut - 0.11, ton, g, bas=h - 0.251, haut=0.282)
                baie(m, 0, haut - 1.732, 0.309, 0.828, "lobe", "", ton)
        for y, t, e in ((haut - 0.231, 0.096, 0.112), (h - 0.245, 0.145, 0.134), (h - 0.397, 0.103, 0.079)):
            m.bloc((0, y, -0.164), (largeur + e, t, 0.328 + e), melange(ton, 0.873), GRÈS)
        for j in range(n):
            x = largeur * ((j + 0.5) / n - 0.5)
            baie(m, x, haut - 1.884, 0.37, 0.785, "lobe", "simple" if nord else "", ton)
            if not nord:
                baie(m, x, h + 0.213, 0.179, 0.362, "carré", "", ton)
        for j in range(n + 1):
            x = (largeur - 0.295) * (j / n - 0.5)
            for k, f in enumerate((0.225, 0.404, 0.645, 0.806, 0.965)):
                v = saillie * f
                m.bloc(
                    (x, h - 1.093 + 0.148 * k, -saillie + 0.5 * v),
                    (0.193 + k * 0.021, 0.151, v),
                    melange(ton, 0.714 + k * 0.037),
                    GRÈS,
                )


def rangee(m, entree, suite, passage=False):
    for i, (s, f, fond, z, b, h, k) in enumerate(suite):
        if not passage and k == 3:
            continue
        L = b - z
        d = fond - f
        a = (b + z) * 0.5
        g = Random(i + 746 if passage else i + 331)
        ton = g.choice(("d1c2a2", "c7c3ac", "c5c1a8", "cec4a5"))
        with m.repere(entree + s * f, 0.0, a, a=s * pi * 0.5):
            m.bloc(
                (0.0, h * 0.5 - 0.374, -d * 0.5),
                (L, h + 0.748, d),
                melange(ton, 0.572 if m.pres else 0.875),
                BLOC,
            )
            if passage and i in (1, 2):
                # Les trois fenêtres se lisent sur une seule élévation.
                # Le chaînage des deux angles extérieurs laisse les baies
                # et les petits jours libres de part et d'autre du raccord.
                assises(m, L, h, ton, g, largeur=0.386, haut=0.16)
                chainage(m, L, h, ton, g, (1,) if i == 1 else (-1,))
                if i == 1:
                    m.bloc((-L * 0.5 - 0.007, h * 0.5, -0.024), (0.021, h, 0.052), melange(ton, 0.56), GRÈS)
            else:
                assises(m, L, h, ton, g, largeur=0.463 if k % 2 else 0.539, haut=0.208 if k == 4 else 0.244)
                chainage(m, L, h, ton, g)
            for y, e, v in [(h - 0.112, 0.212, 0.211), (h - 0.336, 0.085, 0.157), (h - 0.416, 0.058, 0.103)]:
                m.bloc((0.0, y, 0.021), (L + 0.013, e, v), melange(ton, 0.92), GRÈS)
            if passage and i in (0, 3, 4, 7):
                attique(m, L, h, ton, i)
            elif k in (3, 4) or i in (5, 7):
                with m.repere(z=-0.119):
                    if passage and i == 1:
                        # La corniche vue depuis le sol masquerait la base
                        # des merlons. Leur nez accompagne le larmier.
                        for j in range(6):
                            with m.repere(-1.288 - 0.338 * j, h - 0.014, 0.161):
                                m.bloc((0.0, 0.215, 0.0), (0.193, 0.43, 0.276), ton, GRÈS)
                                m.bloc((0.0, 0.432, 0.0), (0.156, 0.061, 0.248), ton, GRÈS)
                                m.bloc((0.0, 0.478, 0.0), (0.086, 0.037, 0.225), ton, GRÈS)
                    else:
                        creneaux(m, L - 0.094, h + 0.094, ton, pas=0.596, grandeur=0.485 + 0.112 * k / 4)
            if not m.lisible:
                continue
            # Les faces que l'on peut rejoindre par les deux bouts reçoivent
            # leur propre bandeau. Les retours gardent la vue sur le quartier.
            for sens in (-1, 1):
                if z >= -14 and b <= 16 and g.random() < 0.64:
                    continue
                with m.repere(sens * L * 0.5, 0.0, -d * 0.5, a=-sens * pi * 0.5):
                    if z < -18.0 or b > 15:
                        assises(m, d, h, ton, g, largeur=0.576)
                        for x in (-1.93, -0.7, 0.76, 1.829):
                            baie(m, x, 2.44, 0.489, 1.332, "lobe", "petite", ton)
                    m.bloc((0.0, h - 0.151, 0.012), (d, 0.224, 0.183), ton, GRÈS)
            with m.repere(0.0, 0.0, -d, a=pi):
                for j in range(1, 5):
                    x = L * (j / 5 - 0.5)
                    baie(m, x, 2.18, 0.513, 1.269, "lobe", "petite", ton)
                    if m.pres:
                        baie(m, x, h - 1.663, 0.412, 0.764, "carré", "petite", ton)
                m.bloc((0, h - 0.211, 0.031), (L, 0.173, 0.238), ton, GRÈS)

            def triplet(axes, bas, w, t, forme, barres):
                for j in axes:
                    baie(
                        m,
                        (j - a) * s,
                        bas,
                        w,
                        t,
                        forme,
                        barres,
                        ton,
                        profondeur=0.093 if passage and i in (1, 2) else 0.071 if passage else 0.113,
                        plein=not passage,
                        fer=0.0078
                        if passage and barres == "losange"
                        else 0.0081
                        if passage and barres in ("lancette", "simple") and i in (2, 6)
                        else 0.0058
                        if passage
                        else 0.0062
                        if i == 3
                        else None,
                    )

            if not passage and i == 3:
                triplet([7.965, 8.796, 9.665], 1.226, 0.406, 1.174, "ogive", "losange")
                triplet([6.183], 0.211, 0.862, 1.776, "ogive", "losange")
                for q in (8.228, 9.102):
                    baie(m, (q - a) * s, 2.889, 0.177, 0.239, "lobe", "", ton)
                with m.repere((6.922 - a) * s):
                    m.bloc((0.0, h * 0.5, 0.113), (0.224, h, 0.224), melange(ton, 0.759), GRÈS)
                    with m.repere(z=0.225):
                        assises(m, 0.211, h, ton, g, haut=0.38)
            elif not passage and i == 2:
                # L'appui suit les reprises du bâtiment. Les têtes restent
                # sous la même corniche derrière les fers de la loggia.
                for axe, appui in ((0.178, 1.394), (-1.398, 1.596), (-2.952, 1.741)):
                    triplet([axe], appui, 0.812, 3.034 - appui, "ogive", "losange")
                m.bloc(((2.213 - a) * s, h * 0.5, 0.063), (0.333, h, 0.158), melange(ton, 0.871), GRÈS)
            elif passage and i in (1, 2):
                triplet([-26.499, -25.536] if i == 1 else [-24.452], 2.208, 0.539, 1.599, "ogive", "losange")
                triplet([-26.106] if i == 1 else [-24.915], 4.076, 0.203, 0.226, "lobe", "")
                if i == 2:
                    triplet([-19.35, -19.944, -20.56], 2.108, 0.371, 1.344, "carré", "simple")
                else:
                    triplet([-28.327, -29.493, -30.659], 2.213, 0.429, 1.618, "carré", "simple")
                for y, e, v in ((4.892, 0.088, 0.082), (4.984, 0.051, 0.135)):
                    m.bloc((0, y, 0.021), (L, e, v), ton, GRÈS)
                for q in [-25.46, -26.682] if i == 1 else [-24.526, -23.233]:
                    baie(m, (q - a) * s, 6.113, 0.347, 0.413, "carré", "", ton, profondeur=0.041)
                if i == 1:
                    # Mur en léger retrait après les trois baies grillagées.
                    m.bloc(((-27.377 - a) * s, 4.212, 0.047), (0.139, 8.483, 0.163), "9a9279", GRÈS)
                    for q in (-29.245, -30.621, -31.864):
                        baie(m, (q - a) * s, 5.36, 0.624, 1.129, "lobe", "", ton)
            elif passage and i in (5, 6):
                triplet([-26.19] if i == 5 else [-24.907, -23.66], 2.49, 0.549, 1.771, "ogive", "simple")
                if i == 6:
                    triplet([-19.248, -19.93, -20.591], 2.089, 0.402, 1.198, "pointe", "lancette")
                else:
                    triplet([-29.161, -30.07, -31.12], 1.934, 0.682, 1.889, "lobe", "losange")
            else:
                n = max(3, floor(L / 1.53))
                bas = 1.387 + 0.15 * k
                for j in range(n):
                    x = L * ((j + 0.5) / n - 0.5)
                    forme = ("lobe", "pointe", "ogive", "ogive", "lobe")[k]
                    grille = ("simple", "lancette", "petite", "ovale", "losange")[k]
                    baie(m, x, bas, 0.497 + 0.037 * k, 1.212 + 0.044 * k, forme, grille, ton)
            if not (passage and i in (1, 2)):
                for j in range(max(2, round(L / 2.41))):
                    x = L * ((j + 0.5) / max(2, round(L / 2.41)) - 0.5)
                    baie(m, x, h - 2.065, 0.532, 1.076, "lobe", "" if k % 2 == 0 else "petite", ton)
                m.bloc((0, h - 2.69, 0.041), (L, 0.141, 0.201), ton, GRÈS)
                m.bloc((0, h - 2.842, 0.042), (L, 0.055, 0.134), melange(ton, 0.71), GRÈS)


def passage_haut(m):
    with m.repere(CENTRE, 0.0, -22.437):
        for s in (-1, 1):
            m.bloc((s * 2.087, 2.811, 0.0), (0.33, 5.94, 1.079), "827b64", BLOC)
            if m.lisible:
                with m.repere(s * 1.922, 0.0, 0.0, a=s * pi * 0.5):
                    assises(m, 1.079, 5.796, "b7ad88", Random(92 + s), largeur=0.72, haut=0.337)
                for y, t, e in (
                    (0.462, 0.106, 0.08),
                    (4.011, 0.133, 0.094),
                    (4.181, 0.037, 0.113),
                    (5.794, 0.057, 0.194),
                    (5.879, 0.075, 0.288),
                ):
                    m.bloc((s * 2.067, y, 0.0), (0.304 + e, t, 1.214), "afa783", GRÈS)
                # Console solidaire de la pile, galbée dans l'épaisseur.
                profil = [
                    (1.922, 3.717),
                    (1.898, 3.948),
                    (1.849, 4.173),
                    (1.722, 4.361),
                    (1.654, 4.429),
                    (1.654, 4.527),
                    (1.732, 4.639),
                    (1.801, 4.752),
                    (1.802, 5.057),
                    (1.756, 5.341),
                    (1.684, 5.534),
                    (1.64, 5.624),
                    (1.64, 5.79),
                ]
                for (u, y), (v, t) in zip(profil, profil[1:]):
                    couleur = "a9a689" if y > 4.742 else "96896a"
                    for k in (-1, 1):
                        z = 0.494 * k
                        m.face(
                            [(s * u, y, z), (s * 1.952, y, z), (s * 1.952, t, z), (s * v, t, z)][:: s * k],
                            couleur,
                            GRÈS,
                        )
                    m.face(
                        [(s * u, y, -0.494), (s * u, y, 0.494), (s * v, t, 0.494), (s * v, t, -0.494)][::s],
                        couleur,
                        GRÈS,
                    )
                for k in (-1, 1):
                    with m.repere(s * 2.087, 0.0, k * 0.54, a=pi if k < 0 else 0):
                        assises(m, 0.331, 5.668, "aba483", Random(551 + s * 4 + k), haut=0.384)
                m.bloc((s * 1.946, 5.666, 0.0), (0.665, 0.085, 1.14), "b7b093", GRÈS)
        m.voute(4.567, 5.783, 1.653, 0.754, 7.011, 0.895, "b5aa88", GRÈS, pied=5.693)
        for z in (-0.48, 0.48):
            if m.lisible:
                m.arc(0.0, 5.784, z, 1.669, 0.074, 0.204, "ddd0ac", GRÈS, 0.474, 20)
                m.bloc((0.0, 6.554, z), (0.177, 0.248, 0.17), "c1bc99", GRÈS)
        m.bloc((0.0, 7.033, 0.0), (4.713, 0.122, 1.164), "bcb390", GRÈS)
    # Le dernier arc laisse passer la rue par le nord.
    with m.repere(CENTRE, 0.0, -40.193):
        m.voute(4.898, 3.697, 2.367, 1.161, 5.851, 0.628, "a9a791", GRÈS, pied=3.58)
        creneaux(m, 4.899, 5.857, "b8b79e", pas=0.579, grandeur=0.58)
    with m.repere(CENTRE, 0.0, -8.706):
        m.voute(4.787, 4.45, 2.259, 1.455, 8.846, 0.944, "cfc8ad", BLOC, pied=4.09)
        creneaux(m, 4.78, 8.91, "e2ddc6", pointe=True, pas=0.502, grandeur=1.141)
        for s in (-1, 1):
            m.bloc((2.748 * s, 7.889, 0.0), (0.813, 2.447, 1.162), "c8c0aa", GRÈS)
            m.bloc((2.748 * s, 8.805, 0.0), (0.931, 0.143, 1.292), "e5dfc6", GRÈS)
            with m.repere(0.0, 0.0, 0.472 * s, a=0.0 if s == 1 else pi):
                assises(m, 4.761, 8.711, "d6d1bc", Random(73 + s), bas=5.954)
                m.bloc((0.0, 6.323, 0.02), (4.921, 0.131, 0.187), "ddd5bd", GRÈS)
                for i in (-1, 0, 1):
                    baie(m, i * 1.13, 7.061, 0.361, 0.569, "lobe", "petite")


def retour(m):
    x, z, b, d, h = SEUILS[-1]
    w = b - x
    with m.repere((x + b) * 0.5, 0, d):
        m.bloc((0.0, h * 0.5 - 0.169, (z - d) * 0.5), (w, h + 0.338, d - z), "9e987d", BLOC)
        assises(m, w, h, ENDUIT, Random(165))
        with m.repere(z=-0.206):
            creneaux(m, w, h + 0.025, ENDUIT, pas=0.637)
        for i in range(-5, 6):
            baie(m, i * 1.448, 2.536, 0.392, 0.914, "lobe", "petite")


def cour(m):
    pierres(m, -11.99, 13.966, -8.042, 8.013)
    for i, (x, z, b, d, h) in enumerate(PAROIS):
        w, t = b - x, d - z
        ox, oz = (x + b) * 0.5, (z + d) * 0.5
        cote = i in (5, 6, 9)
        s = -1 if i in (7, 8, 9) else 1
        L, D = (t, w) if cote else (w, t)
        g = Random(764 + i)
        avec = i in (3, 4, 9)
        ton = "e2decc" if i in (1, 2) else "c3c4ad" if i in (3, 4) else "c5c4a4"
        m.bloc((ox, h * 0.5 - 0.218, oz), (w, h + 0.436, t), melange(ton, 0.635 if m.pres else 0.874), BLOC)
        if i == 6:
            # La courtine se retourne au même niveau du premier au dernier
            # jour. Fermer aussi le joint à la rencontre du mur oblique.
            rehausse = 1.185
            m.bloc((ox, h + 0.5 * rehausse, oz), (w, rehausse + 0.024, t), melange(ton, 0.661), BLOC)
            h += rehausse
            m.bloc((b - 0.111, h * 0.5 - 0.04, d - 0.026), (0.328, h + 0.093, 0.361), melange(ton, 0.735), GRÈS)
            m.bloc((b - 0.057, h - 0.068, d - 0.032), (0.479, 0.159, 0.442), ton, GRÈS)
        elif i == 7:
            m.bloc((x + 0.181, h * 0.5, z + 0.138), (0.424, h, 0.422), melange(ton, 0.814), GRÈS)
        elif i == 3:
            m.bloc((x - 0.008, h * 0.5, d - 0.04), (0.052, h, 0.138), melange(ton, 0.571), GRÈS)
        if i == 9:
            with m.repere(ox, 0.0, d):
                assises(m, w, h, ton, g, largeur=0.453, haut=0.271)
                with m.repere(z=-0.124):
                    creneaux(m, w, h - 0.092, ton, pointe=True, pas=0.812, grandeur=1.288)
                if m.lisible:
                    for y in (1.17, 4.323, 7.212, 8.527):
                        m.bloc((0, y, 0.031), (w + 0.087, 0.116, 0.173), ton, GRÈS)
                    baie(m, 0.25, 4.966, 0.736, 1.657, "lobe", "petite", ton)
                    m.bloc((-w * 0.5 + 0.113, 4.227, 0.079), (0.336, 8.58, 0.312), "b1ad8e", GRÈS)
        # Deux rangs de pierres portent les pointes derrière le frêne.
        # Ce couronnement reste au-dessus de la ligne des fenêtres.
        if i in (3, 4):
            haut = h + (0.537 if i == 3 else 0.432)
            m.bloc((ox, (h + haut) * 0.5, oz), (w, haut - h + 0.014, t), melange(ton, 0.855), BLOC)
            m.bloc((ox, h + 0.138, d), (w, 0.064, 0.184), melange(ton, 0.926), GRÈS)
            h = haut
        with m.repere(
            ox + (s * D * 0.5 if cote else 0.0),
            0.0,
            oz + (0.0 if cote else s * D * 0.5),
            a=-s * pi * 0.5 if cote else (0.0 if s == 1 else pi),
        ):
            assises(
                m, L, h, ton, g, largeur=0.658 if i in (5, 6) else 0.522, haut=0.27 if i in (5, 6) else 0.232
            )
            with m.repere(z=-0.141):
                creneaux(
                    m,
                    L - 0.024,
                    h + 0.012,
                    ton,
                    pointe=avec,
                    pas=0.823 if i == 9 else 0.976 if avec else 0.629 if i != 6 else 0.571,
                    grandeur=1.462 if avec else 0.933 if i == 2 else 0.728,
                )
            if not m.lisible:
                continue
            for y, p, f in [(1.076, 0.046, 0.071), (h - 1.141, 0.121, 0.11), (h - 1.308, 0.054, 0.082)]:
                m.bloc((0.0, y, 0.031), (L, p, f), melange(ton, 0.967), GRÈS)
            if i == 2:
                baie(m, 3.713 - ox, 2.482, 0.692, 1.246, "pointe", "simple", ton)
            elif i == 3:
                for a in (6.416, 7.824):
                    baie(m, a - ox, 2.241, 0.488, 1.252, "lobe", "simple", ton)
            elif i == 4:
                for a in (9.166, 10.504, 11.876, 13.157):
                    baie(m, a - ox, 4.188, 0.567, 1.157, "lobe", "petite", ton)
            elif i == 9:
                for a in (-7.793, -6.162, -4.531, -2.899, -1.62):
                    baie(m, a - oz, 4.864, 0.756, 1.715, "lobe", "petite", ton)
            elif i == 7:
                for a in (-10.465, -8.482, -6.544, -4.778):
                    baie(m, -(a - ox), 3.976, 0.584, 1.191, "lobe", "simple", ton)
            elif i == 6:
                for a in (-1.68, 0.012, 1.712):
                    baie(m, a, 4.837, 0.364, 0.944, "carré", "petite", ton)
            else:
                for j in range(1 if L < 2 else 4):
                    a = 0.0 if L < 2 else L * ((j + 0.5) * 0.25 - 0.5)
                    baie(m, a, h - 2.756, 0.482, 0.997, "lobe", "petite", ton)
            with m.repere(z=-D, a=pi):
                m.bloc((0.0, h - 0.096, 0.0), (L, 0.131, 0.264), ton, GRÈS)
                for a in (-0.274, 0.274):
                    baie(m, a * L, h - 2.691, 0.461, 1.096, "pointe", "simple", ton)
    from arbre_du_puits import jardiniere

    with m.repere(ARBRE[0], 0.0, ARBRE[1]):
        jardiniere(m)


def ouvrages(m):
    if m.code == "Passants":
        pierres(m, -8.867, 8.661, -23.983, 20.631, axe=0.0)
        rangee(m, 0.0, VENELLE)
        retour(m)
    elif m.code == "Grilles":
        rideau(m)
        taverne(m)
    elif m.code == "Traverse":
        pierres(m, -16.31, 1.507, -41.244, -8.063, axe=CENTRE)
        rangee(m, CENTRE, PASSAGE, True)
        passage_haut(m)
    elif m.code == "CourHaute":
        cour(m)
    elif m.code == "Frondaison":
        from arbre_du_puits import ramure

        with m.repere(ARBRE[0], 0.0, ARBRE[1]):
            ramure(m)
