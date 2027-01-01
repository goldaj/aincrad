"""Projeter les appuis fixes des quartiers sur la carte de proximité.

La géométrie des rues, le bâti instancié et les plans intérieurs restent dans
leurs registres. Seuls les appuis en coordonnées de plateau sont admissibles.
Le résultat est un figuré de lecture, sans effet sur la marche et les collisions.
"""
from argparse import ArgumentParser
import json
import mmap
from pathlib import Path
import struct
import tempfile

import numpy as np
import shapely as sh

from contours_plan import Contours
from couture_002 import triangles


RACINE = Path(__file__).resolve().parents[2]
# Le plan des galeries est déjà issu de leurs coupes de circulation.
# Projeter ici leurs plafonds masquerait la voie.
OMIS = {
    "GaleriesDeKarluin005", "DixCaveaux005", "GaleriesStachion",
    "TalphaStachion",  # caps et rochers du rivage, déjà rendus par le sol
}
SOUTERRAINS = {"ChapelleEnterree005", "LacDesFilons005", "PuitsDuJour005", "GoskaiStachion"}
SOUS_KARLUIN = {"clefs", "creuset", "pluvium", "regards", "roulage"}
PIERRE, HAUT, BOIS, ROCHE, CRISTAL, VERRE = range(6)


def appuis(fichier):
    """Lire les seuls nœuds de collision, sans doubler une famille de noms."""
    with fichier.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as glb:
        n = struct.unpack_from("<I", glb, 12)[0]
        doc = json.loads(glb[20:20+n])
        noms = {o["name"] for o in doc["nodes"] if "mesh" in o and o.get("name", "").startswith("Appuis")}
        for nom in sorted(noms):
            if not any(nom.startswith(autre+"_") for autre in noms):
                yield from triangles(glb, nom, blocs=True)


def trianguler(forme):
    """Garder les cours ouvertes et les bords, y compris les îlots intérieurs."""
    pieces = sh.get_parts(sh.constrained_delaunay_triangles(forme))
    if not len(pieces) or not np.isclose(sh.area(pieces).sum(), forme.area, atol=1e-5, rtol=1e-7):
        raise ValueError("Surface modifiée en triangulant une emprise")

    def sommets(anneau):
        return [tuple(q) for q in np.rint(sh.get_coordinates(anneau)[:-1]*100).astype(np.int64).tolist()]

    points, adresses, fins = [], {}, []
    for anneau in (forme.exterior, *forme.interiors):
        for p in sommets(anneau):
            adresses[p] = len(points)//2
            points.extend(p)
        fins.append(len(points)//2)
    indices = [adresses[p] for triangle in pieces for p in sommets(triangle)]
    return [points, indices, fins]


def decouper(triangles_xz, seuil=.72):
    if not len(triangles_xz):
        return []
    # Le centimètre n'est qu'une unité de stockage. La simplification de
    # douze centimètres reste sous le demi-pixel à l'échelle de la rue.
    forme = sh.union_all(sh.polygons(triangles_xz), grid_size=.04)
    forme = sh.simplify(forme, .12, preserve_topology=True)
    resultat = []
    for p in sh.get_parts(forme):
        if not isinstance(p, sh.Polygon) or p.area < seuil:
            continue
        trous = [i for i in p.interiors if sh.Polygon(i).area > seuil]
        q = sh.Polygon(p.exterior, trous)
        if not q.is_valid:
            raise ValueError("Contour invalide")
        resultat.append(trianguler(q))
    return resultat


def projeter(nom, cle, lots):
    if not lots:
        return []
    t = np.vstack(lots)
    if not np.isfinite(t).all():
        raise ValueError(f"Sommet non fini dans {cle}")
    normales = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])
    aire = np.abs(normales[:, 1])
    ok = (aire > .028) & (aire >= np.linalg.norm(normales, axis=1)*.65)
    if not np.any(ok):
        return []
    t, aire = t[ok], aire[ok]
    y = t[:, :, 1].mean(axis=1)
    # Le premier décile de surface projetée donne un socle local stable
    # même en présence d'un pieu profond ou d'une pointe de toiture isolée.
    ordre = y.argsort()
    socle = y[ordre[np.searchsorted(aire[ordre].cumsum(), .1*aire.sum())]]
    xz = t[:, :, [0, 2]]
    ton = PIERRE
    if cle.startswith(("pont_", "marais_", "friben_boreal", "friben_austral", "quai", "salines_cale")):
        ton = BOIS
    if cle.startswith(("aralo_butte", "strates_", "rameaux_rocs", "volupta_dunes")):
        ton = ROCHE
    if cle == "geodes_auvent":
        ton = CRISTAL
    if cle == "geodes_faille":
        ton = VERRE
    formes = []
    couches = [(ton, xz)]
    if cle == "rameaux_serres":
        # Dalle et gradins en pierre. Isoler les jardinières et treilles
        # au-dessus du dallage à 16 m (friben_rameaux_jardins.serres).
        couches.append((VERRE, xz[y > 16.56]))
    elif ton == PIERRE:
        couches.append((HAUT, xz[y > socle+1.85]))
    for style, faces in couches:
        for donnees in decouper(faces):
            formes.append([style, *donnees])
    return formes


def produire(racine, site, cache=None):
    if not site.isascii() or not site.isidentifier() or not site.islower():
        raise ValueError("Nom de plateau invalide")
    fichier = racine/"jeu/monde"/f"quartiers_{site}.json"
    quartiers = json.loads(fichier.read_text(encoding="utf-8"))["chantiers"]
    contours = Contours(cache/site if cache else None, __file__)
    scene = []
    for nom, chantier in sorted(quartiers.items()):
        if nom in OMIS:
            continue
        for cle in sorted(chantier["lots"]):
            # La voûte de Goskai est au-dessus des rues. Ses quartiers
            # triangulés en éventail ne sont pas des murs sur le plan au sol.
            if site == "stachion" and cle.startswith("goskai_roche"):
                continue
            if not cle.isidentifier():
                raise ValueError(f"Nom de lot invalide dans {nom}")
            lots = list(appuis(racine/"jeu/art"/site/(cle+".glb")))
            if not lots:
                continue
            dessins = contours.projeter(nom, cle, lots, projeter)
            if dessins:
                bas = nom in SOUTERRAINS or (site == "karluin" and cle in SOUS_KARLUIN)
                points = np.concatenate([f[1] for f in dessins]).reshape(-1, 2)
                cadre = np.concatenate([points.min(axis=0), points.max(axis=0)]).tolist()
                haut = max(t[:, :, 1].max() for t in lots)
                scene.append((haut, [int(bas), cle, cadre, dessins]))
    # Les étages hauts recouvrent le mobilier des salles basses.
    scene = [f for _, f in sorted(scene, key=lambda ligne: ligne[0])]
    if not scene:
        raise ValueError(f"Aucune emprise pour {site}")
    n = sum(len(formes) for _, _, _, formes in scene)
    detail = f" · {contours.lus} repris · {contours.calcules} recalculés" if cache else ""
    print(f"{site} · {len(scene)} lots · {n} formes{detail}", flush=True)
    return (json.dumps(scene, separators=(",", ":"), allow_nan=False)+"\n").encode()


def enregistrer(cible, donnees, verifier):
    if verifier:
        # Git peut ajouter un CR juste avant l'unique LF final sous Windows.
        brut = cible.read_bytes()
        if brut.endswith(b"\r\n"):
            brut = brut[:-2]+b"\n"
        if brut != donnees:
            raise ValueError(f"Régénérer {cible.name}")
        return
    with tempfile.TemporaryDirectory(dir=cible.parent) as dossier:
        f = Path(dossier)/cible.name
        f.write_bytes(donnees)
        f.replace(cible)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sites", nargs="+")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verifier", action="store_true")
    mode.add_argument("--cache", type=Path)
    args = parser.parse_args()
    for site in args.sites:
        d = produire(RACINE, site, args.cache)
        enregistrer(RACINE/"jeu/monde"/f"emprises_{site}.json", d, args.verifier)
