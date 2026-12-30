"""Raccords du grès avec le terrain de la porte et la crête d’Urbus.

La pente vient du plan. Les ressauts, la végétation et les joints sont des
détails de décor, sans nouvelle piste ni déplacement de l'escalier.
"""

from math import atan2, cos, pi, sin, tau
from random import Random

from ensembles_blender import radial
from maillage import X, Y, ROC, MOUSSE, LIMBE, PETALE, GRÈS, CUIVRE, LAITON, melange, rotation
from urbus_flore import feuille


def gradin(g, o, r, x, z, rayon, hauteur, angle):
    """Un éperon taillé dans le versant, sa lèvre et son assise sous le sol."""
    u, _, v = rotation(angle)
    p = g.sol(x, z)
    n = 12 if hauteur > 4 else 8
    rg = r.uniform(0.56, 0.88)
    faille = r.uniform(0.32, 0.61)
    ocre = r.choice(["ae7957", "bb8863", "936344", "9e7956", "ae855f", "b67a46"])
    teinte = r.choice(["748634", "749041", "79904a", "939942"])
    points, versant = [], []
    for i in range(n):
        a = tau * (i + r.uniform(-0.19, 0.19)) / n
        d = (u * cos(a) + v * (rg * sin(a))) * rayon * r.uniform(0.84, 1.17)
        points.append((d, r.uniform(-0.1, 0.09) + 0.14 * cos(a), r.uniform(-0.26, 0.12)))
        versant.append(g.sol(x + d.x, z + d.z).y)
    # Passer sous le plus bas des triangles du talus qui bordent le rocher.
    # Sur la face à découvert la première couche est donc plus épaisse.
    bas = min(min(versant), p.y) - max(0.97, rayon * 0.346)
    dessous = [p + d + Y * (bas - p.y) for d, _, _ in points]
    t = r.uniform(0.78, 0.86)
    strates = [
        (faille - 0.09, 0.964, ocre, ROC),
        (faille, 0.877, melange(ocre, 0.72), ROC),
        (faille + 0.047, 0.954, "d29f6a", ROC),
        (t, 0.883, ocre, ROC),
        (t + 0.07, 0.946, "ca935d", ROC),
        (0.979, 0.819, melange(ocre, 1.16), ROC),
        (1.0, 0.776, teinte, MOUSSE),
    ]
    if hauteur < 3.6:
        strates = strates[3:]
    erosion = Random(54158 + x * 47 + z * 773)
    # Certains bancs se délitent dans le sens de la pente. Un second
    # décrochement plus bas rattache la falaise à la roche à nu.
    if hauteur > 5.3:
        strates[0:0] = [
            (-0.149, 1.046, melange(ocre, 0.81), ROC),
            (-0.074, 0.977, melange(ocre, 1.013), ROC),
            (0.023, 1.021, melange(ocre, 0.88), ROC),
            (0.057, 0.955, melange(ocre, 1.206), ROC),
        ]
    # Les grandes tables ont des assises intermédiaires et une coiffe
    # subhorizontale. Les pendages des petits blocs ne passent pas à l'échelle.
    table = hauteur > 17
    if table:
        h0 = faille * 0.53
        strates[4:4] = [
            (h0 - 0.038, 0.972, melange(ocre, 1.21), ROC),
            (h0, 0.926, melange(ocre, 0.81), ROC),
            (h0 + 0.013, 0.985, melange(ocre, 0.95), ROC),
        ]
        h1 = 0.5 * (faille + t)
        strates[-4:-4] = [
            (h1, 0.956, melange(ocre, 0.95), ROC),
            (h1 + 0.038, 0.857, melange(ocre, 0.77), ROC),
            (h1 + 0.057, 0.924, melange(ocre, 1.22), ROC),
        ]
    precedent = dessous
    fruit = erosion.uniform(0.05, 0.241) if hauteur > 2.2 else erosion.uniform(0.13, 0.41)
    devers = u * erosion.uniform(-0.234, 0.23) + v * erosion.uniform(-0.166, 0.212)
    for h, e, couleur, mat in strates:
        etage = []
        for d, pente, cassure in points:
            k = e + h * (cassure - fruit) + erosion.uniform(-0.042, 0.035)
            if table:
                k = max(k+0.033*h, 0.583)
                pente *= 0.094 + 0.207 * (1.-h)
            etage.append(
                p + d * k + devers * h * rayon + Y * hauteur * (h + pente + erosion.uniform(-0.008, 0.008))
            )
        for i in range(n):
            col = melange(couleur, 0.91 + 0.14 * sin(i * 3.8))
            contour = [precedent[i], precedent[i - 1], etage[i - 1], etage[i]]
            o.face(contour, col, mat)
            # Le fruit et les failles peuvent décaler une lèvre de plus d’un mètre.
            g.appuis.face(contour)
        precedent = etage
        if h == t + 0.07:
            levre = etage
    if hauteur > 4.2:
        g.plan.setdefault("eperons", []).append([[round(q.x, 2), round(q.z, 2)] for q in levre])
    haut = p + Y * hauteur + devers * rayon
    for i in range(n):
        a, b = precedent[i - 1], precedent[i]
        o.face([haut, b, a], melange(teinte, 0.95 + 0.11 * sin(i)), MOUSSE)
        g.appuis.face([haut, b, a])
        q = a.lerp(b, 0.5)
        if q.y < g.sol(q.x, q.z).y + 0.29:
            continue
        if hauteur >= 3.4 and (b - a).length > 1.63 and r.random() < 0.42:
            f = atan2(q.z - haut.z, q.x - haut.x)
            bord = levre[i - 1].lerp(levre[i], 0.5)
            if table:
                # Départ des tiges pris dans la lèvre, sous un tapis de mousse.
                axe = (levre[i]-levre[i-1]).normalized()
                bord -= radial(f) * .18
                for j in range(-2,3):
                    tige = bord + axe * (.293*j)
                    o.boule(tige - Y*.109, (.443,.292,.433), "778a3a", MOUSSE, 7, 4)
                g.poser("Retombee"+str(i%3),bord-Y*.107,f,(.81,erosion.uniform(.57,1.04),.67))
                continue
            if erosion.random() < 0.54:
                g.poser("Corniche" + str(i % 3), bord - Y * 0.25, f - pi / 2, (0.77, 0.85, 0.891))
                bord += radial(f) * 0.828
            g.poser("Retombee" + str(i % 3), bord - Y * 0.094, f, (0.96, erosion.uniform(0.63, 1.31), 1.04))
        elif r.random() < 0.68:
            g.poser("HerbesRive" + str(i % 3), q - Y * 0.047, i * 2.39, r.uniform(0.62, 1.43))
    if (x, z) in [
        (964, -344),
        (973, -350),
        (968, -408),
        (981, -397),
        (999, -398),
        (1012, -394),
        (1017, -385),
        (1030, -363),
        (1032, -339),
        (871, -396),
        (859, -403),
        (848, -387),
    ]:
        e = erosion.uniform(0.511, 1.063)
        espece = erosion.choice([0, 1, 2, 4, 0])
        g.poser("Bosquet" + str(espece), haut - Y * 0.27, angle, e)
        g.appuis.fut(haut - Y * 0.46, haut + Y * 1.98, 0.323 * e, 0.247 * e, "ffffff", n=5)
    elif hauteur > 4.2 and r.random() < 0.65:
        g.poser("Corniche" + str(int(x) % 3), haut - Y * 0.313, angle, (0.875, 0.95, 0.727))


def versants(g):
    o = g.lot("Talus", "Falaise")
    # Les contreforts s'abaissent vers la prairie. Préserver la vue dégagée
    # au sud, depuis la porte puis depuis chacune des quatre volées.
    for x, z, d, h, a in (
        (968, -408, 10, 14.4, 0.19),
        (964, -402, 5.1, 4.6, 0.23),
        (976, -403, 6.6, 11.1, 0.83),
        (981, -397, 8.0, 6.7, 1.18),
        (975, -392, 6.3, 2.1, 0.21),
        (981, -388, 3.8, 2.3, -0.75),
        (1001, -410, 11.1, 12.6, 1.29),
        (1006, -401, 9.3, 9.8, 1.12),
        (999, -398, 7.6, 8.1, -0.58),
        (1012, -394, 8.1, 6.1, 0.21),
        (1022, -391, 7.5, 12.2, 0.25),
        (1017, -385, 7.4, 8.4, 0.09),
        (1022, -380, 6.5, 5.9, -0.47),
        (1012, -378, 5.2, 2.25, 0.81),
        (1004, -381, 6.1, 3.57, 0.42),
        (996, -384, 3.7, 1.69, 0.81),
        (1037, -369, 10, 7.7, 1.28),
        (1030, -363, 6.44, 4.1, -0.51),
        (1022, -357, 5.4, 2.3, 0.09),
        (1025, -352, 4.07, 1.88, 1.72),
        (1032, -339, 7.9, 5.1, 1.14),
        (1024, -338, 7.0, 4.1, 1.76),
        (879, -407, 9.8, 9.4, -0.2),
        (885, -401, 5.7, 5.5, -0.7),
        (871, -396, 7.3, 7.5, -0.78),
        (876, -390, 5.5, 2.28, 1.37),
        (859, -403, 9.91, 9.55, -0.63),
        (853, -397, 6.4, 8.7, 1.96),
        (848, -387, 7.6, 6.85, -0.09),
        (855, -381, 4.7, 3.34, -0.48),
        (834, -388, 9.93, 6.3, 0.78),
        (828, -383, 8.82, 4.35, -0.33),
        (977, -413, 9.2, 21.5, 0.86),
        (979, -409, 5.17, 10.5, 0.02),
        (984, -411, 4.76, 8.34, -0.2),
        (995, -413, 6.1, 13.3, -1.3),
        (996, -407, 4.47, 6.43, 0.16),
        (990, -395, 8.6, 4.37, 0.336),
        (975, -385, 4.7, 1.67, -0.34),
        (961, -395, 3.8, 1.3, 1.22),
        (1007, -389, 9.2, 2.4, -0.2),
        (1040, -389, 8.73, 5.6, -0.66),
        (1040, -380, 9.1, 4.14, 0.67),
        (1035, -376, 6.88, 2.83, -0.41),
        (1020, -374, 5.7, 2.91, 0.24),
        (1014, -366, 5.2, 2.3, -0.6),
        (1019, -333, 4.3, 1.97, 1.12),
        (868, -405, 8.8, 12.9, -0.11),
        (864, -399, 7.44, 6.78, 1.6),
        (883, -395, 5.9, 3.31, 0.05),
        (886, -387, 4.6, 1.81, 1.04),
        (992, -398, 4.72, 4.23, -0.36),
        (983, -402, 3.78, 4.92, 0.42),
        (990, -400, 2.67, 1.32, 0.52),
        (1026, -347, 6.43, 4.06, 1.27),
        (1012, -354, 4.28, 1.46, 1.13),
        # Dent orientale. Depuis le premier pas la découpe haute cadre la
        # prairie sur la gauche. Le sentier de la vallée reste à découvert.
        (964, -344, 10.8, 29.7, -0.51),
        (973, -350, 8.8, 33.25, 0.18),
        (976, -342, 7.9, 22.65, 1.12),
        (958, -351, 6.7, 13.2, -0.68),
        (955, -343, 4.3, 5.51, 1.33),
        (965, -336, 6.1, 8.7, 0.91),
        (964, -357, 4.1, 6.08, 0.22),
    ):
        gradin(g, o, Random(231795 + x * 67 + z * 17), x, z, d, h, a)
    r = Random(739613)
    for x, z in [
        (1052, -385),
        (1056, -379),
        (1068, -383),
        (1053, -342),
        (1059, -343),
        (1068, -336),
        (1041, -358),
        (1024, -374),
        (1006, -376),
        (1005, -359),
        (985, -367),
        (1039, -393),
        (1007, -370),
        (994, -373),
        (983, -381),
        (964, -392),
        (954, -388),
        (951, -394),
        (899, -395),
        (890, -389),
        (885, -379),
        (867, -377),
        (835, -372),
        (818, -381),
    ]:
        for i in range(r.randrange(2, 5)):
            a = r.uniform(0, tau)
            q = g.sol(x + cos(a) * r.uniform(0, 6.6), z + sin(a) * r.uniform(0, 6.6), -0.18)
            e = r.uniform(0.47, 1.23) if i else r.uniform(1.37, 1.71)
            if r.random() < 0.48 and i:
                g.poser("Gres" + str(i % 3), q + Y * 0.156, a, r.uniform(0.72, 1.7))
                continue
            g.poser("Bosquet" + str(r.choice([0, 2, 2, 3, 4])), q, a, e)
            g.appuis.fut(q - Y * 0.47, q + Y * 2.12, 0.34 * e, 0.237 * e, "ffffff", n=5)
        for i in range(18):
            a = i * 2.39
            d = r.uniform(2.4, 8.8)
            q = g.sol(x + d * cos(a), z + d * sin(a), -0.032)
            if abs(q.y - g.sol(q.x + 1, q.z + 1).y) < 0.224:
                g.poser("Herbes" + str(i % 4), q, a, r.uniform(0.88, 1.66))

    # Débris accumulés au pied des cassures. Seules les petites pierres
    # y sont sans collision. Les éperons ci-dessus portent le promeneur.
    for x, z in [(966, -382), (982, -380), (1006, -351), (995, -366), (873, -378), (892, -384)]:
        for i in range(35):
            q = g.sol(x + r.uniform(-5.4, 5.4), z + r.uniform(-3.2, 3.9))
            if abs(q.y - g.sol(q.x + 1, q.z).y) < 0.081:
                g.poser("GresEclats" + str(i % 3), q, r.random() * tau, r.uniform(0.39, 1.49))


def touffes(g):
    """Rosettes et petites fleurs au pied de la roche et dans les joints de la crête."""
    for numero in range(3):
        o = g.modele("HerbesRive" + str(numero))
        r = Random(5137 + numero)
        for i in range(9):
            b = radial(2.4 * i) * r.uniform(0.01, 0.416) - Y * r.uniform(0.042, 0.089)
            haut = r.uniform(0.153, 0.372) if i else 0.427
            for j in range(9):
                u, _, v = rotation(2.39 * j + 0.32 * i)
                h = haut * (0.66 + 0.33 * sin(j + 0.419 * i))
                c = b + Y * h + u * (0.47 - h * 0.9) * r.uniform(0.39, 0.77)
                feuille(
                    o,
                    b,
                    c,
                    v * r.uniform(0.025, 0.077),
                    r.choice(["587932", "869238", "adad41", "829b50", "62822a"]),
                    LIMBE,
                )
            if numero and i % 2 == 0:
                q = b + X * r.uniform(-0.083, 0.08) + Y * haut * 1.22
                o.fut(b, q, 0.011, 0.005, "729340", LIMBE, 4)
                for k in range(5):
                    u, _, v = rotation(k * tau / 5 + i)
                    feuille(
                        o,
                        q,
                        q + u * 0.058 + Y * 0.022,
                        v * 0.025,
                        "fed075" if numero == 1 else "f4e7cd",
                        PETALE,
                    )
                o.boule(q + Y * 0.008, (0.025, 0.021, 0.025), "ed9f35", PETALE, 5, 3)


def rive(g, o, i, a, s, t, longueurs):
    """Lèvre de pierre, tapis irrégulier et lianes ancrées hors du passage."""
    r = Random(76436 + i * 11 + s)
    u, _, n = rotation(a)
    k = r.uniform(2.37, 4.35)
    centre = t - u * (1.12 * s) - Y * 0.067
    # Les ponts aboutissent sur la face interne, sans végétation dans les axes.
    if s < 0 and any(abs(centre.dot(v)) < k + 1.481 and centre.dot(d) > 0 for d, v in g.rayons):
        return
    roche = r.choice(["c38d62", "d8aa79", "c79269", "b88265", "af7650"])
    col = r.choice(["81963c", "638438", "8d9935", "7f9038"])
    e = r.uniform(0.77, 1.71)
    h = r.uniform(0.144, 0.343)
    hauteur = r.uniform(0.47, 1.36)
    dernier = None
    points = []
    for j in range(9):
        x = (j - 4) * 0.25
        d = 1 - x * x
        m = centre + n * k * x
        large = e * (0.113 + 0.887 * d) * r.uniform(0.63, 1.237)
        y = h * r.uniform(0.48, 1.09) * d
        bord = m + u * large * s
        profil = [
            m - u * s * r.uniform(0.286, 0.634) - Y * 0.224,
            m - u * s * r.uniform(0.05, 0.263) + Y * (0.047 + y),
            m + u * s * (large * 0.77) + Y * (0.038 + y),
            bord - Y * r.uniform(0.046, 0.18),
            bord - u * s * 0.143 - Y * hauteur * (d + 0.16),
            m - u * s * 0.418 - Y * hauteur * (d + 0.57),
        ]
        if dernier:
            for c in range(len(profil) - 1):
                couleur, mat = (col, MOUSSE) if c < 3 else (roche, ROC)
                o.face(
                    [dernier[c], dernier[c + 1], profil[c + 1], profil[c]],
                    melange(couleur, r.uniform(0.834, 1.097)),
                    mat,
                )
        if j in (0, 8):
            o.face(profil, roche, ROC)
        if 1 <= j <= 7 and r.random() < 0.57:
            g.poser(
                "HerbesRive" + str((i + j) % 3),
                profil[1].lerp(profil[2], r.uniform(0.17, 0.94)),
                a + j * 2.39,
                r.uniform(0.72, 1.276),
            )
        points.append(profil[2])
        dernier = profil
    for j, v in enumerate(longueurs):
        indice = j + 2
        if r.random() < 0.22:
            continue
        p = points[indice].lerp(points[indice + 1], 0.5)
        g.poser("Retombee" + str((i // 2 + j) % 3), p - Y * 0.084, a if s == 1 else a + pi, (0.72, v, 0.739))


def jonction(o, p, u, n):
    """Dalles de seuil et double filet de laiton sur le dernier mètre du pont."""
    for s in (-1, 1):
        for j in range(3):
            q = p + u * (0.854 - j * 0.826) + n * (0.65 * s)
            o.bloc(q - Y * 0.021, (0.802, 0.093, 1.269), "c39368" if j == 1 else "dbb685", GRÈS, (u, Y, n))
        q = p + u * 0.018 + n * s * 1.335
        o.bloc(q, (2.43, 0.071, 0.082), "a5714c", CUIVRE, (u, Y, n))
        for i in (-1, 1):
            o.bloc(
                p + u * 1.096 * i + n * s * 1.13 + Y * 0.028,
                (0.181, 0.035, 0.181),
                "d7ac62",
                LAITON,
                rotation(atan2(u.z, u.x) + pi / 4),
            )
    for j in (0, 1):
        o.bloc(p - u * (1.627 + j * 0.175), (0.081, 0.035, 1.65), "efc573", LAITON, (u, Y, n))
