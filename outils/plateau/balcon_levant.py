"""Les deux ressauts clairs et les saillies au levant du plateau 002.

Lieux inventés de la V1. Le poste graphique « passage » de sites.cjs est
ici le repère « saillie », distinct du passage de la cuvette. Chaque assise
est dans le même lot de contacts que le terrain de son secteur.
"""

from math import cos, hypot, sin, tau
from random import Random

from maillage import LIMBE, MOUSSE, PETALE, ROC, TRONC, V, X, Y, Z, melange


# XZ local, rotation V1, ordre du poste dans sites.cjs, hauteurs des têtes
# au-dessus de leur centre au sol. Seules les hauteurs sont choisies en 3D.
LEVRE = (4900.0, 2790.0, -0.55, 30, (10.13, 7.36, 5.47, 6.23, 4.27, 7.02, 6.51, 8.52, 12.27, 15.28, 5.43))
BALCON = (5550.0, 3850.0, 1.30, 37, (13.68, 16.62, 10.07, 8.96))
_CIMES = ((LEVRE, (9, 8, 0)), (BALCON, (0, 1, 3)))


def _axe(a):
    return X * cos(a) + Z * sin(a)


def _empreintes(lieu):
    """Rejouer les 17 pans de sol() et le tirage des bouquets, sans charger le canevas."""
    x0, z0, a, poste, h = lieu
    graine = 2007 + 257 * poste

    def r(a=0.0, b=1.0):
        nonlocal graine
        graine = (1664525 * graine + 1013904223) & 0xFFFFFFFF
        return a + (b - a) * graine / 4294967296

    for j in range(len(h)):
        x, z = r(13.0, 35.0) * (1 if j % 2 else -1), r(-28.0, 31.0)
        for k in range(3):
            u, v = x - 0.9 * k, z - 0.63 * k
            rayon, azimut = (6.0 - 1.7 * k) * r(0.74, 1.0), r(-1.0, 1.0) + a
            ratio = r(0.6, 1.0)
            points = []
            for i in range(17):
                theta, amplitude = tau * i / 17, r(0.82, 1.02)
                points.append((cos(theta) * amplitude, sin(theta) * ratio * amplitude))
            # Seule la moitié à l'ombre consomme un tirage de teinte.
            # Les vingt marques de surface prennent quatre tirages chacune.
            for _ in range(sum(p + q >= -0.28 for p, q in points) + 80):
                r()
            yield (j, k, x0 + u * cos(a) - v * sin(a), z0 + u * sin(a) + v * cos(a), azimut, rayon, points)
        if j % 3 == 0:
            # Un rayon et 18 corolles (X, Z et couleur) du pinceau fl().
            for _ in range(55):
                r()


def sommets(g):
    """Trois réceptions à la lèvre, puis trois au grand balcon. Positions XYZ au sol."""
    resultat = []
    for lieu, indices in _CIMES:
        prises = {
            j: (x, g.sol(x, z).y + lieu[4][j], z) for j, k, x, z, *_ in _empreintes(lieu) if not k and j in indices
        }
        resultat.extend(prises[i] for i in indices)
    return resultat


def _piste(g, lieu):
    x, z = lieu[:2]
    ligne = [(a, b) for a, b, *_ in g.carte.routes["flanc"] if hypot(a - x, b - z) < 91.0]
    if len(ligne) < 3:
        raise ValueError("La voie du flanc ne couvre pas la parcelle.")
    return [(x, z, u - x, v - z) for (x, z), (u, v) in zip(ligne, ligne[1:]) if (x, z) != (u, v)]


def _ecart(p, voie):
    """Plus court vecteur jusqu'à la vraie polyligne, y compris au sommet d'un coude."""
    x, z = float(p.x), float(p.z)
    minimum = 1.0e12
    for a, b, u, v in voie:
        t = max(0.0, min(1.0, ((x - a) * u + (z - b) * v) / (u * u + v * v)))
        dx, dz = x - a - t * u, z - b - t * v
        if dx * dx + dz * dz < minimum:
            minimum = dx * dx + dz * dz
            ecart = V((dx, 0, dz))
    return ecart


def _joint(o, c, p, q, r, ton, mousse=False):
    """Le dessous des tables et les corniches ont la même diagonale en vol et à l'écran."""
    o.face([p, q, r], ton, MOUSSE if mousse else ROC)
    c.face([p, q, r])


def _panicule(o, p, r, taille, fleurs=False):
    """Les feuilles rabattues suivent le vent d'est sur les deux petits massifs."""
    u = _axe(2.84 + r.uniform(-0.32, 0.32))
    w = u.cross(Y)
    for k in range(8):
        v = _axe(tau * k / 8)
        d = taille * r.uniform(0.34, 0.81)
        pied = p - Y * 0.06 + v * 0.046
        milieu = p + (u * 0.18 + v * 0.28 + Y * 0.64) * d
        bout = p + (u * 0.71 + v * 0.432 + Y * 0.47) * d
        e = v.cross(Y) * (0.127 * d)
        ton = r.choice(("96a343", "567439", "779240", "b2b155"))
        o.face([pied, milieu - e, bout, milieu], ton, LIMBE)
        o.face([pied, milieu, bout, milieu + e], melange(ton, 0.783), LIMBE)
    if fleurs:
        for i in (-1, 0, 1):
            t = p + (u * 0.44 + w * (i * 0.154) + Y * (0.633 - 0.16 * i)) * taille
            o.poutre(p - Y * 0.021, t, 0.015, "68733a", TRONC)
            for k in range(5):
                v = _axe(k * tau / 5)
                e = v.cross(Y) * 0.033
                q = t + v * 0.073 + Y * 0.026
                o.face([t, q + e, q + v * 0.047 + Y * 0.039, q - e], "f5ce70" if i else "fff2cd", PETALE)


def _assises(j, secondaire, balcon):
    """Deux bancs de calcaire clair à la lèvre, puis des dalles rousses en encorbellement."""
    if secondaire:
        return [
            (0.0, 1.014, "83654e"),
            (0.176, 0.992, "946842"),
            (0.576, 0.764, "c1976b"),
            (0.673, 0.852, "926048"),
            (0.866, 0.748, "d7b17c"),
            (1.0, 0.51, "dab989"),
        ]
    lune = 0.305 + 0.087 * cos(3.21 * j)
    rupture = 0.596 + 0.046 * sin(1.47 * j)
    if balcon:
        return [
            (0.0, 1.013, "805746"),
            (0.127, 0.956, "a87958"),
            (0.167, 0.883, "835138"),
            (lune, 0.703, "c08452"),
            (lune + 0.043, 0.786, "a16548"),
            (rupture - 0.048, 0.729, "a16a4a"),
            (rupture, 0.661, "bc895d"),
            (rupture + 0.076, 0.914, "835342"),
            (0.783, 0.974, "cb9365"),
            (0.827, 0.942, "daac7b"),
            (0.849, 0.881, "9b6343"),
            (0.915, 0.901, "c77c53"),
            (0.962, 0.826, "e3a778"),
            (1.0, 0.67, "e6bb86"),
        ]
    return [
        (0.0, 1.012, "856452"),
        (0.112, 0.965, "ab804d"),
        (0.149, 0.857, "a57b58"),
        (lune, 0.899, "dec297"),
        (lune + 0.016, 0.796, "946749"),
        (lune + 0.072, 0.872, "c49972"),
        (rupture - 0.081, 0.933, "eed1a1"),
        (rupture, 0.795, "d6b47f"),
        (rupture + 0.039, 0.688, "95694d"),
        (rupture + 0.082, 0.734, "a57856"),
        (0.799, 0.891, "c29865"),
        (0.882, 0.934, "e8cca2"),
        (0.917, 0.873, "cab282"),
        (0.977, 0.808, "ecd6ae"),
        (1.0, 0.682, "f0d699"),
    ]


def _pied(lieu, j, p, vecteurs, voie, appui):
    """Ouvrir sous les saillies une bande dégagée des deux côtés de la piste.

    La projection des têtes de roche reste fidèle à la V1. Pour le tronc des
    deux ressauts sur l'axe, toutes les petites dalles gardent le côté du bloc.
    """
    distance = _ecart(p, voie)
    if distance.length > 13.0:
        return appui
    n = distance.normalized()
    if lieu == BALCON and j == 0:
        n = -X
    elif lieu == LEVRE and j in (5, 7, 9):
        n = _axe(-0.672) * (1 if j == 7 else -1)
    portee = max(-v.dot(n) for v in vecteurs)
    decal = max(0.0, 3.676 + portee * 1.155 - (distance + appui).dot(n))
    return appui + n * decal


def _rocher(g, o, plantes, voie, lieu, entree):
    j, m, x, z, a, rayon, pts = entree
    r = Random(170621 + lieu[3] * 29 + j * 71 + m * 1543)
    balcon = lieu == BALCON
    p = g.sol(x, z)
    u, w = _axe(a), _axe(a + tau / 4)
    h = lieu[4][j] * (1.0 if m == 0 else 0.19 + 0.077 * sin(4.93 * j) if m == 2 else 0.438 + 0.133 * cos(2.94 * j))
    # Les petits éclats restent lisibles au pied des grands. Sur le balcon les
    # lits sont décalés vers le bord et découverts du côté de la mer de nuages.
    if m:
        pts = pts[::2]
    cassure = r.randrange(len(pts))
    rayons = []
    for i, (lateral, prof) in enumerate(pts):
        gorge = 1.0
        if (i - cassure) % len(pts) == 0:
            gorge = 0.714 if m else 0.648
        elif (i - cassure) % len(pts) == 8 and not m:
            gorge = 0.797
        rayons.append((u * lateral + w * prof) * rayon * gorge)
    n = len(pts)
    bancs = _assises(j, m, balcon)
    decal = (-X if balcon else _axe(-0.55 + j % 2 * tau * 0.5)) * min(2.15, h * 0.124)
    talon = _axe(a + 1.4 * m) * (0.81 * m)
    entree_sol = _pied(lieu, j, p, rayons, voie, decal + talon)
    base = p + entree_sol
    fond = min(p.y, *(g.sol(base.x + v.x, base.z + v.z).y for v in rayons)) - 0.79
    q = V((base.x, fond, base.z))
    precedent = [q + v for v in rayons]
    for k in range(n):
        _joint(o, g.appuis, q, precedent[k - 1], precedent[k], "59493e")
    for idx, (s, ep, ton) in enumerate(bancs):
        # Le dessous des saillies à cheval sur le chemin est dégagé sur
        # six mètres. Plus loin de la piste, les tables basses se referment
        # plus tôt pour retrouver l'aplomb du centre de leur empreinte.
        reste = 1.0 - s
        if (entree_sol - decal - talon).length > 0.11:
            seuil = 6.82 if m else min(6.82, h * 0.77)
            reste = 1.0 - max(0.0, min(1.0, (h * s - seuil) / max(0.4, min(3.33, h - seuil))))
        translation = entree_sol * reste + talon * (1.0 - reste)
        if balcon:
            translation += X * (0.72 * sin(s * tau * 1.68) * sin(s * tau * 0.5))
        else:
            translation += w * (0.437 * sin(3.982 * j + s * tau) * sin(s * tau * 0.5))
        centre = p + translation + Y * (s * h)
        ligne = []
        for k, v in enumerate(rayons):
            # Pendage continu entre les lèvres d'une même cassure. Une dalle
            # plus dure ressort en pointe sans créer de géométrie superposée.
            inclinaison = 0.082 * v.z - 0.124 * v.x if balcon else 0.057 * v.x + 0.106 * v.z
            inclinaison += 0.197 * sin(0.56 * k + 1.48 * j)
            y = max(-0.17 * h, min(0.17 * h, inclinaison)) * sin(s * tau * 0.5)
            if s == 1.0:
                y = 0.0
            usure = 0.044 * cos(3.761 * k + 5.88 * s) + 0.06 * sin(0.944 * k + 16.9 * s + j)
            if k == cassure:
                usure += 0.098 * sin(s * 13.8)
            ligne.append(centre + v * (ep + usure) + Y * y)
        for k in range(n):
            a0, b0, c0, d0 = precedent[k], precedent[k - 1], ligne[k - 1], ligne[k]
            nerf = 0.693 if (k - cassure) % n in (0, 1) else 1.0
            nuance = melange(ton, nerf * (1.0 + 0.117 * sin(j * 1.816 + k * 5.77) + 0.035 * cos(k + 2.18 * idx)))
            herbe = idx == len(bancs) - 1 and (k + j) % 5 < 2
            if (idx + k + j) % 2:
                _joint(o, g.appuis, a0, b0, c0, nuance, herbe)
                _joint(o, g.appuis, c0, d0, a0, melange(nuance, 1.027), herbe)
            else:
                _joint(o, g.appuis, a0, b0, d0, nuance, herbe)
                _joint(o, g.appuis, b0, c0, d0, melange(nuance, 0.933), herbe)
        if not m and idx == len(bancs) - 4:
            for k in (3, 9):
                _panicule(plantes, ligne[(k + cassure) % n], r, r.uniform(0.465, 0.921))
        precedent = ligne
    for k in range(n):
        _joint(
            o,
            g.appuis,
            centre,
            ligne[k],
            ligne[k - 1],
            melange("dfbe8e", 1.0 + 0.088 * sin(j + 2.0 * k)),
            (j + k) % 7 < 3,
        )
        if m == 0 and (k - j) % 4 == 0 and (ligne[k] - centre).length > 2.212:
            _panicule(plantes, centre.lerp(ligne[k], 0.862), r, r.uniform(0.467, 1.0), k % 3 == 0)
    if not m and j % 3 == 0:
        pied = base + u * (rayon * 1.19)
        if _ecart(pied, voie).length > 4.42:
            _panicule(plantes, g.sol(pied.x, pied.z), r, 1.18, True)


def installer(g):
    """Le terrain et la végétation de campagne restent gérés par le secteur."""
    for lieu, nom in ((LEVRE, "Levre"), (BALCON, "Balcon")):
        o = g.lot("Gres" + nom, "Balcon")
        plantes = g.lot(nom + "Plantes", "Balcon")
        voie = _piste(g, lieu)
        for entree in _empreintes(lieu):
            _rocher(g, o, plantes, voie, lieu, entree)
