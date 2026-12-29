"""Les deux chemins du couchant et une fenêtre sur la tranche du disque.

Positions et dessin du projet, 002-v1. Les sites secs sont des extrapolations.
Les chemins de visite sont en XZY, les surfaces de réception en XYZ.
"""

from functools import lru_cache
from math import cos, sin, tau
from random import Random

import numpy as np


DEPARTS = {
    "selle": ("traverse", 331),
    "arc": ("ocre", 330),
    "ocre": ("ocre", 444),
    "falaises": ("balcon", 262),
    "rebord": ("balcon", 67),
}

# Postes successifs de sites.cjs. Le poste graphique ocre est une série
# de bancs avant le col, distincte de la source des trois ocres.
ROCHES = {
    "selle": (
        -1160.0,
        4890.0,
        0.53,
        28,
        (15.8, 12.5, 11.0, 6.0, 6.7, 16.0, 9.3, 5.2, 6.4),
    ),
    "arc": (-1480.0, 6230.0, -0.52, 24, (5.8, 12.0, 9.0, 7.8, 6.0, 9.3, 8.5, 4.8)),
    "ocre": (
        -1730.0,
        6750.0,
        0.43,
        35,
        (5.2, 7.0, 8.0, 10.0, 4.2, 8.0, 3.0, 12.0, 6.0, 7.0, 5.0),
    ),
    "falaises": (
        -2680.0,
        5860.0,
        0.85,
        29,
        (7.0, 4.0, 7.0, 6.2, 4.0, 4.2, 3.8, 3.6, 4.0, 8.1, 2.9, 6.0),
    ),
}


def _voies():
    from urbus_plan import lire, local

    t = lire("itineraires.json")["troncons"]
    acces = {
        "selle": [
            [-1164.0, 4887.0, 2.23],
            [-1168.0, 4884.0, 2.24],
            [-1172.0, 4881.0, 2.25],
        ],
        "arc": [
            [-1472.0, 6237.0, 3.65],
            [-1475.0, 6235.0, 3.654],
            [-1478.0, 6232.0, 3.779],
            [-1480.0, 6230.0, 3.926],
            [-1483.0, 6226.0, 4.165],
            [-1485.0, 6222.0, 4.366],
            [-1487.0, 6217.0, 4.60],
        ],
        "ocre": [
            [-1740.0, 6740.0, 2.115],
            [-1737.5, 6742.5, 2.151],
            [-1735.0, 6745.0, 2.407],
            [-1732.5, 6747.5, 2.36],
            [-1730.0, 6750.0, 2.36],
        ],
        "falaises": [
            [-2690.0, 5866.0, 2.98],
            [-2688.0, 5865.0, 3.004],
            [-2686.0, 5864.0, 3.074],
            [-2683.0, 5862.0, 3.186],
            [-2680.0, 5860.0, 3.29],
        ],
        "rebord": [
            [-3260.0, 5135.5, 4.338],
            [-3265.0, 5139.3, 4.55],
            [-3295.0, 5162.0, 5.33],
            [-3338.0, 5203.0, 5.48],
            [-3381.0, 5214.0, 4.97],
            [-3418.0, 5246.0, 4.61],
            [-3460.0, 5270.0, 3.56],
            [-3520.0, 5294.0, 2.65],
            [-3585.0, 5317.0, 1.4],
            [-3640.0, 5342.0, 0.53],
            [-3692.0, 5370.0, -0.03],
            [-3722.0, 5378.0, -0.39],
        ],
    }
    for nom, (voie, i) in DEPARTS.items():
        _, x, z, y = t[voie]["points"][i]
        acces[nom].insert(0, [*local(x, z), y])
    return acces


def chemins():
    """Du point V1 aux vues, en franchissant la voûte sur la piste latérale."""
    acces = _voies()
    fil = np.asarray(acces["rebord"])
    points = []
    for p, q in zip(fil, fil[1:]):
        n = int(np.ceil(np.linalg.norm(q[:2] - p[:2]) / 4.0))
        points.extend(np.linspace(p, q, n, endpoint=False))
    acces["rebord"] = np.vstack((points, fil[-1])).round(5).tolist()
    return acces


def _lisse(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def relief(est, sud, terrain, pistes):
    """Appeler après les pistes de la V1. La distance ne comprend pas les accès."""
    acces = _voies()
    for nom, (x0, z0, *_) in ROCHES.items():
        i = slice(*est.searchsorted([x0 - 72, x0 + 72]))
        j = slice(*sud.searchsorted([z0 - 72, z0 + 72]))
        x, z = est[None, i] - x0, sud[j, None] - z0
        h, d = terrain[j, i], pistes[j, i]
        r = np.hypot(x, z)
        f = _lisse((d - 7.1) / 7.0)
        if nom == "falaises":
            # Bancs discontinus et secs. Pas d'eau au-dessus du promontoire.
            v = (h - 3.0) / 3.65
            b = v - np.floor(v)
            h += (
                2.93
                * (_lisse((b - 0.22) / 0.56) - b)
                * f
                * _lisse((68.0 - r) / 22.0)
                * _lisse(v - 0.32)
            )
        if nom == "arc":
            r = np.hypot(
                x - np.clip(-0.46 * d + 6.5, -7.0, 0.0),
                z - np.clip(-d + 14.0, -13.0, 0.0),
            )
            but = 3.65 + np.clip(d - 9.0, 0.0, 21.0) * 0.049
        elif nom == "selle":
            r = np.hypot(x + 10.0, z + 6.0)
            but = 2.25
        elif nom == "falaises":
            but = 3.29
        else:
            but = 2.36
        h += (but - h) * _lisse((16.0 - r) / 8.0) * f

    # L'axe rejoint le point intérieur du disque. Les deux inflexions
    # au nord du bouquet de la rive évitent les arbres de foret.csv.gz.
    i = slice(*est.searchsorted([-3750, -3200]))
    j = slice(*sud.searchsorted([5090, 5450]))
    x, z = np.meshgrid(est[i].astype(float), sud[j].astype(float))
    h, d = terrain[j, i], pistes[j, i]
    r = np.full_like(h, np.inf)
    cote = np.zeros_like(h)
    ligne = acces["rebord"]
    for (u, v, t), (a, b, w) in zip(ligne, ligne[1:]):
        dx, dz = a - u, b - v
        k = np.clip(((x - u) * dx + (z - v) * dz) / (dx * dx + dz * dz), 0.0, 1.0)
        e = np.hypot(x - u - dx * k, z - v - dz * k)
        ok = e < r
        r[ok] = e[ok]
        cote[ok] = t + (w - t) * k[ok]
    h += (cote - h) * _lisse((21.0 - r) / 12.0) * _lisse((d - 7.1) / 9.0)
    rho = np.hypot(x - 1000.0, z - 3950.0)
    h += (
        (-0.39 - h)
        * _lisse((rho - 4925.0) / 10.0)
        * _lisse((64.0 - abs(z - 5378.0)) / 18.0)
    )


def _arche(g):
    """Balayer les arêtes du grès sur le trait M −19 −5 Q −4 −1 16 −8."""
    from maillage import ROC, V, Y, rotation, melange

    o = g.lot("ArcheDuCouchant", "Confins")
    u, _, w = rotation(-0.52)
    # Les lèvres claires, les surplombs et les nervures du plafond suivent
    # la courbe. L'érosion change à chaque coupe de la voûte.
    section = (
        (1.0, 0.07, "e6ad76"),
        (0.94, 0.46, "e7b578"),
        (0.86, 0.73, "f0bb7e"),
        (0.71, 0.98, "e0a068"),
        (0.63, 0.99, "ffcf87"),
        (0.57, 0.81, "885038"),
        (0.23, 0.79, "ae6445"),
        (0.14, 0.88, "d48b57"),
        (0.09, 0.81, "9e4936"),
        (-0.28, 0.74, "b7653e"),
        (-0.42, 0.94, "ab5337"),
        (-0.49, 0.96, "e1955d"),
        (-0.54, 0.77, "683c31"),
        (-0.87, 0.64, "90513e"),
        (-1.0, 0.28, "66392e"),
        (-0.91, -0.06, "804838"),
        (-0.98, -0.49, "985342"),
        (-0.87, -0.69, "a96849"),
        (-0.68, -0.94, "c17855"),
        (-0.61, -0.95, "f3b77b"),
        (-0.47, -0.77, "9b5039"),
        (0.09, -0.84, "b3694b"),
        (0.15, -0.88, "e4965b"),
        (0.35, -0.77, "a96543"),
        (0.67, -0.96, "c17243"),
        (0.84, -0.83, "e8aa66"),
        (0.91, -0.68, "ffdda7"),
        (0.93, -0.43, "fff0bd"),
    )

    def face(a, b, c, ton):
        o.face([a, b, c], ton, ROC)
        g.appuis.face([a, b, c])

    precedent = None
    for j in range(37):
        a = j * tau / 72.0
        t = 0.5 * (1.0 - cos(a))
        x, z = -19.0 + t * (30.0 + 5.0 * t), -5.0 + t * (8.0 - 11.0 * t)
        p = V((-1480.0, 2.36 + 19.8 * sin(a), 6230.0)) + u * x + w * z
        tangente = u * (30.0 + 10.0 * t) + w * (8.0 - 22.0 * t)
        coupe = tangente.cross(Y).normalized()
        normale = coupe.cross(
            tangente * (0.5 * sin(a)) + Y * (19.8 * cos(a))
        ).normalized()
        ep = 2.83 + 3.18 * cos(a) ** 4 + 0.37 * sin(5.0 * a + 0.9)
        ligne = []
        for i, (h, v, _) in enumerate(section):
            fissure = 1.0 - 0.17 * max(0.0, cos(11 * a + 0.16 * h)) ** 8
            usure = 0.047 * cos(7 * a + i * 0.79) + 0.032 * sin(1.31 * i - j * 1.67)
            ligne.append(
                p + normale * (ep * (h + usure)) + coupe * (3.5 * v * (fissure + usure))
            )
        for i, (_, _, ton) in enumerate(section):
            if j == 0:
                face(p, ligne[i], ligne[i - 1], "734631")
            else:
                col = melange(ton, 0.97 + 0.09 * cos(0.73 * i - j * 2.17))
                face(precedent[i - 1], precedent[i], ligne[i], col)
                face(precedent[i - 1], ligne[i], ligne[i - 1], melange(col, 1.064))
                if j == 36:
                    face(p, ligne[i - 1], ligne[i], "734631")
        precedent = ligne


def sommets(g):
    """Deux paliers [X, Y, Z] à rejoindre en vol sur les témoins du relief."""
    from balcon_levant import _empreintes

    positions = []
    for nom, indice in (("selle", 0), ("falaises", 2)):
        site = ROCHES[nom]
        for j, k, x, z, *_ in _empreintes(site):
            if (j, k) == (indice, 0):
                positions.append([x, g.sol(x, z).y + site[4][j], z])
    return positions


@lru_cache(maxsize=1)
def _socles():
    """Indexer seulement les cellules touchées par les pierres et leurs attenants."""
    from balcon_levant import _empreintes

    cases = {}
    for site in ROCHES.values():
        for _, _, x, z, _, r, _ in _empreintes(site):
            i, j = int(x // 16), int(z // 16)
            for u in (-1, 0, 1):
                for v in (-1, 0, 1):
                    cases.setdefault((i + u, j + v), []).append(
                        (x, z, (1.025 * r + 0.68) ** 2)
                    )
    return cases


def sur_roche(x, z):
    """Réserver les pieds, sans écarter les houppiers qui les surplombent."""
    groupe = _socles().get((int(x // 16), int(z // 16)))
    return bool(groupe) and any((x - u) ** 2 + (z - v) ** 2 < r2 for u, v, r2 in groupe)


def _roches(g, o, nom, voie):
    from balcon_levant import _empreintes, _ecart
    from maillage import Y, rotation, melange
    from pierres_falun import _pierre

    site = ROCHES[nom]
    # Les lits plus nombreux sur la chute sèche dessinent une succession de seuils.
    grille = (
        (
            (0.0, 1.0),
            (0.16, 0.95),
            (0.20, 0.84),
            (0.38, 0.82),
            (0.44, 0.99),
            (0.51, 0.92),
            (0.58, 0.77),
            (0.76, 0.74),
            (0.81, 0.94),
            (0.93, 0.93),
            (1.0, 0.79),
        )
        if nom == "falaises"
        else (
            (0.0, 1.0),
            (0.14, 0.94),
            (0.37, 0.73),
            (0.43, 0.87),
            (0.58, 0.81),
            (0.78, 0.65),
            (0.84, 0.83),
            (0.92, 0.91),
            (1.0, 0.78),
        )
    )
    palette = {
        "arc": ("724234", "92513a", "bd7048", "d8834e", "f9b979"),
        "selle": ("714337", "a46b46", "bb8851", "daa663", "f1cd84"),
        "ocre": ("7b392d", "ac472d", "c86d38", "e78349", "faba68"),
        "falaises": ("855441", "aa7550", "cf9666", "dfa777", "f4d396"),
    }[nom]
    for j, k, x, z, a, rayon, pts in _empreintes(site):
        p = g.sol(x, z)
        u, _, w = rotation(a)
        delta = _ecart(p, voie)
        n = delta.normalized()
        # Ne tasser que la face qui mord sur la chaussée ou sur la sente.
        pied = p + n * max(0.0, 3.89 - delta.length)
        largeur = max(3.89, delta.length) - 2.99
        pans = []
        for dx, dz in pts if k == 0 else pts[::2]:
            v = (u * dx + w * dz) * rayon
            pans.append(v * min(1.0, largeur / max(0.001, -v.dot(n))))
        fond = (
            min(pied.y, *(g.sol(pied.x + v.x, pied.z + v.z).y for v in pans))
            - 0.56
            - k * 0.08
        )
        base = pied + Y * (fond - pied.y)
        sommet = pied + Y * (site[4][j] * (1.0, 0.69, 0.37)[k])
        lits = []
        for m, (s, ep) in enumerate(grille[::2] if k else grille):
            q = base.lerp(sommet, s)
            ligne = []
            for i, v in enumerate(pans):
                h = (
                    0.078
                    * min(5.0, sommet.y - fond)
                    * sin(tau * 0.5 * s)
                    * sin(0.62 * i + 1.72 * j)
                )
                ligne.append(
                    q + v * (ep - 0.087 * cos(s * 10.1 + 2.14 * i + j) ** 2) + Y * h
                )
            ton = palette[(0, 1, 2, 4, 1, 2, 3, 0, 2, 3, 4)[m]]
            lits.append((ligne, melange(ton, 0.97 + 0.11 * cos(1.7 * j + 0.57 * m))))
        _pierre(o, g.appuis, base, sommet, lits, palette[-1])


def _tranche(g):
    """Tronçon visible de la double rive, depuis le repère à 26,8 m du vide."""
    from maillage import FER, LAITON, V, Y, rotation, melange

    o = g.lot("NervuresDuCouchant", "Confins")
    centre = V((1000.0, 0.0, 3950.0))
    # Les six traits de largeur 20, 17, 13, 8, 5 et 3 sont centrés à R−9.
    # Arrêter le rebord extérieur avant R. Aucun palier au-delà du disque.
    profil = (
        (4941.0, -8.0, "344654"),
        (4959.88, -8.0, "243746"),
        (4959.88, -0.16, "344654"),
        (4959.5, 0.13, "45637a"),
        (4957.5, 0.17, "a1a99e"),
        (4955.0, 0.21, "426176"),
        (4953.5, 0.23, "9f9784"),
        (4952.5, 0.34, "ffdea4"),
        (4951.95, 0.29, "4f5b62"),
        (4950.05, 0.29, "394857"),
        (4949.5, 0.34, "4f5b62"),
        (4948.5, 0.23, "ffdea4"),
        (4947.0, 0.21, "9f9784"),
        (4944.5, 0.17, "426176"),
        (4942.5, 0.13, "a1a99e"),
        (4941.32, 0.42, "344654"),
        (4941.0, 0.38, "a0b3b0"),
    )

    def face(a, b, c, ton):
        o.face([a, b, c], ton, LAITON if ton == "ffdea4" else FER)
        g.appuis.face([a, b, c])

    precedent = None
    for j in range(73):
        a = (170.5 + j / 18.0) * tau / 380.0
        u, _, _ = rotation(a)
        ligne = [centre + u * r + Y * h for r, h, _ in profil]
        p = centre + u * 4951.0 - Y * 6.0
        for i, (_, _, ton) in enumerate(profil):
            if j:
                teinte = melange(ton, 0.91) if j % 3 == 2 and ton != "ffdea4" else ton
                face(precedent[i - 1], precedent[i], ligne[i], teinte)
                face(precedent[i - 1], ligne[i], ligne[i - 1], teinte)
            if j == 0:
                face(p, ligne[i], ligne[i - 1], "344654")
            if j == 72:
                face(p, ligne[i - 1], ligne[i], "344654")
        precedent = ligne
        if j % 3 == 1:
            # Têtes des rivets, à cheval sur le listel tourné vers la terre.
            for sens in (-1.0, 1.0):
                q = centre + u * 4941.045 + rotation(a)[2] * (sens * 0.58) + Y * 0.155
                o.fut(q, q - u * 0.097, 0.112, 0.095, "b1864b", LAITON, 8)
                o.fut(q - u * 0.097, q - u * 0.12, 0.057, 0.045, "344654", FER, 6)

    # Les consoles fortes, espacées de onze secteurs, sont hors de ce champ.
    for j in range(171, 175):
        a = j * tau / 380.0 + sin(j * 0.37) * 0.0004
        u, _, w = axes = rotation(a)
        for i in (-1, 0, 1):
            p = centre + u * 4951.0 + w * (27.0 * i + 0.7)
            o.taille_douce(
                p + Y * 0.274, (14.0, 0.39, 1.4), "253d4d", FER, axes, 0, 0.068
            )
            o.taille_douce(
                p + u * 2.5 + Y * 0.49,
                (7.0, 0.074, 0.5),
                "e1c383",
                LAITON,
                axes,
                0,
                0.028,
            )
            for x in (-6.25, -5.15, -3.76, 6.38):
                q = p + u * x + Y * 0.455
                o.fut(q, q + Y * 0.092, 0.136, 0.112, "c59755", LAITON, 8)
                o.fut(q + Y * 0.092, q + Y * 0.118, 0.068, 0.064, "5b6365", FER, 6)


def installer(g):
    from gres_ouest import _depot, _lame, _touffe

    acces = _voies()
    r = Random(247478)
    for nom, lot, depots in (
        ("arc", "EperonsDuCouchant", ((-1473.0, 6226.0), (-1485.0, 6235.0))),
        ("selle", "ReversDesTables", ((-1164.0, 4881.0), (-1151.0, 4895.0))),
        ("falaises", "ChutesSeches", ((-2681.0, 5867.0), (-2688.0, 5859.0))),
        ("ocre", "BancsDeLaPisteOcre", ((-1737.0, 6751.0), (-1729.0, 6741.0))),
    ):
        o = g.lot(lot, "Confins")
        x, z = ROCHES[nom][:2]
        voies = [g.carte.routes[DEPARTS[nom][0]], acces[nom]]
        if nom == "selle":
            voies.append(g.carte.routes["ocre"])
        voie = [
            (u, v, a - u, b - v)
            for ligne in voies
            for (u, v, _), (a, b, _) in zip(ligne, ligne[1:])
            if abs(u - x) < 85.0 and abs(v - z) < 85.0
        ]
        _roches(g, o, nom, voie)
        if nom == "falaises":
            # La roche de la coupe se débite sur les côtés du talweg sec.
            # Les sept lèvres restent hors de l'accès praticable.
            for k in range(7):
                _lame(
                    g,
                    o,
                    -2673.3 + k * 1.27,
                    5862.7 - 1.56 * k,
                    3.95 + 0.48 * cos(2.4 * k),
                    1.86,
                    0.67 + 0.24 * k,
                    1.16 + 0.14 * sin(k),
                    r,
                )
        elif nom == "arc":
            for x1, z1, a in ((-1472.0, 6221.0, -0.47), (-1492.0, 6235.0, -0.67)):
                _lame(g, o, x1, z1, 4.2, 1.84, 1.52, a, r)
                _lame(g, o, x1 + 1.09, z1 + 0.86, 2.98, 1.27, 0.73, a + 0.28, r)
        # Quelques langues d'herbe rase s'allongent au pied des témoins.
        from balcon_levant import _ecart

        vent = Random(40715 + int(-x))
        for _ in range(134):
            a = vent.random() * tau
            f = vent.uniform(6.0, 31.0)
            u, v = x + f * cos(a), z + f * sin(a)
            if _ecart(g.sol(u, v), voie).length < 2.68 or sur_roche(u, v):
                continue
            for j in range(vent.randrange(3, 13)):
                q = g.sol(
                    u + vent.uniform(-1.82, 1.82), v + vent.uniform(-0.97, 0.97), -0.052
                )
                if j % 3 == 0:
                    _touffe(o, q, vent)
                else:
                    motif = vent.choice(
                        ("GresEclats1", "GresEclats2", "HerbesFolles", "HerbesFolles")
                    )
                    g.poser(
                        motif,
                        q,
                        a + vent.uniform(-0.65, 0.65),
                        vent.uniform(0.48, 1.46),
                    )
        for p in depots:
            _depot(g, o, voie, p, r)
            _touffe(o, g.sol(p[0] + 0.6, p[1] + 1.6), r)
    _arche(g)
    _tranche(g)
