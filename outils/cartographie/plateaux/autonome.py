"""Emballer le lecteur hors ligne à partir des éditions compilées."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from choix import CARTES, dossier, editions, lire

WEB = CARTES / "Aincrad-Cartes.zip"
ANCIENS = ("001-v2", "002-v1")
DESSINS = ("atlas.js", "hauteurs.js", "semis.js", "paysage.js", "ambiances.js")
LECTEUR = ("atlas.css", "bocage.js", "bourgs.js", "carte.js", "decors.js", "geometrie.js", "interface.js", "loupe.js",
           "peinture.js", "pinceaux.js", "plans.js", "reseau.js", "souvenir.js", "suivi.js")


def sources(integrale):
    yield "index.html", CARTES / "index.html"
    accueil = lire(CARTES / "plateaux.js")
    if not integrale:
        accueil = "window.ARCHIVE=true;\n" + accueil
    yield "plateaux.js", accueil.encode()
    for nom in LECTEUR:
        yield "lecteur/" + nom, CARTES / "lecteur" / nom
    if integrale:
        yield "lecteur/premiers.html", CARTES / "lecteur/premiers.html"
    for i, nom in enumerate(ANCIENS, 1):
        yield nom + "/apercu.jpg", CARTES / nom / "apercu.jpg"
        if integrale:
            yield nom + "/index.html", CARTES / nom / f"Aincrad-0{i}.html"
    for n in editions():
        rep = dossier(n)
        if (rep / "tour.json").is_file():
            yield f"{rep.name}/tour.html", rep / "tour.html"
        for f in ("apercu.webp", *("donnees/" + x for x in DESSINS)):
            yield f"{rep.name}/{f}", rep / f


def lire_octets(f):
    if isinstance(f, bytes):
        return f
    if f.name in (*LECTEUR, *DESSINS, "index.html", "premiers.html", "tour.html"):
        return lire(f).encode()
    return f.read_bytes()


def fabriquer(sortie, integrale=False):
    # Ordre et dates fixes. Ne jamais archiver tout le répertoire de travail.
    inventaire = dict(sources(integrale))
    t = sortie.with_suffix(".zip.tmp")
    sortie.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(t, "w", compression=ZIP_DEFLATED, compresslevel=8) as z:
        for nom, f in inventaire.items():
            entree = ZipInfo(nom)
            entree.create_system = 3
            entree.external_attr = 0o100644 << 16
            z.writestr(entree, lire_octets(f), compress_type=ZIP_DEFLATED, compresslevel=8)
    if not integrale and t.stat().st_size >= 100 * 1024**2:
        raise ValueError(f"{t.name} · limite d’un fichier GitHub atteinte")
    verifier(t, integrale)
    t.replace(sortie)
    print(sortie.name, sortie.stat().st_size, "octets ·", len(inventaire), "fichiers vérifiés", flush=True)


def verifier(archive, integrale=False, extraire=None):
    inventaire = dict(sources(integrale))
    with ZipFile(archive) as z:
        if list(inventaire) != z.namelist():
            raise ValueError("Liste de fichiers de l’archive différente du lecteur")
        for nom, f in inventaire.items():
            data = z.read(nom)  # Vérifie aussi le CRC de l’entrée.
            if data != lire_octets(f):
                raise ValueError(f"{nom} · contenu différent de la source")
            if extraire:
                dest = extraire / nom
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
                if dest.read_bytes() != data:
                    raise ValueError(f"{nom} · erreur de décompression sur le disque")
    with archive.open("rb") as f:
        print("SHA-256", hashlib.file_digest(f, "sha256").hexdigest())


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--integrale", type=Path, help="Dossier local de livraison avec les deux premiers lecteurs")
    cli.add_argument("--verifier", action="store_true", help="Relire le ZIP existant sans le modifier")
    cli.add_argument("--extraire", type=Path, help="Décompresser les fichiers vérifiés dans ce dossier")
    options = cli.parse_args()
    complet = bool(options.integrale)
    chemin = (options.integrale / WEB.name) if complet else WEB
    if complet and chemin.resolve().is_relative_to(CARTES.parents[1]):
        cli.error("Conserver l’archive intégrale hors du dépôt")
    if options.extraire and options.extraire.resolve().is_relative_to(CARTES.parents[1]):
        cli.error("Extraire vers un répertoire de travail extérieur au dépôt")
    if not options.verifier:
        fabriquer(chemin, complet)
    if options.verifier or options.extraire:
        verifier(chemin, complet, options.extraire)
