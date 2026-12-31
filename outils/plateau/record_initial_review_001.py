"""Record an explicitly initial isolated visual review; does not decide art.
Text must be independently supplied after actual inspection of all native images.
"""
from __future__ import annotations
import argparse,sys
from pathlib import Path
from finaliser_maison_001 import review_isolated_ok,check_isolated_scope,require
from preuve_qa_interieur_001 import summarize,read,sha


def record(qa,cle,out,review):
 qa=qa.resolve(strict=True);out=out.resolve();d=summarize(qa,cle);plan=read(qa/"plan.json");report=read(qa/"rapport.json");check_isolated_scope(plan,report,cle,"initial")
 repo=Path(plan["repo"]).resolve();require(out.suffix.lower()==".md" and out!=qa and qa not in out.parents and out!=repo and repo not in out.parents,"review outside QA/repository required")
 review=review.strip();require(review_isolated_ok(review,"initial"),"review must explicitly favor first isolated test; no copied batch/replay verdict")
 lines=[f"# {cle.upper()} - Revue artistique independante du controle isole initial","",review,"","Commit QA "+d["commit_qa"],"GLB SHA-256 "+d["glb_sha256"],"Rapport isole SHA-256 "+d["rapport_sha256"],"Plan QA SHA-256 "+d["plan_qa_sha256"],"","## Route, niveaux et controles natifs",""]
 for phase in d["phases"]:
  lines.append(f"- {phase['phase']}: {phase['controles']}/{phase['controles']}, {phase['images']} vues, distance {phase['marche_m']}, niveaux {phase['niveaux']}")
 lines.extend(["","Aucune comparaison avec un lot graphique precedent revendiquee.","", "## Empreintes des preuves originales"])
 for phase in d["phases"]:
  folder=qa/cle/phase["phase"]
  for file in sorted(folder.glob("*.log"))+sorted((folder/"captures").glob("*.png")):
   lines.append(f"- {phase['phase']}/{file.name} : {sha(file)}")
 with out.open("x",encoding="utf8",newline="\n") as f:f.write("\n".join(lines)+"\n")
 return sha(out)


def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("qa",type=Path);p.add_argument("cle");p.add_argument("out",type=Path);a=p.parse_args()
 try:print(a.out,record(a.qa,a.cle,a.out,sys.stdin.read()));return 0
 except (ValueError,TypeError,KeyError,OSError) as exc:print(exc,file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
