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
import struct
import sys
import zlib

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
# Le lancement direct du script ne place pas les modules locaux dans le chemin de recherche.
sys.path.insert(0, str(ROOT / "outils"))
from atelier.plateau import Plateau  # noqa: E402
from atelier.voies import voies  # noqa: E402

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
    for f in profil["parcelles"]:
        rectangle(cultures, f, 0, 0.75, 0.99 if f[-1] else 0.53)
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
    return np.array([[alt(centre.x + x, centre.y + z) or 0 for x in coords] for z in coords], dtype="<f4")


def hauteur(sol, x, z):
    u, v = (x + DEMI) / PAS, (z + DEMI) / PAS
    i, j = np.asarray(u).astype(int), np.asarray(v).astype(int)
    a, b = u - i, v - j
    # Même diagonale que les triangles du sol et le HeightMapShape.
    gauche = sol[j, i] + (sol[j, i + 1] - sol[j, i]) * a + (sol[j + 1, i] - sol[j, i]) * b
    droite = (
        sol[j + 1, i + 1]
        + (sol[j + 1, i] - sol[j + 1, i + 1]) * (1 - a)
        + (sol[j, i + 1] - sol[j + 1, i + 1]) * (1 - b)
    )
    return np.where(a + b <= 1, gauche, droite)


def index(x):
    return np.asarray((x + BORD) * ECHANTILLONS, dtype=int).clip(0, N - 1)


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
        arbustes.append([round(x, 2), round(z, 2), round(rayon, 3), no % 256, int(fruit)])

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
            ajouter(x, z, float(t["rayon_houppier_m"]), int(t["variante"]), False)
    x, z, *_ = np.asarray(arbustes).T
    alts = hauteur(sol, x, z)
    for arbre, h in zip(arbustes, alts):
        arbre.append(round(float(h), 3))
    return arbustes, locaux


def abords(sol, couches):
    """Affleurements bas et buissons dans les talus dégagés."""
    rng = random.Random(GRAINE + 14)
    resultat = []
    route, _, pied, champ = couches
    for _ in range(1940):
        x, z = rng.uniform(-321, 321), rng.uniform(-321, 321)
        if math.hypot(x, z) > 322 or abs(x) < 47 and abs(z) < 52:
            continue
        if abs(x - 82) < 37 and abs(z) < 45 or abs(x - 23) < 51 and -112 < z < -48:
            continue
        i, j = int(index(x)), int(index(z))
        if max(route[j - 3 : j + 4, i - 3 : i + 4].max(), champ[j, i]) > 0.02 or pied[j, i] > 0.56:
            continue
        roche = rng.randrange(3) == 0
        e = rng.uniform(0.26, 0.95) if roche else rng.uniform(0.46, 1.53)
        angle = rng.uniform(-math.pi, math.pi)
        ellipse(pied, x, z, 1.22 * e, 1.13 * e, 0.67, 0.91)
        resultat.append(
            [
                round(x, 2),
                round(z, 2),
                round(e, 3),
                round(angle, 3),
                int(roche),
                round(float(hauteur(sol, x, z)), 3),
            ]
        )
    ecrire(OUT / "talus.json", resultat)


def semer(sol, couches):
    """Regrouper les brins en carrés pour le culling et les changements de densité."""
    route, _, ombre, cultures = couches
    alea = np.random.default_rng(GRAINE)
    taille = 32
    donnees = bytearray()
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
            rangs = np.mod((x * 0.99755 + z * 0.06994), 1.05) < 0.57
            lots = [
                gazon & (s < 0.58 + 0.36 * touffe),
                gazon & (s > 0.78) & (touffe > 0.58),
                (terre > 0.79),
                (terre > 0.4) & (terre < 0.6) & rangs,
            ]
            for k, ids in enumerate(lots):
                effectif = int(np.sum(ids))
                if not effectif:
                    continue
                a, b = x[ids], z[ids]
                y = hauteur(sol, a, b)
                tailles = (
                    (0.53 + 0.69 * q[ids]) * (0.64 + 0.57 * touffe[ids]) if k < 2 else 0.8 + 0.35 * q[ids]
                )
                donnees.extend(struct.pack("<hhII", i, j, k, effectif))
                donnees.extend(
                    np.stack([a, y, b, t[ids] * 6.283185, tailles], axis=1).astype("<f4").tobytes()
                )
                totaux[k] += effectif
    (OUT / "semis.bin").write_bytes(donnees)
    return totaux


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
    chemins = raccords(p, cadre, profil)
    couches = routes(chemins, profil)
    sol = relief(p, cadre)
    (OUT / "relief.bin").write_bytes(sol.tobytes())
    arbres, locaux = bois(zone, profil, cadre, sol, couches)
    assert locaux == 79 and sum(t[4] for t in arbres) == 25
    abords(sol, couches)
    semis = semer(sol, couches)
    masque = np.rint(np.stack(couches, axis=2) * 255).astype("u1")
    (OUT / "sol.bin").write_bytes(zlib.compress(masque.tobytes(), level=6))
    ecrire(OUT / "arbres.json", arbres)
    profil.update(
        dict(
            centre=[cadre.x, cadre.y],
            pas=PAS,
            demi=DEMI,
            masque=N,
            etendue=TAILLE,
            rayon=RAYON,
            semis=semis,
            locaux=locaux,
            sol=round(float(sol[DEMI // PAS, DEMI // PAS]), 3),
            sites=[
                [r["id"], r["titre"], round(r["x"] - cadre.x, 3), round(r["y"] - cadre.y, 3)]
                for r in zone["reperes"]
            ],
        )
    )
    ecrire(OUT / "quartier.json", profil)
    print(
        f"{locaux} arbres du quartier, {len(arbres)} au total, {sum(semis)} touffes, {sol.shape[0]}² altitudes"
    )


if __name__ == "__main__":
    main()
