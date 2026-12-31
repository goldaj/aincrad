"""Run one address of an immutable QA queue, preserving other candidates."""
from __future__ import annotations
import argparse,importlib,json,subprocess,sys,time
from pathlib import Path
sys.dont_write_bytecode=True
PHASES=('geometrie','marche','jour','soir')
def require(ok,msg):
 if not ok: raise ValueError(msg)
def selection(plan,key):
 require(key in plan['cles'],'cle absente');ph=[p for p in plan['phases'] if p['cle']==key];require(tuple(p['phase'] for p in ph)==PHASES,'phases invalides ou dupliquees');return ph
def run(b,q,plan,cle):
 repo=Path(plan['repo']);caps=b.verifier_preconditions(repo,plan['cles']);require(plan['phases']==b.commandes(repo,Path(plan['godot']),q,plan['cles'],caps),'commandes non concordantes');ph=selection(plan,cle)
 with b.verrou(q):
  b.comparer(plan,binaire=True)
  for phase in ph:
   folder=q/phase['dossier'];b.comparer(plan,cle=cle)
   if folder.exists():
    current=b.bilan_phase(q,phase);require(current['statut']=='technique_ok' and current['recu']['commit']==plan['commit'],'phase déjà incomplète/refusée, nouveau plan obligatoire');continue
   debut=b.utc();tic=time.monotonic();p=subprocess.run(phase['commande'],cwd=repo,capture_output=True,check=False);folder.mkdir(parents=True,exist_ok=True);(folder/'lanceur.stdout.log').write_bytes(p.stdout);(folder/'lanceur.stderr.log').write_bytes(p.stderr)
   try:b.comparer(plan,cle=cle)
   except (OSError,ValueError,subprocess.SubprocessError):
    b.recu_phase(q,plan,phase,debut,p.returncode,False,time.monotonic()-tic);raise
   b.recu_phase(q,plan,phase,debut,p.returncode,True,time.monotonic()-tic);current=b.bilan_phase(q,phase);print(cle,phase['phase'],current['statut'],flush=True)
   if current['statut']!='technique_ok':return 1
  b.comparer(plan,binaire=True)
 return 0

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('qa',type=Path);p.add_argument('cle');a=p.parse_args()
 try:
  q=a.qa.resolve(strict=True);plan=json.loads((q/'plan.json').read_bytes());repo=Path(plan['repo']).resolve(strict=True);sys.path.insert(0,str(repo/'outils/plateau'));b=importlib.import_module('file_qa_interieurs_001');require(plan['format']==b.FORMAT,'format file inconnu');return run(b,q,plan,a.cle)
 except (ValueError,OSError,KeyError,subprocess.SubprocessError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
