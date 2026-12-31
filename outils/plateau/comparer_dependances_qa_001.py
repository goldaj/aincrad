"""Comparaison hors ligne de deux plans QA; aucune validation visuelle."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path, PurePosixPath
import re
import sys

from staging_candidats_001 import git, revision, sha, lire, ecrire, fichier_sha, INDEX
from index_interieurs_additions import identifiant

FORMAT = "aincrad.comparaison_dependances_qa_001/1"
QA_FORMAT = "aincrad.qa_interieurs_001/1"
QA = (
    "outils/horunka/controle_isole.py",
    "outils/plateau/controle_interieurs_001.gd",
    "outils/plateau/verifier_acces_001.gd",
    "outils/plateau/cadrage_facade_001.gd",
    "outils/plateau/index_interieurs_additions.py",
    "outils/plateau/file_qa_interieurs_001.py",
)
PLANS = PurePosixPath("jeu/monde/interieurs_001_additions")
ASSETS = PurePosixPath("jeu/art/interieurs_001")
CACHE = PurePosixPath("jeu/.godot/imported")
CLE = r"(?:e[0-9]{5}|[rl][0-9]{4})"


def autre_maison(nom, cle):
    p = PurePosixPath(nom)
    expression = (
        CLE + r"\.json" if p.parent == PLANS else
        CLE + r"(?:_series)?\.glb(?:\.import)?" if p.parent == ASSETS else
        CLE + r"(?:_series)?\.glb-[0-9a-f]{32}\.(?:scn|md5)" if p.parent == CACHE else
        r"(?!)"
    )
    return bool(re.fullmatch(expression, p.name)) and p.name.split(".", 1)[0] not in (cle, cle + "_series")


def arbre(repo, commit, cle):
    # Tous les fichiers de jeu suivis (scripts, scènes, shaders, textures,
    # modèles du monde, réglages, remaps, UID, etc.) sans hypothèse sur le
    # graphe de dépendances dynamique de Godot. Seules les pièces d'autres
    # instances additives et le registre sont séparées.
    data = git(repo, "ls-tree", "-r", "-z", commit, "--", "jeu", *QA, brut=True)
    visibles, autres = {}, {}
    for line in data.split(b"\0"):
        if not line:
            continue
        meta, name = line.decode("utf-8").split("\t", 1)
        if name == INDEX:
            continue
        target = autres if autre_maison(name, cle) else visibles
        target[name] = meta
    return visibles, autres


def changements(a, b):
    return [{"chemin": k, "lot": a.get(k), "isole": b.get(k)}
            for k in sorted(a.keys() | b.keys()) if a.get(k) != b.get(k)]


def empreinte(obj):
    return sha(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def contenu(repo, commit, chemin):
    return git(repo, "show", commit + ":" + str(chemin), brut=True)


def registre(repo, commit, cle):
    r = json.loads(contenu(repo, commit, INDEX))
    if r.get("format") != "aincrad.adresses_interieurs/1":
        raise ValueError("Format registre inconnu")
    lieux = r["lieux"]
    cible = lieux[cle]
    if cible.get("id") != identifiant(cle):
        raise ValueError("Identité adresse incohérente")
    x, z = cible["seuil"]
    voisins = {}
    for k, v in lieux.items():
        if k != cle and math.dist(v["seuil"], [x, z]) <= 32.0:
            voisins[k] = v
    return lieux, cible, voisins


def raw_requis(repo, commit, cle):
    plan = str(PLANS / (cle + ".json"))
    c = json.loads(contenu(repo, commit, plan))
    if c.get("id") != identifiant(cle):
        raise ValueError("Identité plan incohérente")
    req = set(QA) | {plan, "jeu/project.godot", "jeu/monde/interieurs_001.json"}
    for banque in [cle] + ([cle + "_series"] if c.get("mobilier") else []):
        glb = str(ASSETS / (banque + ".glb"))
        config = glb + ".import"
        m = re.search(r'^path="res://(\.godot/imported/[^"/]+\.scn)"$',
                      contenu(repo, commit, config).decode("utf-8"), re.M)
        if not m:
            raise ValueError("Remap scène non reconnu : " + config)
        scn = "jeu/" + m[1]
        req |= {glb, config, scn, scn[:-4] + ".md5"}
    return req


def profil(plan, cle):
    phases = {}
    for p in plan.get("phases", []):
        if p.get("cle") != cle:
            continue
        nom = p["phase"]
        if nom in phases:
            raise ValueError("Phase dupliquée")
        cmd = p["commande"]
        sep = cmd.index("--")
        # Accepte les chemins différents, mais pas un changement d'options,
        # de profil, d'heure, de cadrages, de script ou de contrôles.
        phases[nom] = {"script":p["script"], "graphique":"--graphique" in cmd[:sep],
                       "options":[v for v in cmd[sep + 1:] if not v.startswith("--sortie=")],
                       "captures":p.get("captures", []), "niveaux":p.get("niveaux", [])}
    if set(phases) != {"geometrie","marche","jour","soir"}:
        raise ValueError("Il faut les quatre phases projetées, même si deux seulement seront rejouées")
    return phases


def preuves(repo, plan, cle):
    if plan.get("format") != QA_FORMAT or cle not in plan.get("cles", []):
        raise ValueError("Plan QA/clef incorrect")
    c = plan["commit"]
    if not re.fullmatch(r"[a-f0-9]{40}", c) or revision(repo, c) != c:
        raise ValueError("Commit QA inaccessible")
    visibles, autres = arbre(repo, c, cle)
    lieux, cible, voisins = registre(repo, c, cle)
    requis = raw_requis(repo, c, cle)
    raw = {k:v for k,v in plan["empreintes"].items()
           if k != INDEX and not autre_maison(k, cle)}
    manquants = requis - raw.keys()
    if manquants:
        raise ValueError("Empreintes QA manquantes: " + ", ".join(sorted(manquants)))
    if any(not isinstance(v,str) or not re.fullmatch(r"[a-f0-9]{64}",v)
           for v in [*raw.values(), plan["empreintes"][INDEX],plan["godot_sha256"]]):
        raise ValueError("SHA-256 QA invalide")
    return {"commit":c, "moteur":{"sha256":plan["godot_sha256"],"version":plan["godot_version"]},
            "arbre":visibles, "autres":autres, "registre":lieux, "adresse":cible,
            "voisins":voisins,"raw":raw,"profil":profil(plan,cle),
            "registre_sha256":plan["empreintes"][INDEX]}


def comparer(repo, lot, isole, cle):
    identifiant(cle)
    a, b = preuves(repo, lot, cle), preuves(repo, isole, cle)
    diff = {k:changements(a[k],b[k]) for k in ("arbre","raw","profil","moteur","voisins")}
    adresse = a["adresse"] == b["adresse"]
    techniques = adresse and not any(diff.values())
    contextes = changements(a["registre"], b["registre"])
    autres = changements(a["autres"], b["autres"])
    return {"format":FORMAT, "cle":cle, "lot_commit":a["commit"],"isole_commit":b["commit"],
            "empreintes_arbre":{"lot":empreinte(a["arbre"]),"isole":empreinte(b["arbre"])},
            "empreintes_raw":{"lot":empreinte(a["raw"]),"isole":empreinte(b["raw"])},
            "adresse_identique":adresse, "differences":diff,
            "autres_adresses_modifiees":contextes,"autres_maisons_modifiees":autres,
            "registre_brut_identique":a["registre_sha256"] == b["registre_sha256"],
            "identite_technique_mesuree":techniques,
            "contexte_global_a_revoir":bool(contextes or autres or a["registre_sha256"] != b["registre_sha256"]),
            "retest_obligatoire":True,"parite_visuelle_demontree":False,
            "fusion_autorisee":False,"publication_autorisee":False}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for nom in ("repo","lot","isole","sortie"):
        p.add_argument("--"+nom, type=Path, required=True)
    p.add_argument("--cle", required=True)
    a=p.parse_args()
    try:
        # Lecture seule des objets Git; jamais lire/écrire la copie de QA.
        if a.repo.resolve() == a.sortie.resolve() or a.repo.resolve() in a.sortie.resolve().parents:
            raise ValueError("Sortie hors dépôt obligatoire")
        r=comparer(a.repo,lire(a.lot),lire(a.isole),a.cle)
        r["plan_qa_sha256"]={"lot":fichier_sha(a.lot),"isole":fichier_sha(a.isole)}
        ecrire(a.sortie,r)
        print("Identité technique mesurée:",r["identite_technique_mesuree"],"/ Parité visuelle: non démontrée")
        return 0 if r["identite_technique_mesuree"] else 1
    except (OSError,ValueError,KeyError,TypeError) as e:
        print(str(e),file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
