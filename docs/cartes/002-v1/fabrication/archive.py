"""Une archive à une entrée, sans dépendance, date locale ni chemin du poste de création."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import sys

racine = Path(__file__).resolve().parent.parent
nom = "Aincrad-02.html"
fichier = racine / nom
archive = fichier.with_suffix(".zip")


def publier():
    original = fichier.read_bytes()
    if not (b"window.COMPACT=" in original and b"window.ATLAS" in original):
        raise ValueError("Assembler le lecteur autonome avant la distribution.")
    # ZipInfo fournit la date neutre du format ZIP. Le commit Git date le tirage.
    entree = ZipInfo(nom)
    entree.create_system = 3
    entree.external_attr = 0o100644 << 16
    with ZipFile(archive, "w") as sortie:
        sortie.writestr(entree, original, compress_type=ZIP_DEFLATED, compresslevel=6)


def verifier():
    with ZipFile(archive) as source:
        if source.namelist() != [nom] or source.read(nom) != fichier.read_bytes():
            raise ValueError("La copie transportable ne correspond pas au lecteur testé.")
    print("Archive vérifiée", archive.name, archive.stat().st_size, "octets")


if __name__ == "__main__":
    if "--verifier" not in sys.argv:
        publier()
    verifier()
