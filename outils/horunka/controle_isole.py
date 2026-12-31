"""Essais Windows sans fenêtre sur le bureau courant ni son. Python + pywin32.

Le bureau Win32 non interactif n'est ni sélectionné ni affiché. On ne touche
pas aux fenêtres du bureau actif. Il ne s'agit pas d'une isolation de sécurité.
"""

import argparse
import os
from pathlib import Path
import subprocess
import sys
import time


def commande_controle(programme, arguments, projet=None, verbeux=False, *, script=None, graphique=False):
    """Séparer les options du moteur et celles de la visite."""
    commande = [str(programme)]
    if verbeux:
        commande.append("--verbose")
    if projet:
        commande += ["--path", str(projet.resolve())]
    stereo = "--stereo" in arguments
    mesure = "--cadence" in arguments or any(arg.startswith("--mesure=") for arg in arguments)
    if graphique or stereo or mesure or {"--album", "--album-passages", "--court"}.intersection(arguments):
        mobile = stereo or "--leger" in arguments
        resolution = "1920x1080" if mesure else "1440x810"
        if stereo:
            resolution = "1568x864" if "--profil=quest" in arguments else "1600x864"
        commande += [
            "--rendering-method",
            "mobile" if mobile else "forward_plus",
            "--windowed",
            "--disable-vsync",
            "--resolution",
            resolution,
        ]
        if not mesure:
            commande += ["--fixed-fps", "20", "--max-fps", "30", "--frame-delay", "28"]
    else:
        commande += ["--headless", "--fixed-fps", "30" if script else "60"]
    # Le projet désactive OpenXR au démarrage mais garde les variantes
    # de shaders nécessaires à ses deux yeux simulés. « off » les supprime.
    commande += ["--audio-driver", "Dummy", "--xr-mode", "default" if stereo else "off"]
    if script:
        commande += ["--script", str(Path(script).resolve()), "--", *arguments]
    else:
        commande += ["--", "--controle", *arguments]
    return commande


def lancer(programme, dossier, arguments, delai, projet, verbeux, *, script=None, graphique=False):
    import msvcrt

    import pywintypes
    import win32con as con
    import win32event
    import win32process as proc
    import win32service

    debut = proc.STARTUPINFO()
    debut.lpDesktop = "Aincrad_Essai_" + str(os.getpid())
    debut.dwFlags = con.STARTF_USESTDHANDLES
    droits = (
        con.DESKTOP_CREATEMENU
        | con.DESKTOP_CREATEWINDOW
        | con.DESKTOP_READOBJECTS
        | con.DESKTOP_WRITEOBJECTS
        | con.DESKTOP_ENUMERATE
    )
    env = os.environ.copy()
    for cle in ("APPDATA", "LOCALAPPDATA", "TEMP", "TMP"):
        rep = dossier / cle
        rep.mkdir(exist_ok=True)
        env[cle] = str(rep)
    if script or graphique:
        commande = commande_controle(programme, arguments, projet, verbeux, script=script, graphique=graphique)
    else:
        commande = commande_controle(programme, arguments, projet, verbeux)
    # En cas d'échec de la création, ne pas relancer sur le bureau courant.
    bureau = win32service.CreateDesktop(debut.lpDesktop, 0, droits, None)
    try:
        with (
            open(os.devnull, "rb") as nul,
            (dossier / "sortie.log").open("xb") as stdout,
            (dossier / "erreurs.log").open("xb") as stderr,
        ):
            for flux in (nul, stdout, stderr):
                os.set_inheritable(flux.fileno(), True)
            debut.hStdInput, debut.hStdOutput, debut.hStdError = (
                msvcrt.get_osfhandle(f.fileno()) for f in (nul, stdout, stderr)
            )
            processus, fil, pid, _ = proc.CreateProcess(
                str(programme),
                subprocess.list2cmdline(commande),
                None,
                None,
                True,
                proc.BELOW_NORMAL_PRIORITY_CLASS | con.CREATE_NO_WINDOW,
                env,
                str(programme.parent),
                debut,
            )
            fil.Close()
            try:
                print(f"Essai {pid} sur {debut.lpDesktop}", flush=True)
                # Un pilote ou le moteur peut relever la classe après
                # l'initialisation graphique. Garder la priorité de l'essai
                # en utilisant exclusivement le handle créé ici. Ne jamais
                # remonter un processus déjà plus bas.
                echeance = time.monotonic() + delai
                while True:
                    reste = max(0, round((echeance - time.monotonic()) * 1000))
                    fini = win32event.WaitForSingleObject(processus, min(reste, 1250))
                    if fini != win32event.WAIT_TIMEOUT or reste <= 1250:
                        break
                    try:
                        if proc.GetPriorityClass(processus) not in (
                            proc.IDLE_PRIORITY_CLASS, proc.BELOW_NORMAL_PRIORITY_CLASS
                        ):
                            proc.SetPriorityClass(processus, proc.BELOW_NORMAL_PRIORITY_CLASS)
                            print(f"Priorité basse rétablie pour l’essai {pid}", flush=True)
                    except (OSError, pywintypes.error):
                        # Le moteur a pu terminer entre l'attente et la lecture.
                        if win32event.WaitForSingleObject(processus, 0) == win32event.WAIT_TIMEOUT:
                            proc.TerminateProcess(processus, 124)
                            win32event.WaitForSingleObject(processus, 10000)
                            raise
                if fini == win32event.WAIT_TIMEOUT:
                    print(f"Délai de {delai} s dépassé pour cet essai", file=sys.stderr)
                    proc.TerminateProcess(processus, 124)
                    win32event.WaitForSingleObject(processus, 10000)
                    return 124
                statut = proc.GetExitCodeProcess(processus)
                print(f"Fin de l’essai {pid}, code {statut}", flush=True)
                return statut
            finally:
                processus.Close()
    finally:
        bureau.CloseDesktop()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("programme", type=Path, help="Aincrad.exe ou exécutable Godot sans suffixe console")
    parser.add_argument("dossier", type=Path, help="Nouveau dossier de travail hors du dépôt")
    parser.add_argument("--projet", type=Path, help="Dossier jeu en mode projet")
    parser.add_argument("--script", type=Path, help="Banc SceneTree direct, sans activer le contrôle intégré")
    parser.add_argument("--graphique", action="store_true", help="Rendu explicite du banc SceneTree sur bureau isolé")
    parser.add_argument("--verbeux", action="store_true", help="Journal détaillé de Godot dans sortie.log")
    parser.add_argument("--delai", type=int, default=600, help="Durée maximale du contrôle en secondes")
    options = []
    argv = sys.argv[1:]
    if "--" in argv:
        i = argv.index("--")
        options, argv = argv[i + 1 :], argv[:i]
    args = parser.parse_args(argv)
    if os.name != "nt":
        parser.error("Le bureau isolé nécessite Windows et pywin32.")
    if not 0 < args.delai <= 4294967:
        parser.error("Délai hors de portée du minuteur Windows.")
    if args.graphique and not args.script:
        parser.error("--graphique exige --script")
    if args.script and (not args.projet or not args.script.is_file()):
        parser.error("--script exige un fichier existant et --projet")
    if args.script and "--controle" in options:
        parser.error("Ne pas mêler le contrôle intégré au banc SceneTree")
    args.dossier.mkdir(parents=True, exist_ok=False)
    return lancer(
        args.programme.resolve(strict=True),
        args.dossier.resolve(),
        options,
        args.delai,
        args.projet,
        args.verbeux,
        script=args.script, graphique=args.graphique,
    )


if __name__ == "__main__":
    raise SystemExit(main())
