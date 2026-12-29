"""Assises, accoudoirs et basse margelle. Les deux placettes restent distinctes."""

from math import cos, sin, tau, pi

from maillage import GRÈS, BOIS, BLOC, FER, LAITON, ÉMAIL, melange
from bati_formes import IVOIRE, CALCAIRE, ASSISE, FER_NOIR, OR, BRONZE, CHATAIGNE, CHENE, NOYER
from bati_relief import cabochon, chanfrein, ecusson, palmette

CRAIE = "fffbea"
PATINE = "477678"
SCHISTE = "797471"


def pied_de_pierre(m, x):
    """Le haut du pied, évasé à chaque bout, porte la dalle et l'accoudoir."""
    chanfrein(m, (x, -0.021, 0), (0.476, 0.301, 0.702), ASSISE, axe=1, coupe=0.062)
    chanfrein(m, (x, 0.125, 0), (0.43, 0.076, 0.664), IVOIRE, axe=1, coupe=0.047)
    chanfrein(m, (x, 0.236, 0), (0.311, 0.223, 0.504), CALCAIRE, axe=1, coupe=0.063)
    chanfrein(m, (x, 0.327, 0), (0.442, 0.114, 0.638), IVOIRE, axe=1, coupe=0.048)


def accoudoir(m, s):
    # Profil chantourné, dans le sens du dossier vers la main.
    x = 2.103 * s
    with m.repere(x, 0, 0, s * pi / 2):
        section = [
            (-0.314, 0.438),
            (0.202, 0.441),
            (0.277, 0.521),
            (0.276, 0.632),
            (0.218, 0.727),
            (0.01, 0.762),
            (-0.143, 0.841),
            (-0.252, 0.896),
            (-0.317, 0.854),
        ]
        if s < 0:
            section = [(-u, v) for u, v in section[::-1]]
        ar = [(u, v, -0.105) for u, v in section]
        av = [(u, v, 0.105) for u, v in section]
        # La paume repose sur le larmier adouci au-dessus de ce profil.
        m.face(ar[::-1], CALCAIRE, GRÈS)
        m.face(av, IVOIRE, GRÈS)
        for i in range(len(ar)):
            j = (i + 1) % len(ar)
            m.face([ar[i], ar[j], av[j], av[i]], CRAIE, GRÈS)
        if m.pres:
            for z in (-0.089, 0.089):
                m.disque(s * 0.132, 0.613, z, 0.121, ASSISE, GRÈS, 10, 0.064)
                m.disque(s * 0.132, 0.613, z * 1.301, 0.084, PATINE, ÉMAIL, 10, 0.049)
    chanfrein(m, (x, 0.745, 0.093), (0.262, 0.069, 0.358), CRAIE, axe=2, coupe=0.028)


def banc_de_pierre(m):
    """Assise en pierre claire à deux travées, avec piédroit au joint de la dalle."""
    if not m.lisible:
        m.bloc((0, 0.406, 0), (4.572, 0.172, 0.761), IVOIRE, GRÈS)
        m.bloc((0, 0.691, -0.28), (4.371, 0.46, 0.184), IVOIRE, GRÈS)
        for x in (-1.909, 0, 1.909):
            m.bloc((x, 0.056, 0), (0.419, 0.651, 0.646), CALCAIRE, GRÈS)
        return
    for x in (-1.908, 0, 1.908):
        pied_de_pierre(m, x)
    for s in (-1, 1):
        # Deux dalles et une clé de liaison sur chacun des trois appuis.
        chanfrein(m, (s * 1.146, 0.412, 0), (2.282, 0.151, 0.754), CRAIE, coupe=0.031)
        chanfrein(m, (s * 1.125, 0.352, 0), (2.248, 0.064, 0.686), CALCAIRE, coupe=0.024)
        accoudoir(m, s)
        chanfrein(m, (s * 2.087, 0.67, -0.27), (0.263, 0.454, 0.185), IVOIRE, axe=1, coupe=0.031)
    chanfrein(m, (0, 0.686, -0.289), (4.112, 0.431, 0.135), IVOIRE, GRÈS, coupe=0.032)
    chanfrein(m, (0, 0.884, -0.282), (4.419, 0.091, 0.215), CRAIE, GRÈS, coupe=0.027)
    if not m.pres:
        return
    for face in (0, 1):
        with m.repere(z=-0.289, a=face * pi):
            z = 0.06 if face else 0.079
            m.bloc((0, 0.538, z), (3.984, 0.068, 0.043), CALCAIRE, GRÈS)
            m.bloc((0, 0.802, z), (3.984, 0.042, 0.044), CALCAIRE, GRÈS)
            m.bloc((0, 0.792, z + 0.025), (3.96, 0.013, 0.012), BRONZE, LAITON)
            if face:
                # Le dossier donne aussi sur un passage. Les losanges et la
                # petite moulure restent entre son chant et le nu de la dalle.
                for x in (-1.682, 0, 1.682):
                    for i in range(4):
                        palmette(m, (x, 0.671, z + 0.008), 0.13, 0.092, 0.025, i * tau / 4, ASSISE, GRÈS)
                continue
            for x in (-1.682, 0, 1.682):
                m.disque(x, 0.671, z, 0.152, CALCAIRE, GRÈS, 10, 0.077)
                m.disque(x, 0.671, z + 0.036, 0.123, PATINE, ÉMAIL, 10, 0.034)
                cabochon(m, (x, 0.671, z + 0.055), 0.032, OR)
                for i in range(6):
                    palmette(m, (x, 0.671, z + 0.052), 0.115, 0.051, 0.014, i * tau / 6, IVOIRE, GRÈS)
            for s in (-1, 1):
                for i in range(6):
                    x = s * (0.267 + i * 0.225)
                    palmette(m, (x, 0.585, 0.067), 0.163, 0.086, 0.016, 0, CALCAIRE, GRÈS)
                # Rehauts sur les deux sièges de bout, côté main.
                m.bloc((s * 1.915, 0.674, 0.082), (0.053, 0.302, 0.044), ASSISE, GRÈS)


def banc_en_bois(m):
    """Plateau plat en châtaignier, assemblages traversants, deux entretoises et ferrures."""
    for x in (-1.579, 0, 1.579):
        for s in (-1, 1):
            m.poutre((x, -0.132, s * 0.247), (x, 0.371, s * 0.153), 0.139, NOYER, BOIS, 0.171)
            if m.lisible:
                m.bloc((x, 0.038, s * 0.219), (0.164, 0.109, 0.173), FER_NOIR, FER)
        m.bloc((x, 0.332, 0), (0.183, 0.132, 0.63), CHENE, BOIS)
        if m.lisible:
            m.bloc((x, 0.697, -0.249), (0.135, 0.814, 0.117), NOYER, BOIS)
            m.bloc((x, 1.059, -0.247), (0.161, 0.074, 0.137), FER_NOIR, FER)
            m.bloc((x, 0.32, 0.282), (0.219, 0.164, 0.073), FER_NOIR, FER)
            cabochon(m, (x, 0.321, 0.313), 0.043, BRONZE)
    if m.lisible:
        for i, c in enumerate((CHATAIGNE, CHENE, "ae6945", "bd8053")):
            m.bloc((0, 0.443, (i - 1.5) * 0.151), (3.967, 0.116, 0.144), c, BOIS)
        m.bloc((0, 0.235, 0.011), (3.221, 0.133, 0.123), NOYER, BOIS)
        for i in range(2):
            m.bloc((0, 0.736 + 0.189 * i, -0.168), (3.921, 0.159, 0.079), CHATAIGNE if i else CHENE, BOIS)
        if m.pres:
            for s in (-1, 1):
                m.poutre((s * 1.503, 0.139, 0), (s * 1.117, 0.395, 0), 0.089, CHENE, BOIS)
                m.poutre((s * 1.679, 0.144, 0), (s * 1.868, 0.396, 0), 0.083, CHENE, BOIS)
                for x in (-1.578, 0, 1.578):
                    if s == 1:
                        for y in (0.735, 0.924):
                            cabochon(m, (x, y, -0.126), 0.029, BRONZE)
                    for z in (0.082, 0.229):
                        m.couronne(x, 0.502, s * z, 0.019, 0.008, BRONZE, LAITON, 6)
    else:
        m.bloc((0, 0.442, 0), (3.971, 0.118, 0.612), CHATAIGNE, BOIS)
        m.bloc((0, 0.843, -0.195), (3.907, 0.333, 0.086), CHENE, BOIS)
        for x in (-1.58, 1.58):
            m.bloc((x, 0.698, -0.252), (0.137, 0.819, 0.119), NOYER, BOIS)


def siege(m):
    if m.code == "Blanc":
        banc_de_pierre(m)
    else:
        banc_en_bois(m)


def voussoir(m, profil, a, b, ton, mat=GRÈS, fermer=True):
    """Bloc courbe à section radiale convexe. Profil ordonné du dessous vers l'extérieur."""
    g = [(r * sin(a), h, r * cos(a)) for r, h in profil]
    d = [(r * sin(b), h, r * cos(b)) for r, h in profil]
    if fermer:
        m.face(g, ton, mat)
        m.face(d[::-1], ton, mat)
    for i in range(len(g)):
        j = (i + 1) % len(g)
        m.face([g[i], d[i], d[j], g[j]], ton, mat)


def miroir(m, rayon=4.867):
    """La variation de teinte et de pente reste minime sur cette surface sans jet."""
    n = m.echelle(63, 36, 24)
    nb = m.echelle(19, 7, 3)
    hauteur = 0.658

    def sommet(r, i):
        a = tau * i / n
        x, z = r * sin(a), r * cos(a)
        y = (
            hauteur
            + 0.009 * sin(2.15 * x + 1.23 * z)
            + 0.011 * sin(3.26 * z - 0.67 * x)
            + 0.004 * cos(6 * x - z)
        )
        t = 1 - 0.189 * (r / 4.83) ** 4 + 0.026 * sin(1.97 * x - 0.61 * z)
        return (x, y, z), melange("488991", t)

    precedent = None
    for k in range(1, nb + 1):
        couronne = [sommet(k * rayon / nb, i) for i in range(n)]
        for i in range(n):
            j = (i + 1) % n
            p = [couronne[i], couronne[j]]
            if precedent:
                p.extend([precedent[j], precedent[i]])
            else:
                p.append(sommet(0, 0))
            # UV2 (25, 15) dans Godot désigne uniquement l'eau des deux margelles.
            # Les émaillages de la clé et de la rive gardent leur usage ordinaire.
            m.face([v[0] for v in p], "508b92", ÉMAIL, vent=15.0, tons=[v[1] for v in p])
        precedent = couronne


def cle_de_margelle(m, k):
    """Agrafe des blocs de rive, cabochon en céramique et deux tenons latéraux."""
    with m.repere(z=5.352):
        ecusson(m, (0, 0.499, 0.013), 0.529, 0.443, 0.096, ASSISE, GRÈS, 0.228)
        if m.pres:
            m.disque(0, 0.499, 0.072, 0.191, CALCAIRE, GRÈS, 12, 0.072)
            m.disque(0, 0.499, 0.114, 0.144, ("357288", "5a8e7c")[k % 2], ÉMAIL, 12, 0.055)
            for i in range(5):
                palmette(m, (0, 0.499, 0.141), 0.131, 0.061, 0.021, i * tau / 5, OR)
            cabochon(m, (0, 0.499, 0.147), 0.038, OR)
            for s in (-1, 1):
                m.bloc((0.344 * s, 0.508, -0.045), (0.125, 0.353, 0.145), CALCAIRE, GRÈS)


def puits(m):
    """L064, dégagement de la Cité. La margelle reste basse et le centre ouvert au ciel."""
    # Un cœur continu affleure derrière les joints, sans remontée du fond
    # au-dessus du miroir, y compris dans la version réduite de Medai.
    n = m.echelle(64, 40, 28)
    m.couronne(0, 0.151, 0, 5.291, 0.842, SCHISTE, BLOC, n)
    miroir(m)
    if m.lisible:
        for j in range(2):
            div = 32 if m.pres else 22
            for i in range(div):
                a = tau * (i + 0.467 * j) / div
                bas = -0.062 + 0.335 * j
                haut = 0.267 + 0.335 * j
                r = 5.342 + 0.011 * sin(i * 8.179 + j)
                ton = melange(("b4987a", "c7a687")[j], 0.939 + 0.067 * cos(i * 27.371))
                voussoir(
                    m,
                    [(4.809, bas), (r, bas), (r, haut - 0.021), (r - 0.034, haut), (4.809, haut)],
                    a + 0.001,
                    a + tau / div - 0.001,
                    ton,
                    fermer=m.pres,
                )
        m.couronne(0, 0.048, 0, 5.406, 0.269, ASSISE, GRÈS, n)
        m.couronne(0, 0.214, 0, 5.386, 0.085, CALCAIRE, GRÈS, n)
        m.couronne(0, 0.568, 0, 5.363, 0.082, ASSISE, GRÈS, n)
        for i in range(n):
            voussoir(
                m,
                [(5.254, 0.583), (5.382, 0.583), (5.382, 0.643), (5.254, 0.643)],
                tau * i / n,
                tau * (i + 1) / n,
                BRONZE,
                LAITON,
                False,
            )
        for k in range(10):
            with m.repere(a=tau * (k + 0.249) / 10):
                cle_de_margelle(m, k)
    div = m.echelle(36, 28, 18)
    for i in range(div):
        a = tau * i / div
        h = 0.939 + 0.009 * cos(i * 12.911) + (0.018 if i % 6 == 0 else 0.0)
        r = 5.447 + 0.011 * sin(i * 3.455)
        couleur = melange(IVOIRE if i % 6 else CALCAIRE, 0.928 + 0.084 * cos(9.217 * i))
        profil = [
            (4.753, 0.611),
            (r - 0.048, 0.611),
            (r, 0.694),
            (r, h - 0.057),
            (r - 0.067, h),
            (4.779, h),
            (4.709, h - 0.063),
            (4.709, 0.693),
        ]
        if not m.lisible:
            profil = [(4.709, 0.571), (r, 0.571), (r, h), (4.709, h)]
        voussoir(m, profil, a + 0.0011, a + tau / div - 0.0011, couleur, fermer=m.lisible)
        if m.pres and i % 3 == 0:
            # Témoins d'assemblage à fleur de la table, sans tige verticale.
            with m.repere(a=-(a + pi / div)):
                m.couronne(0, h, 5.046, 0.077, 0.013, BRONZE, LAITON, 8)
                m.couronne(0, h + 0.008, 5.046, 0.046, 0.017, PATINE, ÉMAIL, 8)


def puits_clair(m):
    """Les deux assises nues de la cour. La version à cabochons reste à Medai."""
    from random import Random

    g = Random(63251)
    n = m.echelle(58, 39, 29)
    m.couronne(0, 0.202, 0, 5.364, 0.674, "4c5844", GRÈS, m.echelle(96, 64, 40))
    miroir(m, 5.223)
    for k in range(2):
        for i in range(n):
            h = 0.347 + 0.359 * k + g.uniform(-0.002, 0.005)
            b = -0.076 if k == 0 else 0.358
            r = 5.434 + g.uniform(-0.004, 0.003)
            ton = g.choice(("969d7d", "959d79", "949f78", "8f966f", "9ea57f"))
            angle = tau * (i + 0.48 * k) / n
            delta = tau / n
            profil = [
                (5.139, b),
                (r - 0.018, b),
                (r, b + 0.014),
                (r, h - 0.016),
                (r - 0.015, h),
                (5.135, h),
                (5.116, h - 0.017),
                (5.116, b + 0.037),
            ]
            if not m.lisible:
                profil = [(5.117, b), (r, b), (r, h), (5.117, h)]
            voussoir(m, profil, angle + 0.0012, angle + delta - 0.0011, ton, GRÈS, fermer=m.lisible)
