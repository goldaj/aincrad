"""Assembler l'architecture extérieure du premier plateau à partir du plan V2.

Les blocs d'instances et les volumes de collision se lisent séparément. La
génération d'un échantillon de travail ne remplace jamais l'export du jeu.
"""

from argparse import ArgumentParser
from collections import defaultdict, Counter
import gzip
import json
from math import cos, sin, floor, pi, tan
from pathlib import Path
import struct
import sys

import numpy as np

from bati_plan import biseau_portique
from bati_plan import DONNEES, OFF, RACINE, SOLS, HABITAT, RANGS, HAUT_COLONNADE, hauteur_degre, degres, famille, modele, plan

sys.path.insert(0, str(RACINE / "outils"))
from atelier3d.commun import scene_assets  # noqa: E402

PAS = 96
MONDE = RACINE / "jeu/monde"


def exclusions(poses):
    """Ne pas semer d'arbre sous les auvents ou sur les obstacles du premier plan."""
    sortie = []
    for p in poses:
        # Le dallage est praticable. Son emprise relève du masque de végétation
        # seul et ne doit donc pas apparaître parmi les collisions du marcheur.
        if p.nom in SOLS:
            limites = SOLS[p.nom]
            for (a, x, y), (b, u, v) in zip(limites, limites[1:]):
                xmin, xmax = min(x, u), max(y, v)
                sortie.append([p.nom, p.x + (xmin + xmax) * 0.5, p.z + (a + b) * 0.5, xmax - xmin, b - a, 0.0])
        elif p.nom == "Verger":
            # Réserver le retour de la plate-bande aux buis et aux fétuques.
            from gazon_tilleul import LARGEUR, LISIERE, PETIT
            from math import atan2, hypot

            # Le petit parterre des Lueurs garde son seul semis.
            xs, zs = zip(*PETIT)
            sortie.append([p.nom, .5*(min(xs)+max(xs)), .5*(min(zs)+max(zs)),
                           max(xs)-min(xs)+.21, max(zs)-min(zs)+.21, 0.0])
            for (x, z), (u, v) in zip(LISIERE, LISIERE[1:]):
                sortie.append([p.nom, (x + u)*.5, (z + v + LARGEUR)*.5,
                               hypot(u - x, v - z) + .42, LARGEUR + .454, atan2(v - z, u - x)])
        elif p.nom == "Rose":
            sortie.append([p.nom, p.x, p.z, 10.96, 0, 0.0])
        elif p.nom.startswith(("Med", "Tol")):
            _, d, _ = HABITAT[p.nom[:3]]
            x, z = p.local(0, d * 0.5 + 0.56)
            sortie.append([p.nom, x, z, 4.35 * p.echelle[0], 2.42 * p.echelle[2], p.angle])
        elif p.nom.startswith("Etal"):
            sortie.append([p.nom, *p.local(0, 2.411), 10.416, 10.775, p.angle])
        elif p.nom == "Palais":
            sortie.append([p.nom, 0.0, 3044.0, 54.0, 44.7, 0.0])
        for x, z, largeur, profondeur, angle, _, _ in p.obstacles:
            marge = 1.36 if p.origine else 0.2
            sortie.append(
                [
                    p.nom,
                    round(x, 4),
                    round(z, 4),
                    round(largeur + marge, 4),
                    round(profondeur + marge, 4) if profondeur else 0,
                    round(angle, 7),
                ]
            )
    return {"schema": "aincrad.obstacles/1", "obstacles": sortie}


def altitudes(poses, grille_v2=False):
    x = np.asarray([p.x for p in poses])
    z = np.asarray([p.z for p in poses])
    if not grille_v2:
        from terrain import Terrain

        h = np.asarray(Terrain().altitude(x + OFF[0], z + OFF[1]))
    else:
        # Exercices hors jeu uniquement. Même diagonale nord-est / sud-ouest qu'en marche.
        buf = gzip.decompress((DONNEES / "hauteurs.r16.gz").read_bytes())
        m = np.frombuffer(buf, "<u2").reshape(1001, 1001).astype(float)
        # Hors disque, garder le sommet voisin le plus proche pour la rampe et les courtines terminales.
        valides = m > 0
        m = (m - 6400) * 0.01
        for axe in (0, 1):
            for sens in (1, -1):
                m[~valides] = np.where(np.roll(valides, sens, axis=axe), np.roll(m, sens, axis=axe), m)[
                    ~valides
                ]
        u, v = x * 0.1 + 500, z * 0.1 + 500
        i = np.minimum(u.astype(int), 999)
        j = np.minimum(v.astype(int), 999)
        a, b = u - i, v - j
        h = np.where(
            a + b <= 1,
            (1 - a - b) * m[j, i] + a * m[j, i + 1] + b * m[j + 1, i],
            (a + b - 1) * m[j + 1, i + 1] + (1 - a) * m[j + 1, i] + (1 - b) * m[j, i + 1],
        )
    if not np.all(np.isfinite(h)) or h.min() < -30:
        raise ValueError("Hauteur indisponible sur un bâtiment")
    # Le canal de l'aqueduc garde une même ligne de niveau entre deux piles.
    # Les fondations plongent de quatre mètres sous le plan de pose.
    h[np.asarray([p.nom in ("Aqueduc", "Vestige") for p in poses])] = 21.0
    h[np.asarray([p.nom.startswith("Quai") for p in poses])] = 13.40
    return h


def matrice(p, h):
    c, s = cos(p.angle), sin(p.angle)
    sx, sy, sz = p.echelle
    return scene_assets.transform_row(
        (p.x + OFF[0], h, p.z + OFF[1]), (sx * c, 0, sx * s), (0, sy, 0), (-sz * s, 0, sz * c), p.couleur
    )


PIED_RAMPE, HAUT_RAMPE, BORD_RAMPE = 8.70, 20.87, 21.16


def profil_tribune(p, h):
    """Coordonnées des cordes utilisées par les collisions du théâtre.

    La hauteur d'une marche dépend du rayon projeté sur la bissectrice
    de son quartier. Entre deux gradins, la collision suit une rampe.
    """
    from bati_plan import SCENE, RIVE, PASSAGE, ACCÈS, LIMITE, COIN_SCENE, tribune_laterale

    from coulisses_plan import DERIVE
    quartiers = []
    for ri, re, y, a, b, _, j, voie in degres():
        if j:
            continue
        quartiers.append([a, b, ri, re - ri, y, voie])
    terrasse = list(tribune_laterale())
    return {
        "derive": [DERIVE, 21.12],
        "terrasse": terrasse,
        "origine": [p.x + OFF[0], float(h), p.z + OFF[1], p.angle],
        "secteurs": quartiers,
        "rampe": [PIED_RAMPE, HAUT_RAMPE, BORD_RAMPE, HAUT_COLONNADE],
        "estrade": [PASSAGE, LIMITE, RIVE, SCENE],
        "angle_ouest": COIN_SCENE,
        "acces": ACCÈS,
    }


def marches(p, h):
    """Triangles des sièges et cinq appuis continus dans le repère du jeu."""
    from coulisses_plan import abscisse
    points = []
    for ri, re, y, a, b, i, j, voie in degres():
        bas = -0.4 if not j or i==28 else y - hauteur_degre(voie)
        for hauteur in (bas, y):
            for r, t in ((ri, a), (re, a), (re, b), (ri, b)):
                x, z = p.local(abscisse(t, r), -r * cos(t))
                points.append([x + OFF[0], h + hauteur, z + OFF[1]])
    # Les côtés latéraux contiennent les différences de niveau aux limites des allées.
    # Les triangles des faces arrière ne sont utiles qu'en haut du dernier rang.
    faces = []
    pentes = []
    for k, (_ri, _re, _y, _a, _b, i, j, voie) in enumerate(degres()):
        if voie:
            if j:
                continue
            # La capsule suit le plan moyen des nez de marche. Ce biseau évite
            # une discontinuité de hauteur de marche à chaque descente en VR.
            rampe = []
            for r, y in (
                (PIED_RAMPE, -0.012), (HAUT_RAMPE, HAUT_COLONNADE), (BORD_RAMPE, HAUT_COLONNADE),
                (BORD_RAMPE, -0.6), (PIED_RAMPE, -0.6),
            ):
                for t in (_a, _b):
                    x, z = p.local(abscisse(t, r), -r * cos(t))
                    rampe.append([x + OFF[0], h + y, z + OFF[1]])
            pentes.append(rampe)
            continue
        indices = [(4, 5, 6, 7), (0, 4, 7, 3)]
        if j == RANGS - 1:
            indices.append((1, 2, 6, 5))
        if i == 0 or i % 6 == 3:
            indices.append((0, 1, 5, 4))
        if i == 28 or i % 6 == 1:
            indices.append((3, 7, 6, 2))
        for u, v, w, q in indices:
            faces.extend(points[8 * k + t] for t in (u, v, w, u, w, q))
    # La retombée du parapet ferme le dos du dernier rang jusqu'au sol.
    for i in range(52):
        sommets = []
        for hauteur in (-0.81, 5.56):
            for r, t in ((21.1, i), (21.64, i), (21.64, i + 1), (21.1, i + 1)):
                a = t * pi / 52 - pi * 0.5
                x, z = p.local(r * sin(a), -r * cos(a))
                sommets.append([x + OFF[0], h + hauteur, z + OFF[1]])
        for u, v, w, q in ((4, 5, 6, 7), (0, 4, 7, 3), (1, 2, 6, 5), (0, 1, 5, 4), (3, 7, 6, 2)):
            faces.extend(sommets[t] for t in (u, v, w, u, w, q))

    from bati_plan import SCENE, RIVE, PASSAGE, ACCÈS, LIMITE, COIN_SCENE, LINTEAU, LOGE, PORTE, tribune_laterale

    # Le retour est porté par la voûte. Conserver le vide traversable
    # au-dessous et la rive au-dessus du dernier couloir radial.
    for coins, bas, haut in tribune_laterale():
        pts = []
        for y in (bas, haut):
            for u, v in coins:
                x, z = p.local(u, v)
                pts.append([x + OFF[0], h + y, z + OFF[1]])
        n = len(coins)
        for j in range(1, n-1):
            faces.extend(pts[q] for q in (0, j, j+1, n, n+j+1, n+j))
        for j in range(n):
            k = (j+1) % n
            faces.extend(pts[q] for q in (j, j+n, k+n, j, k+n, k))

    def nappe(a, b, y, z, v, t):
        def sommet(x, u, profondeur):
            c, d = p.local(x, profondeur)
            return [c + OFF[0], h + u, d + OFF[1]]

        points = [sommet(a, y, z), sommet(a, v, t), sommet(b, v, t), sommet(b, y, z)]
        faces.extend(points[i] for i in (0, 1, 2, 0, 2, 3))

    # Le dessus de l'estrade et le dessous du linteau sont à des cotes
    # distinctes. Les deux volées prennent le même appui que les gradins.
    nappe(LOGE - PORTE, LOGE + PORTE, 2.226, 5.27, 2.226, -0.869)
    nappe(-1.105, 1.291, LINTEAU, 5.265, LINTEAU, 3.775)
    nappe(-3.31, 5.702, 3.294, 8.94, 3.294, 5.18)
    nappe(-1.105, 1.291, 8.36, 3.775, 8.36, 5.265)
    for z, t in ACCÈS:
        if t < z:
            nappe(-PASSAGE, PASSAGE, SCENE, t, 0.0, z)
        else:
            nappe(-PASSAGE, PASSAGE, 0.0, z, SCENE, t)
    nappe(-PASSAGE, PASSAGE, SCENE, ACCÈS[0][1], SCENE, ACCÈS[1][1])
    for s in (-1, 1):
        a, b = sorted((s * PASSAGE, s * LIMITE))
        u, v = COIN_SCENE if s < 0 else (a, 4.69)
        if s < 0:
            nappe(a, u, SCENE, RIVE, SCENE, v)
        nappe(u, b, SCENE, RIVE, SCENE, 4.69)
        nappe(a, b, -0.13, RIVE, SCENE, RIVE)
        nappe(u, b, SCENE, 4.69, -0.13, 4.69)
        # Fermer le nez latéral et les joues de l'escalier.
        for x, z, t in ((s * LIMITE, RIVE, v), (s * PASSAGE, RIVE, ACCÈS[0][1])):
            flanc = []
            for u, v in ((z, -0.13), (z, SCENE), (t, SCENE), (t, -0.13)):
                c, d = p.local(x, u)
                flanc.append([c + OFF[0], h + v, d + OFF[1]])
            faces.extend(flanc[i] for i in (0, 1, 2, 0, 2, 3))

    return np.asarray(faces, "<f4").tobytes(), pentes


def perron(p, h):
    """Appui continu des marches extérieures de la maison du pont."""
    plan = []
    for z, y in ((6.19, -0.012), (0.53, 3.24), (0.305, 3.24), (0.305, -0.54), (6.19, -0.54)):
        for u in (-8.71, -6.315):
            x, v = p.local(u, z)
            plan.append([x + OFF[0], h + y * p.echelle[1], v + OFF[1]])
    return plan


def socle_grave(p, h):
    """Le haut du quatrième nez rejoint le plan du monument d'arrivée."""
    volume = []
    for z, y in ((4.563, -.019), (3.09, .588), (-3.073, .588), (-3.073, -.37), (4.563, -.37)):
        for u in (-2.963, 2.963):
            x, v = p.local(u, z)
            volume.append([x + OFF[0], h + y, v + OFF[1]])
    return volume


def seuil_galerie(p, h):
    """Plan continu au-dessus de la pierre du portique, biseau vers l'anneau."""
    volume = []
    for z, y in ((14.519, -.049), (14.181, .1499), (-11.921, .1499), (-11.921, -.487), (14.519, -.487)):
        largeur = (217. - z) * tan(pi / 100)
        for u in (-largeur, largeur):
            x, v = p.local(u, z)
            volume.append([x + OFF[0], h + y, v + OFF[1]])
    return volume


def sons_de_la_terrasse(poses, altitudes):
    """Référencer les émetteurs et leur axe avant la division en secteurs."""
    sources = {"fontaines": [], "moulins": []}
    for p, h in zip(poses, altitudes):
        if p.nom in ("Fontaine", "FontaineTilleul"):
            y = float(h) + 1.56 * 1.16 * p.echelle[1]
            sources["fontaines"].append([p.x+OFF[0], round(y, 4), p.z+OFF[1], p.echelle[0]])
        if p.nom.startswith("Eolienne"):
            # L'axe de meule traverse le fût au-dessus de la galerie.
            y = float(h) + 9.2 * p.echelle[1]
            sources["moulins"].append([p.x+OFF[0], round(y, 4), p.z+OFF[1]])
            if p.nom == "Eolienne0":
                # Cloche du pignon latéral tournée d'un quart de tour dans bati_places.
                x,z = p.local(4.99,0.)
                sources["cloche"] = [round(x+OFF[0], 4), round(float(h)+18.3*p.echelle[1], 4), round(z+OFF[1], 4)]
    return sources


def produire(dossier, poses, grille_v2=False):
    alt = altitudes(poses, grille_v2)
    cellules = defaultdict(list)
    for p, h in zip(poses, alt):
        # Les grands monuments ont leur propre volume. L'arrivée à la porte de la
        # tour ne doit pas forcer le chargement de toutes les rues dans son dos.
        cle = (floor((p.x + OFF[0]) / PAS), floor((p.z + OFF[1]) / PAS), p.nom if p.rayon > 60 else "")
        cellules[cle].append((p, float(h)))
    modeles = sorted({modele(p.nom, n) for p in poses for n in range(3)} | {"Ailes_0", "Ailes_1", "Ailes_2"})
    indice = {k: i for i, k in enumerate(modeles)}
    familles = [famille(n.split("_")[0]) for n in modeles]
    # En-tête léger et blocs autonomes. Table de lecture distincte pour
    # accéder aux collisions même quand la caméra est éloignée du joueur.
    tampons = bytearray(b"BA01")
    secteurs = []
    escaliers = {}
    tribune = {}
    ressources = []
    appuis = 0
    for identifiant, contenu in sorted(cellules.items()):
        x, z, _ = identifiant
        borne = [
            min(p.x - p.rayon for p, h in contenu) + OFF[0],
            min(h for p, h in contenu) - 4,
            min(p.z - p.rayon for p, h in contenu) + OFF[1],
            max(p.x + p.rayon for p, h in contenu) + OFF[0],
            max(h + p.haut for p, h in contenu),
            max(p.z + p.rayon for p, h in contenu) + OFF[1],
        ]
        lots = []
        for n in range(3):
            groupes = defaultdict(list)
            for p, h in contenu:
                groupes[modele(p.nom, n)].extend(matrice(p, h))
            brut = bytearray()
            for nom, donnees in sorted(groupes.items()):
                brut += struct.pack("<II", indice[nom], len(donnees) // 16)
                brut += scene_assets.encode_rows(donnees, 16)
            lots.append([len(tampons), len(brut), len(groupes)])
            tampons.extend(brut)
        obstacles = bytearray()
        for p, h in contenu:
            if p.nom in ("Gradins", "Tol4", "Memorial") or p.nom.startswith("Terrasse"):
                cle = len(secteurs)
                tr, pentes = escaliers.get(cle, (b"", []))
                if p.nom == "Gradins":
                    tribune = profil_tribune(p, h)
                    tribune["secteur"] = cle
                    tribune["premiere_pente"] = len(pentes)
                    tri, volumes = marches(p, h)
                    escaliers[cle] = tr + tri, pentes + volumes
                    continue
                forme = {"Memorial": socle_grave, "Tol4": perron}.get(p.nom, seuil_galerie)
                volumes = [forme(p, h)]
                if p.nom in ("Terrasse1", "Terrasse2"):
                    rampe = []
                    for local_x, hauteur, local_z in biseau_portique(-1 if p.nom == "Terrasse1" else 1):
                        est, sud = p.local(local_x, local_z)
                        rampe.append([est + OFF[0], h + hauteur, sud + OFF[1]])
                    volumes.append(rampe)
                escaliers[cle] = tr, pentes + volumes
            for a, b, w, d, t, haut, bas in p.obstacles:
                obstacles += struct.pack(
                    "<7f", a + OFF[0], h + (haut + bas) / 2, b + OFF[1], w, haut - bas, d, t
                )
                appuis += 1
        lots.append([len(tampons), len(obstacles), len(obstacles) // 28])
        tampons.extend(obstacles)
        banques = sorted({famille(p.nom) for p, h in contenu})
        if banques not in ressources:
            ressources.append(banques)
        secteurs.append([[x, z], [round(c, 3) for c in borne], lots, ressources.index(banques)])
    girons = {}
    for i, (triangles, pentes) in escaliers.items():
        girons[i] = [len(tampons), len(triangles), len(triangles) // 36, pentes]
        tampons.extend(triangles)
    (dossier / "bati.bin").write_bytes(tampons)
    titres = Counter(famille(p.nom) for p in poses)
    index = {
        "schema": "aincrad.bati/1",
        "plateau": 1,
        "pas": PAS,
        "elements": len(poses),
        "obstacles": appuis,
        "octets": len(tampons),
        "escaliers": girons,
        "tribune": tribune,
        "tolbana": sons_de_la_terrasse(poses, alt),
        "ressources": ressources,
        "familles": dict(sorted(titres.items())),
        "noms": modeles,
        "banques": familles,
        "secteurs": secteurs,
    }
    enregistrer(dossier / "bati.json", index)
    print(
        f"{len(poses)} poses, {index['obstacles']} appuis, {len(secteurs)} secteurs, "
        f"{len(modeles)} maillages avec relais, {len(tampons)} octets."
    )


def enregistrer(path, donnees):
    path.write_text(
        json.dumps(donnees, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def main():
    parser = ArgumentParser(description=__doc__)
    groupe = parser.add_mutually_exclusive_group()
    groupe.add_argument("--obstacles", type=Path, help="Exporter seulement les exclusions de végétation")
    groupe.add_argument("--sortie", type=Path, default=MONDE, help="Destination de bati.bin et bati.json")
    parser.add_argument("--grille-v2", action="store_true", help="Essai sur le sol de conception seul")
    a = parser.parse_args()
    poses = plan()
    if a.obstacles:
        enregistrer(a.obstacles, exclusions(poses))
        return
    if a.grille_v2 and a.sortie.resolve() == MONDE.resolve():
        parser.error("Réserver l'édition V2 seule à une sortie de contrôle hors du jeu.")
    a.sortie.mkdir(exist_ok=True, parents=True)
    produire(a.sortie, poses, a.grille_v2)


if __name__ == "__main__":
    main()
