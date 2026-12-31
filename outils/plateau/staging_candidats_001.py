"""Préflight et staging local de lots de candidats 001, sans fusion/publication.

La file fixe les commits sources, blobs Git, SHA-256, moteur et base. Le
staging réutilise un worktree de QA explicitement dédié et déjà propre, puis
un import de lot peut être lancé par son responsable. Aucune commande push,
merge, reset ou checkout complet; aucune validation visuelle automatique.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
from datetime import datetime, timezone

from index_interieurs_additions import adresse, identifiant

FORMAT="aincrad.staging_candidats_001/1"
INDEX="jeu/monde/interieurs_001_adresses.json"
RUNTIME=("jeu/plateau","jeu/interface","jeu/rendu","jeu/horunka.gd","jeu/marche.gd","jeu/paysage.gd","jeu/preferences.gd","jeu/project.godot",
         "outils/plateau/verifier_acces_001.gd","outils/plateau/controle_interieurs_001.gd","outils/plateau/file_qa_interieurs_001.py")


def utc():return datetime.now(timezone.utc).isoformat()
def sha(data):return hashlib.sha256(data).hexdigest()
def fichier_sha(path):
    with path.open("rb") as f:return hashlib.file_digest(f,"sha256").hexdigest()
def lire(path):return json.loads(path.read_bytes())
def ecrire(path,data):
    # Aucun écrasement de preuve ou manifeste antérieur.
    with path.open("x",encoding="utf-8",newline="\n") as f:json.dump(data,f,ensure_ascii=False,indent=2);f.write("\n")
def git(repo,*args,brut=False,env=None):
    p=subprocess.check_output(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),*args],env=env)
    return p if brut else p.decode("utf-8").strip()
def revision(repo,ref):return git(repo,"rev-parse","--verify",ref+"^{commit}")
def branche(repo):return git(repo,"branch","--show-current")
def propre(repo):
    if git(repo,"status","--porcelain","--untracked-files=normal"):
        raise ValueError("Worktree de QA non propre; conserver ses travaux, ne pas l'écraser")

def meme_git(a,b):
    def git_common(p):return Path(git(p,"rev-parse","--path-format=absolute","--git-common-dir")).resolve()
    return git_common(a)==git_common(b)

def chemin_admis(cle,nom):
    p=PurePosixPath(nom)
    if p.is_absolute() or ".." in p.parts or "\\" in nom or not p.name or p.as_posix()!=nom:return False
    if p.parent==PurePosixPath("jeu/art/interieurs_001"):
        return p.name in {cle+".glb",cle+"_series.glb",cle+".glb.import",cle+"_series.glb.import"}
    if p.parent==PurePosixPath("jeu/monde/interieurs_001_additions"):return p.name==cle+".json"
    if p.parent==PurePosixPath("outils/plateau"):
        return p.name in {"interieur_"+cle+".py","fabriquer_"+cle+".py",cle+"_blueprint.json"}
    if p.parent==PurePosixPath("docs/atelier") and p.name in {cle+"-audit-avant.json",cle+"-audit-apres.json",cle+"-audit-contract.json"}:
        return True
    if p.parent==PurePosixPath("sources/plateau"):return p.name.lower().endswith(cle+".blend")
    if p.parts[:2]==("docs","atelier") and p.suffix.lower()==".md":
        return re.search(r"(?<![a-z0-9])"+re.escape(cle)+r"(?![a-z0-9])",p.stem.lower()) is not None
    return False


def blob(repo,commit,nom):
    enregistrement=git(repo,"ls-tree",commit,"--",nom).split()
    if len(enregistrement)<3 or enregistrement[0] not in ("100644","100755") or enregistrement[1]!="blob":raise ValueError("Artefact non fichier ordinaire: "+nom)
    oid=git(repo,"rev-parse",commit+":"+nom)
    if git(repo,"cat-file","-t",oid)!="blob":raise ValueError("Artefact non blob: "+nom)
    data=git(repo,"cat-file","blob",oid,brut=True)
    return {"blob":oid,"sha256_git":sha(data),"octets":len(data)}


def preflight_candidat(repo,base,objet):
    cle=objet["cle"]
    id=identifiant(cle)
    commits=objet["commits"]
    if not isinstance(commits,list) or not commits or len(set(commits))!=len(commits):raise ValueError("Commits uniques explicites requis")
    for i,c in enumerate(commits):
        if not re.fullmatch(r"[0-9a-f]{40}",c) or revision(repo,c)!=c:raise ValueError("SHA de commit complet requis: "+str(c))
        parents=git(repo,"rev-list","--parents","-n","1",c).split()
        if len(parents)!=2:raise ValueError("Commit de fusion/racine non admis: "+c)
        if i and subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),"merge-base","--is-ancestor",commits[i-1],c],capture_output=True).returncode:
            raise ValueError("Commits non ordonnés dans la même ascendance")
        for ligne in git(repo,"diff-tree","--no-commit-id","--name-status","--no-renames","-r",c).splitlines():
            etat,nom=ligne.split("\t",1)
            if etat not in ("A","M") or not chemin_admis(cle,nom):raise ValueError("Modification non isolée: "+etat+" "+nom)
    final=commits[-1]
    chemins=sorted(nom for nom in git(repo,"ls-tree","-r","--name-only",final,"--","jeu/art/interieurs_001","jeu/monde/interieurs_001_additions","outils/plateau","sources/plateau","docs/atelier").splitlines() if chemin_admis(cle,nom))
    principaux=[f"jeu/art/interieurs_001/{cle}.glb",f"jeu/monde/interieurs_001_additions/{cle}.json",f"outils/plateau/interieur_{cle}.py"]
    if any(nom not in chemins for nom in principaux) or not any(nom.endswith(".blend") for nom in chemins) or not any(nom.endswith(".md") for nom in chemins):
        raise ValueError("Candidat incomplet (GLB, plan, recette, source Blender et fiche): "+cle)
    if objet.get("chemins") is not None and sorted(objet["chemins"])!=chemins:raise ValueError("Liste explicite des artefacts différente")
    plan=json.loads(git(repo,"show",final+":"+principaux[1],brut=True));adresse(cle,plan)
    if plan.get("mobilier") and f"jeu/art/interieurs_001/{cle}_series.glb" not in chemins:raise ValueError("Banque de séries absente")
    artefacts={n:blob(repo,final,n) for n in chemins}
    if objet.get("hashes_attendus") is not None and objet["hashes_attendus"]!={n:a["sha256_git"] for n,a in artefacts.items()}:
        raise ValueError("SHA-256 Git attendu différent: "+cle)
    presents=[]
    for nom,a in artefacts.items():
        p=subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),"cat-file","-e",base+":"+nom],capture_output=True)
        if p.returncode==0:
            actuel=blob(repo,base,nom)
            if actuel!=a:raise ValueError("Artefact déjà présent mais différent dans base: "+nom)
            presents.append(nom)
    return {"cle":cle,"id":id,"commits":commits,"final":final,"artefacts":artefacts,"presents":presents,"statut":"deja_present" if len(presents)==len(artefacts) else "a_stager"}


def moteur(repo,base,godot):
    godot=godot.resolve(strict=True)
    version=subprocess.check_output([str(godot),"--version"],encoding="utf-8",timeout=30).strip()
    if not version:raise ValueError("Version Godot illisible")
    runtime=git(repo,"ls-tree","-r",base,"--",*RUNTIME,brut=True)
    return {"godot":str(godot),"sha256":fichier_sha(godot),"version":version,"source_runtime_sha256":sha(runtime)}


def planifier(repo,base,spec,godot):
    repo=repo.resolve();base=revision(repo,base)
    if not isinstance(spec,list) or not 1<=len(spec)<=20:raise ValueError("Lot borné de 1 à 20 candidats")
    if len({c["cle"] for c in spec})!=len(spec):raise ValueError("Clef candidate dupliquée")
    candidats=[preflight_candidat(repo,base,c) for c in spec]
    tous=[p for c in candidats for p in c["artefacts"]]
    if len(set(tous))!=len(tous):raise ValueError("Chemins de candidats en collision")
    return {"format":FORMAT,"cree":utc(),"repo":str(repo),"base":base,"moteur":moteur(repo,base,godot),"candidats":candidats,
            "fusion_autorisee":False,"publication_autorisee":False}


def spec_exact(manif):
    return [{"cle":c["cle"],"commits":c["commits"],"chemins":sorted(c["artefacts"]),
             "hashes_attendus":{n:a["sha256_git"] for n,a in c["artefacts"].items()}} for c in manif["candidats"]]


def verifier_manifest(manif):
    if manif.get("format")!=FORMAT:raise ValueError("Format manifeste inconnu")
    nouveau=planifier(Path(manif["repo"]),manif["base"],spec_exact(manif),Path(manif["moteur"]["godot"]))
    for k in ("base","moteur","candidats"):
        if nouveau[k]!=manif[k]:raise ValueError("Manifeste modifié ou provenance différente: "+k)


IMPORT_FORMAT="aincrad.attestation_import_001/1"


def remap_meta(repo,commit,nom):
    """Refuse les remaps externes, les autres maisons et les scripts d'import."""
    a=blob(repo,commit,nom)
    txt=git(repo,"cat-file","blob",a["blob"],brut=True).decode("utf-8")
    cles=[l.split("=",1)[0] for l in txt.splitlines() if "=" in l]
    if len(cles)!=len(set(cles)):
        raise ValueError("Clé remap dupliquée: "+nom)
    source="res://"+nom.removeprefix("jeu/").removesuffix(".import")
    banque=PurePosixPath(source).name
    m=re.search(r'^path="(res://\.godot/imported/'+re.escape(banque)+r'-[0-9a-f]{32}\.scn)"$',txt,re.M)
    attendus=('importer="scene"','type="PackedScene"',f'source_file="{source}"','import_script/path=""','materials/extract=0','_subresources={}')
    if not m or any(txt.splitlines().count(k)!=1 for k in attendus) or txt.splitlines().count(f'dest_files=["{m[1]}"]')!=1:
        raise ValueError("Remap Godot non borné au candidat: "+nom)
    return {**a,"source":nom.removesuffix(".import"),"cache":"jeu/"+m[1].removeprefix("res://")}


def remaps_descendant(repo,stage_commit,qa_commit,candidats):
    if git(repo,"rev-list","--parents","-n","1",qa_commit).split()!=[qa_commit,stage_commit]:
        raise ValueError("Commit QA doit être le descendant direct unique du staging")
    glbs={n:a for c in candidats for n,a in c["artefacts"].items() if n.startswith("jeu/art/interieurs_001/") and n.endswith(".glb")}
    attendus={}
    for nom,a in glbs.items():
        if blob(repo,stage_commit,nom)!=a or blob(repo,qa_commit,nom)!=a:
            raise ValueError("Source GLB du staging/import modifiée: "+nom)
        remap=nom+".import"
        if subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),"cat-file","-e",stage_commit+":"+remap],capture_output=True).returncode:
            attendus[remap]=nom
    changements={}
    for ligne in git(repo,"diff-tree","--no-commit-id","--name-status","--no-renames","-r",qa_commit).splitlines():
        etat,nom=ligne.split("\t",1)
        if etat!="A" or nom not in attendus:
            raise ValueError("Descendant QA contient un changement non autorisé: "+ligne)
        changements[nom]=remap_meta(repo,qa_commit,nom)
    if not attendus or changements.keys()!=attendus.keys():
        raise ValueError("Remaps générés manquants ou aucun remap attendu")
    return changements


def preuve_import(manif,staging,qa,staging_sha256,qa_sha256):
    repo=Path(manif["repo"])
    c0,c1=staging["commit"],qa["commit"]
    if staging.get("candidats")!=manif["candidats"] or staging.get("base")!=manif["base"]:
        raise ValueError("Candidat/staging ne concorde pas")
    if qa.get("godot_sha256")!=manif["moteur"]["sha256"] or qa.get("godot_version")!=manif["moteur"]["version"] or Path(qa["repo"]).resolve()!=Path(staging["worktree"]).resolve():
        raise ValueError("Plan QA, moteur ou worktree ne concordent pas")
    for v in (c0,c1):
        if not re.fullmatch(r"[a-f0-9]{40}",v) or revision(repo,v)!=v:raise ValueError("Commit QA/staging introuvable")
    remaps=remaps_descendant(repo,c0,c1,manif["candidats"])
    empreintes=qa["empreintes"]
    if empreintes.get(INDEX)!=staging.get("manifeste_adresses_sha256"):
        raise ValueError("Registre QA différent")
    for nom,m in remaps.items():
        raw=git(repo,"cat-file","blob",m["blob"],brut=True)
        canon=raw.replace(b"\r\n",b"\n")
        e=empreintes.get(nom)
        if e not in {sha(raw),sha(canon),sha(canon.replace(b"\n",b"\r\n"))}:
            raise ValueError("Empreinte brute de remap QA différente: "+nom)
        for k in (m["cache"],m["cache"].removesuffix(".scn")+".md5"):
            if not re.fullmatch(r"[a-f0-9]{64}",empreintes.get(k,"")):
                raise ValueError("Cache importé non attesté par plan QA: "+k)
        m["sha256_qa"]=e
        m["cache_sha256_qa"]=empreintes[m["cache"]]
        m["md5_fichier_sha256_qa"]=empreintes[m["cache"].removesuffix(".scn")+".md5"]
    return {"format":IMPORT_FORMAT,"staging_sha256":staging_sha256,"plan_qa_sha256":qa_sha256,
            "commit_staging_initial":c0,"commit_qa":c1,"remaps":remaps,
            "fusion_autorisee":False,"publication_autorisee":False}


def remaps_rejeu(manif,repo):
    """Liste de remaps sélectionnés, ré-vérifiés dans les objets Git."""
    r=manif.get("remaps_import_verifies")
    if r is None:return {}
    ajout=r["remaps"]
    glbs={n:a for c in manif["candidats"] for n,a in c["artefacts"].items() if n.startswith("jeu/art/interieurs_001/") and n.endswith(".glb")}
    c0,c1=r["commit_staging_initial"],r["commit_qa"]
    if git(repo,"rev-list","--parents","-n","1",c1).split()!=[c1,c0]:
        raise ValueError("Remaps de rejeu hors descendant direct")
    if set(ajout)!=set(n+".import" for n in glbs if subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),"cat-file","-e",c0+":"+n+".import"],capture_output=True).returncode):
        raise ValueError("Remaps de rejeu étrangers ou manquants")
    for nom,a in ajout.items():
        source=nom.removesuffix(".import")
        if source not in glbs or blob(repo,c1,source)!=glbs[source] or blob(repo,c0,source)!=glbs[source] or remap_meta(repo,c1,nom)!={k:a[k] for k in ("blob","sha256_git","octets","source","cache")}:
            raise ValueError("Remap de rejeu non concordant: "+nom)
        if subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),"cat-file","-e",manif["base"]+":"+nom],capture_output=True).returncode==0 and blob(repo,manif["base"],nom)!={k:a[k] for k in ("blob","sha256_git","octets")}:
            raise ValueError("Remap différent déjà présent sur nouvelle base: "+nom)
    return ajout


def stager(manif,worktree,preuve):
    verifier_manifest(manif)
    repo=Path(manif["repo"]).resolve();w=worktree.resolve(strict=True);preuve=preuve.resolve()
    if w==repo or Path(git(w,"rev-parse","--show-toplevel")).resolve()!=w or not meme_git(repo,w):
        raise ValueError("Worktree de QA distinct du dépôt source obligatoire")
    if not branche(w).startswith("dot/interieurs001-qa-"):raise ValueError("Branche QA locale dédiée dot/interieurs001-qa-* obligatoire")
    if preuve==w or w in preuve.parents or preuve==repo or repo in preuve.parents:raise ValueError("Preuve hors checkout obligatoire")
    if preuve.exists():raise ValueError("Preuve de staging existe déjà")
    propre(w)
    if revision(w,"HEAD")!=manif["base"]:raise ValueError("Worktree QA non épinglé à la base du manifeste")
    # Tout est vérifié avant la première écriture. Si une opération échoue,
    # laisser la copie telle quelle pour audit, jamais de reset automatique.
    remaps=remaps_rejeu(manif,repo)
    autorises={INDEX,*remaps}
    for c in manif["candidats"]:
        chemins=sorted(c["artefacts"]);autorises.update(chemins)
        restaurer=[n for n in chemins if n not in c["presents"]]
        if restaurer:git(w,"restore","--source="+c["final"],"--staged","--worktree","--",*restaurer)
        for nom,a in c["artefacts"].items():
            index=git(w,"ls-files","-s","--",nom).split()
            if len(index)<2 or index[1]!=a["blob"] or git(w,"hash-object","--path",nom,nom)!=a["blob"]:
                raise ValueError("Octets staging non concordants: "+nom)
    for nom,a in remaps.items():
        git(w,"restore","--source="+manif["remaps_import_verifies"]["commit_qa"],"--staged","--worktree","--",nom)
        if git(w,"hash-object","--path",nom,nom)!=a["blob"]:
            raise ValueError("Octets remap de rejeu différents: "+nom)
    subprocess.run([sys.executable,"-B",str(w/"outils/plateau/index_interieurs_additions.py"),str(w)],check=True)
    git(w,"add","--",INDEX)
    modifs=set(git(w,"diff","--cached","--name-only").splitlines())
    if not modifs<=autorises:raise ValueError("Fichiers étrangers au lot: "+str(modifs-autorises))
    if modifs:
        env=dict(os.environ,GIT_AUTHOR_NAME="Eclaire",GIT_AUTHOR_EMAIL="goldaj@users.noreply.github.com",GIT_COMMITTER_NAME="Eclaire",GIT_COMMITTER_EMAIL="goldaj@users.noreply.github.com")
        git(w,"commit","-m","qa(001): stage exact candidates " + ", ".join(c["cle"] for c in manif["candidats"]),env=env)
    propre(w)
    resultat={"format":FORMAT,"date":utc(),"base":manif["base"],"commit":revision(w,"HEAD"),"branche":branche(w),"worktree":str(w),
              "moteur":manif["moteur"],"candidats":manif["candidats"],"manifeste_adresses_sha256":fichier_sha(w/INDEX),"manifeste_adresses_blob":blob(w,revision(w,"HEAD"),INDEX),
              "artefacts_worktree_sha256":{n:fichier_sha(w/n) for n in set(remaps)|{n for c in manif["candidats"] for n in c["artefacts"]}},
              "import_requis":True,"qa_requise":True,"fusion_autorisee":False,"publication_autorisee":False}
    ecrire(preuve,resultat)
    return resultat


def rejeu(manif,staging,plan_qa_path,rapport_path,revue_path,cle,base,godot,import_atteste=None,staging_sha256=None):
    verifier_manifest(manif)
    candidat=next((c for c in manif["candidats"] if c["cle"]==cle),None)
    if candidat is None or staging.get("candidats")!=manif["candidats"] or staging.get("base")!=manif["base"]:
        raise ValueError("Candidat ou staging ne concorde pas")
    repo=Path(manif["repo"])
    commit=staging.get("commit","")
    if not re.fullmatch(r"[0-9a-f]{40}",commit) or revision(repo,commit)!=commit:
        raise ValueError("Commit de staging introuvable")
    if subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),"merge-base","--is-ancestor",manif["base"],commit],capture_output=True).returncode:
        raise ValueError("Staging hors base déclarée")
    autorises={INDEX,*remaps_rejeu(manif,repo)}
    for c in manif["candidats"]:
        for nom,a in c["artefacts"].items():
            autorises.add(nom)
            if blob(repo,commit,nom)!=a:raise ValueError("Blob de staging différent: "+nom)
    if not set(git(repo,"diff","--name-only",manif["base"],commit).splitlines())<=autorises:
        raise ValueError("Moteur ou fichier étranger modifié au staging")
    if blob(repo,commit,INDEX)!=staging.get("manifeste_adresses_blob"):
        raise ValueError("Registre staging non concordant")
    qa=lire(plan_qa_path)
    commit_qa=commit
    attestation=None
    if qa.get("commit")!=commit:
        if import_atteste is None or staging_sha256 is None:
            raise ValueError("Attestation import du descendant QA requise")
        attestation=preuve_import(manif,staging,qa,staging_sha256,fichier_sha(plan_qa_path))
        if lire(import_atteste)!=attestation:
            raise ValueError("Attestation import différente")
        commit_qa=attestation["commit_qa"]
    elif import_atteste is not None:
        raise ValueError("Attestation import inattendue, QA sur commit initial")
    if qa.get("commit")!=commit_qa or qa.get("godot_sha256")!=manif["moteur"]["sha256"] or qa.get("godot_version")!=manif["moteur"]["version"] or Path(qa.get("repo","")).resolve()!=Path(staging["worktree"]).resolve():
        raise ValueError("Plan QA, moteur ou worktree ne concordent pas")
    attendus={"geometrie","marche","jour","soir"}
    qph=[x.get("phase") for x in qa.get("phases",[]) if x.get("cle")==cle]
    if len(qph)!=4 or set(qph)!=attendus:raise ValueError("Plan QA sans quatre phases distinctes")
    raw=staging.get("artefacts_worktree_sha256",{})
    for nom in candidat["artefacts"]:
        if nom.startswith("jeu/") and not nom.endswith(".import"):
            if not raw.get(nom) or qa.get("empreintes",{}).get(nom)!=raw[nom]:raise ValueError("Octets QA différents: "+nom)
    if qa.get("empreintes",{}).get(INDEX)!=staging.get("manifeste_adresses_sha256"):
        raise ValueError("Registre QA différent")
    rapport=lire(rapport_path);revue=lire(revue_path)
    p=rapport.get("maisons",{}).get(cle,{})
    if rapport.get("commit")!=commit_qa or not rapport.get("provenance_verifiee") or p.get("statut")!="revue_visuelle_requise" or len(p.get("phases",[]))!=4 or {x.get("phase") for x in p["phases"]}!=attendus or any(x.get("statut")!="technique_ok" or x.get("cle")!=cle for x in p["phases"]):
        raise ValueError("QA technique complète et concordante requise")
    hashes={n:a["sha256_git"] for n,a in candidat["artefacts"].items()}
    if revue.get("statut")!="accepte" or revue.get("cle")!=cle or revue.get("commit")!=commit_qa or revue.get("rapport_sha256")!=fichier_sha(rapport_path) or revue.get("plan_qa_sha256")!=fichier_sha(plan_qa_path) or revue.get("artefacts_sha256_git")!=hashes or not str(revue.get("reviseur","")).strip():
        raise ValueError("Revue visuelle explicite indépendante et concordante requise")
    spec=[x for x in spec_exact(manif) if x["cle"]==cle]
    nouveau=planifier(Path(manif["repo"]),base,spec,godot)
    nouveau["validation_anterieure"]={"commit_qa":commit_qa,"rapport_sha256":fichier_sha(rapport_path),"plan_qa_sha256":fichier_sha(plan_qa_path),"revue_sha256":fichier_sha(revue_path),
        "runtime_identique":nouveau["moteur"]==manif["moteur"],"retest_obligatoire":True}
    if attestation:
        nouveau["remaps_import_verifies"]={
            "commit_staging_initial":commit,"commit_qa":commit_qa,
            "attestation_import_sha256":fichier_sha(import_atteste),
            "remaps":{n:a for n,a in attestation["remaps"].items() if chemin_admis(cle,n)}}
        remaps_rejeu(nouveau,repo)
    elif manif.get("remaps_import_verifies"):
        nouveau["remaps_import_verifies"]=manif["remaps_import_verifies"]
        remaps_rejeu(nouveau,repo)
    return nouveau


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="action",required=True)
    q=sub.add_parser("planifier");q.add_argument("--repo",type=Path,required=True);q.add_argument("--base",default="origin/main");q.add_argument("--specification",type=Path,required=True);q.add_argument("--godot",type=Path,required=True);q.add_argument("--sortie",type=Path,required=True)
    q=sub.add_parser("stager");q.add_argument("--manifest",type=Path,required=True);q.add_argument("--worktree",type=Path,required=True);q.add_argument("--preuve",type=Path,required=True)
    q=sub.add_parser("attester-import");q.add_argument("--manifest",type=Path,required=True);q.add_argument("--staging",type=Path,required=True);q.add_argument("--plan-qa",type=Path,required=True);q.add_argument("--sortie",type=Path,required=True)
    q=sub.add_parser("rejouer");q.add_argument("--manifest",type=Path,required=True);q.add_argument("--staging",type=Path,required=True);q.add_argument("--plan-qa",type=Path,required=True);q.add_argument("--rapport",type=Path,required=True);q.add_argument("--revue",type=Path,required=True);q.add_argument("--import-atteste",type=Path);q.add_argument("--cle",required=True);q.add_argument("--base",default="origin/main");q.add_argument("--godot",type=Path,required=True);q.add_argument("--sortie",type=Path,required=True)
    a=p.parse_args()
    try:
        if a.action=="planifier":
            if a.sortie.resolve()==a.repo.resolve() or a.repo.resolve() in a.sortie.resolve().parents:raise ValueError("Manifeste hors dépôt obligatoire")
            r=planifier(a.repo,a.base,lire(a.specification),a.godot);ecrire(a.sortie,r);print(len(r["candidats"]),"candidats, aucune écriture du jeu")
        elif a.action=="stager":
            r=stager(lire(a.manifest),a.worktree,a.preuve);print(r["commit"],"local, import et QA nécessaires")
        elif a.action=="attester-import":
            m=lire(a.manifest);source=Path(m["repo"]).resolve()
            if source==a.sortie.resolve() or source in a.sortie.resolve().parents:raise ValueError("Preuve hors dépôt obligatoire")
            verifier_manifest(m)
            r=preuve_import(m,lire(a.staging),lire(a.plan_qa),fichier_sha(a.staging),fichier_sha(a.plan_qa))
            ecrire(a.sortie,r);print(len(r["remaps"]),"remaps attestés; aucune fusion")
        else:
            source=Path(lire(a.manifest)["repo"]).resolve()
            if a.sortie.resolve()==source or source in a.sortie.resolve().parents:raise ValueError("Manifeste hors dépôt obligatoire")
            r=rejeu(lire(a.manifest),lire(a.staging),a.plan_qa,a.rapport,a.revue,a.cle,a.base,a.godot,a.import_atteste,fichier_sha(a.staging));ecrire(a.sortie,r);print(a.cle,"rejeu préparé, nouvelle QA obligatoire")
        return 0
    except (OSError,ValueError,KeyError,StopIteration,subprocess.SubprocessError) as e:
        print(str(e),file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
