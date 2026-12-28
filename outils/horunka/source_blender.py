"""Enregistrer les scènes d’Aincrad avec des chemins de projet dans Blender 4.5."""

from pathlib import Path
import shutil
import subprocess


def enregistrer_source(cible):
    import bpy

    # Le navigateur de l’espace Shading mémorise le dossier ouvert, même en
    # arrière-plan. Un simple raccourcissement laisse la fin du chemin dans le
    # tableau de caractères sérialisé. Recouvrir le champ avant sa valeur finale.
    for ecran in bpy.data.screens:
        for zone in ecran.areas:
            for espace in zone.spaces:
                if espace.type == "FILE_BROWSER" and espace.params is not None:
                    espace.params.directory = b"//" + b"./" * 543
                    espace.params.directory = b"//"

    # À la reprise, Blender peut retirer les planches et matériaux de réserve
    # sans utilisateur actif. Garder les ressources de la scène d’édition.
    if bpy.data.filepath:
        for materiau in bpy.data.materials:
            if not materiau.users:
                materiau.use_fake_user = True

    for image in bpy.data.images:
        if image.source != "FILE" or not image.filepath_raw:
            continue
        if bpy.data.filepath and not image.users:
            image.use_fake_user = True
        chemin = image.filepath_raw
        if not chemin.startswith("//"):
            raise ValueError(f"Chemin de projet attendu pour {image.name}")
        # L’image et chaque copie embarquée ont des chemins indépendants.
        # filepath_raw conserve le tampon de pixels pendant la préparation.
        remplissage = "//" + "./" * 510
        image.filepath_raw = remplissage
        image.filepath_raw = chemin
        for copie in image.packed_files:
            nom = Path(copie.filepath.replace("\\", "/")).name
            copie.filepath = remplissage
            copie.filepath = chemin.rsplit("/", 1)[0] + "/" + nom if nom else chemin

    resultat = bpy.ops.wm.save_as_mainfile(
        filepath=str(Path(cible).resolve()), compress=True, relative_remap=False
    )
    if "FINISHED" not in resultat:
        raise RuntimeError("Échec de l’enregistrement de la scène")


def verifier_flux(flux):
    """Signaler aussi les fragments au-delà du zéro de fin d’un chemin raccourci."""
    fin = b""
    motifs = (b"users/", b"/home/", b":/codex/", b"/appdata/", b"/documents and settings/")
    trouve = False
    while bloc := flux.read(1024 * 1024):
        texte = (fin + bloc).lower().replace(b"\\", b"/")
        trouve |= any(motif in texte for motif in motifs)
        fin = texte[-64:]
    return not trouve


def verifier_source(chemin):
    """Examiner les fichiers produits par l’atelier sans ouvrir de scène."""
    with chemin.open("rb") as f:
        signature = f.read(12)
        if len(signature) == 12 and signature.startswith(b"BLENDER"):
            return verifier_flux(f)
    if not signature.startswith(b"\x28\xb5\x2f\xfd"):
        raise ValueError(f"{chemin.name} · format de scène inattendu")

    zstd = shutil.which("zstd")
    if not zstd:
        raise RuntimeError("La vérification des scènes compressées demande la commande zstd.")
    with subprocess.Popen([zstd, "-qd", "-c", str(chemin)], stdout=subprocess.PIPE) as lecture:
        signature = lecture.stdout.read(12)
        conforme = verifier_flux(lecture.stdout)
    if lecture.returncode:
        raise ValueError(f"{chemin.name} · lecture incomplète")
    if len(signature) != 12 or not signature.startswith(b"BLENDER"):
        raise ValueError(f"{chemin.name} · en-tête Blender absent")
    return conforme


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parents[2] / "sources"
    scenes = sorted(p for lieu in ("horunka", "plateau") for p in (dossier / lieu).glob("*.blend"))
    if not scenes:
        raise SystemExit("Aucune source Blender")
    try:
        a_revoir = [p.name for p in scenes if not verifier_source(p)]
    except (OSError, RuntimeError, ValueError) as e:
        raise SystemExit(str(e)) from e
    if a_revoir:
        raise SystemExit("Chemin de poste à vérifier dans " + ", ".join(a_revoir))
    print(len(scenes), "scènes Blender contrôlées.")
