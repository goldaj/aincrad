#!/usr/bin/env python3
"""Atelier des cartes et volumes d’Aincrad. Utilisable hors connexion."""

import argparse
import csv
import sys
from pathlib import Path

from atelier.plateau import CARTE, TAILLES, Plateau, ecrire_json


def ajouter_cadre(p):
    origine = p.add_mutually_exclusive_group(required=True)
    origine.add_argument("--lieu", help="identifiant d’une fiche, p. ex. horunka")
    origine.add_argument("--objet", help="numéro d’emprise de cette édition, p. ex. E22379")
    origine.add_argument("--xy", type=float, nargs=2, metavar=("EST", "SUD"), help="centre en mètres")
    p.add_argument("--cote", type=int, default=250, choices=TAILLES, help="côté du carré en mètres")


def arguments():
    main = argparse.ArgumentParser(description=__doc__)
    main.add_argument("--carte", type=Path, default=CARTE, help="dossier de carte contenant atelier.json")
    sub = main.add_subparsers(dest="action", required=True)
    sites = sub.add_parser("inventaire", help="retrouver les identifiants des lieux")
    sites.add_argument("mot", nargs="?", default="", help="fragment de nom ou d’identifiant")
    extraction = sub.add_parser("extraire", help="produire une zone compatible avec le relevé du lecteur")
    ajouter_cadre(extraction)
    extraction.add_argument("--sortie", type=Path, required=True, help="fichier JSON de destination")
    tuiles = sub.add_parser("tuiles", help="préparer une retouche 2D sans écrire dans la carte")
    ajouter_cadre(tuiles)
    tuiles.add_argument("--marge", type=float, default=0, help="extension du cadre en mètres par côté")
    eclate = sub.add_parser("eclate", help="assembler une vue éclatée interactive hors connexion")
    eclate.add_argument("--serie", required=True, help="nom de série dans atelier.json, p. ex. tour")
    eclate.add_argument("--sortie", type=Path, required=True, help="fichier HTML de destination")
    volume = sub.add_parser("maquette", help="passer d’une zone métrique au format glTF 2.0 binaire")
    volume.add_argument(
        "--zone", type=Path, required=True, help="fichier JSON exporté par le lecteur ou l’outil"
    )
    volume.add_argument(
        "--profil", help="profil de quartier, p. ex. horunka. Sinon, sol et emprises seules"
    )
    volume.add_argument("--sortie", type=Path, required=True, help="fichier GLB de destination")
    volume.add_argument("--vue", type=Path, help="vue HTML autonome facultative")
    return main, main.parse_args()


def executer(args):
    p = Plateau(args.carte)
    if args.action == "maquette":
        from atelier.maquette import produire

        return produire(p, args.zone, args.profil, args.sortie, args.vue)
    if args.action == "eclate":
        from atelier.eclate import produire

        return produire(p, args.serie, args.sortie)
    if args.action == "inventaire":
        for ident, site in p.sites.items():
            if args.mot.casefold() in (ident + " " + site["titre"]).casefold():
                print(f"{ident:24} {site['x']:>8g} {site['y']:>8g}   {site['titre']} · {site['origine']}")
        return
    cadre = p.cadrer(lieu=args.lieu, objet=args.objet, xy=args.xy, cote=args.cote)
    if args.action == "tuiles":
        indices = list(p.tuiles(cadre, args.marge))
        if not indices:
            raise ValueError("Aucune tuile dans le cadre")
        print("Depuis le dossier fabrication de cette édition, pour un essai local")
        print("node --expose-gc rendu.cjs", *indices)
        return
    zone = p.extraire(cadre)
    ecrire_json(args.sortie, zone)

    def nombre(cle, nom):
        n = len(zone[cle])
        return f"{n} {nom}{'s' if n != 1 else ''}"

    print(f"{args.sortie} · {cadre.cote} m · {nombre('objets', 'emprise')} · {nombre('reperes', 'repère')}")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser, options = arguments()
    try:
        executer(options)
    except (OSError, ValueError, KeyError, csv.Error) as e:
        parser.error(str(e))
