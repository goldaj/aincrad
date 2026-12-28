"""Assemble le seul export PC et vérifie les octets du ZIP avant diffusion."""

import argparse
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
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


def empreinte(archive):
    with archive.open("rb") as f:
        signature = hashlib.file_digest(f, "sha256").hexdigest()
    archive.with_suffix(".zip.sha256").write_text(
        f"{signature}  {archive.name}\n", encoding="ascii", newline="\n"
    )
    return signature


def installateur(iscc, index, cible):
    """Compiler exactement la même liste de fichiers, sans recherche par joker."""
    version = re.search(
        r'^config/version="(\d+\.\d+\.\d+)"$', (JEU / "project.godot").read_text(encoding="utf-8"), re.M
    )
    if not version:
        raise SystemExit("Version du jeu manquante")
    lignes = []
    for nom, fichier in index.items():
        dest = Path(nom).relative_to("Aincrad").parent
        dossier = "{app}" if dest == Path(".") else "{app}\\" + str(dest)
        origine = str(fichier).replace("{", "{{")
        lignes.append(f'Source: "{origine}"; DestDir: "{dossier}"; Flags: ignoreversion')
    with tempfile.TemporaryDirectory(prefix="aincrad-", dir=cible.parent) as temp:
        liste = Path(temp, "fichiers.iss")
        liste.write_text("\n".join(lignes) + "\n", encoding="utf-8-sig")
        subprocess.run(
            [
                iscc,
                "/Q",
                f"/O{temp}",
                f"/DVersionJeu={version[1]}",
                f"/DListeFichiers={liste}",
                ICI / "installer.iss",
            ],
            check=True,
        )
        exe = Path(temp, "Installer-Aincrad.exe")
        # L'autodécompresseur est déjà compressé. Un seul fichier à ouvrir dans Windows.
        with zipfile.ZipFile(cible, "x", zipfile.ZIP_STORED) as z:
            z.write(exe, exe.name)
        with zipfile.ZipFile(cible) as z:
            if z.namelist() != [exe.name]:
                raise SystemExit("Contenu inattendu du ZIP d’installation")
            with z.open(exe.name) as a, exe.open("rb") as b:
                if hashlib.file_digest(a, "sha256").digest() != hashlib.file_digest(b, "sha256").digest():
                    raise SystemExit("Installateur altéré")
    print(cible.name, cible.stat().st_size, "octets.", empreinte(cible))


def livrer(godot, dossier, archive, existant, iscc=None):
    cible = archive.resolve().parent / "Aincrad-Windows.zip"
    if iscc and (cible.exists() or cible == archive.resolve()):
        raise SystemExit("Choisir un nouveau répertoire de publication pour le ZIP d’installation.")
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
    print(len(index), "fichiers vérifiés,", archive.stat().st_size, "octets.", empreinte(archive))
    if iscc:
        installateur(iscc, index, cible)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--godot", default="godot", help="Exécutable de l’éditeur Godot 4.8")
    cli.add_argument("--existant", action="store_true", help="Emballer le binaire testé sans le recompiler")
    cli.add_argument(
        "--iscc", type=Path, help="Compiler aussi Aincrad-Windows.zip avec Inno Setup 7 (ISCC.exe)"
    )
    cli.add_argument("dossier", type=Path, help="Dossier de sortie Windows")
    cli.add_argument("archive", type=Path, help="Nouveau fichier ZIP")
    args = cli.parse_args()
    livrer(args.godot, args.dossier, args.archive, args.existant, args.iscc)
