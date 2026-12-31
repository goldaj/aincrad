"""One-house snapshot of a running immutable QA queue. Never approves art."""
from __future__ import annotations
import argparse,importlib,sys,json
from pathlib import Path
sys.dont_write_bytecode=True
PHASES={"geometrie","marche","jour","soir"}
def require(ok,message):
 if not ok: raise ValueError(message)
def construire(banc,folder,key):
 plan=banc.lire(folder/'plan.json');require(plan.get('format')==banc.FORMAT,'format file inconnu');require(key in plan['cles'],'cle absente');ph=[p for p in plan['phases'] if p['cle']==key];require(len(ph)==4 and {p['phase'] for p in ph}==PHASES,'quatre phases distinctes requises');banc.comparer(plan,binaire=True);res=[banc.bilan_phase(folder,p) for p in ph];require(all(x.get('statut')=='technique_ok' and x.get('ecarts')==0 and x.get('controles',0)>0 and x.get('recu',{}).get('commit')==plan['commit'] for x in res),'phase incomplète/rejetée ou reçu non concordant');banc.comparer(plan,binaire=True);return {'format':banc.FORMAT,'date':banc.utc(),'commit':plan['commit'],'provenance_verifiee':True,'limite':f'Instantané partiel indépendant : quatre phases terminées pour {key} seulement ; aucun verdict sur les autres maisons.','validation_visuelle':False,'fusion_autorisee':False,'maisons':{key:{'statut':'revue_visuelle_requise','controles':sum(p['controles'] for p in res),'images':sum(len(p['images']) for p in res),'phases':res}}}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('qa',type=Path);p.add_argument('cle');p.add_argument('--sortie',type=Path,required=True);a=p.parse_args()
 try:
  folder=a.qa.resolve(strict=True);out=a.sortie.resolve();plan=json.loads((folder/'plan.json').read_bytes());repo=Path(plan['repo']).resolve(strict=True);require(out!=repo and repo not in out.parents and out!=folder and folder not in out.parents,'instantané hors dépôt et hors dossier original obligatoire');require(not out.exists(),'preuve déjà existante');sys.path.insert(0,str(repo/'outils/plateau'));banc=importlib.import_module('file_qa_interieurs_001');d=construire(banc,folder,a.cle)
  with out.open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')
  print(a.cle,d['maisons'][a.cle]['controles'],d['maisons'][a.cle]['images'],banc.sha256(out));return 0
 except (OSError,ValueError,KeyError,TypeError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
