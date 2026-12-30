"""Emballer le lecteur hors ligne à partir des éditions compilées."""
import argparse
import base64
import functools
import gzip
import hashlib
import json
import sys
from array import array
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

from choix import CARTES, dossier, editions, json_court, lire

WEB = CARTES / "Aincrad-Cartes.zip"
# Chaque tome peut se lire seul. Après réunion de leurs dossiers, la vue
# commune charge les cent adresses du même sommaire.
TOMES = ((3, 24, WEB), (25, 54, CARTES / "Aincrad-Cartes-025-054.zip"),
         (55, 100, CARTES / "Aincrad-Cartes-055-100.zip"))


def tome_du(numero):
    return next(t for t in TOMES if t[0] <= numero <= t[1])


ANCIENS = ("001-v2", "002-v1")
DESSINS = ("atlas.js", "hauteurs.js", "semis.js", "paysage.js", "ambiances.js")
LECTEUR = ("atlas.css", "bocage.js", "bourgs.js", "carte.js", "decors.js", "geometrie.js", "interface.js", "loupe.js",
           "peinture.js", "pinceaux.js", "inventions.js", "plans.js", "reseau.js", "souvenir.js", "suivi.js")


@functools.lru_cache(maxsize=48)
def compacter(rep):
    """Prédiction sur deux axes pour l'archive publique, au centimètre exact."""
    source = rep / "donnees"
    mnt = json.loads(lire(source / "hauteurs.js").split("window.MNT=")[1].strip().rstrip(";"))
    del mnt["valeurs"]
    n = mnt["n"]
    z = array("H", gzip.decompress((source / "hauteurs.r16.gz").read_bytes()))
    if sys.byteorder == "big":
        z.byteswap()
    if len(z) != n * n:
        raise ValueError(f"{rep.name} · grille incomplète")
    buf = bytearray()
    for i, v in enumerate(z):
        x = i % n
        gauche = z[i - 1] if x else 0
        haut = z[i - n] if i >= n else 0
        coin = z[i - n - 1] if x and i >= n else 0
        delta = v - gauche - haut + coin
        code = 2 * delta if delta >= 0 else -2 * delta - 1
        while code > 127:
            buf.append(128 | (code & 127))
            code >>= 7
        buf.append(code)
    mnt["voisins"] = base64.b64encode(gzip.compress(buf, compresslevel=9, mtime=0)).decode()
    return ("window.MNT=" + json_court(mnt) + ";\n").encode()


def sources(integrale, tome=TOMES[0]):
    yield "index.html", CARTES / "index.html"
    accueil = lire(CARTES / "plateaux.js")
    if not integrale:
        lo, hi, _ = tome
        sommaire = [[x, y, f.name] for x, y, f in TOMES]
        accueil = ("window.ARCHIVE=true;\nwindow.TOMES=" + json_court(sommaire) +
                   ";\nwindow.TOME=" + str(lo) + ";\n" + accueil +
                   '\nif(new URLSearchParams(location.search).get("reunis")!=="1")' +
                   f'window.PLATEAUX=PLATEAUX.filter(p=>p.n>={lo}&&p.n<={hi});\n')
    yield "plateaux.js", accueil.encode()
    for nom in LECTEUR:
        yield "lecteur/" + nom, CARTES / "lecteur" / nom
    if integrale:
        yield "lecteur/premiers.html", CARTES / "lecteur/premiers.html"
    for i, nom in enumerate(ANCIENS, 1):
        yield f"lecteur/{i:03}.webp", CARTES / f"lecteur/{i:03}.webp"
        if integrale:
            yield nom + "/index.html", CARTES / nom / f"Aincrad-0{i}.html"
    plans = [(n, dossier(n)) for n in editions()]
    plans.append((58, CARTES / "058-v1"))
    for n, rep in plans:
        if not integrale and not tome[0] <= n <= tome[1]:
            continue
        if (rep / "tour.json").is_file():
            yield f"{rep.name}/tour.html", rep / "tour.html"
        for f in ("apercu.webp", *("donnees/" + x for x in DESSINS)):
            yield f"{rep.name}/{f}", compacter(rep) if not integrale and f == "donnees/hauteurs.js" else rep / f


def lire_octets(f):
    if isinstance(f, bytes):
        return f
    if f.name in (*LECTEUR, *DESSINS, "index.html", "premiers.html", "tour.html"):
        return lire(f).encode()
    return f.read_bytes()


def fabriquer(sortie, integrale=False, tome=TOMES[0]):
    # Ordre et dates fixes. Ne jamais archiver tout le répertoire de travail.
    inventaire = dict(sources(integrale, tome))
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
    verifier(t, integrale, tome=tome)
    t.replace(sortie)
    print(sortie.name, sortie.stat().st_size, "octets ·", len(inventaire), "fichiers vérifiés", flush=True)


def verifier(archive, integrale=False, extraire=None, tome=TOMES[0]):
    inventaire = dict(sources(integrale, tome))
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
    for tome in (TOMES[:1] if complet else TOMES):
        cible = chemin if complet else tome[2]
        if not options.verifier:
            fabriquer(cible, complet, tome)
        if options.verifier or options.extraire:
            verifier(cible, complet, options.extraire, tome)
