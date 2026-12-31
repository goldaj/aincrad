"""Run exact planned geometry/walk phases only, no visual or fusion signoff."""
from __future__ import annotations
import argparse,importlib,json,subprocess,sys,time
from pathlib import Path
sys.dont_write_bytecode=True
def require(ok,msg):
 if not ok: raise ValueError(msg)
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('qa',type=Path);p.add_argument('cle');p.add_argument('--sortie',type=Path,required=True);a=p.parse_args()
 try:
  q=a.qa.resolve(strict=True);plan=json.loads((q/'plan.json').read_bytes());repo=Path(plan['repo']).resolve(strict=True);out=a.sortie.resolve();require(out!=repo and repo not in out.parents and out!=q and q not in out.parents and not out.exists(),'preuve neuve hors dépôt et file requise');sys.path.insert(0,str(repo/'outils/plateau'));b=importlib.import_module('file_qa_interieurs_001');require(plan['format']==b.FORMAT and plan['cles']==[a.cle],'plan candidat isolé requis');captures=b.verifier_preconditions(repo,plan['cles']);require(plan['phases']==b.commandes(repo,Path(plan['godot']),q,plan['cles'],captures),'commandes non concordantes');ph=[x for x in plan['phases'] if x['phase'] in ('geometrie','marche')];require(len(ph)==2 and len({x['phase'] for x in ph})==2,'deux phases natives requises');res=[]
  with b.verrou(q):
   for phase in ph:
    b.comparer(plan,binaire=True);folder=q/phase['dossier'];require(not folder.exists(),'phase déjà exécutée, nouveau plan si nécessaire');start=b.utc();clock=time.monotonic();r=subprocess.run(phase['commande'],cwd=repo,capture_output=True,check=False);folder.mkdir(parents=True,exist_ok=True);(folder/'lanceur.stdout.log').write_bytes(r.stdout);(folder/'lanceur.stderr.log').write_bytes(r.stderr);b.comparer(plan,binaire=True);b.recu_phase(q,plan,phase,start,r.returncode,True,time.monotonic()-clock);record=b.bilan_phase(q,phase);res.append(record);require(record['statut']=='technique_ok','phase native refusée '+phase['phase'])
  b.comparer(plan,binaire=True);data={'format':'aincrad.rejeu_headless_001/1','cle':a.cle,'commit':plan['commit'],'plan_sha256':b.sha256(q/'plan.json'),'phases':res,'provenance_verifiee':True,'validation_visuelle':False,'fusion_autorisee':False};
  with out.open('x',encoding='utf-8',newline='\n') as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write('\n')
  print('Deux phases natives vérifiées, aucune validation visuelle',a.cle,sum(x['controles'] for x in res),b.sha256(out));return 0
 except (ValueError,OSError,KeyError,subprocess.SubprocessError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
