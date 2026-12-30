"""Depuis la prairie : courtines, accès aux trois boulevards et garde-corps du sud."""

from math import cos, sin, tau, pi

from maillage import melange, BLOC, CHAUX, GRÈS, LAITON, FER
from bati_formes import CALCAIRE, IVOIRE, ASSISE, OMBRE, FER_NOIR, OR, BRONZE, PALETTE
from bati_vannes import derive
from bati_portes import couronnement, soubassement, facade, passage


def meurtriere(m, x, y, z, w=1.0, h=2.8):
    m.bloc((x, y, z), (w, 0.98 * h, 0.16), OMBRE, FER)
    if m.pres:
        for i in (-1, 1):
            m.bloc((x + i * w * 0.541, y, z + 0.03), (0.114 * w, h + 0.115, 0.213), CALCAIRE, GRÈS)
        m.bloc((x, y - h * 0.51, z + 0.021), (w * 1.41, 0.138, 0.414), IVOIRE, GRÈS)
        m.bloc((x, y, z + 0.107), (0.082 * w, h, 0.051), FER_NOIR, FER)


def courtine(m):
    """Le dernier contrefort à l'ouest de PNE est en retrait de la route tournante."""
    retrait = m.code == "Encoche"
    surmonté = m.code == "Bastion"
    z0 = -8.0 if retrait else -14.65
    z1 = 14.65
    m.bloc((0, 10.48, (z1 + z0) * 0.5), (34.0, 27.04, z1 - z0), "e5d1b3", BLOC)
    if retrait:
        m.bloc((0, 16.7, -10.97), (34.0, 14.6, 7.36), CALCAIRE, BLOC)
    else:
        m.bloc((0, 9.0, -0.55), (7.94, 24.0, 36.0), "d6b995", BLOC)
        m.bloc((0, 20.0, -0.55), (8.44, 2.0, 36.63), IVOIRE, GRÈS)
    m.bloc((0, 24.0, 0), (34.0, 1.447, 30.39), CALCAIRE, GRÈS)
    for k in (-1, 1):
        m.bloc((0, 24.877, 14.56 * k), (34.0, 1.717, 1.36), IVOIRE, BLOC)
        for i in range(8):
            m.bloc(((i - 3.5) * 4.25, 26.451, k * 14.564), (2.419, 1.55, 1.36), "eedabc", BLOC)
        if not m.lisible:
            continue
        with m.repere(0, 0, (z1 if k == 1 else z0), pi if k == -1 else 0):
            for h, t, largeur, ton in [
                (0.74, 1.91, 0.54, ASSISE),
                (2.06, 0.22, 0.746, IVOIRE),
                (3.18, 0.138, 0.335, CALCAIRE),
                (9.111, 0.326, 0.237, ASSISE),
            ]:
                m.bloc((0, h, 0.024), (34.0, t, largeur), ton, GRÈS)
            if not retrait:
                for x in (-1, 1):
                    meurtriere(m, x * 10.367, 17.4, 0.07, 0.87, 3.8)
                    if m.pres:
                        m.arc(x * 10.367, 19.299, 0.17, 1.12, 0.279, 0.382, IVOIRE, GRÈS, 1.0, 9)
                        for j in (-1, 1):
                            m.bloc((x * 10.367 + j * 1.246, 15.58, 0.11), (0.321, 7.62, 0.45), CALCAIRE, GRÈS)
            if m.pres:
                for i in range(18):
                    x = -16.055 + i * 1.888
                    if not retrait and abs(x) < 4.0:
                        continue
                    m.bloc(
                        (x, 0.42, 0.341),
                        (1.837, 1.214, 0.238),
                        melange(ASSISE, 1.028 + 0.086 * cos(17.37 * x)),
                        BLOC,
                    )
                if retrait and k == -1:
                    for j in range(8):
                        x = (j - 3.5) * 4.25
                        m.poutre((x, 5.46, 0.027), (x, 9.52, 6.37), 0.814, ASSISE, GRÈS)
        if m.lisible:
            for i in range(12):
                x = (i - 5.5) * 2.833
                m.bloc((x, 22.189, k * 14.92), (0.96, 2.4, 0.718), ASSISE, GRÈS)
            m.bloc((0, 22.832, k * 14.882), (34.0, 0.232, 0.721), IVOIRE, GRÈS)
        if not retrait:
            with m.repere(0, 0, -0.55 + k * 18, 0 if k == 1 else pi):
                m.bloc((0, 0.932, 0.066), (8.12, 2.674, 0.456), ASSISE, BLOC)
                m.bloc((0, 3.344, 0.056), (7.395, 0.41, 0.437), CALCAIRE, GRÈS)
                m.bloc((0, 14.464, 0.038), (3.896, 8.69, 0.211), CALCAIRE, GRÈS)
                meurtriere(m, 0, 14.717, 0.187, 0.846, 3.036)
                if m.pres:
                    for x in (-3.504, 3.504):
                        for i in range(13):
                            m.bloc((x, 3.988 + i * 1.167, 0.094), (0.76, 1.13, 0.263), CALCAIRE, GRÈS)
    if surmonté:
        m.couronne(0, 28.324, 0, 10.154, 9.2, IVOIRE, BLOC)
        m.moulure(0, 32.362, 0, 11.876, 1.35, ASSISE, GRÈS)
        if m.lisible:
            for j in range(12):
                a = tau * j / 12.0
                with m.repere(10.03 * sin(a), 29.14, 10.03 * cos(a), -a):
                    meurtriere(m, 0, 0, 0, 1.071, 2.4)
        m.fleche(0, 33.0, 0, 12.436, 10.24, "ardoise", 12)


def poivriere(m, signe, ton, retrait):
    """Une tour d'appui, son encorbellement et sa flèche de tuile chaude."""
    with m.repere(signe * 43.0, 0, 0):
        n = m.echelle(40, 24, 16)
        base = 12.0 if retrait else 19.4
        recul = 8.0 if retrait else 0.0
        m.fut((0, -2.61, recul), (0, 6.1, recul), base, base * 0.977, "d8bf9f", BLOC, n, nuance=0.036)
        if retrait:
            # Deux anneaux horizontaux, avec déport des centres. Une section
            # perpendiculaire à l'axe oblique descendrait jusque sur la route.
            for i in range(n):
                a, b = tau * i / n, tau * (i + 1) / n
                p = [
                    (r * sin(t), y, d + r * cos(t))
                    for r, y, d, t in (
                        (base * 0.976, 6.0, recul, a),
                        (base * 0.976, 6.0, recul, b),
                        (17.67, 12.0, 0, b),
                        (17.67, 12.0, 0, a),
                    )
                ]
                m.face(p, melange(CALCAIRE, 1.0 + 0.032 * cos(i * 83)), BLOC)
        else:
            m.fut((0, 6.0, 0), (0, 12.0, 0), base * 0.976, 17.67, CALCAIRE, BLOC, n, nuance=0.032)
        m.fut((0, 11.9, 0), (0, 36.8, 0), 17.71, 17.524, "efdbb9", BLOC, n, nuance=0.041)
        m.couronne(0, 37.019, 0, 19.88, 3.796, IVOIRE, BLOC, n)
        m.fleche(0, 39.0, 0, 21.0, 22.7, "rouge", n)
        if m.lisible and not m.pres:
            # Trois ressauts épousent le profil des quatre troncs de cône.
            # Les liserés horizontaux restent lisibles au premier relais.
            mat, _, bord = PALETTE["rouge"]
            for t in (0.25, 0.5, 0.75):
                r = 21.0 * ((1 - t) ** 1.39 * 0.62 + (1 - t) * 0.38)
                y = 39.0 + 22.7 * t
                m.fut(
                    (0, y - 0.135, 0),
                    (0, y + 0.091, 0),
                    r + 0.195,
                    r - 0.173,
                    melange(bord, 0.674),
                    mat,
                    n,
                    cap=False,
                )
        if not m.lisible:
            # Les grands filets, les baies et les couleurs héraldiques portent
            # la reconnaissance de chaque porte depuis les routes d'approche.
            m.couronne(0, 12.0, 0, 17.972, 1.284, IVOIRE, GRÈS, n)
            m.couronne(0, 34.94, 0, 20.0, 1.05, ASSISE, GRÈS, n)
            couronnement(m, signe, ton)
            soubassement(m, signe, ton, retrait, base, recul, n)
            return
        for y, r, t, teinte in (
            (1.38, base * 0.996, 0.683, ASSISE),
            (5.934, base * 1.002, 0.59, IVOIRE),
            (12.0, 17.972, 1.284, IVOIRE),
            (14.105, 18.181, 0.621, ASSISE),
            (22.36, 17.963, 0.483, ASSISE),
            (34.94, 20.0, 1.05, ASSISE),
            (36.116, 20.093, 0.501, IVOIRE),
            (38.67, 20.188, 0.532, IVOIRE),
        ):
            m.moulure(0, y, recul if y < 7 else 0, r, t, teinte, GRÈS, n)
        couronnement(m, signe, ton)
        soubassement(m, signe, ton, retrait, base, recul, n)


def portail(m):
    """Trois entrées ouvertes. L'échelle du passage central provient des plans."""
    septentrionale = m.code == "Porte1"
    est = m.code == "Porte2"
    ton = {"Porte0": "297984", "Porte1": "a43a26", "Porte2": "513f7d"}[m.code]
    m.voute(74.0, 9.2, 17.5, 13.07, 29.3, 39.0, CALCAIRE, BLOC, pied=7.0015 if est else -2.2)
    if est:
        m.bloc((-31.0, 2.677, 11.5), (27.0, 8.649, 20.0), CALCAIRE, BLOC)
        m.bloc((31.0, 2.677, 0), (27.0, 8.649, 39.0), CALCAIRE, BLOC)
        derive(m, ton)
    m.bloc((0, 29.432, 0), (74.304, 1.25, 40.86), IVOIRE, GRÈS)
    # Large galerie supérieure, horizontale à distance même dans le voile atmosphérique.
    m.bloc((0, 32.27, 0), (60.5, 4.8, 24.8), "f6dfbd", CHAUX)
    m.toit(
        63.7,
        27.0,
        34.5,
        6.9 if septentrionale else 5.616,
        "ardoise" if septentrionale else "pots",
        8.0,
        False,
    )
    for k in (-1, 1):
        retrait = k == -1 and est
        poivriere(m, k, ton, retrait)
        m.bloc((k * 20.8, 9.1, 11.0 if retrait else 0), (5.8, 22.38, 23.0 if retrait else 46.0), IVOIRE, BLOC)
        if m.lisible:
            for h in (1.411, 4.349, 9.076, 18.62, 20.316):
                m.bloc(
                    (k * 20.8, h, 11.0 if retrait else 0),
                    (5.96, 0.475, 23.16 if retrait else 46.16)
                    if h < 2
                    else (6.286, 0.475, 23.404 if retrait else 46.356),
                    ASSISE,
                    GRÈS,
                )
        if retrait:
            m.bloc((-20.81, 13.37, -11.727), (5.791, 13.58, 22.568), IVOIRE, BLOC)
            m.bloc((-20.82, 5.7, -20.456), (5.916, 4.61, 5.286), IVOIRE, BLOC)
            if m.lisible:
                for h in (6.985, 9.076, 18.62, 20.316):
                    m.bloc((-20.81, h, -11.957), (6.282, 0.475, 22.51), ASSISE, GRÈS)
    for s in (-1, 1):
        with m.repere(0, 0, s * 19.5, 0 if s == 1 else pi):
            facade(m, ton, s == 1)
    passage(m, ton)


def seuil_du_jardin(m):
    """Les tours du seuil restent plus basses que la vigie et découvrent l'avenue."""
    from profils import tour

    for s in (-1, 1):
        with m.repere(s * 49.0, 0, 0):
            ton = "d1bf9f"
            tour(
                m,
                (0, 0, 0),
                [
                    (-2.31, 8.94),
                    (0.105, 8.94),
                    (0.712, 8.89),
                    (0.894, 8.6),
                    (2.65, 8.578),
                    (2.737, 8.307),
                    (2.89, 8.173),
                    (3.16, 8.223),
                    (3.349, 8.127),
                    (11.46, 7.838),
                    (11.63, 8.11),
                    (11.941, 8.19),
                    (12.433, 8.183),
                    (12.51, 8.379),
                    (12.994, 8.547),
                    (13.177, 8.6),
                ],
                ton,
                BLOC,
                m.echelle(80, 48, 20),
                nuance=0.074,
            )
            for y, r, h, c in [
                (0.968, 8.776, 0.282, ASSISE),
                (2.612, 8.774, 0.237, IVOIRE),
                (3.174, 8.37, 0.237, CALCAIRE),
                (11.779, 8.38, 0.447, ASSISE),
                (12.87, 8.719, 0.291, CALCAIRE),
                (13.427, 8.757, 0.442, IVOIRE),
            ]:
                m.moulure(0, y, 0, r, h, c)
            m.fleche(0, 13.7, 0, 8.83, 11.146)
            if m.lisible:
                for i in range(16):
                    with m.repere(a=tau * i / 16):
                        if i % 4 == 0:
                            m.banniere(0, 11.53, 8.365, 1.937, 5.096, "437778")
                            m.lanterne(0, 3.719, 8.063, 1.372)
                        else:
                            meurtriere(m, 0, 8.528, 8.016, 0.87, 2.447)
                        if m.pres:
                            for q in (-0.64, 0.64):
                                m.bloc((q, 11.244, 7.957), (0.371, 0.892, 0.718), ASSISE, GRÈS)
                                m.bloc((q, 11.506, 8.091), (0.48, 0.301, 0.832), IVOIRE, GRÈS)
    # La couronne reste libre au-dessus de l’avenue.


def rampe(m):
    for i in range(3):
        x = (i - 1) * 7.25 / 3
        m.bloc((x, 0.349, 0), (0.295, 1.578, 0.331), ASSISE, BLOC)
        m.bloc((x, 1.087, 0), (0.347, 0.149, 0.369), CALCAIRE, GRÈS)
        m.boule((x, 1.214, 0), (0.091, 0.133, 0.091), OR, LAITON, 8, 4)
        if m.pres:
            for k in (-1, 1):
                m.poutre((x, 0.152, 0), (x + k * 0.912, 0.951, 0), 0.052, FER_NOIR, FER)
    for y in (0.378, 0.967):
        m.bloc((0, y, 0), (7.26, 0.086, 0.117), BRONZE, LAITON)


def fortification(m):
    if m.code.startswith("Porte"):
        portail(m)
    elif m.code in ("Courtine", "Encoche", "Bastion"):
        courtine(m)
    elif m.code in ("Vigie", "Retrait", "FaussePorte", "Talus0", "Talus1", "Eperon", "Echauguette"):
        from bati_vigie import construire

        construire(m)
    elif m.code == "Vestibule":
        seuil_du_jardin(m)
    elif m.code == "Rampe":
        rampe(m)
    elif m.code in ("Exedre0", "Exedre1", "Balise", "Lanterneau", "Rose"):
        from bati_pointe import mobilier

        mobilier(m)
    else:
        return False
    return True
