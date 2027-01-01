"""Sommets et indices originaux des GLB mono-matériau exportés par l’atelier."""

import json
import struct

import numpy as np


def surfaces(path, prefixe="", *, canal=0):
    """UV2.x code le matériau. UV2.y donne sa variante ou sa prise au vent."""
    if canal not in (0, 1):
        raise ValueError(f"{path} · canal UV2 inconnu")
    yield from _maillages(path, path.read_bytes(), prefixe, canal)


def _maillages(path, raw, prefixe, canal, *, appuis=False):
    taille = struct.unpack_from("<I", raw, 12)[0]
    doc = json.loads(raw[20 : 20 + taille])
    debut = 28 + taille

    def donnees(i):
        d = doc["accessors"][i]
        vue = doc["bufferViews"][d["bufferView"]]
        element = {5121: "u1", 5123: "<u2", 5125: "<u4", 5126: "<f4"}[d["componentType"]]
        dimensions = {"VEC3": 3, "VEC2": 2, "SCALAR": 1}[d["type"]]
        if "byteStride" in vue:
            raise ValueError(f"{path} · tampon entrelacé non prévu")
        offset = debut + vue.get("byteOffset", 0) + d.get("byteOffset", 0)
        return np.frombuffer(raw, element, count=d["count"] * dimensions, offset=offset)

    if appuis:
        # Ces banques sont exportées à plat, tous les sommets en repère local.
        # Refuser une pose ou une hiérarchie que les tableaux ne décrivent pas.
        scene = doc["scenes"][doc.get("scene", 0)]
        noeuds = [doc["nodes"][i] for i in scene["nodes"]]
        actifs = sorted(n["mesh"] for n in noeuds if "mesh" in n)
        if (actifs != list(range(len(doc["meshes"]))) or
                any(set(n) - {"name", "mesh"} for n in noeuds)):
            raise ValueError(f"{path} · comparaison réservée aux banques à plat")
        for noeud in noeuds:
            if "mesh" not in noeud:
                continue
            nom = doc["meshes"][noeud["mesh"]]["name"]
            etiquette = noeud.get("name", "")
            if nom != etiquette and (nom.startswith(prefixe) or etiquette.startswith(prefixe)):
                raise ValueError(f"{nom} · nom de nœud différent du maillage")
        if doc.get("animations"):
            raise ValueError(f"{path} · animation de la banque non prise en charge")
    for x in doc["meshes"]:
        if not x["name"].startswith(prefixe):
            continue
        if len(x["primitives"]) != 1:
            raise ValueError(f"{x['name']} · nombre de matériaux inattendu")
        prim = x["primitives"][0]
        if appuis and prim.get("mode", 4) != 4:
            raise ValueError(f"{x['name']} · triangles indépendants attendus")
        pts = donnees(prim["attributes"]["POSITION"]).reshape(-1, 3)
        idx = donnees(prim["indices"]).reshape(-1, 3)
        nature = donnees(prim["attributes"]["TEXCOORD_1"])[canal::2]
        yield x["name"], pts, idx, nature


def _appuis(chemin, contenu):
    resultat = {}
    prefixes = ("Appuis", "Contacts", "Relief")
    for nom, pts, tri, nature in _maillages(chemin, contenu, prefixes, 0, appuis=True):
        if nom in resultat:
            raise ValueError(f"{nom} · nom d’appui ambigu")
        resultat[nom] = (pts, tri, nature)
    return resultat


def _cles_faces(coins, tri):
    """Séquence canonique par rotation des sommets, sans renverser la face."""
    vecteurs = coins.view(np.dtype((np.void, coins.strides[0]))).reshape(-1)
    _, identifiants = np.unique(vecteurs, return_inverse=True)
    t = identifiants.reshape(-1)[tri]
    sommets = (np.argmin(t, axis=1)[:, None]+np.arange(3)[None, :])%3
    faces = np.take_along_axis(t, sommets, axis=1)
    return np.ascontiguousarray(faces).view(np.dtype((np.void, faces.itemsize*3)))


def _copies_seules(avant, apres):
    # Identifiants communs aux deux exports, indépendants du découpage UV.
    # Inclure le matériau à chaque coin. Aucun arrondi des coordonnées.
    a, ia, ma = avant
    b, ib, mb = apres
    coins = np.vstack((np.column_stack((a, ma)), np.column_stack((b, mb)))).astype("<f4")
    coins[coins == 0] = 0
    tri = np.vstack((ia, ib.astype(np.int64) + len(a)))
    cle = _cles_faces(coins, tri)
    unique = np.unique(cle[:len(ia)])
    return len(unique) == len(ib) and np.array_equal(unique, np.unique(cle[len(ia):]))


def comparer_appuis(chemin, origine, *, sans_doublons=False):
    """Refuser aussi les inversions de faces et les changements de matériau."""
    avant = _appuis(chemin, origine)
    apres = _appuis(chemin, chemin.read_bytes())
    for nom in sorted(avant.keys() | apres.keys()):
        if nom not in avant or nom not in apres:
            raise ValueError(f"{nom} · appui ajouté ou retiré")
        if sans_doublons:
            if not _copies_seules(avant[nom], apres[nom]):
                raise ValueError(f"{nom} · faces ou matériaux d’appui différents")
            continue
        for label, a, b in zip(("sommets", "triangles", "matériaux"), avant[nom], apres[nom]):
            if not np.array_equal(a, b):
                raise ValueError(f"{nom} · {label} des appuis modifiés")
    return len(apres), sum(len(t) for _, t, _ in apres.values())


def _origine(git, commit, nom):
    """Lire un GLB à la fois sur un unique flux Git local."""
    if "\n" in nom or "\r" in nom:
        raise ValueError("nom de banque incompatible avec la lecture Git par ligne")
    git.stdin.write(f"{commit}:{nom}\n".encode("utf-8"))
    git.stdin.flush()
    entete = git.stdout.readline().split()
    if len(entete) != 3 or entete[1] != b"blob":
        raise ValueError("banque absente du commit de comparaison")
    taille = int(entete[2])
    contenu = git.stdout.read(taille)
    if len(contenu) != taille or git.stdout.read(1) != b"\n":
        raise ValueError("lecture de la banque Git incomplète")
    return contenu


def verifier_surfaces(chemin):
    bilan_surfaces(chemin)


def bilan_surfaces(chemin):
    """Vérifier le relief et les coutures dans les triangles livrés."""
    maillages = triangles = 0
    for nom,pts,tri,_ in surfaces(chemin):
        # Un coude de ferronnerie à angle droit écrasait sa section
        # lors du transport de la normale. Éprouver le résultat exporté.
        a,b,c = pts[tri].transpose(1,0,2).astype(float)
        aire = np.linalg.norm(np.cross(b-a,c-a),axis=1)
        invalides = np.flatnonzero(~np.isfinite(aire) | (aire<=1e-10))
        if not len(aire):
            raise ValueError(f"{chemin.name} · surface vide dans {nom}")
        if len(invalides):
            raise ValueError(f"{chemin.name} · triangle écrasé dans {nom} · {situer(pts,tri,invalides[0])}")
        doubles, indice = _reprises(pts,tri)
        if doubles:
            raise ValueError(f"{chemin.name} · {doubles} faces superposées dans {nom} · {situer(pts,tri,indice)}")
        maillages += 1
        triangles += len(tri)
    if not maillages:
        raise ValueError(f"{chemin.name} · aucune surface")
    return maillages, triangles


def _reprises(pts, tri):
    """Repérer deux triangles de même orientation aux mêmes positions.

    Deux pierres accolées peuvent partager un plan. Leurs faces de contact
    ont des sens opposés. Les coutures de normales et d'UV peuvent aussi
    donner plusieurs indices à un même coin du maillage exporté.
    """
    coins = np.ascontiguousarray(pts, dtype="<f4").copy()
    coins[coins == 0] = 0  # +0 et -0 décrivent la même position.
    cle = _cles_faces(coins, tri)
    doubles = len(tri)-len(np.unique(cle))
    if not doubles:
        return 0, None
    _, indices, comptes = np.unique(cle, return_index=True, return_counts=True)
    repetees = indices[comptes>1]
    return doubles, int(repetees.min())


def faces_reprises(pts, tri):
    """Nombre de triangles surnuméraires, comme pour les premières recettes."""
    return _reprises(pts, tri)[0]


def situer(pts, tri, indice):
    """Repère local GLB en mètres, avant toute transformation de nœud."""
    x,y,z = pts[tri[indice]].mean(axis=0, dtype="f8")
    return f"triangle {indice}, centre XYZ ({x:.4f}, {y:.4f}, {z:.4f})"


def main():
    from argparse import ArgumentParser
    from contextlib import nullcontext
    from pathlib import Path
    import subprocess
    import sys

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("banques", nargs="*", type=Path, help="Fichiers GLB à relire")
    parser.add_argument("--depuis", help="Inclure les GLB ajoutés ou modifiés sous jeu/art depuis ce commit, même non suivis")
    appuis_git = parser.add_mutually_exclusive_group()
    appuis_git.add_argument("--appuis-identiques", action="store_true",
                        help="Exiger les mêmes appuis que dans le commit --depuis")
    appuis_git.add_argument("--appuis-sans-doublons", action="store_true",
                            help="Conserver une occurrence de chaque face orientée avec ses matériaux")
    args = parser.parse_args()
    comparer = args.appuis_identiques or args.appuis_sans_doublons
    if comparer and not args.depuis:
        parser.error("La comparaison des appuis exige --depuis avec un commit de référence.")
    banques = set(p.resolve() for p in args.banques)
    if args.depuis:
        racine = Path(__file__).resolve().parents[2]

        def git(*options):
            return subprocess.check_output(["git", *options], cwd=racine)

        base = git("rev-parse","--verify","--end-of-options",args.depuis+"^{commit}").decode().strip()
        filtre = "AMTD" if comparer else "AMT"
        suivis = git("diff","--no-renames","--name-only","--diff-filter="+filtre,"-z",base,"--","jeu/art")
        nouveaux = git("ls-files","--others","--exclude-standard","-z","--","jeu/art")
        for nom in (suivis+nouveaux).decode("utf-8").split("\0"):
            if nom.lower().endswith(".glb"):
                banques.add(racine/nom)
    if not banques:
        if not args.depuis:
            parser.error("Indiquer au moins une banque ou --depuis.")
        print("Aucune banque GLB modifiée")
        return 0
    flux = nullcontext()
    if comparer:
        flux = subprocess.Popen(["git", "cat-file", "--batch"], cwd=racine,
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    echecs = maillages = triangles = appuis = contacts = 0
    with flux as objets:
        for fichier in sorted(banques):
            try:
                n, t = bilan_surfaces(fichier)
                if objets is not None:
                    nom = fichier.relative_to(racine).as_posix()
                    a, c = comparer_appuis(fichier, _origine(objets, base, nom),
                                           sans_doublons=args.appuis_sans_doublons)
                    appuis += a
                    contacts += c
            except (ValueError, KeyError, OSError, IndexError, struct.error) as erreur:
                print(f"{fichier} · {erreur}",file=sys.stderr)
                echecs += 1
            else:
                maillages += n
                triangles += t
    if comparer:
        if flux.returncode:
            print("Échec du lecteur Git", file=sys.stderr)
            return 1
        bilan = "faces uniques conservées" if args.appuis_sans_doublons else "triangles identiques"
        print(f"{appuis} maillages d’appui comparés · {contacts} {bilan}")
    print(f"{len(banques)} banques · {maillages} maillages et {triangles} triangles conformes · {echecs} banques à revoir")
    return int(bool(echecs))


if __name__ == "__main__":
    raise SystemExit(main())
