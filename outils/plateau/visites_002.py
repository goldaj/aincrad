"""Rejouer les régions du 002 sur le même export Windows, un essai à la fois.

Emploie le bureau privé et les réglages de controle_isole. Journaux, sorties et
bilan restent dans le dossier d'essai hors du dépôt. Un code de sortie nul sans
bilan de visite ne constitue pas un succès.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import time

OUTILS = Path(__file__).resolve().parents[1]
VISITES = {
    "transferts": "--abords --transferts",
    "secteurs": "--abords --secteurs",
    "balcon": "--abords --balcon",
    "galerie": "--abords --galerie",
    "taran": "--abords --taran",
    "traverse": "--abords",
    "origine": "--ascension",
    "tour": "--ascension --labyrinthe",
    "annexes": "--ascension --labyrinthe --annexes",
    **{
        k: "--abords --" + k
        for k in (
            "parvis foret cuvette fourche marome boucles levant pont savane "
            "mare craie terrasses faluns oued confins jardin"
        ).split()
    },
    "charge": "--urbus --charge",
    "toits": "--urbus --toits",
}
# Une mesure propre à chaque trajet. Le code de sortie et le nombre de
# contrôles ne permettent pas seuls de détecter un argument ignoré.
TEMOINS = {
    "transferts": "voyage_201_conservation",
    "secteurs": "secteurs_joints",
    "balcon": "balcon_trouee_vers_urbus",
    "galerie": "maison_vers_nef_retour_marche",
    "taran": "taran_acces_taran",
    "traverse": "depart_248_reprise",
    "origine": "tour_20_aller_battant",
    "tour": "lab_20_aller_borne_003",
    "annexes": "branches_002_20_libres",
    "parvis": "parvis_acces_parvis",
    "foret": "foret_premier_contact_tour",
    "cuvette": "cuvette_acces_cuvette",
    "fourche": "fourche_acces_fourche",
    "marome": "forge_retour_marche",
    "boucles": "boucles_retour_marche",
    "levant": "falun_retour_pose_rose",
    "pont": "patures_raccord_pont",
    "savane": "savane_raccord_ouest",
    "mare": "mare_acces_mare",
    "craie": "craie_acces_craie",
    "terrasses": "terrasses_verger",
    "faluns": "faluns_acces_faluns",
    "oued": "oued_acces_oued",
    "confins": "confins_acces_confins",
    "jardin": "jardin_acces_jardin",
    "charge": "urbus_contacts_debut_2",
    "toits": "urbus_pose_toiture_ouest",
}
DELAIS = {
    "traverse": 2400,
    "origine": 1800,
    "tour": 1800,
    "annexes": 1500,
    "faluns": 1500,
}


def empreinte(p):
    with p.open("rb") as f:
        h = hashlib.sha256()
        for bloc in iter(lambda: f.read(2**20), b""):
            h.update(bloc)
        return h.hexdigest()


def etat(programme):
    return {f.name: empreinte(f) for f in (programme, programme.with_suffix(".pck"))}


def rapport_de_visite(rep, temoin, n):
    fichiers = list(rep.rglob("resultat.json"))
    if len(fichiers) != 1:
        return False
    try:
        detail = json.loads(fichiers[0].read_bytes())
    except (OSError, ValueError):
        return False
    return (
        isinstance(detail, dict)
        and detail.get("total") == n
        and detail.get("echecs") == []
        and detail.get("rendu") is False
        and isinstance(detail.get("mesures"), dict)
        and detail["mesures"].get(temoin) is True
    )


def resultat(rep, code, nom):
    def lire(nom):
        p = rep / nom
        return (
            p.read_text(encoding="utf-8-sig", errors="replace") if p.is_file() else ""
        )

    sortie, erreurs = lire("sortie.log"), lire("erreurs.log")
    bilans = re.findall(r"^BILAN (\d+) contrôles?, (\d+) écarts?\.\s*$", sortie, re.M)
    n, ecarts = map(int, bilans[0]) if len(bilans) == 1 else (0, None)
    alertes = re.findall(
        r"^(?:ECHEC\b|(?:SCRIPT |SHADER )?ERROR:)", sortie + "\n" + erreurs, re.M
    )
    temoin = TEMOINS[nom]
    conforme = rapport_de_visite(rep, temoin, n)
    return {
        "temoin": temoin,
        "rapport_conforme": conforme,
        "code": code,
        "controles": n,
        "ecarts": ecarts,
        "alertes": len(alertes),
        "ok": code == 0 and n > 0 and ecarts == 0 and not alertes and conforme,
    }


def ecrire(rep, bilan):
    visites = bilan["visites"]
    bilan["reussies"] = sum(v["ok"] for v in visites.values())
    bilan["ok"] = (
        bilan["complet"]
        and list(visites) == bilan["prevus"]
        and bilan["reussies"] == len(bilan["prevus"]) > 0
    )
    provisoire = rep / "bilan.tmp"
    provisoire.write_text(
        json.dumps(bilan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    provisoire.replace(rep / "bilan.json")


def verifier(programme, rep, noms):
    sys.path.insert(0, str(OUTILS / "horunka"))
    from controle_isole import lancer

    identite = etat(programme)
    bilan = {"fichiers": identite, "prevus": noms, "visites": {}, "complet": False}
    rep.mkdir(parents=True, exist_ok=False)
    ecrire(rep, bilan)
    for nom in noms:
        debut = time.monotonic()
        dossier = rep / nom
        dossier.mkdir()
        print(f"Ouverture de {nom}", flush=True)
        args = VISITES[nom].split()
        code = lancer(programme, dossier, args, DELAIS.get(nom, 1200), None, False)
        r = resultat(dossier, code, nom)
        r.update(secondes=round(time.monotonic() - debut, 2), arguments=args)
        bilan["visites"][nom] = r
        ecrire(rep, bilan)
        print(
            nom,
            r["controles"],
            "contrôles",
            "OK" if r["ok"] else "à revoir",
            "" if r["rapport_conforme"] else "rapport à vérifier",
            flush=True,
        )

    bilan["complet"] = etat(programme) == identite
    echecs = [k for k, r in bilan["visites"].items() if not r["ok"]]
    total = sum(v["controles"] for v in bilan["visites"].values())
    ecrire(rep, bilan)
    if not bilan["complet"]:
        print("Le programme ou le paquet a changé pendant les essais.", file=sys.stderr)
    print(
        f"{bilan['reussies']}/{len(noms)} visites réussies, {total} contrôles exécutés.",
        *echecs,
    )
    return int(not bilan["ok"])


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("programme", type=Path)
    cli.add_argument(
        "dossier", type=Path, help="Nouveau dossier de travail hors du dépôt"
    )
    cli.add_argument(
        "--seulement", nargs="+", choices=VISITES, help="Par défaut toutes les visites"
    )
    args = cli.parse_args()
    if os.name != "nt":
        cli.error("Le bureau isolé requiert Windows et pywin32.")
    rep = args.dossier.resolve()
    if rep.is_relative_to(OUTILS.parent) or rep.exists():
        cli.error("Choisir un nouveau dossier de mesures en dehors du dépôt.")
    noms = list(dict.fromkeys(args.seulement or VISITES))
    return verifier(args.programme.resolve(strict=True), rep, noms)


if __name__ == "__main__":
    raise SystemExit(main())
