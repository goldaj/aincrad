"""Publier dans un fichier de travail les trajets cotés des contrôles Python.

Le banc Godot les rejoue dans les deux sens. Aucun parcours n'est proposé
dans l'interface et aucune liste de test n'entre dans le jeu distribué.
"""
import argparse
import json
from math import dist, isfinite
from pathlib import Path


def ajouter(carnet, nom, trace, origine=(0., 0., 0.)):
    if nom in carnet or not nom.isidentifier() or len(trace) < 2:
        raise ValueError(f"Nom en double ou trajet incomplet pour {nom}")
    points = []
    for q in trace:
        p = [round(float(a+b), 5) for a,b in zip(origine,q,strict=True)]
        if len(p) != 3 or not all(isfinite(a) for a in p):
            raise ValueError(f"Coordonnées de {nom}")
        if points and dist(p[::2],points[-1][::2]) < .02:
            if abs(p[1]-points[-1][1]) > .05:
                raise ValueError(f"Saut vertical dans {nom}")
            continue
        points.append(p)
    if len(points)<2:
        raise ValueError(f"Trajet vide pour {nom}")
    carnet[nom] = points


def consigner(chemin, rang, carnet):
    if not carnet or rang not in range(1,101):
        raise ValueError("Étage ou sélection vide")
    doc = {"format":"aincrad.trajets/1","plateau":rang,"trajets":carnet}
    chemin.write_text(json.dumps(doc,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",
                       encoding="utf-8",newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sortie", type=Path)
    parser.add_argument("--galey", action="store_true")
    parser.add_argument("--jardins", action="store_true")
    parser.add_argument("--galeries", nargs="+", type=int)
    parser.add_argument("--marais", action="store_true")
    parser.add_argument("--talpha", action="store_true")
    parser.add_argument("--strates", action="store_true")
    parser.add_argument("--relais", action="store_true")
    parser.add_argument("--damier", action="store_true")
    args = parser.parse_args()
    traces = {}
    if args.galey:
        from stachion_galey_plan import ORIGINE, trajets
        for cle, ligne in trajets().items():
            ajouter(traces, "galey_"+cle, ligne, ORIGINE)
    if args.jardins:
        from stachion_jardins_controle import trajets as jardins
        for cle, ligne in jardins().items():
            ajouter(traces, "jardin_"+cle, ligne)
    if args.marais or args.talpha or args.strates or args.relais or args.damier:
        from relief_jeu import Relief
        terrain = Relief(Path(__file__).resolve().parents[2], "stachion")
    if args.marais:
        from stachion_marais_plan import SITES
        from stachion_marais_controle import monde
        for site, (repere, _, chemins, raccords) in SITES.items():
            for i, (_, ligne) in enumerate(chemins):
                voie = monde(repere, ligne)
                # Une amorce enfouie ne porte pas le pied. Seuls les tronçons
                # de raccord au terrain suivent la plus haute des deux faces.
                if i in raccords:
                    voie = [(x, max(y, terrain.hauteur(x,z)), z) for x,y,z in voie]
                ajouter(traces, f"{site.lower()}_{i}", voie)
    if args.talpha:
        from stachion_talpha_controle import trajets as talpha
        for cle, ligne in talpha(terrain.plan).items():
            ajouter(traces, "talpha_"+cle, [(x, terrain.hauteur(x, z), z) for x,z in ligne])
    if args.damier:
        from stachion_damier_plan import GRANDE_RUE, GALERIE, DETOURS, CHEMINS
        for i, voie in enumerate((GRANDE_RUE, GALERIE, *DETOURS)):
            ajouter(traces, "marches_"+str(i), voie)
        for cle, ligne in CHEMINS.items():
            ajouter(traces, "damier_"+cle.replace(" ", "_"), [(x,terrain.hauteur(x,z),z) for x,z in ligne])
    if args.strates:
        from stachion_strates_plan import ACCES, CENTRE, MONTEE, PASSAGE, RETOUR, axes
        u,v = axes(terrain.plan["voies"][14])
        detour = []
        (x1,z1),(x2,z2) = ACCES
        for x,y,z in [(0., -100., z1), (x1, -100., z1),
                      *MONTEE, *PASSAGE[1:], *RETOUR[1:],
                      (x2, -100., z2), (0., -100., z2)]:
            a,b = (k+i*x+j*z for k,i,j in zip(CENTRE,u,v,strict=True))
            detour.append((a,max(y,terrain.hauteur(a,b)),b))
        ajouter(traces, "strates", detour)
    if args.relais:
        from stachion_relais_controle import parcours
        fichier = terrain.nom.with_name("quartiers_stachion.json")
        chantier = json.loads(fichier.read_bytes())["chantiers"]["RelaisStachion"]
        halles, detours, haltes = parcours(terrain.plan, chantier)
        for cle, ligne, _, _ in halles:
            ajouter(traces, cle.replace(" ", "_"), ligne)
        for cle, ligne in detours+haltes:
            ajouter(traces, cle.replace(" ", "_"), [(x,terrain.hauteur(x,z),z) for x,z in ligne])
    if args.galeries:
        from galeries_plan import axes
        fichier = Path(__file__).resolve().parents[2]/"jeu/monde/stachion.json"
        lignes = axes(json.loads(fichier.read_bytes())["voies"])
        for voie in args.galeries:
            ajouter(traces, "galerie_"+str(voie), lignes[voie])
    consigner(args.sortie, 6, traces)
    print(len(traces), "trajets et", sum(map(len,traces.values())), "points cotés")


if __name__ == "__main__":
    main()
