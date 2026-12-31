"""Préparer/exécuter une file séquentielle de QA additive 001; aucune fusion automatique.

La preuve technique est distincte de l'examen visuel humain/agent. Chaque rendu
utilise le bureau Win32 isolé du projet et un profil de données unique.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import re
import os
import struct
import subprocess
import sys
import time
import zlib

from index_interieurs_additions import adresse, construire, identifiant

FORMAT = "aincrad.qa_interieurs_001/1"
PLANS = Path("jeu/monde/interieurs_001_additions")
ASSETS = Path("jeu/art/interieurs_001")
INDEX = Path("jeu/monde/interieurs_001_adresses.json")
GEOMETRIE = "controle_interieurs_001"
ACCES = "verifier_acces_001"
LAUNCHER = Path("outils/horunka/controle_isole.py")
BANC = Path("outils/plateau")
PHASES = (("geometrie", GEOMETRIE, None), ("marche", ACCES, None),
          ("jour", ACCES, 0), ("soir", ACCES, 1))
CAPTURES = {"rue", "facade", "arrivee", "plan", "fin_parcours", "sortie_interieure"}
BILAN = {GEOMETRIE: r"(?m)^Int.rieurs 001\s+(\d+) contr.les,\s*(\d+) .carts\s*$",
         ACCES: r"(?m)^Acc.s 001\s+(\d+) contr.les,\s*(\d+) .carts\s*$"}
ERREUR = re.compile(r"(?im)^\s*(?:SCRIPT ERROR|SHADER ERROR|ERROR|Parse Error|Shader compilation failed)\b")


def utc():
    return datetime.now(timezone.utc).isoformat()


def sauvegarder(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    # Écrire d'un bloc, y compris si un contrôleur consulte l'avancement.
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", "utf-8", newline="\n")
    temp.replace(path)


def lire(path):
    return json.loads(path.read_text("utf-8"))


def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], text=True, encoding="utf-8").strip()


def identite_repo(repo):
    # Refus des fichiers suivis modifiés : HEAD doit désigner les octets qui sont testés.
    # Les fragments/GLB sont hachés séparément pour distinguer aussi CRLF/LF.
    changements = git(repo, "status", "--porcelain", "--untracked-files=normal")
    if changements:
        raise ValueError("Le dépôt de QA doit avoir un état suivi propre; sauvegarder le candidat sur sa branche.")
    return git(repo, "rev-parse", "HEAD")


def cache_importe(repo, relatif):
    # Godot conserve un couple .scn/.md5. Une validation avec cache périmé
    # porterait sur une autre géométrie que le GLB remis.
    glb = repo / relatif
    import_config = glb.with_suffix(".glb.import")
    match = re.search(r'^path="res://(\.godot/imported/[^"/]+\.scn)"$', import_config.read_text("utf-8"), re.M)
    if not match:
        raise ValueError(f"Importer la scène dans Godot avant QA: {relatif}")
    scene = repo / "jeu" / match[1]
    md5 = scene.with_suffix(".md5")
    texte = md5.read_text("utf-8")
    for nom, source in (("source_md5", glb), ("dest_md5", scene)):
        with source.open("rb") as flux:
            digest = hashlib.file_digest(flux, "md5").hexdigest()
        if f'{nom}="{digest}"' not in texte:
            raise ValueError(f"Cache Godot périmé ou corrompu: {relatif}")
    return [p.relative_to(repo) for p in (import_config, scene, md5)]


def empreintes(repo, keys):
    chemins = {INDEX, Path("jeu/monde/interieurs_001.json"), Path("jeu/project.godot"), LAUNCHER,
              BANC / (GEOMETRIE + ".gd"), BANC / (ACCES + ".gd"), BANC / "cadrage_facade_001.gd",
              BANC / "index_interieurs_additions.py", BANC / "file_qa_interieurs_001.py"}
    for key in keys:
        plan = PLANS / (key + ".json")
        chemins.add(plan)
        banques = [ASSETS / (key + ".glb")]
        if lire(repo / plan).get("mobilier"):
            banques.append(ASSETS / (key + "_series.glb"))
        for glb in banques:
            chemins.add(glb)
            chemins.update(cache_importe(repo, glb))
    return {p.as_posix(): sha256(repo / p) for p in sorted(chemins)}


def captures_niveaux(plan):
    if int(plan.get("id", 0)) < 100001 or not plan.get("superpose", False):
        return set()
    niveaux = {float(a[4]) if len(a)>4 else 0. for a in plan["pieces"]}
    return {f"plan_niveau_{i}" for i in range(len(niveaux))}


def verifier_preconditions(repo, keys):
    if not keys or len(set(keys)) != len(keys):
        raise ValueError("Fournir au moins une clef unique")
    for key in keys:
        identifiant(key)
    texte = construire(repo)
    if (repo / INDEX).read_text("utf-8") != texte:
        raise ValueError("Manifeste non régénéré : exécuter index_interieurs_additions.py avant le banc")
    planifie = {}
    for key in keys:
        plan = lire(repo / PLANS / (key + ".json"))
        adresse(key, plan)
        if not plan.get("parcours"):
            raise ValueError(f"{key}: aucune preuve de marche complète prévue")
        vues = plan["vues"]
        if not isinstance(vues, dict) or any(
            not re.fullmatch(r"[A-Za-z0-9_-]+", vue) for vue in vues
        ):
            raise ValueError(f"{key}: noms de vues non portables")
        etiquettes = ["vue-" + vue if vue in CAPTURES else vue for vue in vues]
        niveaux = captures_niveaux(plan)
        if len(set(etiquettes)) != len(etiquettes) or set(etiquettes) & niveaux:
            raise ValueError(f"{key}: noms de vues ambigus après préfixage")
        planifie[key] = sorted(CAPTURES | set(etiquettes) | niveaux)
    return planifie


def commandes(repo, godot, sortie, keys, captures):
    phases = []
    for key in keys:
        for nom, script, soir in PHASES:
            rep = sortie / key / nom
            args = [sys.executable, "-B", str(repo / LAUNCHER), str(godot), str(rep),
                    "--projet", str(repo / "jeu"), "--script", str(repo / BANC / (script + ".gd")),
                    "--delai", "1800"]
            if soir is not None:
                args.append("--graphique")
            args += ["--", "--jouer", "--lieu=" + key, "--cadre=tout", "--profils=2",
                     "--soir=" + str(soir or 0), "--sans-lanterne",
                     "--sortie=" + (rep / "captures").as_posix()]
            if script == ACCES:
                args.append("--clavier")
            phases.append({"cle": key, "phase": nom, "script": script, "commande": args,
                           "dossier": f"{key}/{nom}", "captures": captures[key] if soir is not None else [],
                           "niveaux": sorted(int(v.rsplit("_",1)[-1]) for v in captures[key] if v.startswith("plan_niveau_")) if script==ACCES else []})
    return phases


def preparer(repo, godot, sortie, keys):
    repo, godot, sortie = repo.resolve(), godot.resolve(strict=True), sortie.resolve()
    if sortie == repo or repo in sortie.parents:
        raise ValueError("Les preuves QA doivent rester hors du dépôt")
    captures = verifier_preconditions(repo, keys)
    commit = identite_repo(repo)
    version = subprocess.check_output([str(godot), "--version"], encoding="utf-8", timeout=30).strip()
    if not version:
        raise ValueError("Version Godot non lisible")
    plan = {"format": FORMAT, "cree": utc(), "repo": str(repo), "commit": commit,
            "godot": str(godot), "godot_version": version, "godot_sha256": sha256(godot),
            "empreintes": empreintes(repo, keys), "cles": keys,
            "phases": commandes(repo, godot, sortie, keys, captures)}
    sortie.mkdir(parents=True, exist_ok=False)
    sauvegarder(sortie / "plan.json", plan)
    return plan


def comparer(plan, *, binaire=False, cle=None):
    repo = Path(plan["repo"])
    if identite_repo(repo) != plan["commit"]:
        raise ValueError("Révision du dépôt changée : refaire la file sur un nouveau dossier")
    for nom, attendu in plan["empreintes"].items():
        p = Path(nom)
        if cle is not None and (p.parent in (PLANS, ASSETS, Path("jeu/.godot/imported"))) and p.name.split(".",1)[0] not in (cle, cle + "_series"):
            continue
        if sha256(repo / nom) != attendu:
            raise ValueError(f"Octets modifiés depuis la préparation: {nom}")
    if binaire and sha256(Path(plan["godot"])) != plan["godot_sha256"]:
        raise ValueError("Exécutable Godot changé")


def png(path):
    # Vérifier toutes les CRC et la fin IEND. Une image tronquée n'est pas une preuve.
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or len(data)<45:
        return None
    i, dims, idat, fin = 8, None, False, False
    while i + 12 <= len(data):
        taille = struct.unpack_from(">I", data, i)[0]
        if i + taille + 12 > len(data):
            return None
        genre = data[i+4:i+8]
        bloc = data[i+4:i+8+taille]
        crc = struct.unpack_from(">I", data, i+8+taille)[0]
        if zlib.crc32(bloc) != crc:
            return None
        if i == 8:
            if genre != b"IHDR" or taille != 13:
                return None
            dims = struct.unpack_from(">II", data, i+8)
        idat = idat or genre==b"IDAT"
        i += taille + 12
        if genre == b"IEND":
            fin = taille==0 and i==len(data)
            break
    if not fin or not idat or dims != (1440,810):
        return None
    return {"sha256": hashlib.sha256(data).hexdigest(), "octets": len(data), "dimensions": list(dims)}


def bilan_phase(sortie, phase, *, verifie_empreintes=True):
    rep = sortie / phase["dossier"]
    etat_path = sortie / "etats" / (phase["cle"] + "-" + phase["phase"] + ".json")
    res = {"cle": phase["cle"], "phase": phase["phase"], "statut": "incomplet", "controles": 0,
           "ecarts": None, "images": {}, "preuves": {}, "motifs": []}
    if not etat_path.is_file():
        res["motifs"].append("aucun reçu d'exécution de la file")
        return res
    etat = lire(etat_path)
    res["recu"] = etat
    if not verifie_empreintes or etat.get("commande") != phase["commande"] or not etat.get("empreintes_verifiees"):
        res["motifs"].append("provenance des entrées non vérifiée")
    if etat.get("code") != 0:
        res["motifs"].append(f"code retour {etat.get('code')}")
    for fichier in ("sortie.log", "erreurs.log"):
        p = rep / fichier
        if not p.is_file():
            res["motifs"].append("journal manquant: " + fichier)
            continue
        h = sha256(p)
        res["preuves"][fichier] = h
        if etat.get("preuves", {}).get(fichier) != h:
            res["motifs"].append("journal différent du reçu: " + fichier)
    if (rep / "sortie.log").is_file() and (rep / "erreurs.log").is_file():
        stdout = (rep / "sortie.log").read_text("utf-8", errors="replace")
        stderr = (rep / "erreurs.log").read_text("utf-8", errors="replace")
        correspondances = re.findall(BILAN[phase["script"]], stdout)
        if len(correspondances) != 1:
            res["motifs"].append("bilan final unique absent")
        else:
            res["controles"], res["ecarts"] = map(int, correspondances[0])
            if res["controles"] <= 0 or res["ecarts"] != 0:
                res["motifs"].append("contrôles absents ou écarts")
        if ERREUR.search(stdout) or ERREUR.search(stderr):
            res["motifs"].append("erreur moteur signalée")
        if phase["script"] == ACCES and not re.search(r"(?m)^Seuil " + re.escape(phase["cle"]) + r"\s", stdout):
            res["motifs"].append("preuve du trajet de cette maison absente")
        if phase.get("niveaux"):
            niveaux = re.findall(r"(?m)^PLAN_NIVEAU " + re.escape(phase["cle"]) + r" (\d+) (-?[\d.]+)m (\d+) vol.es\s*$", stdout)
            res["niveaux"] = [{"niveau":int(i),"altitude":float(h),"volees":int(n)} for i,h,n in niveaux]
            if sorted(int(i) for i,_,_ in niveaux) != phase["niveaux"]:
                res["motifs"].append("compteurs de niveaux absents ou ambigus")
    for vue in phase["captures"]:
        nom = "2-" + phase["cle"] + "-" + vue + ".png"
        p = rep / "captures" / nom
        meta = png(p) if p.is_file() else None
        if meta is None:
            res["motifs"].append("capture absente ou dimension invalide: " + nom)
        elif etat.get("preuves", {}).get("captures/" + nom) != meta["sha256"]:
            res["motifs"].append("capture différente du reçu: " + nom)
        else:
            res["images"][nom] = meta
    res["statut"] = "refuse" if res["motifs"] else "technique_ok"
    return res


def recu_phase(sortie, plan, phase, debut, code, provenance, secondes):
    rep = sortie / phase["dossier"]
    chemins = [rep / "sortie.log", rep / "erreurs.log"]
    chemins += sorted((rep / "captures").glob("*.png"))
    preuves = {p.relative_to(rep).as_posix(): sha256(p) for p in chemins if p.is_file()}
    sauvegarder(sortie / "etats" / (phase["cle"] + "-" + phase["phase"] + ".json"),
                {"debut": debut, "fin": utc(), "duree_s": round(secondes, 3), "code": code,
                 "commit": plan["commit"], "commande": phase["commande"],
                 "empreintes_verifiees": provenance, "preuves": preuves})


@contextmanager
def verrou(sortie):
    chemin = sortie / "execution.lock"
    with chemin.open("x", encoding="utf-8") as f:
        f.write(str(os.getpid()))
    try:
        yield
    finally:
        chemin.unlink(missing_ok=True)


def executer(sortie, plan):
    with verrou(sortie):
        executer_file(sortie, plan)


def executer_file(sortie, plan):
    # Un seul processus de contrôle à la fois, aucun lancement d'éditeur/import ici.
    # Une tentative interrompue garde ses preuves; ne jamais écraser un dossier.
    comparer(plan, binaire=True)
    captures = verifier_preconditions(Path(plan["repo"]), plan["cles"])
    if plan["phases"] != commandes(Path(plan["repo"]), Path(plan["godot"]), sortie, plan["cles"], captures):
        raise ValueError("Commandes de la file modifiées ou dossier déplacé")
    bloquees = set()
    for phase in plan["phases"]:
        if phase["cle"] in bloquees:
            continue
        rep = sortie / phase["dossier"]
        if rep.exists():
            if bilan_phase(sortie, phase)["statut"] != "technique_ok":
                bloquees.add(phase["cle"])
            continue
        comparer(plan, cle=phase["cle"])
        debut, temps = utc(), time.monotonic()
        p = subprocess.run(phase["commande"], cwd=plan["repo"], capture_output=True, check=False)
        rep.mkdir(parents=True, exist_ok=True)
        (rep / "lanceur.stdout.log").write_bytes(p.stdout)
        (rep / "lanceur.stderr.log").write_bytes(p.stderr)
        try:
            comparer(plan, cle=phase["cle"])
        except (OSError, ValueError, subprocess.SubprocessError):
            recu_phase(sortie, plan, phase, debut, p.returncode, False, time.monotonic()-temps)
            raise
        recu_phase(sortie, plan, phase, debut, p.returncode, True, time.monotonic()-temps)
        resultat = bilan_phase(sortie, phase)
        print(phase["cle"], phase["phase"], resultat["statut"], flush=True)
        if resultat["statut"] != "technique_ok":
            bloquees.add(phase["cle"])


def agreger(sortie, plan):
    provenance = True
    limite = ""
    try:
        comparer(plan, binaire=True)
    except (OSError, ValueError, subprocess.SubprocessError) as e:
        provenance, limite = False, str(e)
    resultats = [bilan_phase(sortie, p, verifie_empreintes=provenance) for p in plan["phases"]]
    maisons = {}
    for key in plan["cles"]:
        phases = [p for p in resultats if p["cle"] == key]
        ok = provenance and all(p["statut"] == "technique_ok" for p in phases)
        maisons[key] = {"statut": "revue_visuelle_requise" if ok else "non_qualifie",
                        "controles": sum(p["controles"] for p in phases),
                        "images": sum(len(p["images"]) for p in phases), "phases": phases}
    rapport = {"format": FORMAT, "date": utc(), "commit": plan["commit"],
               "provenance_verifiee": provenance, "limite": limite,
               "validation_visuelle": False, "fusion_autorisee": False, "maisons": maisons}
    sauvegarder(sortie / "rapport.json", rapport)
    return rapport


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="action", required=True)
    q = sub.add_parser("planifier")
    q.add_argument("--repo", required=True, type=Path)
    q.add_argument("--godot", required=True, type=Path)
    q.add_argument("--sortie", required=True, type=Path)
    q.add_argument("cles", nargs="+")
    for op in ("executer", "agreger"):
        q = sub.add_parser(op)
        q.add_argument("sortie", type=Path)
    a = p.parse_args()
    try:
        if a.action == "planifier":
            plan = preparer(a.repo, a.godot, a.sortie, a.cles)
            print(f"{len(plan['cles'])} maisons; {len(plan['phases'])} commandes prévues, aucune exécutée")
            return 0
        sortie = a.sortie.resolve(strict=True)
        plan = lire(sortie / "plan.json")
        if plan.get("format") != FORMAT:
            raise ValueError("Format de file inconnu")
        if a.action == "executer":
            executer(sortie, plan)
        rapport = agreger(sortie, plan)
        for key, res in rapport["maisons"].items():
            print(key, res["statut"], res["controles"], "contrôles", res["images"], "images")
        return 0 if all(r["statut"] == "revue_visuelle_requise" for r in rapport["maisons"].values()) else 1
    except (OSError, ValueError, subprocess.SubprocessError, KeyError) as e:
        print(str(e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
