"""Assemble le seul export PC et vérifie les octets du ZIP avant diffusion."""

import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import zipfile

from ressources import verifier

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
JEU = RACINE / "jeu"
LANCEURS = {
    "Leger": "--xr-mode off -- --leger",
    "Rift-CV1": "--xr-mode on -- --vr --profil=cv1",
    "Quest-1": "--xr-mode on -- --vr --profil=quest",
}


def lancer(godot, *args):
    subprocess.run(
        [godot, "--headless", "--path", JEU, "--audio-driver", "Dummy", "--xr-mode", "off", *args],
        check=True,
    )


def livrer(godot, dossier, archive, existant):
    notice_materiaux = verifier()
    dossier = dossier.resolve()
    chemin = dossier / "Aincrad.exe"
    dossier.mkdir(parents=True, exist_ok=True)
    if not existant:
        if chemin.exists() or chemin.with_suffix(".pck").exists():
            raise SystemExit("Choisir un nouveau répertoire de construction ou utiliser --existant.")
        lancer(godot, "--import")
        lancer(godot, "--export-release", "Windows", chemin)
    fichiers = [chemin, chemin.with_suffix(".pck")]
    if not all(p.is_file() and p.stat().st_size > 1024 for p in fichiers):
        raise SystemExit("Export incomplet. Vérifier le modèle Windows x86_64.")
    # Liste positive. Ne jamais collecter un journal, une capture ou un fichier de travail voisin.
    for nom, options in LANCEURS.items():
        cmd = dossier / ("Aincrad-" + nom + ".cmd")
        texte = '@echo off\r\nstart "" /D "%~dp0." "%~dp0Aincrad.exe" --rendering-method mobile '
        cmd.write_bytes((texte + options + "\r\n").encode("ascii"))
        fichiers.append(cmd)
    # Choix pour une ouverture sur PC. R et le lancement ordinaire gardent la grande place.
    for nom, repere in (("Horunka", 4), ("Passages", 18)):
        cmd = dossier / ("Aincrad-" + nom + ".cmd")
        texte = '@echo off\r\nstart "" /D "%~dp0." "%~dp0Aincrad.exe" --xr-mode off -- '
        cmd.write_bytes((texte + f"--repere={repere}\r\n").encode("ascii"))
        fichiers.append(cmd)
    # Réutiliser les quatre trajets de la capsule et les mesures intégrées au jeu.
    # Le test ne modifie pas les préférences ni la reprise après interruption.
    for nom, qualite in (("Equilibre", 2), ("Ultra", 4), ("Max", 5)):
        cmd = dossier / ("Aincrad-Mesure-" + nom + ".cmd")
        texte = (
            '@echo off\r\nstart "" /D "%~dp0." "%~dp0Aincrad.exe" --rendering-method forward_plus '
            "--xr-mode off --disable-vsync --windowed --resolution 1920x1080 --audio-driver Dummy "
            f"-- --controle --mesure={qualite} --ouvrir-rapport\r\n"
        )
        cmd.write_bytes(texte.encode("ascii"))
        fichiers.append(cmd)
    notice = dossier / "Lire-moi.txt"
    notice.write_text((ICI / notice.name).read_text(encoding="utf-8"), encoding="utf-8-sig", newline="\r\n")
    fichiers.append(notice)
    licences = dossier / "Licences"
    licences.mkdir(exist_ok=True)
    ressources = licences / "PolyHaven.txt"
    ressources.write_text(notice_materiaux, encoding="utf-8-sig", newline="\r\n")
    fichiers.append(ressources)
    moteur = licences / "Godot.txt"
    lancer(godot, "--script", ICI / "licences.gd", "--", moteur)
    if moteur.stat().st_size < 4096:
        raise SystemExit("Avis de licence du moteur manquants")
    fichiers.append(moteur)
    for src, dest in [
        (RACINE / "LICENSE", "Aincrad.txt"),
        *[
            (JEU / "interface/polices" / (nom + "-OFL.txt"), nom + "-OFL.txt")
            for nom in ("CormorantGaramond", "Manrope")
        ],
    ]:
        shutil.copyfile(src, licences / dest)
        fichiers.append(licences / dest)
    archive.parent.mkdir(parents=True, exist_ok=True)
    index = {"Aincrad/" + p.relative_to(dossier).as_posix(): p for p in fichiers}
    with zipfile.ZipFile(archive, "x", zipfile.ZIP_DEFLATED, compresslevel=5) as z:
        for nom, p in index.items():
            z.write(p, nom)
    with zipfile.ZipFile(archive) as z:
        if sorted(z.namelist()) != sorted(index):
            raise SystemExit("Liste des fichiers incohérente")
        for nom, p in index.items():
            with z.open(nom) as a, p.open("rb") as b:
                if hashlib.file_digest(a, "sha256").digest() != hashlib.file_digest(b, "sha256").digest():
                    raise SystemExit("Contenu altéré pour " + nom)
    with archive.open("rb") as f:
        signature = hashlib.file_digest(f, "sha256").hexdigest()
    archive.with_suffix(".zip.sha256").write_text(
        f"{signature}  {archive.name}\n", encoding="ascii", newline="\n"
    )
    print(len(index), "fichiers vérifiés,", archive.stat().st_size, "octets.", signature)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--godot", default="godot", help="Exécutable de l’éditeur Godot 4.8")
    cli.add_argument("--existant", action="store_true", help="Emballer le binaire testé sans le recompiler")
    cli.add_argument("dossier", type=Path, help="Dossier de sortie Windows")
    cli.add_argument("archive", type=Path, help="Nouveau fichier ZIP")
    args = cli.parse_args()
    livrer(args.godot, args.dossier, args.archive, args.existant)
