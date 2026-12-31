"""Contrôles des axes, obstacles, maillages et plages de lecture des secteurs bâtis."""

import argparse
from collections import defaultdict
import json
from math import ceil, cos, dist, floor, hypot, sin, tau
from pathlib import Path
import struct
import tempfile

import numpy as np

from bati_plan import DONNEES, OFF, RACINE, famille, modele, plan
from bati import PAS, produire, scene_assets


def echantillon(points, pas=0.25):
    """Coordonnées de vérification distinctes des points de génération du décor."""
    serie = [points[0]]
    for a, b in zip(points, points[1:]):
        n = max(1, ceil(dist(a, b) / pas))
        serie.extend((a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(1, n + 1))
    return np.asarray(serie)


def trajets():
    pistes = json.loads((DONNEES / "itineraires.json").read_text(encoding="utf-8"))["troncons"]
    chemins = json.loads((RACINE / "jeu/monde/chemins.json").read_text(encoding="utf-8"))["routes"]
    for k, p in pistes.items():
        if p["type"] == "interieur":
            continue
        ligne = [v[1:3] for v in p["points"]]
        if k in ("tour", "col"):
            # Les liaisons de la place sont ajustées à l’échelle de la rue.
            # Mesurer le chemin effectif, conserver la marge de 85 cm.
            locale = [(x - OFF[0], z - OFF[1]) for x, z in chemins[k]]
            for i in (0,-1):
                if hypot(locale[i][0]-ligne[i][0],locale[i][1]-ligne[i][1])>.01:
                    raise ValueError(f"{k} · jonction des chemins et du plan")
            ligne = locale
        yield k, 0.85, ligne
    for nom, k in (("pno", "ouest"), ("pne", "est")):
        x, z = pistes[k]["points"][0][1:3]
        f = 31 / hypot(x, z - 3280)
        yield nom, 2.5, [(x, z), (f * x, 3280 + f * (z - 3280))]
    for sgn in (-1, 1):
        a, b = (35, 2150) if sgn == -1 else (20, 2200)
        pts = [(0.0, 1347.95), (0.0, 2010.0)]
        for i in range(1, 61):
            t = i / 60
            pts.append(
                (
                    2 * t * (1 - t) * a + t * t * 268 * sgn,
                    (1 - t) ** 2 * 2010 + 2 * t * (1 - t) * b + t * t * 2420,
                )
            )
        pts += [(sgn * 268.0, 2900.0), (sgn * 120.0, 3120.0), (sgn * 18.0, 3256.0)]
        yield f"pn-{sgn}", 2.5, pts
    yield "marche", 2.5, [(0, 3305), (0, 3880)]
    yield "promenade", 2.5, [(0, 4240), (0, 4978)]
    yield "toursud", 2.5, [(-83, -4113), (-83, -4133)]
    yield "rampe-porte", 1.5, [(-r * cos(0.59), r * sin(0.59)) for r in (4820, 4900)]
    yield "rezeru", 1.5, [(-4027.57, 2696.68), (-4072, 2726), (-4099, 2745), (-4114, 2755), (-4145, 2775)]
    yield "boutique", 0.85, [(825, -450), (841, -452), (849, -453)]
    # Contrôles indépendants des orientations ou du nom du maillage.
    # Le pas de 2,10 m depuis la façade permet de lire la devanture.
    yield "seuil-cadran", 1.15, [(-1856.8859, 2365.0537), (-1838.2192, 2365.474)]
    yield "seuil-pain", 1.15, [(-1818.9363, 2385.8099), (-1800.9379, 2385.6654)]
    yield "seuil-drap", 1.15, [(-1755.1716, 2420.7555), (-1738.6829, 2420.5311)]
    yield "seuil-poterie", 1.15, [(-1791.0587, 2473.2877), (-1805.5231, 2463.6449)]
    yield "seuil-livres", 1.15, [(-1744.5736, 2478.7367), (-1756.8458, 2470.4185)]
    yield "seuil-armes", 1.15, [(-214.71, 3630.42), (-189.29, 3630.42)]
    yield "seuil-auberge", 1.15, [(-158.68, 3518.42), (-119.32, 3518.42)]
    yield "seuil-occasion", 1.15, [(1085.08, 3594.96), (1085.08, 3631.04)]
    yield "ponton-cabane", 1.5, [(-3348, 2898), (-3348, 2922)]
    yield "ponton-port", 1.5, [(1775, 600), (1804, 600)]
    yield "table-oratoire", 1.5, [(-411, 3207.31), (-389, 3207.31)]
    yield (
        "verriere",
        1.5,
        [
            (360 + u * cos(0.18) - 10.72 * sin(0.18), 4350 + u * sin(0.18) + 10.72 * cos(0.18))
            for u in (-14, 14)
        ],
    )
    yield "ailes-palais", 1.5, [(-166.03, 2890), (-166.03, 2908)]
    yield "galerie-est", 2.5, [(1810.28, 1996.12), (1769.943, 1944.098)]
    yield "portail", 2.5, [(31 * cos(j * tau / 72), 3280 + 31 * sin(j * tau / 72)) for j in range(73)]
    # Contrôler aussi les trottoirs et débouchés des ponts sur toute leur longueur.
    # La rue longe la pile de caisses et s’amincit au coin de E22597.
    yield "quai-tolbana", 1.16, [(x - OFF[0], z - OFF[1]) for x, z in chemins["quai-tolbana"]]
    for nom, trace in chemins.items():
        if nom.startswith("pont-") or nom in (
            "vers-place",
            "vers-nord",
            "vers-est",
            "sud-cite",
            "ilot",
            "anse",
            "theatre",
            "reflet",
        ):
            yield nom, 0.85, [(x - OFF[0], z - OFF[1]) for x, z in trace]
    ponts = json.loads((RACINE / "jeu/monde/ouvrages.json").read_text(encoding="utf-8"))["tabliers"]
    for pont in ponts:
        if pont["genre"] != "ville":
            continue
        x, z, a = pont["x"] - OFF[0], pont["z"] - OFF[1], pont["a"]
        r = pont["longueur"] * 0.5 + 5
        for cote in (-1, 1):
            lisiere = cote * (pont["largeur"] * 0.5 - 0.55)
            yield (
                f"{pont['nom']}_{cote}",
                0.92,
                [(x + u * cos(a) - lisiere * sin(a), z + u * sin(a) + lisiere * cos(a)) for u in (-r, r)],
            )


def cellules(x, z, largeur):
    return int(floor(x / largeur)), int(floor(z / largeur))


def index_sol(poses, largeur):
    blocs = defaultdict(list)
    for p in poses:
        for x, z, w, d, a, haut, bas in p.obstacles:
            r = hypot(w, d) * 0.51 + 14
            i0, j0 = cellules(x - r, z - r, largeur)
            i1, j1 = cellules(x + r, z + r, largeur)
            for i in range(i0, i1 + 1):
                for j in range(j0, j1 + 1):
                    blocs[i, j].append((p, x, z, w, d, cos(a), sin(a)))
    return blocs


def circulation(poses, afficher=True):
    """La marge est prise du centre de la voie au premier appui architectural."""
    largeur = 56
    blocs = index_sol(poses, largeur)
    erreurs = []
    total = 0
    controles = {}
    for nom, marge, pts in trajets():
        e = echantillon(pts)
        total += len(e)
        minimum = 14.0
        cible = ""
        grille = np.floor(e / largeur).astype(int)
        limites = np.r_[0, np.flatnonzero(np.any(np.diff(grille, axis=0), axis=1)) + 1, len(e)]
        for a, b in zip(limites, limites[1:]):
            for o, x, z, w, d, c, s in blocs[tuple(grille[a])]:
                xx, zz = e[a:b, 0] - x, e[a:b, 1] - z
                if d == 0:
                    rayon = np.hypot(xx, zz) - w * 0.5
                else:
                    dx = np.abs(xx * c + zz * s) - w * 0.5
                    dz = np.abs(zz * c - xx * s) - d * 0.5
                    rayon = np.hypot(np.maximum(0, dx), np.maximum(0, dz)) + np.minimum(0, np.maximum(dx, dz))
                m = float(np.min(rayon))
                if m < minimum:
                    minimum = m
                    p = e[a + np.argmin(rayon)]
                    cible = f"{o.nom} {o.origine} à ({x:.2f},{z:.2f}) / ({p[0]:.2f},{p[1]:.2f})"
                if m < marge:
                    p = e[a + np.argmin(rayon)]
                    erreurs.append(
                        f"{nom} · {m:.3f} m · {o.nom} {o.origine} ({x:.2f},{z:.2f}) / ({p[0]:.2f},{p[1]:.2f})"
                    )
        controles[nom] = (minimum, len(e))
        if afficher:
            print(f"{nom:14} {len(e):7d} {minimum:6.2f} {cible}")
    if erreurs:
        raise ValueError(f"{len(erreurs)} accès à dégager\n" + "\n".join(erreurs[:50]))
    print(
        f"{len(controles)} parcours, {total} échantillons, marge minimale "
        f"{min(v[0] for v in controles.values()):.3f} m."
    )
    return controles


def inspecter(dossier, poses):
    index = json.loads((dossier / "bati.json").read_text(encoding="utf-8"))
    data = (dossier / "bati.bin").read_bytes()
    if data[:4] != b"BA01" or len(data) != index["octets"] or index["plateau"] != 1:
        raise ValueError("Format des données hors contrat")
    noms = index["noms"]
    attendus = {modele(p.nom, n) for p in poses for n in range(3)} | {f"Ailes_{i}" for i in range(3)}
    if set(noms) != attendus or len(noms) != len(attendus):
        raise ValueError("Liste de maillages incomplète")
    if [famille(n.split("_")[0]) for n in noms] != index["banques"]:
        raise ValueError("Répartition des banques différente de celle des prototypes")
    elements = [0, 0, 0]
    appuis = 0
    fin = 4
    for cle, borne, lots, source in index["secteurs"]:
        ensemble = set(index["ressources"][source])
        reference = None
        for n, (debut, taille, nombre) in enumerate(lots):
            if debut != fin or debut + taille > len(data):
                raise ValueError(f"Plage non contiguë dans {cle}")
            if n == 3:
                if nombre * 28 != taille:
                    raise ValueError("Trame des obstacles mal alignée")
                obs = np.frombuffer(data, "<f4", count=nombre * 7, offset=debut).reshape(-1, 7)
                if not np.isfinite(obs).all() or np.any(obs[:, 3:5] <= 0) or np.any(obs[:, 5] < 0):
                    raise ValueError("Dimensions invalides")
                fin += taille
                appuis += nombre
                continue
            centres = []
            for _ in range(nombre):
                objet, count = struct.unpack_from("<II", data, fin)
                fin += 8
                if (
                    count < 1
                    or objet >= len(noms)
                    or not noms[objet].endswith("_" + str(n))
                    or index["banques"][objet] not in ensemble
                ):
                    raise ValueError(f"Identifiant de LOD incohérent dans {cle}")
                buf = np.frombuffer(data, "<f4", count=count * 16, offset=fin).reshape(count, 16)
                if not np.isfinite(buf).all():
                    raise ValueError("Pose non finie")
                t = buf[:, :12].reshape(count, 3, 4)
                if (
                    np.any(np.linalg.det(t[:, :, :3]) <= 0)
                    or np.any(np.floor(t[:, [0, 2], 3] / PAS) != cle)
                    or np.any((t[:, :, 3] < borne[:3]) | (t[:, :, 3] > borne[3:]))
                ):
                    raise ValueError(f"Pose ou secteur invalide dans {cle}")
                centres.extend(q.tobytes() for q in buf)
                elements[n] += count
                fin += count * 64
            centres.sort()
            if reference is not None and centres != reference:
                raise ValueError(f"Une pose change entre les niveaux de détail dans {cle}")
            reference = centres
            if fin != debut + taille:
                raise ValueError(f"Taille de bloc incorrecte dans {cle}")
    rampes = socles = seuils = biseaux = 0
    for ident, (debut, taille, nombre, pentes) in index["escaliers"].items():
        for volume in pentes:
            if volume and volume[0][2] > 0 and dist(volume[1], volume[0]) > 25.:
                if not 0.21 < volume[0][1] - volume[4][1] < .22 or not .72 < dist(volume[4], volume[2]) < .79:
                    raise ValueError("Pente latérale du portique")
                biseaux += 1
            elif volume and volume[0][2] > 0 and volume[1][0] - volume[0][0] > 9:
                seuils += 1
            elif volume and volume[0][2] > 0:
                socles += 1
            else:
                rampes += 1
        if np.asarray(pentes).shape != (len(pentes), 10, 3) or not np.isfinite(pentes).all():
            raise ValueError("Géométrie des escaliers du 001")
        if debut != fin or taille != nombre * 36 or int(ident) >= len(index["secteurs"]):
            raise ValueError("Lecture des escaliers du 001")
        fin += taille
    if biseaux != 2:
        raise ValueError("Nombre de biseaux latéraux du portique")
    if seuils != sum(p.nom.startswith("Terrasse") for p in poses):
        raise ValueError("Nombre de marches devant la galerie")
    if socles != 1:
        raise ValueError("Nombre de plans d’accès au Mémorial")
    if rampes != 6:
        raise ValueError("Nombre de rampes de Tolbana")
    obstacles = sum(len(p.obstacles) for p in poses if p.nom != "Gradins")
    if elements != [len(poses)] * 3 or appuis != obstacles or fin != len(data):
        raise ValueError("Contenu incomplet")
    print(
        f"{elements[0]} poses conservées entre les trois niveaux, {appuis} obstacles et "
        f"{len(index['secteurs'])} secteurs relus."
    )


def verifier_glb(jeu, poses):
    from surfaces import verifier_surfaces

    noms = {modele(p.nom, i) for p in poses for i in range(3)} | {f"Ailes_{i}" for i in range(3)}
    banques = sorted({famille(n.split("_")[0]) for n in noms})
    fichiers = [f"art/bati-{b}.glb" for b in banques]
    profil = {
        "schema": "scene-3d/1",
        "glb": fichiers,
        "godot_import": True,
        "attributes": ["POSITION", "NORMAL", "TEXCOORD_0", "TEXCOORD_1", "COLOR_0"],
    }
    compte = scene_assets.audit(jeu, profil)
    for cle, f in zip(banques, fichiers):
        contenu = (jeu / f).read_bytes()
        taille = struct.unpack_from("<I", contenu, 12)[0]
        g = json.loads(contenu[20 : 20 + taille].decode("utf-8"))
        formes = {o["name"] for o in g["meshes"]}
        attendues = {n for n in noms if famille(n.split("_")[0]) == cle}
        if attendues != formes:
            raise ValueError(f"{cle}, liste divergente\n{attendues ^ formes}")
        # Le module Godot reprend le maillage brut et lui applique la pose
        # du secteur. Il n'interprète pas les matrices des nœuds du GLB.
        if len(g["nodes"]) != len(formes) or any(
            n["name"] != g["meshes"][n["mesh"]]["name"]
            or any(t in n for t in ("rotation", "scale", "translation", "matrix"))
            for n in g["nodes"]
        ):
            raise ValueError(f"{cle} · les pièces doivent être exportées à leur origine")
        if g.get("images") or g.get("textures") or len(g["materials"]) != 1:
            raise ValueError(f"{cle} · les matériaux de travail sont réservés au fichier Blender")
        verifier_surfaces(jeu / f)
    print("Contrat GLB vérifié", compte)


def charge(jeu):
    """Compter les triangles indexés du bâti résident, avant tout rejet du rendu.

    Banc de comparaison des exports uniquement. Le calcul à la pose forcée
    reprend les rayons Équilibré de bati.gd, le fondu du terrain sur 45 m
    et sa marge de 6 m. Les ombres et les jets d'Horunka sont exclus.
    """
    from terrain import Terrain

    ref = jeu / "monde"
    index = json.loads((ref / "bati.json").read_text(encoding="utf-8"))
    trame = (ref / "bati.bin").read_bytes()
    tailles = {}
    triangles = {}
    for path in (jeu / "art").glob("bati-*.glb"):
        tailles[path.stem[5:]] = path.stat().st_size
        with path.open("rb") as f:
            f.seek(12)
            taille = struct.unpack("<I", f.read(4))[0]
            f.seek(20)
            g = json.loads(f.read(taille))
        for maillage in g["meshes"]:
            triangles[maillage["name"]] = sum(
                g["accessors"][p["indices"]]["count"] // 3 for p in maillage["primitives"]
            )
    points = {
        "Porte NO": (-2106.11, 2276.86),
        "Boulevard": (-1829, 2410),
        "Horloge": (-10, 3378),
        "Palais": (4, 3042),
        "Marché": (19, 3661),
        "Pont": (221, -3083),
        "Ferme": (421, -3097),
        "Medai": (842, -448),
        "Rēzeru": (-4076.1, 2729.2),
        "Tour": (-83, -4126),
        "Ouest 1": (-1420, 2600),
        "Ouest 2": (-1250, 2800),
        "Ouest 3": (-1150, 3028),
        "Pointe": (0, 4960),
        "Est 6": (1180, 3490),
    }
    sol = Terrain(ref)
    ponts = json.loads((ref / "ouvrages.json").read_text(encoding="utf-8"))["tabliers"]
    print("Charge du lot Équilibré. Maillage résident avant rejet du champ, hors jets, sans ombres.")
    for nom, (x, z) in points.items():
        x, z = x + OFF[0], z + OFF[1]
        # La pose du pont suspendu vise le tablier, à 31 cm au-dessus
        # du terrain après le terrassement final de la culée ouest.
        appui = sol.altitude(x, z)
        for pont in ponts:
            c, s = cos(pont["a"]), sin(pont["a"])
            dx, dz = x - pont["x"], z - pont["z"]
            t = dx * c + dz * s
            r = pont["longueur"] * 0.5
            if abs(t) <= r and abs(dz * c - dx * s) <= pont["largeur"] * 0.5:
                v = pont["profil"]
                appui = max(appui, np.interp(t, np.linspace(-r, r, len(v)), v))
                break
        oeil = [x, appui + 1.67, z]
        compte = [0, 0, 0]
        groupes = 0
        banques = set()
        for _, borne, lots, source in index["secteurs"]:
            proche = [max(borne[i], min(borne[i + 3], oeil[i])) for i in range(3)]
            # La dernière silhouette et l'avance de chargement utilisent
            # le même disque horizontal que le terrain au pied du rempart.
            rayon = hypot(proche[0] - x, proche[2] - z)
            if rayon <= 750 + 158:
                banques.update(index["ressources"][source])
            if rayon > 750 + 45 + 6:
                continue
            # Au-dessus d'une porte, la hauteur compte encore pour le détail.
            d = dist(oeil, proche)
            n = 0 if d <= 56 + 6 else 1 if d <= 228 + 6 else 2
            pos, _, nb = lots[n]
            groupes += nb
            for _ in range(nb):
                j, rep = struct.unpack_from("<II", trame, pos)
                modele = index["noms"][j]
                compte[n] += triangles[modele] * rep
                if modele.startswith("Eolienne"):
                    compte[n] += triangles[f"Ailes_{n}"] * rep
                    groupes += rep
                pos += 8 + 64 * rep
        octets = sum(tailles[b] for b in banques)
        print(
            f"{nom:11} {sum(compte):>9d} tri {str(compte):>30}  {groupes:5d} groupes  {octets / 1048576:6.2f} Mio de GLB sources"
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jeu", type=Path, default=RACINE / "jeu")
    parser.add_argument("--plan", action="store_true", help="Seulement les trajets en plan")
    parser.add_argument(
        "--charge", action="store_true", help="Comparer les maillages résidents à quinze poses fixes"
    )
    parser.add_argument(
        "--rejouer", action="store_true", help="Exiger la reproduction des deux fichiers de jeu"
    )
    a = parser.parse_args()
    if a.charge:
        charge(a.jeu)
        return
    poses = plan()
    circulation(poses)
    if a.plan:
        return
    inspecter(a.jeu / "monde", poses)
    verifier_glb(a.jeu, poses)
    if a.rejouer:
        with tempfile.TemporaryDirectory(dir="D:/Codex/tmp") as tmp:
            sortie = Path(tmp)
            produire(sortie, poses)
            for nom in ("bati.bin", "bati.json"):
                if (a.jeu / "monde" / nom).read_bytes() != (sortie / nom).read_bytes():
                    raise ValueError(f"Fichier non reproduit : {nom}")
        print("Les poses et leur index sont reproductibles à l'octet.")


if __name__ == "__main__":
    main()
