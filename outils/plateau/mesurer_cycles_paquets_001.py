"""Exécuter le banc de cycles PCK headless et échantillonner le working set Windows.

Le RSS (WorkingSetSize) et PrivateUsage proviennent de GetProcessMemoryInfo du
processus exact créé ici, distincts de l'allocateur static Godot. Profil local
isolé, éventuellement réutilisé uniquement pour le test de reprise.
"""
from pathlib import Path
import argparse
import ctypes
from ctypes import wintypes
import json
import os
import re
import subprocess
import sys
import time

class Compteurs(ctypes.Structure):
    _fields_=[("cb",wintypes.DWORD),("PageFaultCount",wintypes.DWORD),
              *((k,ctypes.c_size_t) for k in ("PeakWorkingSetSize","WorkingSetSize","QuotaPeakPagedPoolUsage",
                "QuotaPagedPoolUsage","QuotaPeakNonPagedPoolUsage","QuotaNonPagedPoolUsage","PagefileUsage",
                "PeakPagefileUsage","PrivateUsage"))]


def mesure(handle):
    d=Compteurs();d.cb=ctypes.sizeof(d)
    fn=ctypes.windll.psapi.GetProcessMemoryInfo
    fn.argtypes=[wintypes.HANDLE,ctypes.POINTER(Compteurs),wintypes.DWORD];fn.restype=wintypes.BOOL
    if not fn(wintypes.HANDLE(int(handle)),ctypes.byref(d),d.cb):return None
    return {"utc":time.time(),"rss":d.WorkingSetSize,"rss_pic":d.PeakWorkingSetSize,"prive":d.PrivateUsage}


def fusionner(stdout,samples):
    evenements=[]
    for ligne in stdout.splitlines():
        if ligne.startswith("CYCLE_PAQUET "):
            d=json.loads(ligne[len("CYCLE_PAQUET "):])
            proche=min(samples,key=lambda a:abs(a["utc"]-d["utc"])) if samples else None
            d["windows"]=proche if proche and abs(proche["utc"]-d["utc"])<=.30 else None
            evenements.append(d)
    return evenements


def executer(projet,godot,script,manif,sortie,profil,options,delai):
    if os.name!="nt":raise ValueError("Echantillonnage Windows uniquement")
    if godot.name.lower().endswith("_console.exe"):raise ValueError("Utiliser Godot natif sans suffixe console: ce dernier lance un autre PID")
    projet,godot,script,manif,sortie,profil=[p.resolve() for p in (projet,godot,script,manif,sortie,profil)]
    if any(projet==p or projet in p.parents for p in (sortie,profil)):raise ValueError("Preuves et profil hors jeu")
    sortie.mkdir(parents=True,exist_ok=False)
    env=os.environ.copy()
    for key in ("APPDATA","LOCALAPPDATA","TEMP","TMP"):
        d=profil/key;d.mkdir(parents=True,exist_ok=True);env[key]=str(d)
    cmd=[str(godot),"--headless","--audio-driver","Dummy","--fixed-fps","30","--xr-mode","off","--path",str(projet),
         "--script",str(script),"--","--jouer","--paquets-interieurs="+str(manif),*options]
    t=time.monotonic();samples=[]
    with (sortie/"stdout.log").open("xb") as so,(sortie/"stderr.log").open("xb") as se:
        proc=subprocess.Popen(cmd,env=env,stdout=so,stderr=se,creationflags=subprocess.BELOW_NORMAL_PRIORITY_CLASS|subprocess.CREATE_NO_WINDOW)
        while proc.poll() is None:
            d=mesure(proc._handle)
            if d:samples.append(d)
            if time.monotonic()-t>delai:
                proc.terminate();proc.wait(timeout=10);break
            time.sleep(.15)
    stdout=(sortie/"stdout.log").read_text("utf-8",errors="replace")
    stderr=(sortie/"stderr.log").read_text("utf-8",errors="replace")
    pids=re.findall(r"(?m)^CYCLE_PID (\d+)\s*$",stdout)
    if pids != [str(proc.pid)]:
        raise ValueError(f"PID moteur non concordant: {pids} vs {proc.pid}; RSS non utilisable")
    ev=fusionner(stdout,samples)
    m=re.findall(r"(?m)^Cycles PCK : (\d+) contr.les, (\d+) .carts\s*$",stdout)
    rapport={"commande":cmd,"code":proc.returncode,"secondes":time.monotonic()-t,"samples":len(samples),
             "rss_pic":max((s["rss_pic"] for s in samples),default=None),"memoire_privee_pic":max((s["prive"] for s in samples),default=None),
             "pid":proc.pid,"bilan":m,"stderr_vide":not stderr,"evenements":ev,
             "sorties":sum(e["etape"]=="sortie" for e in ev)}
    (sortie/"rss.jsonl").write_text("".join(json.dumps(s)+"\n" for s in samples),"utf-8")
    (sortie/"rapport.json").write_text(json.dumps(rapport,ensure_ascii=False,indent=2)+"\n","utf-8")
    print({k:v for k,v in rapport.items() if k not in ("commande","evenements")})
    return 0 if proc.returncode==0 and len(m)==1 and int(m[0][0])>0 and int(m[0][1])==0 and not stderr else 1


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for nom in ("projet","godot","manifeste","sortie","profil"):
        p.add_argument("--"+nom,type=Path,required=True)
    p.add_argument("--delai",type=int,default=1800)
    a,extra=p.parse_known_args();options=extra[1:] if extra and extra[0]=="--" else extra
    try:return executer(a.projet,a.godot,Path(__file__).with_name("verifier_paquets_cycles_001.gd"),a.manifeste,a.sortie,a.profil,options,a.delai)
    except (OSError,ValueError,subprocess.SubprocessError) as e:print(str(e),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
