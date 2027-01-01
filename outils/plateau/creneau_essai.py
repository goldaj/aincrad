"""Limiter les essais simultanés du même poste Windows, sans modifier Godot."""
import argparse
from contextlib import contextmanager, ExitStack
import csv
import ctypes
import os
from pathlib import Path
import subprocess
import sys
import time

BASE = Path(os.environ.get("AINCRAD_ESSAIS", "D:/Codex/tmp/aincrad-coordination-0101/essais.lock"))


def mesures():
    # MEMORYSTATUSEX, deux DWORD suivis de sept DWORDLONG.
    etat = (ctypes.c_ulonglong * 8)()
    etat[0] = ctypes.sizeof(etat)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(etat)):
        raise ctypes.WinError()
    table = subprocess.run(["tasklist.exe","/NH","/FO","CSV","/FI","IMAGENAME eq Godot*"],
                           capture_output=True, check=True, timeout=30,
                           creationflags=subprocess.CREATE_NO_WINDOW)
    lignes = csv.reader(table.stdout.decode("oem",errors="replace").splitlines())
    return etat[2] // 2**20, sum(1 for r in lignes if r and r[0].lower().startswith("godot"))


@contextmanager
def prendre(f, place):
    import msvcrt
    f.seek(place)
    try:
        msvcrt.locking(f.fileno(),msvcrt.LK_NBLCK,1)
    except OSError as e:
        if e.errno not in (11,13,35,36):
            raise
        yield False
    else:
        try:
            yield True
        finally:
            f.seek(place)
            msvcrt.locking(f.fileno(),msvcrt.LK_UNLCK,1)


@contextmanager
def creneau(attente=1800, chemin=BASE):
    chemin.parent.mkdir(parents=True,exist_ok=True)
    fin = time.monotonic()+attente
    with chemin.open("a+b",buffering=0) as f, ExitStack() as tenue:
        while True:
            # La place 0 sérialise la mesure. La réservation couvre aussi
            # l'amorçage du lanceur avant l'apparition de son processus.
            retenue = None
            with prendre(f,0) as arbitre:
                if arbitre:
                    mo,n = mesures()
                    if mo>=4096 and n<2:
                        for place in (1,2):
                            if tenue.enter_context(prendre(f,place)):
                                retenue = place
                                break
            if retenue:
                yield retenue
                return
            restant = fin - time.monotonic()
            if restant<=0:
                raise TimeoutError("aucune place, commande non lancée")
            time.sleep(min(restant, 9.))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--etat",action="store_true")
    p.add_argument("--attente",type=int,default=1800)
    p.add_argument("commande",nargs=argparse.REMAINDER)
    a = p.parse_args()
    if a.etat:
        print("%d Mio libres, %d Godot" % mesures())
        return 0
    cmd = a.commande[1:] if a.commande[:1]==["--"] else a.commande
    if not cmd or a.attente<0:
        p.error("commande ou délai invalide")
    try:
        with creneau(a.attente):
            return subprocess.run(cmd).returncode
    except TimeoutError as e:
        print(e, file=sys.stderr)
        return 75


if __name__=="__main__":
    raise SystemExit(main())
