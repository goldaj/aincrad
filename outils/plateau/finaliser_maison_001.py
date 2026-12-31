"""Prepare one manually reviewed isolated house registry and documentation. No push."""
from __future__ import annotations
import argparse,hashlib,json,re,subprocess,sys
from datetime import datetime
from pathlib import Path
from preuve_qa_interieur_001 import summarize,sha,valid_key

def require(ok,message):
 if not ok: raise ValueError(message)
def anchor(value):return ''.join(c if c.isalnum() or c in '-_' else '-' if c==' ' else '' for c in value.lower())
MODES={"rejeu":"rejeu isol[ée]","initial":"contr[ôo]le isol[ée] initial"}
def review_isolated_ok(text,mode="rejeu"):
 # A single explicit independent verdict, never a borrowed batch verdict.
 if mode not in MODES:return False
 lines=re.findall(r"(?im)^Verdict artistique ind[ée]pendant\s*:\s*([^\r\n]+)$",text)
 if mode=="initial":return len(lines)==1 and bool(re.fullmatch(r"(?i)favorable sur le "+MODES[mode]+r"\.?",lines[0].strip()))
 return len(lines)==1 and bool(re.match(r"(?i)^favorable sur le "+MODES[mode]+r"(?:[,.;]|\s|$)",lines[0]))

def check_isolated_scope(plan,report,cle,mode,comp=None):
 require(mode in MODES,"mode de contrôle invalide")
 require(plan.get("cles")==[cle] and set(report.get("maisons",{}))=={cle}
         and len(plan.get("phases",[]))==4 and all(x.get("cle")==cle for x in plan["phases"]),
         "preuves multi-adresses ou périmètre non isolé")
 require(mode!="initial" or comp is None,"un contrôle initial ne prétend pas comparer un lot précédent")


def french_date(iso):
 d=datetime.fromisoformat(iso).astimezone();months=('janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre')
 return f"{d.day} {months[d.month-1]} {d.year}"

def execute(repo,q,cle,review,review_sha,reg,reg_key,reg_n,fiche,resume,comp=None,dry=True,mode="rejeu",regression_proof_sha=None):
 repo=repo.resolve(strict=True);q=q.resolve(strict=True);require(valid_key(cle) and valid_key(reg_key),'cle invalide');require(repo not in q.parents and repo!=q,'dossier QA hors repo');d=summarize(q,cle);head=subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip();require(head==d['commit_qa'],'revue ne correspond pas au HEAD');require(not subprocess.check_output(['git','-C',str(repo),'status','--porcelain'],text=True),'worktree non propre');rt=review.read_text(encoding='utf-8');require(sha(review)==review_sha and all(x in rt for x in (head,d['glb_sha256'],d['rapport_sha256'],d['plan_qa_sha256'])) and review_isolated_ok(rt,mode),'revue indépendante explicite non concordante');
 if mode=='initial' or regression_proof_sha:
  from regression_native_001 import verify
  verify(repo,q,reg,reg_key,reg_n,regression_proof_sha)
 st=(reg/'sortie.log').read_text(encoding='utf-8',errors='replace');require((reg/'erreurs.log').stat().st_size==0 and re.search(r'(?m)^Accès 001\s+'+str(reg_n)+r' contrôles, 0 écarts\s*$',st) and re.search(r'(?m)^Seuil '+reg_key+r'\s',st),'régression non confirmée');
 f=(repo/fiche).resolve(strict=True);require(repo in f.parents and f.suffix=='.md' and cle in f.stem.lower(),'fiche non concordante');plan_path=repo/f'jeu/monde/interieurs_001_additions/{cle}.json';plan=json.loads(plan_path.read_bytes());require(sha(plan_path)==d['plan_brut_sha256'],'plan brut modifié');canonical=hashlib.sha256(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode()).hexdigest();assets={f'jeu/art/interieurs_001/{cle}.glb':d['glb_sha256']};qa_plan=json.loads((q/'plan.json').read_bytes());qa_report=json.loads((q/'rapport.json').read_bytes());check_isolated_scope(qa_plan,qa_report,cle,mode,comp);
 if plan.get('mobilier'):
  path=f'jeu/art/interieurs_001/{cle}_series.glb';assets[path]=qa_plan['empreintes'][path]
 require(all(sha(repo/path)==dig for path,dig in assets.items()),'GLB modifiée');
 if mode=='initial':
  compnote="Contrôle isolé initial : les quatre phases ont été exécutées sur cette intégration. Aucune capture graphique de lot antérieur n'est revendiquée ni comptée. "
 elif comp:
  c=json.loads(comp.read_bytes());require(c['cle']==cle and c['isole_commit']==head,'comparaison non concordante');compnote=f"Comparaison lot/isolé `{sha(comp)}` : identité technique mesurée {str(c['identite_technique_mesuree']).lower()}, contexte global à revoir {str(c['contexte_global_a_revoir']).lower()}. En tout état, les quatre phases ont été rejouées sur l'intégration isolée ; aucune ancienne capture n'est comptée comme nouvelle. "
 else:compnote=''
 date=french_date(qa_plan['cree']);title=f"{plan['nom']} {cle.upper()} — contrôle final du {date}";a=anchor(title);vpath=repo/'jeu/monde/interieurs_001_validation.json';v=json.loads(vpath.read_bytes());require(cle.upper() not in v['validations'],'maison déjà validée');record={'checks':{'collisions':True,'assets_graphiques':True,'regression':True,'carte':True,'entree_sortie_E':True},'assets_sha256':assets,'preuve':'docs/plateau/essais.md#'+a,'plan_sha256':canonical};relfiche=f.relative_to(repo/'docs').as_posix();distance=next(x['marche_m'] for x in d['phases'] if x['phase']=='marche');require(distance and distance>0,'distance absente');
 rows='\n'.join(f"| {x['phase']} | {x['controles']}/{x['controles']}, {x['images']} vues | `{x['sortie_sha256']}` |" for x in d['phases']);rows+=f"\n| Régression {reg_key.upper()} | {reg_n}/{reg_n} | `{sha(reg/'sortie.log')}` |"
 regnote=("Reçu de régression prospectif `"+regression_proof_sha+"`. " if regression_proof_sha else "")
 section=f"## {title}\n\nGodot `{d['godot']}`, profil équilibré 1440 × 810 jour et soir, banc graphique isolé ; intégration `{head}`. [Fiche](../{relfiche}). GLB `{d['glb_sha256']}`, plan canonique `{canonical}`. Recette isolée : {d['controles']}/{d['controles']} contrôles, {d['images']} nouvelles vues, {distance:.2f} m à pied. Entrée et sortie E et carte propre.\n\n| Banc | Résultat | SHA-256 journal de sortie |\n|---|---|---|\n{rows}\n\n{resume.strip()}\n\n{compnote}Rapport isolé `{d['rapport_sha256']}`, plan QA `{d['plan_qa_sha256']}`, revue indépendante `{review_sha}`. {regnote}Aucune validation utilisateur, Ultra ou VR. Preuves locales non publiées."
 print(json.dumps({'record':record,'anchor':a,'count_after':len(v['validations'])+1,'dry_run':dry,'mode_controle':mode},ensure_ascii=False,indent=2));
 if dry:return
 def append(file,s):file.write_bytes((file.read_text(encoding='utf-8').rstrip()+'\n\n'+s.strip()+'\n').encode())
 v['validations'][cle.upper()]=record;vpath.write_bytes((json.dumps(v,ensure_ascii=False,indent=2)+'\n').encode());append(repo/'docs/plateau/essais.md',section)
 append(repo/'docs/plateau/passages.md',f"### {plan['nom']} ({cle.upper()}) — {date}\n\nAdresse originale {plan['id']}, intérieur non canonique, carte indépendante, accès et retour E. [Fiche](../{relfiche}) et [recette finale](essais.md#{a}).")
 import posixpath
 proofrel=posixpath.relpath('docs/plateau/essais.md',f.parent.relative_to(repo).as_posix());append(f,f"### Validation finale\n\n[Recette complète et revue indépendante]({proofrel}#{a}) : {d['controles']}/{d['controles']}, {d['images']} nouvelles vues, {distance:.2f} m à pied, régression {reg_key.upper()} {reg_n}/{reg_n}.")
 append(repo/'docs/journal/README.md',f"- **Assistant · {cle.upper()}** — [Recette finale](../plateau/essais.md#{a}) : {d['controles']}/{d['controles']}, {d['images']} nouvelles vues, {distance:.2f} m à pied et régression {reg_key.upper()} {reg_n}/{reg_n}. Revue indépendante favorable.")

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--qa',type=Path,required=True);p.add_argument('--cle',required=True);p.add_argument('--review',type=Path,required=True);p.add_argument('--review-sha',required=True);p.add_argument('--regression',type=Path,required=True);p.add_argument('--regression-cle',required=True);p.add_argument('--regression-n',type=int,required=True);p.add_argument('--fiche',required=True);p.add_argument('--resume',type=Path,required=True);p.add_argument('--comparaison',type=Path);p.add_argument('--mode',choices=tuple(MODES),default='rejeu');p.add_argument('--regression-proof-sha');p.add_argument('--appliquer',action='store_true');a=p.parse_args()
 try:execute(a.repo,a.qa,a.cle,a.review,a.review_sha,a.regression,a.regression_cle,a.regression_n,a.fiche,a.resume.read_text(encoding='utf-8'),a.comparaison,not a.appliquer,a.mode,a.regression_proof_sha);return 0
 except (ValueError,OSError,KeyError,TypeError,subprocess.SubprocessError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':raise SystemExit(main())
