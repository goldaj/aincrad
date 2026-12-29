"""Regrouper les triangles de contact du 002 en secteurs indépendants de la vue."""

import argparse
import json
from collections import defaultdict
import mmap
from pathlib import Path
from struct import Struct, unpack_from
import zlib

from couture_002 import exiger, triangles

ENTETE = Struct("<4sIII")
INDEX = Struct("<iiIII")
TRIANGLE = Struct("<9f")
PAS = 32
DEBORD = 25
# Inclure explicitement les coques ordinaires. Les volées adaptées à la
# marche et la galerie escamotable gardent leur propre cycle d’activation.
RELIEFS = ("vallee", "ouest", "sud", "levant", "bassin", "defile", "chaussee", "brume", "falun", "centre", "flanc", "dunes", "sables", "talweg")
APPUIS = {
    "vallee": ("Appuis", "AppuisNef"),
    **{nom: ("Appuis" + nom.capitalize(),) for nom in
       ("ouest", "sud", "marome", "cuvette", "foret", "taran", "mare", "craie", "terrasses", "oued", "jardin", "tranche")},
}
# Coordonnée réservée hors du disque. Les rares grandes parois et le
# périmètre restent actifs sans imposer leur largeur à tous les secteurs.
FIXE = (0x7FFFFFFF, 0x7FFFFFFF)


def lister(racine, plan=None):
    lots = defaultdict(bytearray)
    dossier = racine / "jeu/art/urbus"
    fichiers = {f.stem for f in dossier.glob("*.glb")}
    exiger((set(RELIEFS) | set(APPUIS)) <= fichiers, "Banque du 002 absente")
    for banque in sorted(fichiers):
        chemin = dossier / (banque + ".glb")
        with (
            chemin.open("rb") as f,
            mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as glb,
        ):
            n = unpack_from("<I", glb, 12)[0]
            doc = json.loads(glb[20:20+n])
            coques = {o["name"] for o in doc["nodes"] if "mesh" in o
                      and o.get("name", "").startswith("Appuis")
                      and not o["name"].startswith(("AppuisVolee", "AppuisGalerie"))}
            attendues = set(APPUIS.get(banque, ()))
            exiger(coques == attendues, f"Contacts à déclarer dans {banque} : {coques ^ attendues}")
            terrain = any(o.get("name", "").startswith("Relief_") and not o["name"].endswith("_Fond")
                          for o in doc["nodes"])
            exiger(terrain == (banque in RELIEFS), f"Déclaration du terrain de {banque}")
            noms = (("Relief",) if banque in RELIEFS else ()) + APPUIS.get(banque, ())
            for nom in noms:
                compte = 0
                for (a, b, c), _, _ in triangles(glb, nom, sans_fond=True):
                    x = min(a[0], b[0], c[0])
                    z = min(a[2], b[2], c[2])
                    grand = (max(a[0], b[0], c[0]) - x > DEBORD
                             or max(a[2], b[2], c[2]) - z > DEBORD)
                    exiger(not grand or nom != "Relief", "Triangle de terrain hors marge")
                    cle = FIXE if grand else (int(x // PAS), int(z // PAS))
                    # Même ordre que Godot à l’import glTF. Une seule
                    # copie de chaque face, sans coupe ni interpolation.
                    lots[cle].extend(TRIANGLE.pack(*a, *c, *b))
                    compte += 1
                exiger(compte > 0, f"Contacts absents de {banque} : {nom}")
    from troncs_002 import inserer, patrons
    if plan is None:
        plan = json.loads((racine / "jeu/monde/urbus.json").read_text(encoding="utf-8"))
    exiger(plan["futs"] == patrons(), "Coques de secours des troncs")
    n = inserer(plan["motifs"], lots, PAS, DEBORD)
    exiger(n > 0, "Aucun tronc de forêt")
    print(n, "troncs dans les secteurs")
    return lots


PARTIE = 40 * 1024 * 1024


def morceau(chemin, i):
    return chemin.with_stem(f"{chemin.stem}_{i:02}") if i else chemin


def produire(racine, verifier=False, plan=None):
    lots = lister(racine, plan)
    chemin = racine / "jeu/monde/sol_urbus.bin"
    entete = ENTETE.pack(b"SU05", PAS, DEBORD, len(lots))
    if verifier:
        # Deux versions de zlib peuvent produire des octets différents.
        contenu = bytearray()
        fins = set()
        partie = 0
        while morceau(chemin, partie).is_file():
            texte = morceau(chemin, partie).read_bytes()
            exiger(0 < len(texte) <= PARTIE, f"Taille de la partie {partie}")
            contenu.extend(texte)
            fins.add(len(contenu))
            partie += 1
        exiger(partie == 1 + len(list(chemin.parent.glob("sol_urbus_[0-9][0-9].bin"))),
               "Parties manquantes ou surnuméraires")
        exiger(contenu[: len(entete)] == entete, "Signature ou nombre de secteurs")
    else:
        contenu = bytearray(entete)
    debut = len(entete) + len(lots) * INDEX.size
    corps = bytearray()
    bornes = [0]
    for i, ((x, z), lot) in enumerate(sorted(lots.items())):
        if verifier:
            a, b, base, n, taille = INDEX.unpack_from(
                contenu, len(entete) + i * INDEX.size
            )
            exiger((a, b, base, taille) == (x, z, debut, len(lot)), f"Index {x}, {z}")
            exiger(
                zlib.decompress(contenu[base : base + n]) == lot, f"Contacts {x}, {z}"
            )
            debut += n
            fins.discard(debut)
        else:
            bloc = zlib.compress(lot, 3)
            offset = debut + len(corps)
            if offset+len(bloc)-bornes[-1] > PARTIE:
                exiger(len(bloc)<=PARTIE and offset>bornes[-1], "Secteur trop gros")
                bornes.append(offset)
            contenu += INDEX.pack(x, z, debut + len(corps), len(bloc), len(lot))
            corps.extend(bloc)
    if verifier:
        exiger(not fins and debut == len(contenu), "Fin de partie en plein secteur")
    else:
        contenu.extend(corps)
        bornes.append(len(contenu))
        for i,(a,b) in enumerate(zip(bornes, bornes[1:])):
            morceau(chemin, i).write_bytes(memoryview(contenu)[a:b])
    print(
        "Contacts 002",
        len(lots),
        "secteurs",
        sum(map(len, lots.values())) // TRIANGLE.size,
        "triangles",
        len(contenu),
        "octets",
    )


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--racine", type=Path, default=Path(__file__).resolve().parents[2])
    cli.add_argument("--verifier", action="store_true")
    args = cli.parse_args()
    produire(args.racine, args.verifier)
