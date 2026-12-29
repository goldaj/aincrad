"""Grès de l'ouest du 002. Repères locaux XZ et cotes de marche en mètres.

Le passage de la savane aux terres nues reprend la lecture L007 de la V1.
Les aiguilles et les terrasses suivent les postes 25 et 26 de sites.cjs.
Hauteurs, dépôts et corniches sont des propositions de relief du projet.
"""

from math import cos, sin, tau
from random import Random

import numpy as np


DEPARTS = {
    "aride": ("desert", 107),
    "aiguilles": ("desert", 167),
    "corniches": ("ouest-haut", 191),
    "terrasses": ("oued", 278),
}
AIGUILLES = (
    -2340.0,
    1140.0,
    0.83,
    25,
    (16.6, 14.5, 9.2, 18.7, 12.6, 9.4, 17.4, 11.6, 10.4, 7.6, 20.1, 13.4, 15.8),
)
TERRASSES = (-3110.0, 2780.0, 0.11, 26, (4.1, 1.4, 3.8, 4.65, 6.4, 3.2, 5.2, 2.4, 1.25))


def chemins():
    """Depuis chaque station V1 jusqu'au repère, coordonnées [X, Z, Y]."""
    from urbus_plan import lire, local

    lignes = lire("itineraires.json")["troncons"]
    acces = {
        "aride": [[-2053.0, 1035.0, 4.17], [-2050.0, 1040.0, 4.18]],
        "aiguilles": [
            [-2329.0, 1149.0, 4.054],
            [-2331.0, 1147.5, 4.064],
            [-2333.0, 1146.0, 4.14],
            [-2336.0, 1143.0, 4.339],
            [-2340.0, 1140.0, 4.38],
        ],
        "corniches": [
            [-1925.0, 1800.0, 2.922],
            [-1923.0, 1805.0, 2.916],
            [-1922.0, 1807.5, 3.03],
            [-1921.0, 1810.0, 3.193],
            [-1920.5, 1812.5, 3.258],
            [-1920.0, 1815.0, 3.31],
            [-1920.0, 1820.0, 3.31],
        ],
        "terrasses": [
            [-3102.0, 2786.0, 1.738],
            [-3106.0, 2783.0, 1.742],
            [-3110.0, 2780.0, 1.77],
        ],
    }
    for nom, (voie, indice) in DEPARTS.items():
        _, x, z, y = lignes[voie]["points"][indice]
        acces[nom].insert(0, [*local(x, z), y])
    return acces


def _lisse(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def relief(est, sud, terrain, pistes):
    """Réserver les triangles des voies V1 et façonner quatre raccords locaux."""
    for x0, z0, sol, pas in (
        (-2340.0, 1140.0, 4.38, 4.2),
        (-3110.0, 2780.0, 1.77, 3.3),
        (-1920.0, 1820.0, 3.31, 3.85),
        (-2050.0, 1040.0, 4.18, 0.0),
    ):
        i = slice(*est.searchsorted([x0 - 70.0, x0 + 70.0]))
        j = slice(*sud.searchsorted([z0 - 70.0, z0 + 70.0]))
        x, z = est[None, i] - x0, sud[j, None] - z0
        h = terrain[j, i]
        d = np.hypot(x, z)
        libre = _lisse((pistes[j, i] - 7.1) / 8.0)
        force = libre * _lisse((65.0 - d) / 24.0)
        if pas:
            # Marquer les bancs dans les talus, sans marches sur le fond du vallon.
            u = (h - sol) / pas
            f = u - np.floor(u)
            h += (
                force
                * _lisse((u - 0.4) / 0.9)
                * pas
                * 0.79
                * (_lisse((f - 0.22) / 0.56) - f)
            )
        else:
            # Deux longueurs d'onde dans le dépôt balayé par le vent.
            h += (
                force
                * _lisse((d - 9.0) / 20.0)
                * (
                    0.11 * np.sin(0.41 * z - 0.12 * x)
                    + 0.17 * np.cos(0.09 * x + 0.18 * z)
                )
            )
        h += (sol - h) * _lisse((16.0 - d) / 9.0) * libre


def _voie(g, nom, acces):
    x, z = acces[nom][-1][:2]
    ligne = g.carte.routes[DEPARTS[nom][0]]
    return [
        (u, v, a - u, b - v)
        for voie in (ligne, acces[nom])
        for (u, v, _), (a, b, _) in zip(voie, voie[1:])
        if abs(u - x) < 110 and abs(v - z) < 110
    ]


def sommets(g):
    """Réceptions en vol [X, Y, Z] sur la table nord puis sur le banc de l'oued."""
    from balcon_levant import _empreintes

    resultat = []
    for lieu, indice in ((AIGUILLES, 0), (TERRASSES, 3)):
        for j, k, x, z, *_ in _empreintes(lieu):
            if (j, k) == (indice, 0):
                resultat.append([x, g.sol(x, z).y + lieu[4][j], z])
    return resultat


def _bancs(g, o, voie, lieu):
    from balcon_levant import _empreintes, _ecart
    from maillage import Y, rotation, melange
    from pierres_falun import _pierre

    haut = lieu == AIGUILLES
    for j, k, x, z, angle, rayon, pts in _empreintes(lieu):
        p = g.sol(x, z)
        u, _, w = rotation(angle)
        vecteurs = [
            (u * dx + w * dz) * rayon for dx, dz in (pts if k == 0 else pts[::2])
        ]
        ecart = _ecart(p, voie)
        n = ecart.normalized()
        # Les sommets du tournant restent sur le dessin. Déporter les pieds
        # pour dégager le passage avant de refermer l'encorbellement en hauteur.
        proche = haut and j in (1, 3, 7, 11)
        h = lieu[4][j] * ((1.0, 0.86, 0.73) if proche else (1.0, 0.69, 0.41))[k]
        decal = max(0.0, 3.42 - ecart.length + max(-v.dot(n) for v in vecteurs))
        translation = n * decal
        if not proche:
            # Du côté de l'oued, retenir le bord des petits lits côté sentier.
            translation = n * max(0.0, 3.58 - ecart.length)
            marge = max(3.58, ecart.length) - 2.79
            for v in vecteurs:
                if v.dot(n) < -marge:
                    v *= marge / -v.dot(n)
        pied = p + translation
        y = min(p.y, *(g.sol(pied.x + v.x, pied.z + v.z).y for v in vecteurs)) - 0.48
        base = pied + Y * (y - pied.y)
        sommet = (p if proche else pied) + Y * h
        r = Random(50137 + j * 71 + k * 157 + lieu[3])
        # Une couche dure coiffe les fûts annelés. Les lèvres des bancs
        # suivent des lits plus larges sur l'ancienne ravine.
        gorge = r.uniform(0.48, 0.70)
        strates = (
            (
                (0.0, 1.0, "985936"),
                (0.137, 0.79, "a75839"),
                (0.19, 0.84, "de9754"),
                (0.255, 0.67, "d88b51"),
                (0.54, gorge, "a65335"),
                (0.57, gorge + 0.09, "e6ad67"),
                (0.73, 0.54, "b56642"),
                (0.796, 0.47, "7e4634"),
                (0.826, 0.72, "8f5035"),
                (0.95, 0.76, "cc814b"),
                (1.0, 0.61, "f3c887"),
            )
            if haut
            else (
                (0.0, 1.0, "a86a41"),
                (0.32, 0.91, "bc7e4c"),
                (0.38, 0.96, "efc78e"),
                (0.55, 0.81, "975834"),
                (0.72, 0.79, "b77446"),
                (0.79, 0.97, "854632"),
                (0.91, 0.99, "cd8c51"),
                (1.0, 0.89, "ecc885"),
            )
        )
        if k:
            strates = strates[::2] + (() if len(strates) % 2 else strates[-1:])
        if proche:
            # La maille passant sous une tête ne doit pas tracer une
            # diagonale en travers du gabarit entre deux strates éloignées.
            seuil = (p.y + 6.32 - y) / (sommet.y - y)
            if all(abs(seuil - s) > 0.016 for s, _, _ in strates):
                ep = float(
                    np.interp(
                        seuil, [s for s, _, _ in strates], [e for _, e, _ in strates]
                    )
                )
                strates = sorted((*strates, (seuil, ep, "c07b49")))
        lits = []
        for s, ep, ton in strates:
            if haut and not j and not k and s == 1.0:
                ep = 0.81
            niveau = y + s * (sommet.y - y)
            retrait = (
                min(1.0, max(0.0, (niveau - p.y - 6.47) / 1.97)) if proche else 0.0
            )
            q = pied - translation * retrait + Y * (niveau - pied.y)
            ligne = []
            for i, v in enumerate(vecteurs):
                nervure = 0.061 * sin(i * 3.11 + 12.0 * s + j) ** 2
                inclinaison = (
                    min(0.078 * h, 0.55) * sin(tau * s * 0.5) * sin(1.33 * i + j)
                )
                ligne.append(q + v * (ep - nervure) + Y * inclinaison)
            lits.append((ligne, melange(ton, 0.91 + 0.14 * sin(j + 5.0 * s))))
        _pierre(o, g.appuis, base, sommet, lits, "f1c986" if haut else "e5b171")


def _lame(g, o, x, z, longueur, largeur, h, angle, r):
    """Tranche oblique de sable consolidé, avec éclat clair sur la lèvre."""
    from maillage import Y, rotation, melange, GRÈS
    from pierres_falun import _pierre

    u, _, w = rotation(angle)
    p = g.sol(x, z)
    rayons = [
        (u * (longueur * cos(a)) + w * (largeur * sin(a))) * r.uniform(0.86, 1.04)
        for a in (i * tau / 11 for i in range(11))
    ]
    y = min(p.y, *(g.sol(x + v.x, z + v.z).y for v in rayons)) - 0.21
    base = p + Y * (y - p.y)
    sommet = p + Y * h
    plis = []
    for s, ep, ton in (
        (0.0, 1.0, "9e6143"),
        (0.49, 0.88, "ba784b"),
        (0.566, 0.89, "f7d893"),
        (0.72, 0.79, "a3633e"),
        (0.89, 0.93, "d08b53"),
        (1.0, 0.78, "edc789"),
    ):
        q = base.lerp(sommet, s)
        ligne = [q + v * ep + Y * (0.25 * h * v.dot(w) * s / largeur) for v in rayons]
        plis.append((ligne, melange(ton, r.uniform(0.92, 1.08))))
    _pierre(o, g.appuis, base, sommet, plis, "e3af71", GRÈS)


def _touffe(o, p, r):
    from maillage import Y, LIMBE, rotation, melange

    # Les gaines sèches sont rabattues en éventail sur la rive sous le vent.
    u, _, w = rotation(-0.41)
    for i in range(12):
        t = r.uniform(-1.0, 1.0)
        s = r.uniform(0.18, 0.64)
        a = p + w * (0.105 * t) - Y * 0.082
        b = a + (u * 0.28 + w * (0.3 * t) + Y * 0.73) * s
        c = b + (u * 0.63 + w * (0.22 * t) + Y * r.uniform(-0.27, 0.33)) * s
        ton = r.choice(("bb893c", "dbc16b", "ebe292", "978946"))
        o.face([a, b - w * 0.017, c, b], ton, LIMBE)
        o.face([a, b, c, b + w * 0.017], melange(ton, 0.68), LIMBE)


def _depot(g, o, voie, centre, r):
    """Disques disjoints de boue fissurée. Le lit de l'oued reste sec."""
    from balcon_levant import _ecart
    from maillage import Y, GRÈS

    for j in range(-2, 3):
        for i in range(-2, 3):
            if i * i + j * j > 6:
                continue
            x, z = centre[0] + (i + 0.5 * (j % 2)) * 0.74, centre[1] + j * 0.65
            p = g.sol(x, z)
            if _ecart(p, voie).length < 2.64:
                continue
            angles = [tau * (k + 0.5) / 6 for k in range(6)]
            bords = [g.sol(x + 0.411 * cos(a), z + 0.411 * sin(a)) for a in angles]
            if any(abs(q.y - p.y) > 0.114 for q in bords):
                continue
            q = p + Y * r.uniform(0.038, 0.067)
            ton = r.choice(("dba967", "dba66d", "c88e54", "deac74", "e1b573"))
            for k, a in enumerate(bords):
                b = bords[k - 1]
                v, w = a.lerp(q, 0.061) + Y * 0.037, b.lerp(q, 0.061) + Y * 0.037
                o.face([v, w, q], ton, GRÈS)
                o.face([a - Y * 0.073, b - Y * 0.073, w, v], "986140", GRÈS)


def installer(g):
    from balcon_levant import _ecart

    acces = chemins()
    r = Random(2471689)
    for nom, lot, depots in (
        (
            "aride",
            "TerresNues",
            ((-2045.0, 1041.0), (-2040.0, 1043.0), (-2051.0, 1048.0)),
        ),
        ("aiguilles", "AiguillesDeGres", ((-2343.0, 1136.0), (-2337.0, 1134.0))),
        ("corniches", "CornichesDuRebord", ((-1915.0, 1817.0), (-1910.0, 1820.0))),
        (
            "terrasses",
            "LitsDeSable",
            ((-3108.0, 2775.0), (-3103.0, 2774.0), (-3113.0, 2784.0)),
        ),
    ):
        o = g.lot(lot, "GresOuest")
        voie = _voie(g, nom, acces)
        if nom in ("aiguilles", "terrasses"):
            _bancs(g, o, voie, AIGUILLES if nom == "aiguilles" else TERRASSES)
        if nom == "corniches":
            # Écailles étagées du rebord oriental, contre le talus montant.
            for x, z, a, h in (
                (-1937.0, 1840.0, -0.17, 1.7),
                (-1924.0, 1837.0, -0.36, 3.2),
                (-1914.0, 1832.0, -0.77, 5.3),
                (-1907.0, 1823.0, -1.06, 3.1),
                (-1903.0, 1812.0, -1.19, 2.5),
                (-1896.0, 1808.0, -0.8, 4.1),
            ):
                _lame(g, o, x, z, 8.86, 4.26, h, a, r)
                _lame(g, o, x - 2.42, z - 3.6, 5.32, 2.48, h * 0.49, a + 0.18, r)
        if nom == "aride":
            for x, z, h in (
                (-2078.0, 1025.0, 1.43),
                (-2067.0, 1019.0, 0.89),
                (-2039.0, 1054.0, 0.74),
                (-2015.0, 1031.0, 0.61),
                (-2021.0, 1033.0, 0.84),
            ):
                _lame(g, o, x, z, 5.26, 1.67, h, -0.41, r)
        for centre in depots:
            _depot(g, o, voie, centre, r)
            for i in range(5):
                x = centre[0] + r.uniform(-3.0, 3.0)
                z = centre[1] + r.choice((-1.0, 1.0)) * r.uniform(1.6, 3.3)
                p = g.sol(x, z)
                if _ecart(p, voie).length > 3.54:
                    if i % 2:
                        _touffe(o, p, r)
                    else:
                        _lame(
                            g,
                            o,
                            x,
                            z,
                            r.uniform(0.48, 1.33),
                            0.37,
                            r.uniform(0.16, 0.37),
                            -0.41,
                            r,
                        )


def bords(g):
    """Laisser respirer le désert entre les laisses du lit et les bosquets du vallon."""
    r = Random(260032)
    q = g.carte
    for cle in ("desert", "ouest-haut", "oued", "balcon"):
        for i, (x, z, _) in enumerate(g.plan["pistes"][cle]):
            if x > -1652.0 or r.random() > 0.294:
                continue
            t = r.uniform(0.0, tau)
            d = r.uniform(5.3, 42.0)
            u, v = x + d * cos(t), z + d * sin(t)
            # Garder le pied des ouvrages dégagé et le banc libre.
            if (u + 2621) ** 2 + (v - 1581) ** 2 < 33**2 or (u + 2737) ** 2 + (
                v - 2175
            ) ** 2 < 16**2:
                continue
            if abs(u + 3382) < 38.0 and abs(v - 4798) < 74.0:
                continue
            clair = r.random()
            for j in range(r.randint(5, 23)):
                px = u + r.gauss(0.0, 2.98)
                pz = v + r.gauss(0.0, 1.655)
                if q.mesure(px, pz, q.v) < 3.814:
                    continue
                nom = r.choice(("GresEclats1", "GresEclats2", "Herbes6"))
                if clair < 0.25 and r.random() < 0.72:
                    nom = r.choice(("Herbes4", "Herbes6", "HerbesFolles"))
                g.poser(
                    nom, g.sol(px, pz, -0.026), r.random() * tau, r.uniform(0.39, 0.972)
                )
