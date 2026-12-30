"""Contrôler le fonds privé en lecture seule et repérer les images à réexaminer.

Aucun échantillon ni inventaire écrit. Une correspondance de fichiers ne
prouve ni le monde représenté, ni la qualité de la lecture faite sur place.
"""

from argparse import ArgumentParser
from base64 import b64decode
import csv
import json
from functools import lru_cache
from hashlib import sha256
from io import StringIO
from pathlib import Path, PurePosixPath
import re
from subprocess import check_output, CalledProcessError
import sys
from urllib.parse import quote, unquote

PROJET = Path(__file__).resolve().parents[2]
IMAGES = {".jpeg", ".jpg", ".png", ".tif", ".tiff", ".webp", ".gif", ".avif", ".bmp", ".jxl", ".heic", ".svg"}
PUBLIC = "https://github.com/goldaj/aincrad/blob/main/"
PRIVE = "https://github.com/goldaj/aincrad-visual-references/blob/"


def chemin(base, nom):
    t = PurePosixPath(nom)
    path = (base / nom).resolve()
    if not nom or "\\" in nom or t.is_absolute() or ".." in t.parts or not path.is_relative_to(base):
        raise ValueError("Chemin de document hors du dossier")
    return path


def git(base, *args):
    return check_output(["git", "-C", str(base), *args])


@lru_cache(maxsize=32)
def arbre(base, revision):
    if not re.fullmatch(r"[a-fA-F0-9]{7,40}|HEAD|main", revision):
        raise ValueError("Utiliser HEAD, main ou une empreinte de révision")
    resultat = {}
    for entree in git(base, "ls-tree", "-r", "-z", revision).split(b"\0"):
        if not entree:
            continue
        meta, nom = entree.split(b"\t", 1)
        if PurePosixPath(nom.decode()).suffix.lower() in IMAGES:
            resultat[nom.decode()] = meta.split()[-1]
    return resultat


@lru_cache(maxsize=128)
def liens(fiche):
    texte = fiche.read_text(encoding="utf-8-sig")
    motifs = re.findall(r"\]\(" + re.escape(PRIVE) + r"([0-9a-f]{40})/([^\s)]+)\)", texte)
    return {(rev, unquote(p)) for rev, p in motifs}


def controle(base, secteur, ancien):
    base = base.resolve(strict=True)
    with chemin(base, "catalogue.csv").open("r", encoding="utf-8-sig", newline="") as flux:
        lignes = list(csv.DictReader(flux))
    erreurs = []
    fichiers = set()
    ids = set()
    contenu = {}
    total = 0
    references = 0
    sv = git(base, "rev-parse", "HEAD").decode().strip()
    courant = arbre(base, sv)
    for f in base.rglob("*"):
        if f.suffix.lower() not in IMAGES or not f.is_file() or ".git" in f.relative_to(base).parts:
            continue
        nom = f.relative_to(base).as_posix()
        chemin(base, nom)
        contenu[nom] = (f.stat().st_size, sha256(f.read_bytes()).hexdigest())
    for ligne in lignes:
        id_, nom = ligne["id"], ligne["fichier"]
        chemin(base, nom)
        if nom in fichiers or id_ in ids:
            erreurs.append(f"Doublon · {id_}")
        fichiers.add(nom)
        ids.add(id_)
        if contenu.get(nom) != (int(ligne["octets"]), ligne["sha256"].lower()):
            erreurs.append(f"Image absente ou empreinte différente · {id_}")
        if ligne["secteur"] != secteur:
            continue
        total += 1
        for colonne in ("fiche", "source"):
            url = ligne[colonne].split("#")[0]
            if not url.startswith(PUBLIC):
                erreurs.append(f"Fiche à préciser · {colonne} de {id_}")
                continue
            doc = chemin(PROJET, unquote(url[len(PUBLIC) :]))
            if not doc.is_file() or not any(
                p == nom and nom in courant and arbre(base, rev).get(p) == courant[nom] for rev, p in liens(doc)
            ):
                erreurs.append(f"Lien direct à contrôler · {colonne} de {id_}")
            else:
                references += 1
    for p in sorted(contenu.keys() - fichiers):
        erreurs.append(f"Hors manifeste · {p}")
    for p in sorted(set(courant) ^ set(contenu)):
        erreurs.append(f"Écart à la révision · {p}")
    modifications = git(base, "diff", "--name-only", "-z", "HEAD", "--").split(b"\0")
    for fichier in modifications:
        if fichier.decode() in fichiers:
            erreurs.append("Image locale modifiée · " + fichier.decode())
    print(f"{sv} · {len(contenu)} images présentes · {len(lignes)} entrées")
    if secteur:
        print(f"{secteur} · {total} images · {references}/{2 * total} liens directs vers les mêmes objets Git")
        if not total:
            erreurs.append("Secteur absent du fonds")
    if ancien:
        avant = arbre(base, ancien)
        delta = sorted(p for p in avant.keys() | courant.keys() if avant.get(p) != courant.get(p))
        print(f"{len(delta)} changement(s) depuis {ancien}, tous secteurs")
        for p in delta:
            print("Retrait" if p not in courant else "À revoir", "·", p)
    for e in erreurs:
        print(e)
    print("Contrôle technique uniquement. Examiner les images et leur contexte avant attribution.")
    return not erreurs


def image_privee(fonds, identifiant, revision=None):
    """Lire le catalogue et une seule image du même commit, sans extraction sur disque."""
    if revision and not re.fullmatch(r"[a-fA-F0-9]{40}", revision):
        raise ValueError("Empreinte complète du commit attendue")
    if fonds is None and not revision:
        raise ValueError("Sans copie Git, préciser le commit privé avec --revision")
    if fonds is not None:
        fonds = fonds.resolve(strict=True)
        revision = revision or git(fonds, "rev-parse", "HEAD").decode("ascii").strip()

    def lire(nom):
        if fonds is not None:
            return git(fonds, "cat-file", "blob", f"{revision}:{nom}")
        # gh assure l'authentification. Aucun secret ni fichier intermédiaire.
        depot = "repos/goldaj/aincrad-visual-references"
        # Éviter la transposition des octets de l'image par le terminal Windows.
        doc = json.loads(check_output(["gh", "api", f"{depot}/contents/{quote(nom)}?ref={revision}"]))
        if doc.get("type") != "file":
            raise ValueError("Le chemin ne désigne pas un fichier")
        if doc.get("encoding") == "none" and re.fullmatch(r"[a-f0-9]{40}", doc["sha"]):
            doc = json.loads(check_output(["gh", "api", f"{depot}/git/blobs/{doc['sha']}"]))
        if doc.get("encoding") != "base64":
            raise ValueError("Encodage de fichier inconnu")
        return b64decode("".join(doc["content"].split()), validate=True)

    catalogue = csv.DictReader(StringIO(lire("catalogue.csv").decode("utf-8-sig"), newline=""))
    entrees = [ligne for ligne in catalogue if ligne["id"] == identifiant]
    if len(entrees) != 1:
        raise ValueError("Identifiant inconnu ou ambigu dans cette révision")
    ligne = entrees[0]
    nom = ligne["fichier"]
    chemin_git = PurePosixPath(nom)
    if (chemin_git.is_absolute() or ".." in chemin_git.parts or "\\" in nom
            or chemin_git.as_posix() != nom or chemin_git.suffix.lower() not in IMAGES):
        raise ValueError("Chemin d’image invalide")
    octets = lire(nom)
    if len(octets) != int(ligne["octets"]) or sha256(octets).hexdigest() != ligne["sha256"].lower():
        raise ValueError("La taille ou l’empreinte de l’image diffère du catalogue")
    return octets


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("fonds", type=Path, nargs="?", help="Copie Git locale avec catalogue.csv")
    parser.add_argument("--lire", metavar="ID", help="Transmettre une image vérifiée sur la sortie binaire")
    parser.add_argument("--revision", help="Avec --lire, commit privé complet. Sans copie locale, accès via gh")
    parser.add_argument("--etage", help="Relire les liens dans les fiches du secteur, par exemple 001")
    parser.add_argument("--depuis", help="Empreinte de la dernière révision examinée")
    a = parser.parse_args()
    try:
        if a.lire:
            if a.etage or a.depuis:
                parser.error("--lire est indépendant de l’audit par secteur")
            if sys.stdout.isatty():
                parser.error("Connecter la sortie binaire à l’outil de comparaison")
            sys.stdout.buffer.write(image_privee(a.fonds, a.lire, a.revision))
            return
        if not a.fonds or a.revision:
            parser.error("Pour l’audit, indiquer la copie Git et réserver --revision à --lire")
        if not controle(a.fonds, a.etage, a.depuis):
            raise SystemExit(1)
    except (OSError, ValueError, KeyError, CalledProcessError, csv.Error) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
