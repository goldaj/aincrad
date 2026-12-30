"""De l'ombre d'Urbus aux premiers épis.

Le grès suit les lits de la falaise, mais ceux-ci affleurent ici par plaques.
Les pousses ont un pied commun avec la silhouette visible de loin.
"""

from math import atan2, cos, sin, tau
from random import Random

from ensembles_blender import radial
from maillage import X, Y, Z, LIMBE, PETALE, MOUSSE, ROC, TRONC, melange, rotation
from urbus_flore import couronne, feuille

# Troisième valeur = dégagement à laisser au semis de fond de la carte.
ROCHERS = [
    (-222, -8, 4),
    (-273, 17, 7),
    (-298, 57, 6),
    (-323, 48, 7),
    (-351, 60, 9),
    (-359, 85, 6),
    (-387, 109, 9),
    (-322, 106, 8),
    (-344, 9, 8),
    (-235, 81, 6),
    (-392, 51, 10),
]
ARBRES = [
    (-237, 17, 8),
    (-270, 37, 8),
    (-289, 22, 7),
    (-318, 64, 8),
    (-346, 55, 8),
    (-369, 86, 7),
    (-382, 66, 6),
    (-361, 102, 9),
    (-309, 8, 8),
    (-253, -12, 6),
    (-371, 15, 8),
    (-9, 330, 9),
    (15, 320, 8),
    (92, 345, 8),
    (-10, 390, 8),
]


def affleurement(g, o, x, z, r, largeur, haut):
    """Les retraits de chaque lit laissent paraître une lèvre de couleur claire."""
    p = g.sol(x, z)
    a = r.uniform(-1.09, 0.39)
    u, _, v = rotation(a)
    n = 11 if haut > 1.3 else 7
    epaisseur = r.uniform(0.4, 0.86)
    faces = []
    for i in range(n):
        t = tau * (i + r.uniform(-0.205, 0.205)) / n
        faces.append((u * cos(t) + v * (epaisseur * sin(t))) * r.uniform(0.748, 1.197) * largeur)
    bas = None
    gris = r.choice(["b98455", "a36746", "b08b61", "a8653c", "ce935f"])
    inclinaison = r.choice([-1, 1]) * r.uniform(0.146, 0.285)
    # Une cassure traverse les bancs. D'une plaque à l'autre, la lèvre
    # disparaît, s'effondre ou dépasse de la pierre en dessous.
    pente = [inclinaison * cos(i * tau / n) + r.uniform(-0.091, 0.077) for i in range(n)]
    creux = [r.uniform(0.64, 1.147) for _ in range(n)]
    strie = r.uniform(0.44, 0.699)
    devers = u * largeur * r.uniform(-0.23, 0.19) + v * largeur * r.uniform(-0.142, 0.1)
    couches = [
        (-0.58, 1, gris, ROC),
        (0.154, 0.926, gris, ROC),
        (0.231, 0.882, "deb37c", ROC),
        (strie - 0.084, 0.912, gris, ROC),
        (strie, 0.858, "814a31", ROC),
        (strie + 0.039, 0.925, "a26339", ROC),
        (0.821, 0.849, gris, ROC),
        (0.945, 0.714, "d3a268", ROC),
        (1.0, 0.616, "b9a966", MOUSSE),
    ]
    if haut < 1.27:
        couches = [couches[i] for i in (0, 1, 3, 7, 8)]
    for h, retrait, ton, mat in couches:
        etage = []
        for i, s in enumerate(faces):
            decal = haut * (pente[i] + r.uniform(-0.012, 0.012))
            e = retrait * (1 + (creux[i] - 1) * max(h, 0)) + r.uniform(-0.035, 0.035)
            etage.append(p + s * e + Y * (haut * h + decal) + devers * h)
        if bas:
            for i, b in enumerate(bas):
                c = bas[i - 1]
                d = etage[i - 1]
                e = etage[i]
                o.face([b, c, d, e], melange(ton, 0.904 + 0.143 * cos(i * 3.4)), mat)
                if h == strie + 0.039 and i % 3 == 1:
                    # Petits genêts sur les surplombs et éclats sous la lèvre.
                    f = e.lerp(d, 0.312)
                    for k in range(10):
                        t = radial(k * 2.39)
                        feuille(
                            o,
                            f - Y * 0.046,
                            f + t * r.uniform(0.09, 0.345) + Y * r.uniform(-0.132, 0.21),
                            t.cross(Y) * r.uniform(0.03, 0.065),
                            r.choice(["70813a", "728b34", "96a547", "b3ae46"]),
                        )
        bas = etage
    for i in range(n):
        o.face([p + Y * haut, bas[i], bas[i - 1]], melange("849239", 0.97 + 0.19 * cos(i)), MOUSSE)
        for k in range(r.randrange(2, 5) if haut > 1.3 else 1):
            t = r.random()
            q = bas[i].lerp(bas[i - 1], t)
            e = r.uniform(0.087, 0.3)
            for _ in range(8 if haut > 1.0 else 4):
                b = radial(r.random() * tau)
                feuille(
                    o,
                    q - Y * 0.061,
                    q + b * r.uniform(0.08, 0.288) + Y * e,
                    b.cross(Y) * r.uniform(0.017, 0.048),
                    r.choice(["87982e", "6c842c", "95a447", "ad962b"]),
                )
    # Coller le contact aux cassures extérieures sans multiplier les petites faces.
    fond = [p + f * 0.942 - Y * 0.47 for f in faces]
    toit = bas
    for i in range(n):
        g.appuis.face([fond[i], fond[i - 1], toit[i - 1], toit[i]])
        g.appuis.face([p + Y * haut, toit[i], toit[i - 1]])


def ombelle(g, numero):
    """Arbres aux charpentières étalées, éclats d'écorce et couronnes en étages."""
    r = Random(1700 + numero)
    o = g.modele("BosquetOmbelle" + str(numero))
    loin = g.modele("CimeOmbelle" + str(numero))
    bois = ["644333", "865237", "594337"][numero]
    teinte = ["7d9e3b", "b68c33", "4c884e"][numero]
    h = [4.37, 5.48, 5.16][numero]
    tronc = [
        -Y * 0.395,
        Y * 0.536 + X * 0.11,
        Y * 1.89 + X * 0.23 + Z * 0.16,
        Y * 2.88 + X * 0.02 + Z * 0.37,
        Y * (h * 0.707) - X * 0.33 + Z * 0.359,
        Y * h - X * 0.6 + Z * 0.18,
    ]
    o.courbe(tronc, [0.72, 0.49, 0.359, 0.295, 0.259, 0.108], bois, TRONC, 11, lisser=True)
    loin.courbe(tronc[::2] + [tronc[-1]], [0.591, 0.386, 0.261, 0.125], bois, TRONC, 6)
    for i in range(8):
        u, _, v = rotation(i * 2.39)
        racine = [
            tronc[1] - Y * 0.486 + u * r.uniform(1.13, 1.547) - Y * 0.262,
            tronc[1] + u * 0.59 - Y * 0.34,
            tronc[1] + u * 0.357,
            tronc[2] + u * 0.28,
        ]
        o.courbe(racine, [0.137, 0.278, 0.167, 0.05], melange(bois, 0.834 + 0.048 * i), TRONC, 7, lisser=True)
        for k in range(4):
            q = tronc[1] + u * 0.45 + v * (0.052 * k)
            o.courbe(
                [q - Y * 0.16, q + Y * 0.39 + X * 0.042, q + Y * 0.905 + X * 0.041 + Z * 0.095],
                [0.036, 0.023, 0.003],
                melange(bois, 1.37),
                TRONC,
                4,
            )
    for branche in range(9):
        a = branche * 2.39 + numero
        u, _, v = rotation(a)
        ancre = tronc[2 + branche % 3]
        portee = r.uniform(2.41, 4.59) * (1 if numero != 2 else 0.81)
        cible = u * portee + Y * (h + 0.447 * branche % 2) + v * 0.213
        coude = ancre.lerp(cible, 0.317) + v * r.uniform(-0.495, 0.532) + Y * 0.302
        joint = ancre.lerp(cible, 0.76) + v * 0.273 - Y * 0.319
        o.courbe([ancre, coude, joint, cible], [0.229, 0.177, 0.084, 0.05], bois, TRONC, 8, lisser=True)
        loin.courbe([ancre, joint, cible], [0.184, 0.101, 0.054], bois, TRONC, 5)
        for cote in (-1, 1):
            tete = (
                cible
                + v * cote * r.uniform(0.525, 1.341)
                + u * r.uniform(-0.881, 0.2)
                + Y * r.uniform(-0.1, 0.609)
            )
            o.courbe([joint, tete.lerp(joint, 0.6) + v * 0.204, tete], [0.066, 0.054, 0.024], bois, TRONC, 6)
            ton = melange(teinte, r.uniform(0.79, 1.28))
            w = r.uniform(1.164, 1.876)
            e = r.uniform(0.434, 0.776) * (1.43 if numero == 2 else 1.0)
            for m in (o, loin):
                couronne(m, tete, a, (w, e, w * 0.864), ton, branche, m == o)
            for k in range(14):
                b, _, c = rotation(2.39 * k + a)
                pointe = tete + b * w * r.uniform(0.577, 0.981) + Y * r.uniform(-0.03, 0.381)
                couronne(o, pointe, a + k, (0.556, 0.326, 0.537), melange(ton, 1.16 + 0.2 * cos(k)), k, False)
                for j in range(4):
                    d = b * cos(j * 1.46) + c * sin(j * 1.46)
                    q = pointe + d * 0.393
                    feuille(
                        o,
                        q,
                        q + d * 0.43 + Y * r.uniform(-0.526, 0.117),
                        d.cross(Y) * 0.131,
                        melange(ton, 0.72 + 0.17 * j),
                    )
    for k in range(4):
        p = tronc[-1] + Y * (2.0 - 0.241 * k) + radial(1.71 * k) * 1.237
        o.courbe([tronc[-2], tronc[-1], p], [0.117, 0.114, 0.037], bois, TRONC, 6)
        for m in (o, loin):
            couronne(m, p, k, (2.21, 0.95, 2.1), melange(teinte, 1.21), k, m == o)


def arbres(g):
    for i in range(3):
        ombelle(g, i)
    for i, (x, z, _) in enumerate(ARBRES):
        numero = [0, 1, 2, 0, 2, 1, 0, 2, 1, 0, 2, 2, 1, 0, 2][i]
        a = 1.727 * i
        p = g.sol(x, z)
        e = 0.922 + 0.235 * sin(4.331 * i)
        if z == 330:
            e = 1.298
        g.poser("BosquetOmbelle" + str(numero), p, a, e)
        u, _, v = rotation(a)
        g.appuis.courbe(
            [
                p - Y * 0.397,
                p + (Y * 0.616 + u * 0.098) * e,
                p + (Y * 1.968 + u * 0.224 + v * 0.176) * e,
                p + (Y * 3.0 + v * 0.35) * e,
            ],
            [e * 0.63, e * 0.486, e * 0.345, e * 0.26],
            "ffffff",
            n=8,
        )


def chaume(g, i):
    """Touffe de graminées en volume, dix à seize hampes, gaines et arêtes."""
    o = g.modele("Chaume" + str(i))
    loin = g.modele("Paille" + str(i))
    r = Random(727 + i * 5)
    vert = ["718335", "9b9134", "9a722c", "83943c"][i]
    epillet = ["f1c859", "ffdd83", "ecac47", "e0d485"][i]
    for k in range(13 + i):
        u, _, v = rotation(2.3999 * k + i * 0.821)
        p = u * (r.uniform(0.096, 0.874)) - Y * 0.068
        hauteur = r.uniform(0.727, 1.39)
        t = p + Y * hauteur * 0.462 + u * 0.049
        b = p + Y * hauteur + u * r.uniform(0.136, 0.308) + X * 0.107
        ton = melange(vert, r.uniform(0.741, 1.164))
        ble = melange(epillet, r.uniform(0.794, 1.125))
        for a, w in ((v, 0.018), (u, 0.013)):
            o.face([p - a * w, p + a * w, t + a * w, t - a * w], ton, LIMBE)
            o.face(
                [t - a * w, t + a * w, b + a * w * 0.49, b - a * w * 0.49],
                mat=LIMBE,
                tons=[ton, ton, ble, ble],
            )
        for j in (-1, 1):
            racine = p.lerp(t, 0.719 + 0.33 * j)
            crete = racine + Y * 0.316 + u * j * 0.124
            pointe = crete + u * j * r.uniform(0.158, 0.336) - Y * r.uniform(0.016, 0.203)
            o.face([racine - v * 0.023, racine + v * 0.023, crete + v * 0.042, crete - v * 0.042], ton, LIMBE)
            o.face([crete - v * 0.042, crete + v * 0.042, pointe], melange(ton, 1.46), LIMBE)
        haut = b + Y * 0.231 + u * 0.127
        if k % 4 != 3:
            d = haut - b
            for j in range(6):
                base = b + d * (j / 7.0)
                cote = v * (1 - 2 * (j % 2)) * 0.041
                pointe = base + cote + d * 0.374
                o.face(
                    [base, base + cote - u * 0.016, pointe, base + cote + u * 0.016],
                    melange(ble, 0.85 + 0.064 * j),
                    PETALE,
                )
                o.face(
                    [pointe - u * 0.008, pointe + u * 0.008, pointe + d * 0.454 + cote * 0.349], ble, PETALE
                )
        if k % 2 == 0:
            loin.face(
                [p - v * 0.209, p + v * 0.209, b + v * 0.084, b - v * 0.084],
                mat=LIMBE,
                tons=[ton, ton, ble, melange(ble, 0.752)],
            )
            loin.face([b - v * 0.045, b + v * 0.084, haut], ble, PETALE)


def lupins(g, i):
    """Épis de fleurs autour des touffes. La couleur s'éclaircit vers les boutons."""
    o = g.modele("HerbesLupin" + str(i))
    r = Random(72933 + i)
    for k in range(5):
        d, _, n = rotation(k * 2.388 + i * 0.664)
        p = d * r.uniform(0.038, 0.471) - Y * 0.073
        b = p + Y * r.uniform(0.536, 0.97) + d * 0.154
        h = b + Y * 0.392 + d * 0.083
        o.courbe([p, b, h], [0.017, 0.009, 0.006], "619047", LIMBE, 4)
        for t in range(4):
            m = p.lerp(b, 0.216 + 0.164 * t)
            q = m + d * 0.164 + Y * 0.106 + n * (0.084 * (-1) ** t)
            o.fut(m, q, 0.007, 0.006, "528a42", LIMBE, 3)
            for j in range(6):
                u = radial(j * 1.048 + t)
                feuille(
                    o,
                    q,
                    q + u * 0.123 + Y * r.uniform(0.014, 0.095),
                    u.cross(Y) * 0.031,
                    r.choice(["80a736", "619437", "497a3c"]),
                )
        for j in range(26):
            t = j / 25
            u, _, v = rotation(j * 2.399)
            depart = b.lerp(h, t)
            e = 0.074 - 0.039 * t
            q = depart + u * e + Y * 0.017
            ton = melange(("825cd1", "ec7355")[i], 0.69 + 0.87 * t)
            o.face([depart, q - v * e * 0.41, q + Y * e * 0.691, q + v * e * 0.41], ton, PETALE)
            o.face(
                [q - v * e * 0.39, q + u * 0.021, q + v * e * 0.39, q + Y * e * 0.768],
                melange(ton, 1.37),
                PETALE,
            )
            if j % 2 == 0:
                o.face([q - v * 0.017, q + u * 0.034, q + v * 0.017], "f8eaca", PETALE)


def terrain(g, x, z):
    return min(g.carte.mesure(x, z, g.carte.v), g.carte.mesure(x, z, g.carte.sud))


def libre(g, x, z):
    if (x + 5.53) ** 2 + (z - 327.55) ** 2 < 5.29 or (x - 3.86) ** 2 + (z - 326.15) ** 2 < 0.64:
        return False
    return not any((x - a) ** 2 + (z - b) ** 2 < (r * 0.536) ** 2 for a, b, r in ROCHERS)


def lisiere(g):
    r = Random(1349)
    for i in range(4):
        chaume(g, i)
    for i in range(2):
        lupins(g, i)
    # Le rythme change avec la distance à la route. Contours irréguliers et
    # taches plus hautes en retrait, sans aligner les touffes sur la grille.
    for i in range(52):
        x, z, _ = g.carte.sillons["herbes"][5 + i]
        for s in (-1, 1):
            a = 2.1 + 0.677 * r.random() + 1.13 * sin(i * 0.36)
            b = 15.0 + 9.0 * sin(0.23 * i + s * 0.942) + 4.0 * sin(0.52 * i)
            for j in range(42):
                d = a + (b - a) * r.random() ** 1.367
                x1 = x + r.uniform(-4.3, 4.3)
                z1 = z + s * d
                if x1 > -184 or not libre(g, x1, z1):
                    continue
                route = terrain(g, x1, z1)
                if route < 3.41 or route > 22:
                    continue
                champ = min(1.0, (-x1 - 181) / 98)
                vague = 0.52 + 0.23 * cos(0.372 * x1 + 0.604 * z1) + 0.26 * sin(0.14 * x1 - 0.24 * z1)
                if r.random() > 0.269 + 0.65 * champ + 0.31 * (vague - 0.53):
                    continue
                e = (0.56 + 0.58 * vague) * (0.578 + 0.519 * champ) * min(1.0, 0.317 + route * 0.13)
                q = g.sol(x1, z1)
                g.poser(
                    "Chaume"
                    + str(int(4 * (0.511 + 0.345 * sin(0.13 * x1 + 0.08 * z1) + r.uniform(-0.135, 0.135)))),
                    q,
                    r.uniform(0, tau),
                    (e * 1.14, e, e * 1.14),
                )
    for k in range(61):
        x = r.uniform(-409, -241)
        z = r.uniform(-33, 121)
        d = terrain(g, x, z)
        if d < 12:
            continue
        for j in range(19):
            u, v = x + sin(j * 2.39) * j * 0.637, z + cos(j * 2.39) * j * 0.263
            if terrain(g, u, v) < 8 or not libre(g, u, v):
                continue
            g.poser("Chaume" + str(k % 4), g.sol(u, v), r.uniform(0, tau), r.uniform(0.786, 1.296))


def accotements(g):
    # Le même tirage donne les teintes d'un bouquet sur plusieurs mètres.
    # Les cailloux des bas-côtés restent en dehors des ornières.
    for i in range(3):
        o = g.modele("GresEclats" + str(i))
        r = Random(918 + i)
        for k in range(2 + i * 3):
            b = X * r.uniform(-0.56, 0.69) + Z * r.uniform(-0.191, 0.191)
            e = r.uniform(0.031, 0.083) if k else r.uniform(0.092, 0.157)
            o.boule(
                b - Y * e * 0.134,
                (e, e * r.uniform(0.268, 0.476), e * r.uniform(0.424, 0.902)),
                r.choice(["c69b71", "cfa879", "dac69b", "9c7854"]),
                ROC,
                5,
                3,
                0.18,
            )
    r = Random(51297)
    # Même suite de tirages pour les abords existants. La suite de la
    # piste est plantée avec le calendrier sec du vallon.
    for cle in ("herbes", "croix", "ravin", "marome"):
        voie = g.carte.sillons[cle]
        if cle == "herbes":
            voie = voie[:58]
        if cle == "ravin":
            voie = voie[:24]
        if cle == "marome":
            voie = voie[:33]
        debut = 1 if cle in ("ravin", "marome") else 3
        demi = g.carte.largeurs[cle] * 0.5
        for i in range(debut, len(voie) - 1):
            x, z, _ = voie[i]
            dx, dz = voie[i + 1][0] - x, voie[i + 1][1] - z
            u, _, v = rotation(atan2(dz, dx))
            for s in (-1, 1):
                couleur = r.randrange(6)
                for k in range(21):
                    d = demi + 0.87 + 9.84 * r.random() ** 2
                    q = X * x + Z * z + u * r.uniform(-0.39, 5.25) + v * d * s
                    if terrain(g, q.x, q.z) < demi + 1.013 or not libre(g, q.x, q.z):
                        continue
                    e = r.uniform(0.521, 1.293) * min(1.0, (d - demi) * 0.649)
                    modele = "Herbes" + str(couleur if k % 4 == 0 else 6)
                    if couleur in (2, 3) and k % 5 == 0:
                        modele = "HerbesLupin" + str(int(couleur == 3))
                    g.poser(modele, g.sol(q.x, q.z), r.random() * tau, e)
                # Éclats mêlés à la terre plutôt que chapelets réguliers.
                for k in range(r.randrange(4)):
                    q = X * x + Z * z + u * r.uniform(0.0, 4.976) + v * (demi + r.uniform(-0.61, 1.358)) * s
                    g.poser(
                        "GresEclats" + str(r.randrange(3)),
                        g.sol(q.x, q.z),
                        r.random() * tau,
                        r.uniform(0.36, 1.134),
                    )
    for i in range(93):
        x, z = (
            (r.uniform(-91, 140), r.uniform(246, 429))
            if i < 62
            else (r.uniform(-391, -212), r.uniform(-19, 123))
        )
        if terrain(g, x, z) < 7.69:
            continue
        for j in range(13):
            a, b = x + sin(j * 2.39) * j * 0.903, z + cos(j * 2.39) * j * 0.367
            if terrain(g, a, b) < 3.67 or not libre(g, a, b):
                continue
            g.poser(
                "Herbes" + str(6 if j % 3 else i % 6), g.sol(a, b), r.random() * tau, r.uniform(0.79, 1.461)
            )
    for x, z in [
        (-6.72, 327.5),
        (-4.35, 328.97),
        (-5.854, 325.51),
        (4.36, 325.79),
        (-8.57, 329.0),
        (3.218, 326.42),
    ]:
        for i in range(5):
            p = g.sol(x + 0.493 * sin(2.39 * i), z + 0.473 * cos(2.39 * i))
            g.poser(
                ("HerbesLupin0", "Herbes1", "Herbes0", "Herbes6", "Herbes6")[i],
                p,
                1.334 * i,
                r.uniform(0.32, 0.709),
            )


def bosquet(x, z, graine):
    # La V1 fournit des centres de couronnes. Ouvrir des trouées à l'abord
    # des pâtures. À l'ouest, garder le pied des hautes herbes au soleil.
    onde = 0.221 * sin(0.069 * x + 0.057 * z) + 0.174 * cos(0.12 * z - 0.032 * x)
    clairiere = 0.0
    if -490 < x < -218 and -59 < z < 168:
        clairiere = 0.51 + onde
    if -131 < x < 151 and 225 < z < 486:
        clairiere = 0.397 + onde
    return (graine * 37.81) % 1 >= clairiere


def installer(g):
    r = Random(8301)
    for i, (x, z, largeur) in enumerate(ROCHERS):
        o = g.lot("Gres_ouest" + str(i // 3), "Ouest")
        haut = r.uniform(0.184, 0.528) * largeur
        affleurement(g, o, x, z, r, largeur * 0.592, haut)
        for j in range(10):
            a = i + j * 2.399
            d = r.uniform(0.37, 0.91) * largeur
            b = x + cos(a) * d
            c = z + sin(a) * d
            e = r.uniform(0.086, 0.311) * largeur
            if terrain(g, b, c) < e + 3.06:
                continue
            affleurement(g, o, b, c, r, e, r.uniform(0.327, 1.28) * e)
    arbres(g)
    lisiere(g)
    accotements(g)
