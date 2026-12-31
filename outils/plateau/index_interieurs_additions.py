"""Build the small runtime address index from independently versioned rooms.

Usage: python -B outils/plateau/index_interieurs_additions.py [--check] [repository]
No Blender or Godot required. The index never stores room geometry or recipes.
"""
import argparse
import json
import math
import re
import struct
from pathlib import Path

FORMAT = "aincrad.adresses_interieurs/1"
CHAMPS = (
    "format", "id", "nom", "rue", "court", "seuil", "dehors", "recul",
    "portee", "largeur_entree", "largeur_sortie", "accueil", "ancre",
    "normale", "orientation_accueil", "regard",
)
REQUIS = {
    "format", "id", "nom", "rue", "seuil", "dehors", "recul", "centre",
    "ambiance", "axe", "annexes", "pieces", "stations", "lumieres", "murs",
    "piliers", "volees", "vues",
}


def identifiant(cle):
    # Match the frozen inventory: E00001..., R0000..., L0000...
    e = re.fullmatch(r"e[0-9]{5}", cle) and int(cle[1:]) > 0
    rl = re.fullmatch(r"[rl][0-9]{4}", cle)
    if not (e or rl):
        raise ValueError(f"invalid building key: {cle}")
    return ("erl".index(cle[0]) + 1) * 100000 + int(cle[1:])


def finies(valeur, n):
    return isinstance(valeur, list) and len(valeur) == n and all(
        type(x) in (float, int) and math.isfinite(x) for x in valeur
    )



def finitions_series(cle, p):
    """Opt-in strict, sans modifier le format ni le contenu de l'index."""
    if "finitions_series" not in p:
        return []
    lignes, series = p["finitions_series"], p.get("series")
    if type(lignes) is not list or not 1 <= len(lignes) <= 256 or type(series) is not dict:
        raise ValueError(f"invalid series finishes: {cle}")
    vus = set()
    for r in lignes:
        if type(r) is not dict or set(r) != {"serie", "instance", "bois_pente"}:
            raise ValueError(f"invalid series finish record: {cle}")
        nom, i, pente = r["serie"], r["instance"], r["bois_pente"]
        if (type(nom) is not str or not nom or nom.startswith(("EauLogis", "Perspective"))
                or nom not in series or type(series[nom]) is not list
                or type(i) is not int or not 0 <= i < len(series[nom])):
            raise ValueError(f"unknown series finish pose: {cle}")
        # Bounds first: enormous Python integers do not overflow isfinite().
        if type(pente) not in (int, float) or not 0 <= pente <= 1 or not math.isfinite(pente):
            raise ValueError(f"invalid wood slope: {cle}")
        if (nom, i) in vus:
            raise ValueError(f"duplicate series finish pose: {cle}")
        vus.add((nom, i))
    return lignes


def bois_glb(path, noms):
    """Read only selected native triangles' TEXCOORD_1; reject unsupported opt-in
    encodings. Not a general glTF reader and not a visual/material certification.
    """
    def require(ok):
        if not ok:
            raise ValueError(f"unsupported or invalid wood finish GLB: {path.name}")
    with path.open("rb") as f:
        header = f.read(20)
        require(len(header) == 20)
        magic, version, total, taille, kind = struct.unpack("<4sIIII", header)
        require(magic == b"glTF" and version == 2 and total == path.stat().st_size
                and kind == 0x4E4F534A and 0 < taille <= 16*1024*1024 and taille%4 == 0)
        doc = json.loads(f.read(taille))
        h = f.read(8)
        require(len(h) == 8)
        taille_bin, kind = struct.unpack("<II", h)
        debut = f.tell()
        require(kind == 0x004E4942 and debut + taille_bin == total)
        require(type(doc) is dict and len(doc["buffers"]) == 1 and "uri" not in doc["buffers"][0]
                and type(doc["buffers"][0].get("byteLength")) is int
                and 0 <= doc["buffers"][0]["byteLength"] <= taille_bin)
        donnees = {}
        def accessor(i, typ, codes, limite):
            require(type(i) is int and 0 <= i < len(doc["accessors"]))
            a = doc["accessors"][i]
            require(a.get("type") == typ and a.get("componentType") in codes
                    and "sparse" not in a and not a.get("normalized", False))
            vid = a.get("bufferView")
            require(type(vid) is int and 0 <= vid < len(doc["bufferViews"]))
            v = doc["bufferViews"][vid]
            require(v.get("buffer") == 0)
            n = a.get("count")
            code, width = codes[a["componentType"]]
            require(type(n) is int and 0 < n <= limite)
            start, size, offset, stride = v.get("byteOffset", 0), v.get("byteLength"), a.get("byteOffset", 0), v.get("byteStride", width)
            require(all(type(x) is int and x >= 0 for x in (start, size, offset, stride))
                    and width <= stride <= 252 and (stride == width if typ == "SCALAR" else stride%4 == 0)
                    and (n-1)*stride+width <= 16*1024*1024
                    and (offset + (n-1)*stride + width) <= size
                    and start+size <= doc["buffers"][0]["byteLength"])
            f.seek(debut+start+offset)
            raw = f.read((n-1)*stride+width)
            require(len(raw) == (n-1)*stride+width)
            return n, raw, stride, code
        for node in doc.get("nodes", []):
            nom = node.get("name")
            if nom not in noms:
                continue
            require(nom not in donnees and type(node.get("mesh")) is int
                    and 0 <= node["mesh"] < len(doc["meshes"]))
            mesh = doc["meshes"][node["mesh"]]
            oui = False
            for primitive in mesh.get("primitives", []):
                if primitive.get("mode", 4) != 4:
                    continue
                uv = primitive.get("attributes", {}).get("TEXCOORD_1")
                if uv is None:
                    continue
                n, raw, stride, code = accessor(uv, "VEC2", {5126: ("<2f", 8)}, 250000)
                # The exporter writes the layer as an ordinary non-normalized float.
                pos = primitive.get("attributes", {}).get("POSITION")
                require(type(pos) is int and 0 <= pos < len(doc["accessors"])
                        and type(doc["accessors"][pos].get("count")) is int
                        and doc["accessors"][pos]["count"] == n)
                codes_uv = [struct.unpack_from(code, raw, k*stride)[0] for k in range(n)]
                require(all(math.isfinite(x) for x in codes_uv))
                if "indices" in primitive:
                    ni, ri, si, ci = accessor(primitive["indices"], "SCALAR",
                                              {5121: ("<B",1),5123: ("<H",2),5125: ("<I",4)}, 750000)
                    indices = [struct.unpack_from(ci, ri, k*si)[0] for k in range(ni)]
                else:
                    indices = range(n)
                require(len(indices)%3 == 0 and all(0 <= i < n for i in indices))
                oui |= any(all(abs(codes_uv[indices[k+j]]-2.) <= .0001 for j in range(3))
                           for k in range(0,len(indices),3))
            donnees[nom] = oui
    return donnees


def verifier_bois(cle, plan, assets):
    lignes = finitions_series(cle, plan)
    if not lignes:
        return
    noms = {r["serie"] for r in lignes}
    trouve = {}
    paths = [assets / (cle + ".glb")]
    if plan.get("mobilier"):
        paths.append(assets / (cle + "_series.glb"))
    for path in paths:
        try:
            banque = bois_glb(path, noms)
        except (KeyError, IndexError, TypeError, AttributeError, OverflowError, struct.error, OSError) as exc:
            raise ValueError(f"invalid wood finish asset: {cle}") from exc
        if trouve.keys() & banque.keys():
            raise ValueError(f"ambiguous wood finish series: {cle}")
        trouve.update(banque)
    if set(trouve) != noms or not all(trouve.values()):
        raise ValueError(f"series finish without wood layer 2 triangle: {cle}")


def adresse(cle, p):
    expected = identifiant(cle)
    if not isinstance(p, dict) or not REQUIS <= p.keys() or p["format"] != "aincrad.interieur/1":
        raise ValueError(f"invalid room plan: {cle}")
    if type(p["id"]) is not int or p["id"] != expected:
        raise ValueError(f"ID / key mismatch: {cle} ({p['id']} != {expected})")
    if p.get("issues") or p.get("traverses") or "porche" in p:
        raise ValueError(f"new rooms currently support one independent doorway: {cle}")
    if not finies(p["seuil"], 2) or not finies(p["dehors"], 2) or abs(math.hypot(*p["dehors"]) - 1) > 1e-4:
        raise ValueError(f"invalid exterior doorway: {cle}")
    if not finies(p["centre"], 3) or p["centre"][1] < 100:
        raise ValueError(f"missing isolated interior origin: {cle}")
    if not isinstance(p["nom"], str) or not p["nom"].strip() or not isinstance(p["rue"], str) or not p["rue"].strip():
        raise ValueError(f"missing room identity: {cle}")
    if not p["pieces"] or not p["vues"] or not p["stations"]:
        raise ValueError(f"missing room map / viewpoints: {cle}")
    for champ in ("recul", "portee", "largeur_entree", "largeur_sortie", "accueil"):
        if champ in p and (type(p[champ]) not in (int, float) or not math.isfinite(p[champ]) or p[champ] <= 0):
            raise ValueError(f"invalid {champ}: {cle}")
    if p["recul"] > min(8.0, p.get("portee", 4.48)):
        raise ValueError(f"arrival is outside the interaction range: {cle}")
    if "ancre" in p and not finies(p["ancre"], 3):
        raise ValueError(f"invalid internal exit point: {cle}")
    if "normale" in p and (not finies(p["normale"], 2) or abs(math.hypot(*p["normale"])-1)>1e-4):
        raise ValueError(f"invalid internal exit axis: {cle}")
    if "parcours" in p and (not isinstance(p["parcours"], list) or not p["parcours"]
                           or not all(finies(q, 2) or finies(q, 3) for q in p["parcours"])):
        raise ValueError(f"invalid walking QA route: {cle}")
    finitions_series(cle, p)
    return {k: p[k] for k in CHAMPS if k in p}


def construire(racine):
    monde = racine / "jeu" / "monde"
    assets = racine / "jeu" / "art" / "interieurs_001"
    base = json.loads((monde / "interieurs_001.json").read_text("utf-8"))
    ids = {int(p["id"]) for p in base["lieux"].values()}
    points = {}
    for cle, p in base["lieux"].items():
        ids.update(int(l["id"]) for l in p.get("issues", []))
        ids.update(int(l["id"]) for l in p.get("traverses", []))
        for lien in (p, *p.get("issues", []), *p.get("traverses", [])):
            if finies(lien.get("seuil"), 2):
                points[tuple(round(v, 4) for v in lien["seuil"])] = cle
    lieux = {}
    for f in sorted((monde / "interieurs_001_additions").glob("*.json")):
        cle = f.stem
        plan = json.loads(f.read_text("utf-8"))
        a = adresse(cle, plan)
        if a["id"] in ids or cle in base["lieux"]:
            raise ValueError(f"duplicated address: {cle}")
        ids.add(a["id"])
        point = tuple(round(v, 4) for v in a["seuil"])
        if point in points:
            raise ValueError(f"duplicated position: {cle} / {points[point]}")
        points[point] = cle
        if not (assets / (cle + ".glb")).is_file():
            raise ValueError(f"missing GLB asset: {cle}")
        if plan.get("mobilier") and (plan["mobilier"] != cle + "_series" or not (assets / (cle + "_series.glb")).is_file()):
            raise ValueError(f"invalid / missing furniture bank: {cle}")
        verifier_bois(cle, plan, assets)
        lieux[cle] = a
    return json.dumps({"format": FORMAT, "lieux": lieux}, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(",", ":")) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("racine", type=Path, nargs="?", default=Path(__file__).resolve().parents[2])
    parser.add_argument("--check", action="store_true", help="fail if the indexed addresses differ")
    args = parser.parse_args()
    contenu = construire(args.racine)
    cible = args.racine / "jeu" / "monde" / "interieurs_001_adresses.json"
    if args.check:
        if not cible.exists() or cible.read_text("utf-8") != contenu:
            parser.error("regenerate the address index")
    else:
        cible.write_text(contenu, encoding="utf-8", newline="\n")
    print(f"{len(json.loads(contenu)['lieux'])} supplementary addresses, {len(contenu.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
