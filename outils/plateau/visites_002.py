"""Rejouer les régions du 002, du 003 ou du 004 sur le même export Windows, un essai à la fois.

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
VISITES_002 = tuple(VISITES)
VISITES_003 = {
    "stations": "--zumfut",
    "rues": "--zumfut --route --rues",
    "atelier": "--zumfut --atelier",
    "passerelles": "--zumfut --ponts",
    "camp": "--zumfut --camp",
    "grottes": "--zumfut --grottes",
    "cretes": "--zumfut --cretes",
    "anse": "--zumfut --anse",
    "embranchements": "--zumfut --sombre --annexes",
    "sombre": "--zumfut --sombre",
    "voies": "--zumfut --route",
}
VISITES.update(VISITES_003)
COUVERTURES_004 = (512, 538, 519, 545, 559, 572, 590, 591)
ESCALES_004 = (502, 505, 527, 536, *COUVERTURES_004, 547, 551, 554, 558,
               573, 574, 575, 533, 576, 577, 579,
               580, 581, 582, 583, 584, 528, 585, 586, 587, 588, 589, 592)
VISITES_004 = {
    "barque": "--rovia --porte",
    "canaux": "--rovia --carte",
    "escales": "--rovia --carte --vol --vues=" + ",".join(map(str, ESCALES_004)),
    "conduits": "--rovia --trajets",
    "refuges": "--rovia --granit --salles --niveaux=10,18",
    "granit": "--rovia --granit",
}
VISITES.update(VISITES_004)
# Garder « continu » pour l'export 0.7.0. Sur les quatre étages, employer
# « continu_004 » dont les témoins exigent la traversée de la porte à la barque.
VISITES["continu_004"] = "--ascension --continu"
VISITES["continu"] = "--ascension --continu"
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
    "stations": "bois_441_appui",
    "rues": "voie_27_1_marche",
    "atelier": "volée_atelier_retour_place",
    "passerelles": "passerelles_parcours",
    "camp": "tentes_sud_parcours",
    "grottes": "deux_sous_sols_parcours",
    "cretes": "sources_parcours",
    "anse": "belvedere_parcours",
    "embranchements": "branches_003_20_libres",
    "sombre": "sombre_01_retour_sortie",
    "voies": "voie_13_1_marche",
    "continu": [
        "continu_002_aller_marche", "continu_003_aller_marche",
        "sombre_20_aller_porte_fermee", "sombre_01_retour_sortie",
        "continu_003_retour_marche", "lab_20_aller_retour_002",
        "continu_002_retour_marche", "tour_20_aller_retour_sommet",
        "tour_01_retour_retour_001",
    ],
}
TEMOINS.update({
    "barque": ["rovia_borne_004", "rovia_liberation_003", "rovia_retour_003"],
    "canaux": ["rovia_onglets_et_titres", "canaux_501_appui", "canaux_537_plan",
               "canaux_540_regard", "canaux_527_mini", "canaux_536_charge",
               "canaux_565_zoom", "canaux_568_plateau", "rovia_destinations"],
    "escales": ["canaux_%d_vol_pose" % n for n in ESCALES_004]
               + ["canaux_573_coupe_plan", "canaux_574_coupe_mini", "canaux_533_coupe_plan",
                  "canaux_579_coupe_mini", "canaux_580_coupe_plan", "canaux_584_sous_la_fourche",
                  "canaux_584_tronc_sans_palier", "canaux_585_coupe_mini", "canaux_586_coupe_plan",
                  "canaux_587_coupe_mini", "canaux_%d_halte" % ESCALES_004[-1]]
               + ["canaux_%d_plancher_village" % n for n in (585, 586, 587)]
               + ["canaux_%d_%s" % (n, test) for n in COUVERTURES_004
                  for test in ("plafond", "dessus", "sous_abri")]
               + ["canaux_558_plafond", "canaux_512_quai_couvert", "canaux_538_quai_couvert",
                  "canaux_589_pont_calfats", "canaux_589_hangar",
                  "canaux_590_belvedere", "canaux_590_coupe_plan",
                  "canaux_591_grumes", "canaux_591_coupe_mini", "canaux_592_grumes"],
    "conduits": ["rive_00_0_parcours", "rive_06_1_parcours", "rive_11_0_bief_117",
                 "rive_11_1_bief_240", "rive_34_1_parcours", "rive_43_0_parcours",
                 "rive_48_0_cote_11", "rive_52_1_parcours", "rive_53_0_cote_39",
                 "rive_55_1_cote_16", "rive_56_1_parcours", "rive_57_0_cote_35",
                 "rive_63_0_cote_15", "rive_65_1_parcours", "rive_66_1_cote_02",
                 "rive_67_0_cote_12", "rive_68_0_cote_102", "rive_69_1_parcours",
                 "rive_70_0_cote_17", "rive_71_0_cote_38", "rive_72_1_cote_04",
                 "rive_73_1_parcours", "rive_74_0_cote_06", "rive_75_1_parcours",
                 "rive_76_0_cote_09", "rive_77_0_cote_11", "rive_78_1_cote_18",
                 "rive_79_0_cote_05", "rive_80_1_parcours", "rive_81_0_cote_55", "rive_81_1_cote_03", "rive_82_0_cote_10",
                 "rive_83_1_cote_04", "rive_84_1_parcours", "rovia_itineraires"]
                + ["rive_%02d_%d_appui_continu" % (i, s) for i in (19, 20, 78, 79, 80, 81, 82, 83, 84) for s in (0, 1)],
    "refuges": ["granit_10_salle", "granit_18_revenir", "granit_18_fermeture"],
    "granit": ["granit_20_aller_porte_fermee", "granit_20_aller_halte_haute",
               "granit_01_retour_sortie"],
    "continu_004": [
        "continu_002_aller_marche", "continu_003_aller_marche",
        "sombre_20_aller_borne_004", "continu_004_aller_marche",
        "granit_20_aller_porte_fermee", "granit_01_retour_sortie",
        "continu_004_retour_marche", "sombre_20_aller_retour_003",
        "sombre_01_retour_sortie", "continu_003_retour_marche",
        "lab_20_aller_retour_002", "continu_002_retour_marche",
        "tour_20_aller_retour_sommet", "tour_01_retour_retour_001",
    ],
})
DELAIS = {
    "continu_004": 10800,
    "canaux": 5400,
    "conduits": 10800,
    "escales": 2400,
    "granit": 3600,
    "traverse": 2400,
    "origine": 1800,
    "tour": 1800,
    "annexes": 1500,
    "faluns": 1500,
    "sombre": 1800,
    "voies": 3600,
    "continu": 5400,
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
        and all(
            detail["mesures"].get(cle) is True
            for cle in ([temoin] if isinstance(temoin, str) else temoin)
        )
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
    choix = cli.add_mutually_exclusive_group()
    choix.add_argument(
        "--plateau", choices=["002", "003", "004"], default="002", help="Série complète (002 par défaut)"
    )
    choix.add_argument(
        "--seulement", nargs="+", choices=VISITES, help="Trajets nommés, continu pour 0.7.0 ou continu_004 pour les quatre plateaux"
    )
    args = cli.parse_args()
    if os.name != "nt":
        cli.error("Le bureau isolé requiert Windows et pywin32.")
    rep = args.dossier.resolve()
    if rep.is_relative_to(OUTILS.parent) or rep.exists():
        cli.error("Choisir un nouveau dossier de mesures en dehors du dépôt.")
    serie = {"002": VISITES_002, "003": VISITES_003, "004": VISITES_004}[args.plateau]
    noms = list(dict.fromkeys(args.seulement or serie))
    return verifier(args.programme.resolve(strict=True), rep, noms)


if __name__ == "__main__":
    raise SystemExit(main())
