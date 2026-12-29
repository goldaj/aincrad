"""Assembler une série verticale de plans et la diffuser sans serveur."""

import base64
import gzip
import json
import math
import re
from pathlib import Path

from .plateau import Plateau, lire_json

VUES = Path(__file__).resolve().parents[1] / "vues"


def autonome(modele, donnees, sortie):
    """Le modèle, son style et son script forment une page entièrement locale."""

    def source(nom):
        return (VUES / nom).read_text(encoding="utf-8").strip()

    marqueurs = {
        "@STYLE@": source("base.css") + "\n" + source(modele + ".css"),
        "@LOGIQUE@": source("integration.js") + "\n" + source(modele + ".js"),
        "@DONNEES@": json.dumps(donnees, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("&", "\\u0026"),
    }
    page = source(modele + ".html")
    for marqueur, valeur in marqueurs.items():
        if page.count(marqueur) != 1:
            raise ValueError(f"Gabarit invalide · {marqueur}")
        page = page.replace(marqueur, valeur)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(page + "\n", encoding="utf-8", newline="\n")


def valider(niveaux, diametre):
    """Un changement de plan ne doit pas détacher un palier ou déplacer l'axe du fût."""
    if len(niveaux) < 2 or not (math.isfinite(diametre) and diametre > 0):
        raise ValueError("Série ou diamètre invalide")
    cx, cy = niveaux[0]["fit"][:2]
    for i, p in enumerate(niveaux):
        k = p["key"]
        if not re.fullmatch(r"[a-z0-9-]+", k) or p["level"] != i + 1:
            raise ValueError(f"Niveau mal ordonné · {k}")
        if p["fit"][:2] != [cx, cy] or not (p["height"] > 0 and p["width"] > 0):
            raise ValueError(f"Axe ou dimension invalide · {k}")
        if len(p["spine"]) < 2 or len(p["stations"]) < 2:
            raise ValueError(f"Chemin de traversée incomplet · {k}")
        for chemin in [p["spine"], *p["annexes"]]:
            if len(chemin) < 2 or any(
                math.hypot(u - cx, v - cy) > diametre / 2 + 0.001 for u, v, *_ in chemin
            ):
                raise ValueError(f"Chemin hors gabarit ou incomplet · {k}")
        for x, y, w, h, _ in p["pieces"]:
            if not (
                w > 0
                and h > 0
                and math.hypot(abs(x - cx) + w / 2, abs(y - cy) + h / 2) <= diametre / 2 + 0.001
            ):
                raise ValueError(f"Salle hors gabarit ou invalide · {k}")
        # Tolérance de calcul uniquement (ex. 9,2 + 4,6 s’arrondit sous 13,8).
        if any(not p["h"] - 1e-9 <= z <= p["h"] + p["height"] + 1e-9 for x, y, z in p["spine"]):
            raise ValueError(f"Hauteur de passage incohérente · {k}")
        if p["prev"] != (niveaux[i - 1]["key"] if i else "") or p["next"] != (
            niveaux[i + 1]["key"] if i + 1 < len(niveaux) else ""
        ):
            raise ValueError(f"Lien de palier manquant · {k}")
        if i:
            precedent = niveaux[i - 1]
            if abs(precedent["h"] + precedent["height"] - p["h"]) > 0.001:
                raise ValueError(f"Décalage vertical · {k}")
            if precedent["spine"][-1][:2] != p["spine"][0][:2]:
                raise ValueError(f"Escalier décalé en plan · {k}")
        if abs(p["spine"][0][2] - p["h"]) > 0.001:
            raise ValueError(f"Entrée décalée en altitude · {k}")


def assembler(p: Plateau, serie: str):
    cfg = p.cfg["series"]
    if serie not in cfg:
        raise ValueError("Série inconnue. Séries disponibles · " + ", ".join(cfg))
    spec = cfg[serie]
    source = lire_json(p.donnees / "interieurs.json")["interiors"]
    niveaux = [source[k] for k in spec["niveaux"]]
    valider(niveaux, spec["diametre"])
    # Le catalogue compilé porte la sélection d'appuis de l'édition.
    # Il est lu comme du JSON strict, sans exécuter de JavaScript.
    raw = (p.donnees / "atlas.js").read_text(encoding="utf-8-sig")
    if raw.startswith("window.EDITION="):
        charge = json.loads(raw.removeprefix("window.EDITION=").strip().removesuffix(";"))
        carte = json.loads(gzip.decompress(base64.b64decode(charge, validate=True)))
        if carte["edition"] != p.cfg["edition"]:
            raise ValueError("Édition du catalogue différente du plateau")
        # Mêmes identifiants L que dans les fiches du disque. Le catalogue
        # compact ne reprend que les lectures utilisées par des repères.
        dernier = max((i for q in niveaux for i in q["sources"]), default=0)
        lectures = [None] * dernier
        for i in range(dernier):
            t = carte["refs"].get(f"L{i+1:03}")
            if t:
                lectures[i] = {"repere": t["passage"]}
        atlas = dict(interieurs=carte["interieurs"], cotes=carte["cotes_interieures"], lectures=lectures)
    else:
        atlas = json.loads(raw.split("window.ATLAS=", 1)[-1].strip().removesuffix(";"))
    for q in niveaux:
        if atlas["interieurs"].get(q["key"]) != q:
            raise ValueError(f"Plan périmé dans le lecteur · {q['key']}. Recompiler le catalogue de cette édition.")
    cotes = {}
    passages = {}
    for q in niveaux:
        for code in q["dims"]:
            t = atlas["cotes"][code]
            cotes[code] = {k: t[k] for k in ("dimension", "lecture", "origine", "statut", "passage")}
        for n in q["sources"]:
            passage = atlas["lectures"][n - 1]
            if not passage:
                raise ValueError(f"Appui manquant · L{n:03}")
            passages[n] = passage["repere"]
    hauteur = round(niveaux[-1]["h"] + niveaux[-1]["height"] - niveaux[0]["h"], 3)
    return dict(
        serie=serie,
        titre=spec["titre"],
        diametre=spec["diametre"],
        hauteur=hauteur,
        etage=p.cfg["etage"],
        edition=p.cfg["edition"],
        niveaux=niveaux,
        cotes=cotes,
        passages=passages,
        registre=p.cfg["registre"],
    )


def produire(p, serie, sortie):
    data = assembler(p, serie)
    autonome("eclate", data, sortie)
    print(f"{sortie} · {len(data['niveaux'])} niveaux · {data['hauteur']:g} m de haut")
