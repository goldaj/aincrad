"""Réunir les coins communs aux huit modèles de rameaux de l'herbier d'Horunka."""

from collections import Counter
import json
from pathlib import Path
import struct
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier3d.commun import scene_assets  # noqa: E402

# L'export des normales par boucle réintroduit de très petits écarts même
# entre deux coins du même limbe. Garder les ruptures entre peau et tranche.
ECART = .00024
RAYON = 1.51  # Sphère locale des deux versions, utilisée dans frondaison.gd.
ATTRIBUTS = {"POSITION", "NORMAL", "COLOR_0", "TEXCOORD_0", "TEXCOORD_1"}


def _herbier(fichier):
    """Le profil Blender de ce lot écrit un seul bloc avec un tableau par vue."""
    doc = scene_assets._glb(fichier)
    donnees = fichier.read_bytes()
    debut = scene_assets.HEADER.size + struct.unpack_from("<I", donnees, 12)[0]
    taille, nature = struct.unpack_from("<I4s", donnees, debut)
    if nature != b"BIN\0" or taille != len(donnees) - debut - 8 or len(doc["buffers"]) != 1:
        raise ValueError("Bloc inattendu dans l'herbier")
    tableaux = []
    for i, (d, v) in enumerate(zip(doc["accessors"], doc["bufferViews"], strict=True)):
        if d["bufferView"] != i or d.get("byteOffset", 0) or v["buffer"] or "byteStride" in v:
            raise ValueError(f"Disposition inattendue dans l'herbier à l'entrée {i}")
        dt = np.dtype({5126: "<f4", 5123: "<u2", 5125: "<u4", 5121: "u1"}[d["componentType"]])
        n = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}[d["type"]]
        compte = d["count"] * n
        if compte * dt.itemsize != v["byteLength"]:
            raise ValueError(f"Taille inattendue dans l'herbier à l'entrée {i}")
        depart = debut + 8 + v.get("byteOffset", 0)
        tableaux.append(np.frombuffer(donnees, dt, compte, depart).reshape(-1, n))
    return doc, tableaux


def _indexer(attributs):
    # Le numéro d'usage et la marque de vent sont tous deux dans le second
    # canal UV. Conserver intégralement ces deux valeurs, le premier canal,
    # les positions et les teintes. Seule la normale autorise un écart.
    colonnes = [a.view(np.uint8).reshape(len(a), -1) for k, a in attributs.items() if k != "NORMAL"]
    c = np.ascontiguousarray(np.column_stack(colonnes))
    _, identifiants = np.unique(c.view(np.dtype((np.void, c.shape[1]))), return_inverse=True)
    groupes = [[] for _ in range(identifiants.max() + 1)]
    resultat = np.empty(len(c), dtype=np.intp)
    directions = attributs["NORMAL"].tolist()
    for i, groupe in enumerate(identifiants.ravel().tolist()):
        # Comparer au premier coin conservé, sans propager une tolérance
        # de proche en proche autour de la feuille.
        x, y, z = directions[i]
        for j in groupes[groupe]:
            u, v, w = directions[j]
            if (u-x)**2 + (v-y)**2 + (w-z)**2 <= ECART**2:
                resultat[i] = j
                break
        else:
            groupes[groupe].append(i)
            resultat[i] = i
    gardes, indices = np.unique(resultat, return_inverse=True)
    return gardes, indices.ravel()


def _emballer(doc, tableaux):
    bloc = bytearray()
    for i, a in enumerate(tableaux):
        doc["accessors"][i]["count"] = len(a)
        doc["bufferViews"][i].update(byteOffset=len(bloc), byteLength=a.nbytes)
        bloc.extend(a.tobytes())
        bloc.extend(b"\0" * (-len(bloc) % 4))
    doc["buffers"][0]["byteLength"] = len(bloc)
    texte = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    texte += b" " * (-len(texte) % 4)
    tete = scene_assets.HEADER.pack(b"glTF", 2, 28 + len(bloc) + len(texte), len(texte), b"JSON")
    return tete + texte + struct.pack("<I4s", len(bloc), b"BIN\0") + bloc


def comparer(avant, apres):
    """Vérifier tous les coins dans l'ordre des triangles, y compris les autres plantes."""
    a, depart = _herbier(avant)
    b, fin = _herbier(apres)
    for cle in ("nodes", "materials", "scenes"):
        if a[cle] != b[cle]:
            raise ValueError(f"Herbier modifié hors des rameaux dans {cle}")
    for m, n in zip(a["meshes"], b["meshes"], strict=True):
        nom = m["name"]
        if nom != n["name"]:
            raise ValueError(f"Modèle déplacé dans l'herbier · {nom}")
        for p, q in zip(m["primitives"], n["primitives"], strict=True):
            if p.get("material") != q.get("material") or p["attributes"] != q["attributes"]:
                raise ValueError(f"Attributs modifiés · {nom}")
            x, y = depart[p["indices"]].ravel(), fin[q["indices"]].ravel()
            if x.shape != y.shape or len(x) % 3:
                raise ValueError(f"Triangles différents · {nom}")
            for k, i in p["attributes"].items():
                origine, obtenu = depart[i][x], fin[i][y]
                if k == "NORMAL" and nom.startswith("Modele_BotaBrin"):
                    if np.all(np.linalg.norm(origine - obtenu, axis=1) <= ECART + 1e-8):
                        continue
                if not np.array_equal(origine, obtenu):
                    raise ValueError(f"Coin modifié · {nom} · {k}")


def partager(source, sortie):
    if source.resolve() == sortie.resolve():
        raise ValueError("Garder l'herbier initial pour la comparaison")
    doc, tableaux = _herbier(source)
    modeles = doc["meshes"]
    partages = Counter(p["indices"] for m in modeles for p in m["primitives"])
    usages = Counter(i for m in modeles for p in m["primitives"] for i in p["attributes"].values())
    debut = fin = nombre = 0
    for m in modeles:
        if not m["name"].startswith("Modele_BotaBrin"):
            continue
        p, = m["primitives"]
        attr = p["attributes"]
        if set(attr) != ATTRIBUTS or any(usages[i] != 1 for i in attr.values()):
            raise ValueError(f"Réexaminer le partage des attributs de {m['name']}")
        positions = tableaux[attr["POSITION"]]
        if np.max(np.linalg.norm(positions, axis=1)) > RAYON:
            raise ValueError(f"Revoir la borne des rameaux dans frondaison.gd · {m['name']}")
        gardes, renvoi = _indexer({k: tableaux[i] for k, i in attr.items()})
        for i in attr.values():
            tableaux[i] = tableaux[i][gardes]
        j = p["indices"]
        # Les fruitiers, les feuilles cordiformes et les hêtres ont le
        # même nombre de faces. Blender partage leurs indices d'origine.
        if partages[j] > 1:
            partages[j] -= 1
            q = len(tableaux)
            doc["accessors"].append(dict(doc["accessors"][j], bufferView=q))
            doc["bufferViews"].append(doc["bufferViews"][j].copy())
            tableaux.append(tableaux[j])
            p["indices"] = j = q
        tableaux[j] = renvoi[tableaux[j]].astype(tableaux[j].dtype)
        nombre += 1
        debut += len(positions)
        fin += len(gardes)
    if nombre != 8:
        raise ValueError(f"Herbier · {nombre} modèles de rameaux au lieu de huit")
    sortie.write_bytes(_emballer(doc, tableaux))
    comparer(source, sortie)
    print(f"Herbier · {nombre} rameaux · {debut} sommets ramenés à {fin}")
