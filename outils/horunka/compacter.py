"""Réemballer des scènes Godot Windows 4.8, sans changer les octets lus par le jeu.

Les ressources restent des RSCC lus directement par Godot, en blocs Zstandard.
Aucune extraction au démarrage. Les images, le son et les autres données du jeu
sont copiés à l'identique. La source et la destination sont deux fichiers distincts.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from hashlib import md5, sha256
from pathlib import Path
import struct
import tempfile
import time

import zstandard as zstd

BLOC = 2 * 1024**2
NIVEAU = 17
ENTETE = struct.Struct("<4s5I2Q")
FICHE = struct.Struct("<2Q16sI")
COMPRESSION = struct.Struct("<4s3I")


@dataclass(frozen=True)
class Entree:
    nom: str
    offset: int
    taille: int
    somme: bytes
    fiche: int


def somme(data):
    # Champ demandé par le format PCK de Godot 4.8.
    return md5(data, usedforsecurity=False).digest()


def lire_pck(f):
    fin = f.seek(0, 2)
    f.seek(0)
    debut = f.read(ENTETE.size)
    signature, fmt, maj, mineur, _revision, flags, base, index = ENTETE.unpack(debut)
    if (signature, fmt, maj, mineur, flags) != (b"GDPC", 4, 4, 8, 2) or not 112 <= base <= index <= fin - 4:
        raise ValueError("Format attendu · export PCK Godot 4.8 séparé, complet et sans chiffrement")
    f.seek(0)
    entete = bytearray(f.read(base))
    f.seek(index)
    tableau = bytearray(f.read())
    n, = struct.unpack_from("<I", tableau)
    i = 4
    fiches = {}
    for _ in range(n):
        longueur, = struct.unpack_from("<I", tableau, i)
        i += 4
        nom = tableau[i:i+longueur].rstrip(b"\x00").decode("utf-8")
        i += longueur
        pos, nb, marque, attributs = FICHE.unpack_from(tableau, i)
        if not nom or nom in fiches or attributs or pos + base + nb > index:
            raise ValueError(f"Entrée incompatible · {nom}")
        fiches[nom] = Entree(nom, base + pos, nb, marque, i)
        i += FICHE.size
    if i != len(tableau):
        raise ValueError("Taille de répertoire inattendue")
    return entete, tableau, fiches


def lire(f, e):
    f.seek(e.offset)
    data = f.read(e.taille)
    if len(data) != e.taille or somme(data) != e.somme:
        raise ValueError(f"Écart du contenu avec l'index · {e.nom}")
    return data


def developper(b):
    magie, mode, longueur, taille = COMPRESSION.unpack_from(b)
    if magie != b"RSCC" or mode != 2 or not 1 <= longueur <= 16 * 1024**2 or not taille or b[-4:] != magie:
        raise ValueError("Scène extérieure au format RSCC Zstandard")
    nombre = 1 + taille // longueur
    position = COMPRESSION.size + 4 * nombre
    if position + 4 > len(b):
        raise ValueError("Liste de blocs tronquée")
    tailles = struct.unpack_from(f"<{nombre}I", b, COMPRESSION.size)
    if sum(tailles) + position + 4 != len(b):
        raise ValueError("Taille RSCC invalide")
    sortie = bytearray()
    lecteur = zstd.ZstdDecompressor(max_window_size=16 * 1024**2)
    source = memoryview(b)
    for n in tailles:
        trame = source[position:position+n]
        if zstd.frame_content_size(trame) > longueur:
            raise ValueError("Trame trop longue pour son bloc")
        morceau = lecteur.decompress(trame, max_output_size=longueur,
                                    allow_extra_data=False)
        if len(morceau) != min(longueur, taille-len(sortie)):
            raise ValueError("Taille du bloc décompressé")
        sortie.extend(morceau)
        position += n
    if len(sortie) != taille:
        raise ValueError("Scène incomplète")
    return sortie


def comprimer(d, compresseur, pas=BLOC):
    # Éviter la dernière trame vide lors d'un multiple du pas.
    if pas < 1 or not d:
        raise ValueError("Scène ou pas de bloc vide")
    while len(d) % pas == 0:
        pas += 1
    blocs = [compresseur.compress(memoryview(d)[i:i+pas]) for i in range(0, len(d), pas)]
    return (COMPRESSION.pack(b"RSCC", 2, pas, len(d))
            + struct.pack(f"<{len(blocs)}I", *map(len, blocs))
            + b"".join(blocs) + b"RSCC")


def scene(b, cache, compresseur):
    original = developper(b)
    fichier = cache / (sha256(b).hexdigest()+".scn") if cache else None
    if fichier and fichier.is_file():
        try:
            avant = fichier.read_bytes()
            if len(avant) <= len(b) and developper(avant) == original:
                return avant, True
        except (ValueError, zstd.ZstdError, struct.error):
            pass
    nouveau = comprimer(original, compresseur)
    if len(nouveau) >= len(b):
        nouveau = b
    if developper(nouveau) != original:
        raise ValueError("La scène recomprimée diffère de la source")
    if fichier:
        with tempfile.NamedTemporaryFile(dir=cache, delete=False) as t:
            t.write(nouveau)
        Path(t.name).replace(fichier)
    return nouveau, False


def preparer(source, cible, cache):
    t = time.monotonic()
    if cache:
        cache /= f"godot48-zstd-{'-'.join(map(str,zstd.ZSTD_VERSION))}-{NIVEAU}-{BLOC}"
        cache.mkdir(exist_ok=True, parents=True)
    total = reprises = 0
    compresseur = zstd.ZstdCompressor(level=NIVEAU)
    with source.open("rb") as f, cible.open("xb") as g:
        entete, tableau, index = lire_pck(f)
        g.write(entete)
        for k, e in enumerate(sorted(index.values(), key=lambda item: item.offset)):
            b = lire(f, e)
            if e.nom.endswith(".scn") and b.startswith(b"RSCC") and e.taille > 8192:
                b, repris = scene(b, cache, compresseur)
                total += 1
                reprises += int(repris)
                if total % 40 == 0:
                    print(f"{k+1}/{len(index)} éléments · {total} scènes dont {reprises} reprises", flush=True)
            pos = g.tell() - len(entete)
            FICHE.pack_into(tableau, e.fiche, pos, len(b), somme(b), 0)
            g.write(b)
            g.write(bytes((-g.tell()) % 16))
        struct.pack_into("<Q", entete, 32, g.tell())
        g.write(tableau)
        g.seek(0)
        g.write(entete)
    print(f"{total} scènes · {reprises} reprises · {time.monotonic()-t:.1f} s", flush=True)


def verifier(source, cible):
    t = time.monotonic()
    modifiees = 0
    with source.open("rb") as f, cible.open("rb") as g:
        h, _, entrees = lire_pck(f)
        h2, _, fichiers = lire_pck(g)
        if h[:32] != h2[:32] or h[40:] != h2[40:] or list(entrees) != list(fichiers):
            raise ValueError("En-tête ou liste des ressources modifiée")
        for nom, e in sorted(entrees.items(), key=lambda x: x[1].offset):
            a = lire(f, e)
            b = lire(g, fichiers[nom])
            if a == b:
                continue
            if (not nom.endswith(".scn") or len(b) >= len(a)
                    or developper(a) != developper(b)):
                raise ValueError(f"Données différentes · {nom}")
            modifiees += 1
    print(f"{len(entrees)} ressources identiques après lecture · {modifiees} scènes réduites · "
          f"{source.stat().st_size} → {cible.stat().st_size} octets · {time.monotonic()-t:.1f} s")


def traiter(source, cible, cache=None):
    if cible.exists():
        raise FileExistsError(cible)
    cible.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=cible.parent, prefix="rscc-") as d:
        paquet = Path(d) / "compact.pck"
        preparer(source, paquet, cache)
        verifier(source, paquet)
        paquet.rename(cible)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("cible", type=Path)
    cli.add_argument("--cache", type=Path)
    cli.add_argument("--verifier", action="store_true", help="Comparer deux exports déjà produits")
    args = cli.parse_args()
    if args.verifier:
        verifier(args.source, args.cible)
    else:
        traiter(args.source, args.cible, args.cache)
