"""Draft an evidence block from exact QA receipts; never approves art or publishes."""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path

PHASES = ("geometrie", "marche", "jour", "soir")
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1<<20), b""): h.update(chunk)
    return h.hexdigest()
def read(p): return json.loads(p.read_text(encoding="utf-8"))
def require(ok, message):
    if not ok: raise ValueError(message)
def safe(base, relative):
    p=(base/relative).resolve(strict=True)
    require(base.resolve() in p.parents and p.is_file(), "preuve hors dossier: "+str(relative))
    return p

def valid_key(key):
    return bool(re.fullmatch(r"(?:e\d{5}|[rl]\d{4})",key))

def summarize(folder, key, report_path=None):
    require(valid_key(key), "cle invalide")
    pp,rp=folder/"plan.json",report_path or folder/"rapport.json"
    plan,report=read(pp),read(rp)
    require(report["commit"]==plan["commit"] and report["provenance_verifiee"], "provenance non concordante")
    require(re.fullmatch(r"[0-9a-f]{40}",plan["commit"]),"commit incomplet")
    h=report["maisons"][key]
    require(h["statut"]=="revue_visuelle_requise", "banc non qualifie")
    planned=[x for x in plan["phases"] if x["cle"]==key]
    q={x["phase"]:x for x in planned}
    res={x["phase"]:x for x in h["phases"]}
    require(len(planned)==len(h["phases"])==4 and set(q)==set(res)==set(PHASES),"phases manquantes ou dupliquees")
    asset=f"jeu/art/interieurs_001/{key}.glb"; house=f"jeu/monde/interieurs_001_additions/{key}.json"
    require(all(x in plan["empreintes"] for x in (asset,house)),"empreintes source manquantes")
    rows=[]
    for phase in PHASES:
        x,y=res[phase],q[phase]
        require(x["cle"]==key and x["statut"]=="technique_ok" and x["ecarts"]==0 and x["controles"]>0 and not x["motifs"],"phase non qualifiee: "+phase)
        state=read(safe(folder,f"etats/{key}-{phase}.json")); require(state==x["recu"] and state["commit"]==plan["commit"] and state["commande"]==y["commande"] and state["code"]==0 and state["empreintes_verifiees"],"recu modifie: "+phase)
        require(y["dossier"]==f"{key}/{phase}","dossier phase inattendu")
        base=folder/y["dossier"]
        for name in ("sortie.log","erreurs.log"):
            digest=sha(safe(base,name)); require(digest==x["preuves"][name]==state["preuves"][name],"journal modifie: "+phase+"/"+name)
        expected={f"2-{key}-{v}.png" for v in y["captures"]}
        require(set(x["images"])==expected,"liste images incomplete")
        for name,m in x["images"].items():
            image=safe(base,"captures/"+name)
            require(m["dimensions"]==[1440,810] and image.stat().st_size==m["octets"] and sha(image)==m["sha256"]==state["preuves"]["captures/"+name],"image modifiee: "+name)
        stdout=(base/"sortie.log").read_text(encoding="utf-8",errors="replace")
        m=re.search(r"(?m)^Seuil "+key+r".*?, ([0-9.]+) m ",stdout)
        levels=x.get("niveaux",[])
        require([i["niveau"] for i in levels]==y["niveaux"],"niveaux incoherents")
        rows.append({"phase":phase,"controles":x["controles"],"images":len(expected),"marche_m":float(m.group(1)) if m else None,"niveaux":levels,"sortie_sha256":x["preuves"]["sortie.log"],"erreurs_sha256":x["preuves"]["erreurs.log"],"duree_s":state["duree_s"]})
    require(sum(x["controles"] for x in rows)==h["controles"] and sum(x["images"] for x in rows)==h["images"],"totaux modifies")
    return {"cle":key,"commit_qa":plan["commit"],"godot":plan["godot_version"],"godot_sha256":plan["godot_sha256"],"glb_sha256":plan["empreintes"][asset],"plan_brut_sha256":plan["empreintes"][house],"plan_qa_sha256":sha(pp),"rapport_sha256":sha(rp),"controles":h["controles"],"images":h["images"],"phases":rows,"validation_artistique":False,"fusion_autorisee":False,"note":"Preuves historiques revérifiées, pas de réexécution ni de verdict visuel."}

def markdown(d):
    lines=[f"### Preuves techniques {d['cle'].upper()}","",f"Révision `{d['commit_qa']}`, Godot `{d['godot']}` ; {d['controles']} contrôles, {d['images']} vues. GLB `{d['glb_sha256']}`, plan brut `{d['plan_brut_sha256']}`.","","| Phase | Contrôles | Marche (m) | Images | SHA-256 journal de sortie |","|---|---:|---:|---:|---|"]
    for p in d["phases"]:
        lines.append(f"| {p['phase']} | {p['controles']}/{p['controles']} | {p['marche_m'] if p['marche_m'] is not None else '—'} | {p['images']} | `{p['sortie_sha256']}` |")
    lines.extend(["",f"Plan QA `{d['plan_qa_sha256']}` ; rapport `{d['rapport_sha256']}`. Contrôles d'intégrité des reçus, journaux et images : réussis.","", "Revue visuelle indépendante, conclusion de régression et décision de fusion à joindre séparément. Ce brouillon n'autorise aucune publication.",""])
    return "\n".join(lines)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("qa",type=Path);p.add_argument("cle");p.add_argument("--json",action="store_true");p.add_argument("--rapport",type=Path,help="instantane partiel explicite, hors dossier original");a=p.parse_args()
    try:
        d=summarize(a.qa.resolve(strict=True),a.cle,a.rapport.resolve(strict=True) if a.rapport else None);print(json.dumps(d,ensure_ascii=False,indent=2) if a.json else markdown(d));return 0
    except (OSError,KeyError,ValueError,TypeError) as e: print(str(e),file=__import__('sys').stderr);return 2
if __name__=="__main__":raise SystemExit(main())
