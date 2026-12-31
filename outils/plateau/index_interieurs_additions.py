"""Build the small runtime address index from independently versioned rooms.

Usage: python -B outils/plateau/index_interieurs_additions.py [--check] [repository]
No Blender or Godot required. The index never stores room geometry or recipes.
"""
import argparse
import json
import math
import re
from pathlib import Path
import importlib.util
from functools import lru_cache

@lru_cache(maxsize=1)
def _verifier_finitions():
    spec=importlib.util.spec_from_file_location("finition_locale_001",Path(__file__).with_name("finition_locale_001.py"))
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.verifier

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
    if "finitions_locales" in p: _verifier_finitions()(p)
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
