"""Les quatre petits marchés du sud. Les mêmes objets peuvent passer de la boutique au plein air."""

from math import cos, sin, tau, pi
from random import Random

from bati_formes import CHENE, CHATAIGNE, IVOIRE, NOYER, OR, BRONZE
from maillage import BOIS, LAITON, ÉTOFFE, ÉMAIL, PATE, FRUIT, melange
from profils import cercle

SOIES = ("913037", "226270", "d9a442", "593362", "456f5e", "b8593b", "684035")
LIN = "f6e1ba"


def le_de_toile(m, a, b, d, h, axe, style, ton, indice):
    """Un lé entre deux coutures. Le bourrelet est pris dans la coupe de la tente."""
    nb = 4 if m.pres else 2
    if style == 2:
        sections = [
            (0, h),
            (0.31 * d, h - 0.08 - (h - 3.463) * 0.31),
            (0.73 * d, h - 0.071 - (h - 3.463) * 0.73),
            (d, 3.463),
        ]
    elif style == 1:
        sections = [axe[0], (0.547, 4.259), axe[1], (1.953, 3.642), axe[-1]]
    else:
        sections = axe

    def point(v, y, u):
        t = v / d
        x = a + (b - a) * u
        if style == 2:
            x *= t
        y += sin(pi * u) * sin(t * pi) * (0.047 + 0.038 * cos(3 * u + indice * 4.116))
        return x, y, v

    for j in range(nb):
        u, v = j / nb, (j + 1) / nb
        col = melange(ton, 0.915 + 0.133 * sin((j + 0.5) * pi / nb))
        for (z, y), (w, k) in zip(sections, sections[1:]):
            p, q, r, s = point(z, y, u), point(z, y, v), point(w, k, v), point(w, k, u)
            m.face([p, r, s] if p == q else [p, q, r, s], col, ÉTOFFE)
            if j == 0 and m.pres:
                m.fut(p, s, 0.009, 0.009, melange(ton, 0.739), ÉTOFFE, 5, cap=False)

    # La retombée reste cousue à la traverse, l'ourlet libre suit le vent.
    def chute(u, t):
        rond = sin(pi * u)
        pli = 0.031 * sin((u * 2 + indice * 0.31) * pi) * t
        pointe = 0.17 * (1.0 - abs(2 * u - 1.0)) if style == 2 else (0.137 if style == 1 else 0.091) * rond
        return a + (b - a) * u, 3.463 - t * (0.185 + pointe + 0.01 * sin(indice)), d + 0.048 * t + pli

    n = 8 if m.pres else 4
    for k in range(n):
        u, v = k / n, (k + 1) / n
        for t, r, c in ((0.0, 0.816, ton), (0.816, 0.884, OR if style == 2 else LIN), (0.884, 1.0, ton)):
            m.face(
                [chute(u, t), chute(v, t), chute(v, r), chute(u, r)],
                melange(c, 0.941 + 0.073 * cos(k * 1.24 + indice)),
                ÉTOFFE,
                vent=[0.08 * t, 0.08 * t, 0.08 * r, 0.08 * r],
            )
    if style == 2 and m.pres and indice % 2 == 1:
        x, y, z = chute(0.5, 1.0)
        m.boule((x, y - 0.032, z), (0.032, 0.042, 0.032), OR, LAITON, 8)
        m.fut((x, y - 0.053, z), (x, y - 0.148, z), 0.015, 0.043, SOIES[3], ÉTOFFE, 9)
        m.couronne(x, y - 0.07, z, 0.024, 0.021, OR, LAITON, 9)


def ossature(m, style, ton):
    """Contrefiches vers le toit, lambrequin du comptoir et dos de l'étagère."""
    from soieries import laize

    for s in (-1, 1):
        for t in (-1, 1):
            x = s * 4.124
            z = t * 1.892
            m.bloc((x, 0.261, z), (0.294, 0.453, 0.304), CHATAIGNE, BOIS)
            for y in (0.491, 1.116, 2.95, 3.277):
                m.bloc((x, y, z), (0.241, 0.046, 0.255), BRONZE, LAITON)
            m.poutre((x, 2.761, z), (s * 3.391, 3.447, z), 0.079, NOYER, BOIS)
            m.disque(x, 3.391, z + 0.125 * t, 0.058, OR, LAITON, 10, 0.028)
        for k in range(3):
            y = 1.164 + 0.471 * k
            m.bloc((s * 4.036, y, -1.62), (0.147, 0.153, 0.947), CHATAIGNE, BOIS)
        # La contre-fiche haute ne déborde pas sur le passage.
        m.poutre((s * 4.121, 2.748, -1.843), (s * 4.121, 3.661, -0.171), 0.101, CHATAIGNE, BOIS)
        m.bloc((s * 4.107, 1.791, -1.827), (0.126, 2.961, 0.133), CHENE, BOIS)
    for i in range(20):
        x = (i - 9.5) * 0.406
        m.bloc((x, 0.62, -1.999), (0.397, 1.166, 0.072), melange(CHENE, 0.89 + 0.113 * sin(i * 7)), BOIS)
    for i in range(6):
        x = (i - 2.5) * 1.32
        m.bloc((x, 0.642, -2.059), (0.069, 1.163, 0.057), CHATAIGNE, BOIS)
    m.bloc((0, 0.149, -2.05), (8.178, 0.136, 0.125), NOYER, BOIS)
    for y in (0.973, 1.089):
        m.bloc((0, y, 2.262), (8.131, 0.031, 0.034), LIN if y < 1 else OR, ÉTOFFE)
    for i in range(-4, 5):
        x = i * 0.858
        for s in (-1, 1):
            m.poutre((x, 0.743 + s * 0.164, 2.294), (x + 0.152, 0.743, 2.294), 0.018, LIN, ÉTOFFE)
            m.poutre((x, 0.743 + s * 0.164, 2.294), (x - 0.152, 0.743, 2.294), 0.018, LIN, ÉTOFFE)
    # Les coupons du drapier se prolongent déjà en façade.
    for j in () if style == 2 else (-1, 1):

        def surface(u, v):
            x = j * 3.537 + (u - 0.5) * 0.79
            return x, 1.125 - v * (0.879 + 0.064 * sin(u * 5.7)), 2.316 + v * (0.061 * sin(15.71 * u) + 0.033)

        laize(m, surface, SOIES[(style * 2 + 1) % 7], 6, 7)
    for s in (-1, 1):
        m.poutre((s * 0.631, 3.41, 1.897), (s * 0.631, 3.41, 2.532), 0.087, NOYER, BOIS)
    for y in (2.492, 3.036):
        m.bloc((0, y, 2.029), (1.786, 0.024, 0.028), LIN, LAITON)
    for x in (-0.844, 0.844):
        m.disque(x, 2.767, 2.036, 0.068, OR, LAITON, 9, 0.049)
        m.disque(x, 2.767, 2.061, 0.042, ton, ÉMAIL, 9, 0.019)


def enseigne(m, style, ton):
    """Les emblèmes se lisent depuis les deux côtés du boulevard."""

    def fruit():
        for s in (-1, 1):
            m.disque(0.102 * s, 2.733, 2.056, 0.158, IVOIRE, ÉMAIL, 17, 0.039)
            m.poutre((s * 0.106, 2.821, 2.08), (s * 0.261, 2.98, 2.08), 0.049, OR, LAITON)
        m.boule((0.216, 2.912, 2.088), (0.123, 0.045, 0.02), "74a561", ÉMAIL, 9, 4)

    def pain():
        m.boule((0, 2.742, 2.058), (0.426, 0.197, 0.08), LIN, PATE, 16, 6)
        for i in range(-1, 2):
            m.poutre((i * 0.177 - 0.058, 2.876, 2.104), (i * 0.177 + 0.03, 2.747, 2.149), 0.033, "975623", BOIS)
        for s in (-1, 1):
            m.poutre((s * 0.398, 2.617, 2.043), (s * 0.678, 2.962, 2.043), 0.024, OR, LAITON)
            for i in range(4):
                m.disque(s * (0.512 + 0.05 * i), 2.697 + 0.066 * i, 2.058, 0.044, LIN, ÉMAIL, 7, 0.037)

    def fil():
        for i in (-1, 0, 1):
            x = i * 0.251
            m.bloc((x, 2.761, 2.079), (0.167, 0.301, 0.073), SOIES[3 + i] if i else LIN, ÉTOFFE)
            for k in (-1, 1):
                m.bloc((x, 2.76 + 0.174 * k, 2.074), (0.216, 0.042, 0.08), LIN, BOIS)
            for j in range(4):
                m.poutre(
                    (x - 0.08, 2.63 + 0.068 * j, 2.12), (x + 0.08, 2.677 + 0.068 * j, 2.12), 0.012, OR, ÉTOFFE
                )

    def argile():
        for s in (-1, 1):
            cercle(m, (s * 0.186, 2.794, 2.064), 0.107, 0.018, LIN, ÉMAIL, 14)
        m.disque(0, 2.723, 2.076, 0.177, LIN, ÉMAIL, 19, 0.059)
        for y, w in ((2.556, 0.271), (2.894, 0.196), (2.944, 0.282)):
            m.bloc((0, y, 2.087), (w, 0.066, 0.081), LIN, ÉMAIL)
        m.bloc((0, 2.708, 2.119), (0.323, 0.046, 0.032), ton, ÉMAIL)

    (fruit, pain, fil, argile)[style]()


def fruits(m):
    from bati_primeurs import cage, recolte, COINGS, POMMES, FIGUES, POIRES

    g = Random(1706)
    m.fut((-4.139, 3.406, -0.968), (4.139, 3.406, -0.968), 0.034, 0.034, BRONZE, LAITON, 10)
    for k in (-1, 1):
        m.poutre((k * 4.116, 3.406, -1.902), (k * 4.116, 3.406, 0), 0.087, CHENE, BOIS)
        m.poutre((k * 4.116, 3.026, -1.879), (k * 4.116, 3.412, -0.989), 0.069, NOYER, BOIS)
    for k in range(8):
        x = (k - 3.5) * 0.995
        z = 1.723 + 0.046 * cos(k * 17)
        haut = (0.237, 0.173, 0.341, 0.228)[k % 4]
        cage(m, x, 1.121, z, 0.94, haut, 0.746, CHENE if k % 3 else CHATAIGNE)
        tons = (POIRES, FIGUES, COINGS, POMMES)[(k * 3 + 1 + k // 4) % 4]
        recolte(m, x, 1.105 + haut, z, 0.818, 0.528, tons, g)
        if k % 2 == 0:
            m.panneau(
                (x - 0.226, haut + 1.204, z + 0.314), (0.211, 0.0, 0.0), (0.027, 0.222, -0.039), LIN, ÉTOFFE
            )
    for i in range(7):
        x = (i - 3) * 1.097
        for j in range((2, 3, 1, 1, 3, 2, 1)[i]):
            y = 1.262 if j == 0 else 1.2155 + j * 0.471
            cage(m, x, y, -1.62, 1.015, 0.281, 0.771, CHATAIGNE if i % 2 else CHENE, ouvert=False)
        if i % 2 == 0:
            p = x, 3.407, -0.968
            m.fut(p, (x, 2.634, -0.968), 0.014, 0.011, "876236", ÉTOFFE, 6)
            for k in range(12):
                a = tau * k / 3 + 0.84 * int(k / 3)
                r = 0.125 - 0.021 * int(k / 3)
                q = x + r * cos(a), 2.977 - k * 0.046, -0.968 + r * sin(a)
                m.boule(q, (0.074, 0.095, 0.075), g.choice(POIRES if i % 4 else POMMES), FRUIT, 9, 5)
                m.fut((x, q[1] + 0.139, -0.968), q, 0.011, 0.008, "577434", BOIS, 5)


def pains(m):
    from fournil import pain_rond, torsade, tresse

    for i in range(6):
        x = (i - 2.5) * 1.268
        m.bloc((x, 1.164, 1.694), (1.188, 0.086, 0.836), "bd8958", BOIS)
        m.bloc((x, 1.214, 1.689), (1.101, 0.019, 0.749), LIN if i % 3 else "537b72", ÉTOFFE)
        for k in (-1, 1):
            m.bloc((x + k * 0.541, 1.254, 1.694), (0.058, 0.109, 0.802), CHATAIGNE, BOIS)
        for j in range(2):
            z = 1.538 + 0.336 * j
            mode = (i * 2 + j) % 5
            if mode == 1:
                with m.repere(x, 1.221, z, 0.041 * cos(i * 5)):
                    tresse(m, 0.811)
            else:
                for q in range(3):
                    with m.repere(x + (q - 1) * 0.321, 1.224, z, sin(i + q * 7)):
                        if mode == 3 and q == 1:
                            torsade(m, 2)
                        else:
                            pain_rond(
                                m,
                                0.153,
                                (i + j + q) % 2,
                                ("9e4a29", "cc7133", "b35e2a", "da9947")[(i + q + j) % 4],
                            )
        for j in range((1, 2, 3, 2, 1, 3)[i]):
            y = 1.262 if j == 0 else 1.2155 + j * 0.471
            m.bloc((x, y + 0.016, -1.668), (1.164, 0.036, 0.741), "c89355", BOIS)
            for k in (-1, 0, 1):
                m.boule(
                    (x + 0.364 * k, y + 0.161, -1.668),
                    (0.156, 0.136, 0.307),
                    "c77732" if i % 2 else "db994f",
                    PATE,
                    12,
                    6,
                )
                for q in (-0.121, 0, 0.121):
                    m.poutre(
                        (x + 0.364 * k - 0.078, y + 0.262, -1.712 + q),
                        (x + 0.364 * k + 0.076, y + 0.274, -1.636 + q),
                        0.036,
                        "f5c074",
                        PATE,
                    )


def coupons(m):
    from soieries import laize, rouleau

    for i in range(7):
        x = (i - 3) * 1.074
        for k in (-1, 1):
            t = SOIES[(i + 2 + 2 * k) % 7]
            z = -1.582
            y = 1.264
            h = 1.418 + 0.243 * sin(7.18 * i + k) + 0.158 * k
            r = 0.242
            xx = x + k * 0.255
            m.fut((xx, y, z), (xx, y + h, z), r, r, t, ÉTOFFE, 20)
            for u, dt in ((0.091, 0.046), (0.136, 0.008), (0.81, 0.021), (0.852, 0.041), (0.901, 0.012)):
                m.couronne(xx, y + h * u, z, r + 0.003, dt, LIN if u != 0.852 else OR, ÉTOFFE, 20)
            m.couronne(xx, y + h - 0.01, z, 0.086, 0.093, NOYER, BOIS, 10)
        if i % 2 == 0:
            # La pointe des coupons passe du comptoir au tombant par un coude arrondi.
            nb = (2, 3, 4, 2)[i // 2]
            for j in range(nb):
                teinte = SOIES[(i + j * 2) % 7]
                haut = 1.121 + j * 0.129
                m.bloc((x, haut + 0.063, 1.71), (0.985, 0.126, 0.742), teinte, ÉTOFFE)
                m.bloc((x, haut + 0.083, 2.088), (0.956, 0.029, 0.026), LIN if j % 2 else OR, ÉTOFFE)
            y = 1.122 + nb * 0.129

            def plis(u, v):
                p = v * 2.0
                b = 0.043 * sin(15.7 * u + 0.61 * i * v)
                if p <= 1.0:
                    return x + (u - 0.5) * 0.877, y + 0.005 + 0.012 * sin(pi * p) + 0.104 * b, 1.316 + 0.726 * p
                p -= 1.0
                arc = min(p / 0.217, 1.0) * pi * 0.5
                return (
                    x + (u - 0.5) * 0.877,
                    y + 0.005 - 0.126 * (1.0 - cos(arc)) - 0.491 * max(0.0, p - 0.217) + 0.028 * p * sin(17 * u),
                    2.042 + 0.143 * sin(arc) + 0.163 * p + p * b,
                )

            laize(m, plis, SOIES[(i + 3) % 7], 16, 12)
        else:
            for j in range(3):
                with m.repere(x + (j - 1) * 0.31, 1.272, 1.714, 0.054 * cos(i + j)):
                    rouleau(m, SOIES[(j + i * 3) % 7], 0.859, 0.146)
            for j in (-1, 1):
                with m.repere(x + j * 0.148, 1.524, 1.695, 0.034 * j):
                    rouleau(m, SOIES[(j + i + 1) % 7], 0.773, 0.138)
    for k in (-1, 1):
        m.banniere(k * 3.254, 3.331, 2.195, 0.961, 1.578, SOIES[1 if k == 1 else 3])


def vaisselle(m):
    from ceramiques import jarre, profil_creux
    from bati_comptoirs import cruche

    for i in range(9):
        x = (i - 4) * 0.861
        if i % 2 == 0:
            with m.repere(x, 1.122, 1.698, 0.362 * sin(7.11 * i)):
                jarre(m, (0.716, 0.58, 0.858, 0.662, 0.691)[i // 2], 0, SOIES[(i + 4) % 7], anses=True, n=21)
        else:
            cruche(m, i, x, SOIES[(i + 4) % 7])
            for s in (-1, 1):
                with m.repere(x + s * 0.311, 1.122, 1.981):
                    profil_creux(m, 0.264, 1, LIN, n=16)
        for j in range((2, 3, 1, 3, 2)[i % 5]):
            y = 1.262 if j == 0 else 1.2155 + j * 0.471
            for k in (-1, 1):
                with m.repere(x + k * 0.191, y, -1.62 + k * 0.073):
                    profil_creux(
                        m, 0.269 + 0.039 * cos(i * 4.71 + j + k), (i + j) % 3, SOIES[(i + j + k) % 7], n=14
                    )
    for k in (-1, 1):
        for j in range(3):
            x = k * (3.627 - j * 0.782)
            m.fut((x, 3.461, 1.876), (x, 2.939, 1.876), 0.016, 0.016, BRONZE, LAITON, 6)
            m.disque(x, 2.769, 1.881, 0.26, BRONZE, LAITON, 20, 0.147)
            m.disque(x, 2.769, 1.973, 0.21, SOIES[(k + j) % 7], ÉMAIL, 19, 0.068)
            cercle(m, (x, 2.769, 2.017), 0.158, 0.013, LIN, ÉMAIL, 17, pans=5)
            for t in range(8):
                a = t * tau / 8
                m.disque(x + 0.088 * cos(a), 2.769 + 0.088 * sin(a), 2.017, 0.026, LIN, ÉMAIL, 8, 0.016)
            m.disque(x, 2.769, 2.017, 0.043, OR, LAITON, 10, 0.019)


def presenter(m, style, ton):
    ossature(m, style, ton)
    enseigne(m, style, ton)
    (fruits, pains, coupons, vaisselle)[style](m)
