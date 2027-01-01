"""Rebâtir les volumes du 004 à partir des recettes choisies, puis contrôler leurs raccords.

Sans sélection, ne modifier aucun fichier du jeu et vérifier les ressources.
La sélection par dépendance remonte les imports Python locaux, pas les
ressources artistiques lues au moyen d'un chemin construit à l'exécution.
"""
from argparse import ArgumentParser
import ast
from functools import lru_cache
import os
from pathlib import Path
import subprocess
import sys
import tempfile

from ateliers_004 import SCENES_004, module

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
FABRICATION = ("terrain", "berges", "carte", "lieux", *SCENES_004, "granit", "emprises")
ENTREES = {nom: module(nom) for nom in SCENES_004}
ENTREES.update(terrain="rovia_plan", berges="rovia_berges", carte="rovia_carte",
               lieux="rovia_lieux", granit="granit_blender", emprises="rovia_emprises")


@lru_cache(maxsize=None)
def imports(nom):
    for dossier in (ICI, ICI.parent / "horunka"):
        source = dossier / (nom + ".py")
        if source.is_file():
            break
    else:
        return set()
    modules = set()
    for noeud in ast.walk(ast.parse(source.read_bytes(), filename=str(source))):
        if isinstance(noeud, ast.ImportFrom) and noeud.module:
            modules.add(noeud.module.split(".")[0])
        if isinstance(noeud, ast.Import):
            modules.update(obj.name.split(".")[0] for obj in noeud.names)
    return modules


def dependances(nom):
    pile, lus = [nom], set()
    while pile:
        fichier = pile.pop()
        if fichier in lus:
            continue
        lus.add(fichier)
        pile.extend(imports(fichier) - lus)
    return lus


def lots(noms, modifications=()):
    reste = set(noms)
    for f in modifications:
        if f.suffix != ".py":
            raise ValueError(f"{f} · indiquer une source .py ou sélectionner les lots par leur nom")
        source = f.stem
        if source == "granit_plan":
            reste.add("granit")
        elif source == "rovia_lieux":
            # Point de vue seul. La recette met aussi à jour le plan en place.
            reste.add("lieux")
        else:
            cibles = {k for k, entree in ENTREES.items() if source in dependances(entree)}
            if not cibles:
                raise ValueError(f"Aucune recette ne dépend de {f}")
            reste.update(cibles)
    if "terrain" in reste:
        # Certaines recettes lisent les triangles, d'autres les axes du plan.
        reste.update(("berges", "carte", *SCENES_004))
        reste.discard("lieux")
    if reste.intersection(SCENES_004): reste.add("emprises")
    return [k for k in FABRICATION if k in reste]


def commandes(selection, blender, godot, plan, cache=None):
    python = [sys.executable, "-B"]
    for k in selection:
        if k not in SCENES_004 and k not in ("granit", "emprises"):
            yield python + [ICI / (ENTREES[k] + ".py")]
    # Un point ajouté en fin de plan peut échapper au contrôle de continuité
    # des indices déjà présents. Le signaler avant les exports de Blender.
    if godot and "lieux" in selection:
        yield [godot, "--headless", "--audio-driver", "Dummy", "--xr-mode", "off",
               "--path", RACINE / "jeu", "--script", ICI / "onglets_plan.gd", "--", "rovia"]

    def editer(fichier, *noms):
        return [blender, "--background", "--threads", "2", "-noaudio", "--factory-startup",
                "--python-exit-code", "1", "--python", ICI / fichier, "--", RACINE, *noms]

    objets = [k for k in selection if k in SCENES_004]
    # Blender conserve des maillages des scènes précédentes en mémoire.
    # Des lots courts bornent cette mémoire et partagent un registre en écriture.
    for i in range(0, len(objets), 3):
        yield editer("rovia_blender.py", *objets[i:i+3])
    if "granit" in selection:
        yield python + [ICI / "granit_plan.py", plan]
        yield editer("granit_blender.py", plan)
    if "emprises" in selection:
        yield python + [ICI / "rovia_emprises.py"] + (["--cache", cache] if cache else [])
    if godot:
        yield [godot, "--headless", "--audio-driver", "Dummy", "--xr-mode", "off",
               "--path", RACINE / "jeu", "--import"]
    yield python + [ICI / "verifier_quartiers.py"]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("noms", nargs="*", metavar="LOT",
                        help="Recettes accessibles · " + ", ".join(FABRICATION))
    parser.add_argument("--depuis", nargs="+", type=Path, default=[], help="Scripts aux recettes à reprendre")
    parser.add_argument("--tous", action="store_true", help="Reconstruire même les sources Blender")
    parser.add_argument("--simuler", action="store_true", help="Lister les travaux sans les lancer")
    parser.add_argument("--cache", type=Path, help="Dossier temporaire pour les projections inchangées du plan")
    parser.add_argument("--blender", default="blender")
    parser.add_argument("--godot", help="Importer aussi dans l'éditeur indiqué, sans fenêtre")
    args = parser.parse_args()
    if inconnus := set(args.noms) - set(FABRICATION):
        parser.error("Recettes inconnues · " + ", ".join(sorted(inconnus)))
    try:
        selection = lots(FABRICATION if args.tous else args.noms, args.depuis)
    except ValueError as exc:
        parser.error(str(exc))
    print("004 ·", ", ".join(selection) or "vérification seule", flush=True)
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="2", PYTHONDONTWRITEBYTECODE="1")
    with tempfile.TemporaryDirectory(prefix="granit-") as dossier:
        plan = Path(dossier) / "granit.json"
        for cmd in commandes(selection, args.blender, args.godot, plan, args.cache.resolve() if args.cache else None):
            print(subprocess.list2cmdline(cmd), flush=True)
            if args.simuler:
                continue
            with subprocess.Popen(cmd, cwd=RACINE, env=env, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT) as proc:
                erreur = False
                for ligne in proc.stdout:
                    erreur |= b"SCRIPT ERROR:" in ligne or b"ERROR:" in ligne
                    sys.stdout.buffer.write(ligne)
                if proc.wait() or erreur:
                    raise SystemExit(f"Échec du programme {cmd[0]}")


if __name__ == "__main__":
    main()
