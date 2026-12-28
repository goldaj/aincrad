"""Convertir les données de l'atlas en terrain, masques et semis pour Godot.

Exécuter avec le Python du projet, en amont de Blender. Les binaires contiennent
des données numériques, sans dépendance au format des images de référence.
"""

import csv
import gzip
import json
import math
from pathlib import Path
import random
import sys
import zlib

import numpy as np
from vallons import bruit, relief as vallons, triangle, hauteur_campagne, PAS_TERROIR, DEMI_TERROIR

ROOT = Path(__file__).resolve().parents[2]
# Le lancement direct du script ne place pas les modules locaux dans le chemin de recherche.
sys.path.insert(0, str(ROOT / "outils"))
from atelier.plateau import Plateau  # noqa: E402
from atelier.voies import voies  # noqa: E402
import couvert  # noqa: E402

CARTE = ROOT / "docs/cartes/001-v2"
OUT = ROOT / "jeu/monde"
PAS = 10
DEMI = 1920
N = 2048
TAILLE = 768
ECHANTILLONS = N / TAILLE
RAYON = 300
GRAINE = 171102
BORD = TAILLE // 2


def lire(path):
    return json.loads(path.read_text(encoding="utf-8"))


def ecrire(path, data):
    path.write_text(
        json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n"
    )


def lisser(f):
    r = np.clip(f, 0, 1)
    return r * r * (3 - 2 * r)


def remplir(couche, x0, z0, x1, z1, f):
    """Peindre seulement les texels du voisinage demandé, en mètres."""
    i, j = max(0, int((x0 + BORD) * ECHANTILLONS)), max(0, int((z0 + BORD) * ECHANTILLONS))
    k, fin_z = min(N, int((x1 + BORD) * ECHANTILLONS + 1)), min(N, int((z1 + BORD) * ECHANTILLONS + 1))
    if k <= i or fin_z <= j:
        return
    x = (np.arange(i, k)[None, :] + 0.5) / ECHANTILLONS - BORD
    z = (np.arange(j, fin_z)[:, None] + 0.5) / ECHANTILLONS - BORD
    vue = couche[j:fin_z, i:k]
    np.maximum(vue, f(x, z), out=vue)


def trace(couche, points, largeur, flou=0.78):
    r = largeur * 0.5
    marge = r + flou
    for (x, z), (u, v) in zip(points, points[1:]):
        if min(x, u) > BORD + marge or min(z, v) > BORD + marge:
            continue
        dx, dz = u - x, v - z
        denom = max(1e-8, dx**2 + dz**2)

        def ruban(a, b):
            t = np.clip(((a - x) * dx + (b - z) * dz) / denom, 0, 1)
            dist = np.hypot(a - x - t * dx, b - z - t * dz)
            return lisser(0.5 + (r - dist) / flou)

        remplir(couche, min(x, u) - marge, min(z, v) - marge, max(x, u) + marge, max(z, v) + marge, ruban)


def ellipse(couche, x, z, rx, rz, force=1.0, bord=0.32):
    def tache(a, b):
        return force * lisser((1 - np.hypot((a - x) / rx, (b - z) / rz)) / bord)

    remplir(couche, x - rx, z - rz, x + rx, z + rz, tache)


def rectangle(couche, plan, marge, flou, force=1):
    x, z, w, d, angle = plan[:5]
    c, s = math.cos(angle), math.sin(angle)
    r = math.hypot(w, d) * 0.5 + abs(marge) + flou * 2

    def pave(u, v):
        i = abs((u - x) * c + (v - z) * s) - w / 2
        j = abs((v - z) * c - (u - x) * s) - d / 2
        dist = np.hypot(np.maximum(i, 0), np.maximum(j, 0)) + np.minimum(np.maximum(i, j), 0)
        return force * lisser(0.5 + (marge - dist) / flou)

    remplir(couche, x - r, z - r, x + r, z + r, pave)


def raccords(plateau, centre, profil):
    chemins = voies(plateau.plan, profil, centre)
    troncons = lire(CARTE / "donnees/itineraires.json")["troncons"]
    for numero, nom, axe, sens in [
        (5, "ouest", 1, 1),
        (6, "nord-bois", 1, -1),
        (7, "lisiere", 0, 1),
        (1, "pommiers", 1, -1),
    ]:
        sortie = chemins[numero]["points"]
        limite = sortie[-1][axe] * sens
        t = troncons[nom]
        suite = [[x - centre.x, z - centre.y] for _, x, z, _ in t["points"]]
        if math.hypot(*suite[0]) > math.hypot(*suite[-1]):
            suite.reverse()
        pts = [p for p in suite if p[axe] * sens > limite and max(map(abs, p)) < BORD + 6]
        if not pts or math.dist(sortie[-1], pts[0]) > 9:
            raise ValueError(f"Vérifier le raccord {nom} avec l’atlas")
        chemins.append(dict(points=[sortie[-1], *pts], largeur=t["largeur_m"], piste=nom))
    return chemins


def routes(chemins, profil):
    routes, pavage, ombre, cultures = np.zeros((4, N, N), dtype=np.float32)
    segments = []
    for q in chemins:
        pts = q["points"]
        trace(routes, pts, q["largeur"] * 1.16)
        segments.extend(zip(pts, pts[1:]))

    # Les bords de la place, accès aux portes et ombres de contact restent
    # des choix d'aménagement. Les axes et les emprises viennent de la carte.
    for x, z, rx, rz in [(-3, 0, 15, 11), (-8, 6.5, 8.5, 7.5), (-13, -7, 6, 9)]:
        ellipse(routes, x, z, rx, rz, bord=0.16)
        ellipse(pavage, x, z, rx + 0.2, rz + 0.2, bord=0.19)
    for i, path in enumerate(chemins[:5]):
        trace(pavage, path["points"], path["largeur"] * 1.24, 1.1)
    lignes = (np.arange(N) + 0.5) / ECHANTILLONS - BORD
    pavage *= lisser((53 - np.hypot(lignes[None, :], lignes[:, None] * 1.23)) / 13)

    for b in profil["batis"]:
        x, z, w, d, a = b["plan"]
        distance = d / 2 * b["facade"]
        u, v = x - math.sin(a) * distance, z + math.cos(a) * distance
        projections = []
        for (x1, z1), (x2, z2) in segments:
            dx, dz = x2 - x1, z2 - z1
            q = ((u - x1) * dx + (v - z1) * dz) / max(1e-8, dx * dx + dz * dz)
            t = min(1, max(0, q))
            projections.append((x1 + dx * t, z1 + dz * t))
        cible = min(projections, key=lambda p: math.dist((u, v), p))
        trace(routes, [(x, z), (u, v), cible], 2.45)
        rectangle(routes, b["plan"], 0.55, 1.2)
        rectangle(pavage, b["plan"], 0.17, 1.5, 0.76)
        rectangle(ombre, b["plan"], -0.43, 2.1, 0.95)

        # Pavés des seuils les plus fréquentés puis usure du sol devant chaque étal.
        for dx, dz, largeur, epaisseur, mineral in {
            "objets": [(-4.11, 2.01, 5.57, 4.12, 0.91), (3.75, 1.11, 2.1, 1.4, 0.51)],
            "restaurant": [(0.0, 1.24, 18.75, 4.35, 0.93)],
            "armes": [(0.0, 1.33, 10.22, 3.54, 0.76)],
            "auberge": [(0.0, 1.6, 15.77, 3.93, 0.89)],
            "etable": [(-1.0, 1.65, 14.61, 3.4, 0.0)],
        }.get(b["type"], []):
            lx = x + dx * math.cos(a) - (distance + (dz - 0.68) * b["facade"]) * math.sin(a)
            lz = z + dx * math.sin(a) + (distance + (dz - 0.68) * b["facade"]) * math.cos(a)
            seuil = (lx, lz, largeur, epaisseur, a)
            rectangle(routes, seuil, 0.276, 1.29)
            if mineral:
                rectangle(pavage, seuil, 0.006, 1.253, mineral)
            if abs(dx) > 3:
                rectangle(ombre, seuil, -0.79, 1.38, 0.47)
        # Pour les cours, mesurer depuis le véritable nu du mur, façade puis arrière.
        # (sens, centre local, avance, largeur, profondeur, part de pavés, occlusion)
        cours = {
            "restaurant": [
                (-1, 5.74, 1.56, 5.91, 3.54, 0.41, 0.42),
                (-1, -3.96, 1.177, 8.48, 2.38, 0.58, 0.32),
            ],
            "armes-h": [(-1, 1.223, 1.81, 6.237, 4.189, 0.246, 0.517)],
            "auberge-h": [(-1, 1.883, 1.31, 13.69, 3.36, 0.588, 0.44)],
            "objets-h": [(-1, -0.974, 1.37, 9.733, 3.13, 0.584, 0.327)],
            "logement": [
                (1, 0.0, 1.263, 4.456, 2.621, 0.862, 0.459),
                (-1, -3.725, 1.122, 5.27, 2.02, 0.52, 0.33),
                (-1, 3.47, 2.313, 7.23, 1.488, 0.018, 0.063),
            ],
            "maison-ouest": [
                (1, 0.0, 0.944, 3.774, 2.167, 0.72, 0.359),
                (-1, 3.184, 0.896, 4.219, 2.302, 0.086, 0.438),
                (-1, -4.41, 0.671, 2.397, 1.923, 0.15, 0.374),
            ],
            "maison-verger": [
                (1, 0.011, 1.36, 4.467, 2.823, 0.781, 0.433),
                (1, 4.044, 0.951, 3.147, 2.167, 0.108, 0.174),
            ],
            "maison-sud": [
                (1, 0, 1.02, 8.82, 2.141, 0.694, 0.343),
                (-1, -4.46, 1.699, 7.421, 4.266, 0.072, 0.428),
                (-1, 4.873, 1.022, 7.146, 2.882, 0.277, 0.211),
            ],
            "maison-est": [
                (1, 4.13, 0.79, 6.731, 2.13, 0.568, 0.272),
                (-1, -1.03, 2.488, 6.944, 1.357, 0.118, 0.098),
            ],
        }
        for sens, dx, avance, largeur, prof, mineral, force in cours.get(b["id"], []):
            dz = (d / 2 - b.get("retrait", 0.68) + avance) * b["facade"] * sens
            lx = x + dx * math.cos(a) - dz * math.sin(a)
            lz = z + dx * math.sin(a) + dz * math.cos(a)
            marque = (lx, lz, largeur, prof, a)
            rectangle(routes, marque, 0.088, 1.48, 0.63 if force < 0.12 else 1.0)
            rectangle(pavage, marque, -0.3, 1.54, mineral)
            rectangle(ombre, marque, -0.549, 1.375, force)
    for f in profil["parcelles"]:
        rectangle(cultures, f, 0, 0.75, 0.99 if f[-1] else 0.53)
    for x, z, _, _, _ in profil["parvis"]:
        ellipse(ombre, x, z, 2.2, 2.2, 0.846, 0.51)
    for allee in profil["jardin"]["allees"]:
        trace(routes, allee, 1.457, 1.041)
        trace(pavage, allee, 0.618, 1.539)
    x, z = profil["jardin"]["sphere"]
    ellipse(routes, x, z, 2.489, 2.482, bord=0.32)
    ellipse(pavage, x, z, 1.872, 1.89, bord=0.336)
    ellipse(ombre, x, z, 0.758, 0.733, 0.921, 0.41)
    x, z, demi, prof = profil["jardin"]["treille"]
    for s in (-1, 1):
        ellipse(ombre, x + s * demi, z, 0.91, prof * 0.7, 0.819, 0.631)
    x, z, r = profil["eau"]
    ellipse(ombre, x, z, r + 0.9, r + 0.9, 0.93, 0.49)
    for x, z in profil["meules"]:
        ellipse(ombre, x, z, 1.78, 1.78, 0.77, 0.48)
    return routes, pavage, ombre, cultures


def relief(plateau, centre):
    # Même interpolation que la carte. Seuls des coins hors champ à plus de
    # 2 km peuvent tomber en dehors du disque du plateau.
    alt = plateau.relief.altitude
    coords = range(-DEMI, DEMI + 1, PAS)
    sol = np.array([[alt(centre.x + x, centre.y + z) or 0 for x in coords] for z in coords], dtype="<f4")
    # Microrelief proposé pour la scène, sans modifier la carte source. Le noyau bâti,
    # les chaînages de la porte et les deux enclos restent sur leur nivellement.
    x = np.asarray(coords, dtype=float)[None, :]
    z = x.T
    r = np.hypot(x, z)
    bourg = lisser((np.maximum(abs(x) - 61, abs(z) - 52) - 10) / 40)
    enclos = lisser(
        np.hypot(np.maximum(abs(z) - 52, 0), np.maximum(0, 52 - x) + np.maximum(0, x - 125)) / 24
    )
    intensite = np.minimum(bourg, enclos)

    def butte(x0, z0, rx, rz):
        return np.exp(-(((x - x0) / rx) ** 2) - ((z - z0) / rz) ** 2)

    sentier = (
        np.sin(0.105 * x - 0.061 * z + 0.39)
        + 0.418 * np.cos(0.249 * z + 0.122 * x)
        + 0.237 * np.sin(0.276 * x - 0.121 * z)
    )
    val = (
        6.34 * butte(-123, -19, 76, 45)
        + 4.22 * butte(24, -109, 77, 32)
        + 7.82 * butte(87, 158, 105, 66)
        + 5.48 * butte(-95, 109, 53, 71)
        - 1.08 * butte(2, 106, 38, 33)
        + 8.92 * butte(156, -65, 39, 66)
    )
    cote = lisser((r - 125.0) / 163.0)
    proche = vallons(x, z, 82.0)
    loin = vallons(x, z, 317.0)
    relief = (
        (val + 0.673 * sentier) * intensite
        + cote * (20.36 * proche - 4.757)
        + lisser((r - 387.0) / 744.0) * (113.351 * loin**1.621 - 4.9)
    )
    return (sol + relief).astype("<f4")


def terroir(grille, couches, traces, chemins, profil):
    """Modeler les chemins et les talus du hameau, sans toucher aux ancrages de la carte."""
    pas = PAS_TERROIR
    demi = DEMI_TERROIR
    n = round(2 * demi / pas) + 1
    x = np.arange(n, dtype=float)[None, :] * pas - demi
    z = x.T
    socle = triangle(grille, PAS, x, z)
    # Largeur d'emprise de chaque voie, projections sur sa polyligne réelle.
    # Les accotements sont modelés indépendamment à droite et à gauche.
    bermes = np.zeros_like(socle)
    pourtour = np.zeros_like(socle)
    for num, voie in enumerate(chemins):
        demie = voie["largeur"] * 0.58
        marge = demie + 4.0
        for (u, v), (a, b) in zip(voie["points"], voie["points"][1:]):
            i = max(0, int((min(u, a) - marge + demi) / pas))
            j = max(0, int((min(v, b) - marge + demi) / pas))
            k = min(n, 1 + int((max(u, a) + marge + demi) / pas))
            f = min(n, 1 + int((max(v, b) + marge + demi) / pas))
            if k <= i or f <= j:
                continue
            xx = x[:, i:k]
            zz = z[j:f, :]
            dx, dz = a - u, b - v
            t = np.clip(((xx - u) * dx + (zz - v) * dz) / max(0.001, dx * dx + dz * dz), 0, 1)
            d = np.hypot(xx - u - t * dx, zz - v - t * dz) - demie
            irr = bruit(xx, zz, 2.4, num + 46)
            epaulement = 0.74 + bruit(xx, zz, 5.6, num + 18) * 0.87
            talus = np.exp(-(((d - 0.41 - irr * 0.785) / epaulement) ** 2))
            fosse = np.exp(-(((d - 0.13) / 0.72) ** 2))
            cible = bermes[j:f, i:k]
            np.maximum(cible, talus * (0.39 + 0.74 * irr), out=cible)
            bord = pourtour[j:f, i:k]
            np.maximum(bord, fosse, out=bord)
    texel = (x + TAILLE * 0.5) * N / TAILLE - 0.5
    i = np.floor(texel).astype(int)
    a = texel - i

    def echantillon(table):
        p = table[i.T, i] * (1 - a) + table[i.T, i + 1] * a
        q = table[i.T + 1, i] * (1 - a) + table[i.T + 1, i + 1] * a
        return p * (1 - a.T) + q * a.T

    route, pierre, _, culture = couches
    route = echantillon(route)
    pierre = echantillon(pierre)
    culture = echantillon(culture)
    texel = (x + TAILLE * 0.25) * N * 2 / TAILLE - 0.5
    i = np.floor(texel).astype(int)
    a = texel - i
    orniere = echantillon(traces[:, :, 1])
    mediane = echantillon(traces[:, :, 0])
    # Protéger la place, les terrasses et le voisinage des fondations.
    libre = lisser((np.hypot(0.98 * x, 1.08 * z) - 29.0) / 14.0)
    for plan in profil["batis"]:
        u, v, w, d, angle = plan["plan"]
        xx = (x - u) * math.cos(angle) + (z - v) * math.sin(angle)
        zz = (z - v) * math.cos(angle) - (x - u) * math.sin(angle)
        libre *= lisser((np.maximum(abs(xx) - w * 0.5, abs(zz) - d * 0.5) - 3.5) / 4.3)
    libre *= lisser((demi - 1.0 - np.maximum(abs(x), abs(z))) / 12.0)
    libre *= 1.0 - lisser((pierre - 0.024) / 0.27)
    # Les meules, la grange et les deux colonnes conservent leurs socles.
    for u, v, r in [(-19, -55, 4.0), (55, -9, 12.0), *[(u, v, 2.45) for u, v in profil["meules"]]]:
        libre *= lisser((np.hypot(x - u, z - v) - r) / 2.3)
    tache = bruit(x, z, 8.73, 28)
    terre = bruit(x, z, 1.428, 6) - 0.5
    sable = bruit(x, z, 0.698, 9) - 0.5
    ride = bruit(x, z, 3.8, 5) - 0.5
    friche = bruit(x, z, 14.61, 18) - 0.5
    raie = (x * 0.99755 + z * 0.06994) * 5.984 - 1.78
    rang = (
        (0.047 * np.cos(raie) + 0.037 * terre)
        * lisser((culture - 0.06) / 0.32)
        * (1.0 - lisser((culture - 0.639) / 0.21))
    )
    plantation = lisser((culture - 0.053) / 0.39)
    sol = (0.081 * terre + 0.041 * sable + 0.153 * ride + 0.427 * friche) * (0.337 + 1.316 * tache)
    sol += bermes * (0.094 + 0.352 * tache) - 0.064 * pourtour
    sol = sol * (1 - plantation) + plantation * (0.035 * ride + 0.029 * terre + rang)
    bande = 0.026 * terre + 0.016 * sable + 0.035 * ride
    bande += mediane * (0.029 + 0.021 * friche) - orniere * (0.039 + 0.054 * tache)
    sol = sol * (1.0 - route) + bande * route
    fin = (socle + sol * libre).astype("<f4")
    assert np.isfinite(fin).all() and np.max(np.abs(fin - socle)) < 1.125
    for ligne in (0, -1):
        assert np.allclose(fin[ligne], socle[ligne], rtol=0, atol=0.00001)
        assert np.allclose(fin[:, ligne], socle[:, ligne], rtol=0, atol=0.00001)
    return fin


def hauteur(sol, x, z):
    if isinstance(sol, tuple):
        return hauteur_campagne(sol[0], PAS, sol[1], x, z)
    return triangle(sol, PAS, x, z)


def index(x):
    return np.asarray((x + BORD) * ECHANTILLONS, dtype=int).clip(0, N - 1)


def repeupler(arbres, sol, couches, obstacles):
    """Relier le bois occidental aux chemins forestiers. Position de décor du jeu.

    Les ancrages de l'atlas ont déjà été posés. Les profils décrivent des noyaux
    de croissance, et non une frontière ou une densité cartographique connue.
    """
    route, _, occlusion, cultures = couches
    alea = random.Random(GRAINE + 625)
    cases = {}

    def ranger(x, z, rayon):
        cases.setdefault((math.floor(x / 8), math.floor(z / 8)), []).append((x, z, rayon))

    for x, z, rayon, *_ in arbres:
        if max(abs(x), abs(z)) < RAYON:
            ranger(x, z, rayon)

    for x, z, taille, *_ in obstacles:
        ranger(x, z, taille * 1.28)

    def libre(x, z, rayon):
        # Un mélange d'arbres isolés et de bouquets qui se touchent par les cimes.
        i, j = index(x), index(z)
        if cultures[j, i] > 0.01 or route[j - 5 : j + 6, i - 5 : i + 6].max() > 0.012:
            return False
        for a in range(math.floor(x / 8) - 2, math.floor(x / 8) + 3):
            for b in range(math.floor(z / 8) - 2, math.floor(z / 8) + 3):
                for u, v, r in cases.get((a, b), ()):
                    if (u - x) ** 2 + (v - z) ** 2 < (0.418 + (r + rayon) * 0.566) ** 2:
                        return False
        return True

    # À l'ouest, garder une petite trouée au-delà des premiers troncs.
    # Au nord, le verger garde toute son emprise. Le chemin de l'est ne se
    # referme qu'après les pâturages, sur l'approche du bois.
    sujets = []
    for x0, z0, a, b, cap, n in [
        (-99, -13, 30, 55, 0.176, 142),
        (-110, 31, 51, 24, 0.419, 86),
        (-151, 2, 45, 28, -0.637, 107),
        (-165, -49, 39, 68, -0.452, 172),
        (-123, -65, 53, 38, 0.32, 141),
        (-88, -81, 33, 54, -0.28, 99),
        (-141, -113, 49, 36, -0.78, 93),
        (-84, -123, 61, 27, -0.12, 118),
        (-32, -132, 47, 21, 0.03, 105),
        (21, -136, 49, 22, 0.294, 69),
        (74, -114, 28, 38, 0.09, 42),
        (154, -39, 34, 24, -0.575, 61),
        (182, -55, 33, 27, -0.32, 58),
        (153, 1, 21, 33, -0.81, 51),
        (182, -17, 26, 29, -0.17, 64),
        (211, -40, 35, 29, 0.15, 69),
        (204, -77, 42, 23, 0.017, 36),
    ]:
        for _ in range(n):
            angle = alea.uniform(0.0, math.tau)
            d = alea.random() ** 0.59
            u, v = d * a * math.cos(angle), d * b * math.sin(angle)
            x = x0 + u * math.cos(cap) - v * math.sin(cap)
            z = z0 + u * math.sin(cap) + v * math.cos(cap)
            if -63 < x < 124 and z > -112 or x > -77 and z > 30:
                continue
            if ((x + 121) / 20) ** 2 + ((z + 14) / 11) ** 2 < 1:
                continue
            relief = math.sin(0.074 * x + 0.12 * z) + 0.61 * math.cos(0.23 * x - 0.066 * z)
            if relief + 0.5 * alea.random() < -1.02:
                continue
            r = alea.uniform(4.047, 7.143) + 0.421 * relief
            sujets.append((round(x, 2), round(z, 2), r, alea.randrange(256)))

    def planter(x, z, r, no):
        if not libre(x, z, r):
            return False
        arbres.append([x, z, round(r, 3), no, 0, round(float(hauteur(sol, x, z)), 3)])
        ranger(x, z, r)
        return True

    # Les jeunes sujets ont une ramure plus basse et un tronc très fin.
    alea.shuffle(sujets)
    adultes = [(x, z, r) for x, z, r, no in sujets if planter(x, z, r, no)]
    rejetons = 0
    for x, z, r in adultes:
        if alea.random() > 0.43:
            continue
        angle = alea.random() * math.tau
        for k in range(alea.randint(1, 4)):
            d = r * alea.uniform(1.02, 1.43)
            t = angle + alea.uniform(-0.793, 0.753)
            u, v = round(x + d * math.cos(t), 2), round(z + d * math.sin(t), 2)
            if (-61 < u < 120 and v > -108) or (-74 < u < 113 and v > 33):
                continue
            if planter(u, v, alea.uniform(0.836, 2.38), 256 + alea.randrange(256)):
                rejetons += 1
    # Ce couvert plus dense intervient après le placement des pierres et des
    # fleurs. Une nouvelle rangée d'arbres ne déplace aucun ancien talus.
    for x, z, rayon, _, pomme, _ in arbres:
        if max(abs(x), abs(z)) >= BORD + 12 or pomme or (-55 < x < 100 and -109 < z < 79):
            continue
        poids = 0.658 + 0.078 * math.sin(x * 0.124 + z * 0.326)
        ellipse(occlusion, x - 0.2, z, rayon * 1.17, rayon, poids, 0.81)
        ellipse(occlusion, x, z, rayon * 0.34, rayon * 0.34, 0.94, 0.94)
    return {"adultes": len(adultes), "jeunes": rejetons}


def separer_troncs(arbres, sol, couches):
    """Traduire les points serrés du plan en pieds distincts dans le volume de marche."""
    route, _, _, cultures = couches
    cases = {}
    decalages = []
    for i, (x, z, r, *_) in enumerate(arbres):
        if math.hypot(x, z) > couvert.RAYON_SOLIDE + 5:
            continue
        cases.setdefault((math.floor(x / 8), math.floor(z / 8)), []).append(i)
    for (a, b), indices in cases.items():
        voisins = [
            j for u in range(a - 1, a + 2) for v in range(b - 1, b + 2) for j in cases.get((u, v), ())
        ]
        for i in indices:
            for j in voisins:
                if i <= j:
                    continue
                x, z, r, *_ = arbres[i]
                u, v, s, *_ = arbres[j]
                d = math.hypot(x - u, z - v)
                if d >= 0.102 * (r + s):
                    continue
                # Garder le centre de la paire, les deux houppiers et leur
                # variété. Le passage entre les troncs reste utilisable.
                angle = math.atan2(z - v, x - u)
                ecart = 0.5 * (0.112 * (r + s) + 1.073 - d)
                dx, dz = ecart * math.cos(angle), ecart * math.sin(angle)
                for k, signe in ((i, 1), (j, -1)):
                    arbre = arbres[k]
                    avant = arbre[:2]
                    p, q = round(avant[0] + signe * dx, 2), round(avant[1] + signe * dz, 2)
                    if route[index(q), index(p)] > 0.01 or cultures[index(q), index(p)] > 0.01 or arbre[4]:
                        raise ValueError(f"Vérifier le pied de l’arbre {k} contre la voie ou le verger")
                    arbre[:2] = p, q
                    arbre[5] = round(float(hauteur(sol, p, q)), 3)
                    decalages.append([k, *avant, p, q])
    return decalages


def bois(zone, profil, centre, sol, couches):
    alea = random.Random(GRAINE)
    arbustes = []
    route, _, occlusion, cultures = couches
    verger = profil["verger"]

    def ajouter(x, z, rayon, no, local):
        if not local and max(abs(x), abs(z)) < BORD:
            i, j = index(x), index(z)
            if route[j, i] > 0.01 or cultures[j, i] > 0.01:
                return
        fruit = local and x > verger["ouest"] and z < verger["sud"]
        if max(abs(x), abs(z)) < BORD + 12:
            ellipse(occlusion, x - 0.2, z, rayon * 1.17, rayon, 0.44, 0.87)
            ellipse(occlusion, x, z, rayon * 0.34, rayon * 0.34, 0.94, 0.94)
        arbustes.append([round(x, 2), round(z, 2), round(rayon, 3), no, int(fruit)])

    for objet in zone["objets"]:
        if objet["type"] == "arbre":
            ajouter(
                objet["x"] - centre.x,
                objet["y"] - centre.y,
                objet["largeur"] / 2,
                alea.randrange(256),
                True,
            )
    locaux = len(arbustes)
    with gzip.open(CARTE / "donnees/foret.csv.gz", "rt", encoding="utf-8") as f:
        for t in csv.DictReader(f):
            x = float(t["x_est_m"]) - centre.x
            z = float(t["y_sud_m"]) - centre.y
            r = math.hypot(x, z)
            if max(abs(x), abs(z)) <= centre.cote / 2 or r > 1650:
                continue
            if r > 410 and alea.random() > (410 / r) ** 2.4:
                continue
            ajouter(x, z, float(t["rayon_houppier_m"]), int(t["variante"]) % 256, False)
    x, z, *_ = np.asarray(arbustes).T
    alts = hauteur(sol, x, z)
    for arbre, h in zip(arbustes, alts):
        arbre.append(round(float(h), 3))
    return arbustes, locaux


def litiere(sol, couches, arbres, detail):
    """Quelques poches irrégulières entre les racines, y compris après replantation."""
    rng = random.Random(GRAINE + 923)
    route, _, _, champ = couches
    ajouts = []
    for x, z, rayon, no, pomme, _ in arbres:
        distance = math.hypot(x, z)
        if pomme or no >= 256 or distance < 71 or distance > 316:
            continue
        if rng.random() < 0.235:
            continue
        vent = math.atan2(0.52, 1.0) + rng.uniform(-math.pi, math.pi)
        # Laisser des plages de sol nu, conserver la lecture des bifurcations.
        for k in range(rng.randint(1, 3)):
            theta = vent + rng.uniform(-1.04, 1.04) + k * 1.793
            d = rayon * rng.uniform(0.184, 0.341)
            u = round(x + d * math.cos(theta), 3)
            v = round(z + d * math.sin(theta), 3)
            col, lig = int((u + BORD) * ECHANTILLONS), int((v + BORD) * ECHANTILLONS)
            if max(route[lig, col], champ[lig, col]) > 0.13:
                continue
            espece = 43
            taille = rng.uniform(0.68, 1.19)
            if k == 1 and rng.random() < 0.426:
                espece = rng.randint(7, 10) if rng.random() < 0.366 else rng.randint(31, 41)
                taille *= 0.516 if espece <= 10 else 1.163
            ajouts.append(
                [u, v, round(taille, 3), round(theta, 3), espece, 0.001 if espece == 43 else -0.008]
            )
    if not ajouts:
        return 0
    a, b = np.asarray(ajouts).T[:2]
    for ligne, alt in zip(ajouts, hauteur(sol, a, b)):
        ligne[5] = round(float(ligne[5] + alt), 4)
    detail.extend(ajouts)
    return len(ajouts)


def abords(sol, couches, arbres, chemins):
    """Le détail s'accroche aux troncs, affleurements, accotements et anciens passages.

    0 = buisson, 1..6 = roches, 7..10 = fougères, 11..16 = pervenches,
    17..22 = orties, 23..30 = gazanias, 31..41 = oxalis, 42..43 = sol.
    Les variantes d'une même espèce sont triées par nom de maillage dans Godot.
    """
    rng = random.Random(GRAINE + 14)
    resultat = []
    route, pavement, pied, champ = couches

    def noter(x, z, e, genre, h=0, angle=None):
        a = rng.uniform(-math.pi, math.pi) if angle is None else angle
        resultat.append([round(x, 3), round(z, 3), round(e, 3), round(a, 3), genre, h])

    def touche(x, z):
        return min(N - 1, max(0, int((z + BORD) * ECHANTILLONS))), min(
            N - 1, max(0, int((x + BORD) * ECHANTILLONS))
        )

    def plantule(x, z, famille):
        # Plantes qui supportent l'ombre, les sols déplacés, puis les fossés ensoleillés.
        j, i = touche(x, z)
        if max(route[j, i], champ[j, i]) > 0.33 or pied[j, i] > 0.73:
            return
        a, b, lo, hi = [
            (7, 10, 0.63, 1.77),
            (11, 16, 0.91, 1.42),
            (17, 22, 1.18, 2.38),
            (23, 30, 0.19, 0.38),
            (31, 41, 1.27, 3.33),
        ][famille]
        noter(x, z, rng.uniform(lo, hi), rng.randint(a, b), -0.009)

    def entourage(x, z, taille, n, famille):
        for _ in range(n):
            angle = rng.uniform(0.0, math.tau)
            d = taille * rng.uniform(0.25, 1.31)
            plantule(x + math.cos(angle) * d, z + math.sin(angle) * d, famille)

    def roche(x, z, e, satellite=False):
        genre = rng.choice([1, 2, 3, 4, 5, 6])
        noter(x, z, e, genre, -0.087 * e)
        ellipse(pied, x, z, 1.19 * e, 1.04 * e, 0.736, 0.94)
        if satellite:
            return
        arc = rng.uniform(-math.pi, math.pi)
        for k in range(rng.randint(2, 5)):
            t = arc + rng.uniform(-1.6, 1.6)
            d = e * rng.uniform(0.55, 1.19)
            u, v = x + math.cos(t) * d, z + math.sin(t) * d
            j, i = touche(u, v)
            if route[j, i] > 0.16 or champ[j, i] > 0.1:
                continue
            if k % 2 == 0:
                roche(u, v, e * rng.uniform(0.17, 0.61), True)
            else:
                plantule(u, v, 0)
        if e > 0.65:
            entourage(x + 0.41 * e, z - 0.39 * e, 0.69 * e, 3, 4)
            noter(x + e * 0.72, z + e * 0.18, e * 0.92, 42, -0.01)

    # Balises de mise en scène, adaptées au relief et écartées des accès.
    for x, z, e in [
        (-14.7, 30.2, 0.95),
        (-9.8, 31.7, 0.45),
        (13.7, 13.4, 0.75),
        (11.2, 14.4, 0.49),
        (-11.0, -41.0, 0.68),
        (-7.0, -43.0, 1.24),
        (4.9, 37.5, 0.73),
        (-8.1, 45.0, 0.88),
        (-39.5, 50.0, 0.77),
        (-30.0, -48.0, 1.29),
        (37.0, -68.2, 0.88),
        (-72.0, -0.2, 2.67),
        (-68.7, -2.5, 1.36),
        (-75.0, -1.0, 1.59),
        (59.0, -44.8, 1.69),
        (41.2, -54.0, 1.45),
        (73.0, 49.0, 1.28),
    ]:
        j, i = touche(x, z)
        if route[j, i] < 0.16:
            roche(x, z, e)
    # Groupes asymétriques sur les contreforts avec de grands espaces de respiration.
    for _ in range(2680):
        x, z = rng.uniform(-334, 334), rng.uniform(-334, 334)
        r = math.hypot(x, z)
        if r > 332 or abs(x) < 47 and abs(z) < 52:
            continue
        if abs(x - 82) < 37 and abs(z) < 45 or abs(x - 23) < 51 and -112 < z < -48:
            continue
        j, i = touche(x, z)
        if max(route[j - 4 : j + 5, i - 4 : i + 5].max(), champ[j, i]) > 0.02 or pied[j, i] > 0.47:
            continue
        silex = 0.5 + 0.24 * math.sin(x * 0.057 + z * 0.091) + 0.26 * math.sin(z * 0.067 - x * 0.033)
        if rng.random() < 0.25 + silex * 0.16:
            e = rng.uniform(0.26, 0.77) + max(0, silex - 0.37) ** 2 * (7.64 if r > 114 else 3.76)
            if e > 1 and route[j - 13 : j + 14, i - 13 : i + 14].max() > 0.01:
                continue
            roche(x, z, e)
        elif silex < 0.58 or r < 170:
            e = rng.uniform(0.46, 1.59)
            noter(x, z, e, 0, -0.067 * e)
            ellipse(pied, x, z, 1.22 * e, 1.13 * e, 0.597, 0.91)
            if rng.random() < 0.354:
                noter(x + e * 0.632, z + 0.517 * e, e * 0.619, 0, -0.037 * e)
    for x, z, r, no, pomme, _ in arbres:
        if math.hypot(x, z) > 333:
            continue
        proche = math.hypot(x, z) < 125
        sous_bois = no % 5
        for _ in range(rng.randint(2 if proche else 0, 7 if proche else 3)):
            theta = rng.uniform(0, math.tau)
            d = r * rng.uniform(0.153, 0.441)
            u, v = x + math.cos(theta) * d, z + math.sin(theta) * d
            j, i = touche(u, v)
            if route[j, i] > 0.18:
                continue
            if proche or sous_bois == 0:
                noter(u, v, rng.uniform(0.78, 1.63), 43, 0.006)
            if rng.random() < 0.56:
                plantule(u, v, 0)
            elif proche:
                entourage(u, v, 0.56, 4, rng.choice([2, 4, 1 if pomme else 0]))
        if not proche and sous_bois in (1, 4):
            plantule(x + 0.63, z - 0.65, 0)

    # Des lacunes de largeur et d'espacement différentes évitent un double alignement mécanique.
    for q in chemins:
        for (x, z), (u, v) in zip(q["points"], q["points"][1:]):
            longueur = math.hypot(x - u, z - v)
            if longueur < 0.033 or math.hypot(x, z) > 341:
                continue
            dx, dz = (u - x) / longueur, (v - z) / longueur
            for _ in range(int(longueur * 1.76 + rng.random())):
                t = rng.random() * longueur
                d = q["largeur"] * 0.58 * rng.choice([-1, 1])
                a, b = x + t * dx - dz * d, z + t * dz + dx * d
                j, i = touche(a, b)
                if pavement[j, i] > 0.5 or champ[j, i] > 0.1:
                    continue
                e = rng.uniform(0.31, 0.82)
                decal = rng.uniform(-0.48, 0.21)
                noter(a - dz * decal, b + dx * decal, e, 42, -0.011 * e)
                if rng.random() < 0.079:
                    noter(x + dx * t - dz * d * 0.23, z + dz * t + dx * d * 0.23, e * 0.73, 42, -0.011 * e)
                a -= dz * d * 0.37
                b += dx * d * 0.37
                if rng.random() < 0.28:
                    entourage(a, b, 0.72, rng.randint(3, 9), rng.choice([0, 2, 3, 3, 4, 4, 1]))
                if rng.random() < 0.109 and max(abs(a), abs(b)) > 43:
                    j, i = touche(a, b)
                    if route[j, i] < 0.01 and champ[j, i] < 0.01:
                        noter(a, b, rng.uniform(0.11, 0.41), rng.randint(1, 6), -0.03)
    # Les jardins des particuliers combinent plusieurs strates et ménagent une allée.
    for x, z, d in [
        (-12, 33, 3),
        (12, 11, 4),
        (22, 7, 3),
        (-16, 14, 2),
        (-7, -27, 4),
        (14, -25, 2),
        (39, 10, 5),
        (-36, 17, 4),
        (8.3, 25.9, 2),
        (-25, -8, 2),
        (30.4, -66, 3),
        (-46, 44, 4),
        (11.0, 18.5, 2),
        (-8, 24, 2),
    ]:
        for _ in range(26):
            u, v = x + rng.gauss(0, d * 0.6), z + rng.gauss(0, d * 0.39)
            entourage(u, v, 0.731, rng.randint(3, 8), rng.choice([0, 1, 1, 3, 3, 4]))
    # Une taille et un ancrage par éclat, aussi sur les talus et les ornières.
    # Le tirage garde la répartition des autres espèces identique.
    groupes = [item for item in resultat if item[4] == 42]
    resultat = [item for item in resultat if item[4] != 42]
    rng = random.Random(GRAINE + 741)
    for x, z, e, angle, _, _ in groupes:
        radius = max(0.013, min(0.221, e * rng.uniform(0.047, 0.128)))
        noter(x, z, radius, 42, -0.104 * radius, angle)
        for _ in range(rng.randint(2, 7) if max(abs(x), abs(z)) < 172 else 1):
            t = rng.uniform(-math.pi, math.pi)
            d = e * rng.uniform(0.094, 0.932)
            u, v = x + math.cos(t) * d, z + math.sin(t) * d
            rad = radius * rng.uniform(0.168, 0.727)
            noter(u, v, rad, 42, -0.074 * rad)
    a, b = np.asarray(resultat).T[:2]
    h = hauteur(sol, a, b)
    for ligne, y in zip(resultat, h):
        ligne[5] = round(float(ligne[5] + y), 4)
    return resultat, [item for item in resultat if 1 <= item[4] <= 6 and item[2] > 0.69]


def passage(chemins):
    """Traces de roues à l'endroit où passent les charrettes. Un canal pour la
    bande tassée, un pour ses ornières. L'extérieur du village reste franchissable."""
    toile = np.zeros((N, N, 2), dtype=np.float32)
    pixel = TAILLE / (2 * N)
    for numero, q in enumerate(chemins):
        if q["largeur"] < 2.45:
            continue
        cumul = 0.0
        for (x, z), (u, v) in zip(q["points"], q["points"][1:]):
            dx, dz = u - x, v - z
            longueur = math.hypot(dx, dz)
            if longueur < 0.001:
                continue

            def cadre(a, b):
                return max(0, int((min(a, b) - 2.5) / pixel + N / 2)), min(
                    N, 1 + int((max(a, b) + 2.5) / pixel + N / 2)
                )

            i, j = cadre(x, u)
            k, o = cadre(z, v)
            if i >= j or k >= o:
                cumul += longueur
                continue
            a = (np.arange(i, j)[None, :] + 0.5 - N / 2) * pixel - x
            b = (np.arange(k, o)[:, None] + 0.5 - N / 2) * pixel - z
            t = np.clip((a * dx + b * dz) / longueur, 0.0, longueur)
            d = np.hypot(a - dx * t / longueur, b - dz * t / longueur) * np.sign(b * dx - a * dz)
            distance = t + cumul
            ecart = 0.68 + 0.049 * np.cos(0.506 * distance + numero)
            centre = 0.185 * np.sin(0.341 * distance) + 0.127 * np.sin(0.719 * distance + 0.2)
            r = np.abs(d - centre)
            orniere = 1.0 - lisser((np.abs(r - ecart) - 0.024) / 0.263)
            p = toile[k:o, i:j]
            np.maximum(p[:, :, 0], (1.0 - lisser((r - 0.257) / 0.498)), out=p[:, :, 0])
            np.maximum(p[:, :, 1], orniere, out=p[:, :, 1])
            cumul += longueur
    (OUT / "passage.bin").write_bytes(zlib.compress(np.rint(toile * 255.0).astype("u1").tobytes(), level=6))
    return toile


def semer(sol, couches):
    """Regrouper les brins en carrés pour le culling et les changements de densité."""
    route, _, ombre, cultures = couches
    alea = np.random.default_rng(GRAINE)
    taille = 32
    donnees = []
    totaux = [0] * 4
    for i in range(-10, 10):
        for j in range(-10, 10):
            # Cellules destinées aux MultiMesh. Les premières instances d'une
            # cellule sont un sous-ensemble uniforme, y compris au niveau bas.
            r = math.hypot(i + 0.5, j + 0.5) * taille
            if r > RAYON + 35:
                continue
            n = int(taille * taille * (2.55 if r < 142 else 0.77))
            u, v, t, s, q = alea.random((5, n))
            x, z = (i + u) * taille, (j + v) * taille
            ii, jj = index(x), index(z)
            terre = cultures[jj, ii]
            sentier = route[jj, ii]
            o = ombre[jj, ii]
            gazon = (terre < 0.07) & (sentier < 0.08) & (o < 0.74)
            touffe = 0.5 + 0.21 * np.sin(0.63 * x + 0.17 * z) + 0.25 * np.sin(0.34 * z - 0.82 * x)
            martelage = np.maximum(0.0, o - 0.206) * 1.726
            gazon &= (martelage == 0) | (q + (0.5 - touffe) * 0.512 > martelage)
            rangs = np.mod((x * 0.99755 + z * 0.06994), 1.05) < 0.57
            # Distinguer une vraie planche des bordures interpolées d’un champ de blé.
            legume = (x > -34) & (x < 41)
            lots = [
                gazon & (s < 0.58 + 0.36 * touffe),
                gazon & (s > 0.78) & (touffe > 0.58),
                (terre > 0.79),
                (terre > 0.4) & (terre < 0.6) & rangs & legume,
            ]
            for k, ids in enumerate(lots):
                effectif = int(np.sum(ids))
                if not effectif:
                    continue
                a, b = x[ids], z[ids]
                if k == 3:
                    a = a - (np.mod(a * 0.99755 + b * 0.06994, 1.05) - 0.28) * 0.78
                y = hauteur(sol, a, b)
                tailles = (
                    (0.53 + 0.69 * q[ids]) * (0.64 + 0.57 * touffe[ids])
                    if k < 2
                    else 0.945 + 0.16 * q[ids]
                    if k == 2
                    else 0.685 + 0.535 * q[ids]
                )
                if k == 3:
                    for tx, tz, e in zip(a, b, tailles):
                        ellipse(ombre, tx, tz, 0.49 * e, 0.48 * e, 0.78, 0.85)
                ensemble = np.stack([a, y, b, t[ids] * math.tau, tailles], axis=1).astype("<f4")
                if k == 3:
                    # La planche de légumes porte un modèle rapproché très dense. Garder
                    # les coordonnées réelles dans chaque groupe pour la portée de vue.
                    groupes = np.floor(ensemble[:, [0, 2]] / 8).astype(int)
                    for ci, cj in np.unique(groupes, axis=0):
                        rangs_courts = ensemble[(groupes[:, 0] == ci) & (groupes[:, 1] == cj)]
                        donnees.append((int(ci), int(cj), k, rangs_courts))
                else:
                    donnees.append((i, j, k, ensemble))
                totaux[k] += effectif
    return totaux, donnees


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    profil = lire(CARTE / "fabrication/quartiers/horunka.json")
    zone = lire(ROOT / "docs/atelier/001/horunka.json")
    p = Plateau()
    cadre = p.cadrer(lieu=profil["repere"])
    assert [cadre.x, cadre.y, cadre.cote] == [zone["cadre"][k] for k in ("x", "y", "cote")]
    ouvrages = [o for o in zone["objets"] if o["type"] != "arbre"]
    assert len(ouvrages) == len(profil["batis"]) == 10
    for b, o in zip(profil["batis"], ouvrages):
        x, z, w, d, a = b["plan"]
        assert (
            math.dist(
                (x + cadre.x, z + cadre.y, w, d, math.degrees(a)),
                (o["x"], o["y"], o["largeur"], o["profondeur"], o["rotation"]),
            )
            < 0.03
        ), b["id"]
        b["sol"] = o["sol"]
    # Deux plantations de décor sur la place. Elles restent distinctes des 79
    # ancrages de la carte et du relevé des 25 pommiers du premier plateau.
    profil["parvis"] = [[-11.748, 0.99, "Aubepine", 4.429, -0.442], [7.356, 6.515, "Tilleul", 3.937, 0.831]]
    # Propositions de décor, rangées hors des emprises et itinéraires documentaires.
    profil["jardin"] = {
        "treille": [21.33, 6.15, 1.587, 1.524],
        "sphere": [24.91, 11.67],
        "allees": [
            [
                [21.53, 1.55],
                [21.33, 6.15],
                [21.21, 8.588],
                [21.72, 12.554],
                [22.534, 15.11],
                [23.861, 21.34],
            ],
            [[9.241, 13.346], [15.223, 14.558], [19.498, 14.331], [22.444, 13.544], [24.91, 11.67]],
            [[21.218, 9.547], [24.91, 11.67], [30.452, 13.287], [33.938, 17.832], [34.85, 20.428]],
        ],
    }
    chemins = raccords(p, cadre, profil)
    couches = routes(chemins, profil)
    traces = passage(chemins)
    grille = relief(p, cadre)
    fin = terroir(grille, couches, traces, chemins, profil)
    del traces
    (OUT / "relief.bin").write_bytes(grille.tobytes())
    (OUT / "terroir.bin").write_bytes(fin.tobytes())
    sol = (grille, fin)
    arbres, locaux = bois(zone, profil, cadre, sol, couches)
    assert locaux == 79 and sum(t[4] for t in arbres) == 25
    detail, obstacles = abords(sol, couches, arbres, chemins)
    # Les petits objets et le couvert de l'atlas restent à leur place.
    # Ajuster les volumes avant de poser les rejets et la litière des racines.
    profil["pieds_ajustes"] = separer_troncs(arbres, sol, couches)
    profil["replants"] = repeupler(arbres, sol, couches, obstacles)
    profil["litiere"] = litiere(sol, couches, arbres, detail)
    semis, touffes = semer(sol, couches)
    # La forêt de l'étage prend le relais à la fin des collisions du pilote.
    # Conserver les tirages antérieurs et leurs exclusions jusqu'à cette étape
    # évite de changer une plante au centre lorsque le lointain est remplacé.
    limite = couvert.RAYON_SOLIDE ** 2
    arbres = [a for a in arbres if a[0] ** 2 + a[1] ** 2 + a[5] ** 2 < limite]
    detail = [a for a in detail if a[0] ** 2 + a[1] ** 2 < limite]
    retenues = []
    semis = [0] * 4
    for i, j, espece, poses in touffes:
        lot = poses[poses[:, 0] ** 2 + poses[:, 2] ** 2 < limite]
        if len(lot):
            retenues.append((i, j, espece, lot))
            semis[espece] += len(lot)
    touffes = retenues
    profil["couvert"] = couvert.ecrire(OUT / "horunka-001.bin", arbres, detail, touffes, sol, hauteur)
    masque = np.rint(np.stack(couches, axis=2) * 255).astype("u1")
    (OUT / "sol.bin").write_bytes(zlib.compress(masque.tobytes(), level=6))
    profil.update(
        dict(
            centre=[cadre.x, cadre.y],
            pas=PAS,
            demi=DEMI,
            terroir=dict(pas=PAS_TERROIR, demi=DEMI_TERROIR),
            masque=N,
            etendue=TAILLE,
            rayon=RAYON,
            semis=semis,
            details=len(detail),
            locaux=locaux,
            sol=round(hauteur(sol, 0.0, 0.0), 3),
            sites=[
                [r["id"], r["titre"], round(r["x"] - cadre.x, 3), round(r["y"] - cadre.y, 3)]
                for r in zone["reperes"]
            ],
        )
    )
    ecrire(OUT / "quartier.json", profil)
    print(
        f"{locaux} arbres du quartier, {len(arbres)} au total, {sum(semis)} touffes, {grille.shape[0]}² + {fin.shape[0]}² altitudes"
    )


if __name__ == "__main__":
    main()
