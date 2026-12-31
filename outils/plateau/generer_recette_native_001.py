"""Assemble une recette native Cite indépendante, sans exécuter son code.

Le tronc commun génère appuis de mobilier à partir des sommets et une route
horizontale A* avec retour direct. Le fragment auteur reste responsable de
l'architecture, des objets originaux, des stations et de leurs vérifications.
"""
from __future__ import annotations
import argparse
import ast
import csv
import hashlib
import math
from pathlib import Path
import re
import sys

TEMPLATE=Path(__file__).with_name("recette_native_001_tronc.py.txt")
TAIL='\nif __name__=="__main__":main()\n'
COTES={"W":"shell_width","D":"shell_depth","H":"ground_storey_height","U":"upper_storey_height",
       "SX":"sx","SY":"sy","SZ":"sz","DW":"door_width","DH":"door_height"}


def constants(text):
    tree=ast.parse(text); out={}
    required={"CLE","SCENE","ID","VARIANTE","SEUIL","DEHORS","VOLS",*COTES}
    for st in tree.body:
        if isinstance(st,ast.Assign):
            for target in st.targets:
                if isinstance(target,ast.Name) and target.id in required:
                    if target.id in out:raise ValueError("Constante dupliquée: "+target.id)
                    out[target.id]=ast.literal_eval(st.value)
    if set(out)!=required:raise ValueError("Constantes manquantes: "+str(sorted(required-out.keys())))
    if sum(isinstance(n,ast.FunctionDef) and n.name=="construire" for n in tree.body)!=1:
        raise ValueError("Une fonction construire auteur est requise")
    return out


def nombre(x):
    return isinstance(x,(int,float)) and not isinstance(x,bool) and math.isfinite(x)


def egal(a,b,tol=1e-6):
    return nombre(a) and abs(a-float(b))<=tol


def verifier(frag,row):
    c=constants(frag)
    key=c["CLE"]
    if not isinstance(key,str) or not re.fullmatch(r"e[0-9]{5}",key) or int(key[1:])==0:
        raise ValueError("Identifiant ordinaire Cite invalide")
    if row["origin"]!=key.upper() or c["SCENE"]!=key.upper() or c["ID"]!=int(row["entrance_id"]) or c["ID"]!=100000+int(key[1:]):
        raise ValueError("Identifiant inventaire non concordant")
    if row["status"]!="a_faire" or row["qa_status"]!="non_commence":
        raise ValueError("Adresse non disponible dans l'inventaire")
    if row["model"]!="Cite"+str(c["VARIANTE"]) or not isinstance(c["VARIANTE"],int):
        raise ValueError("Adaptateur spécifique aux Cite ordinaires")
    for k,n in COTES.items():
        if not egal(c[k],row[n]):raise ValueError("Cote non concordante: "+k)
    for k,names in (("SEUIL",("threshold_x","threshold_z")),("DEHORS",("outward_x","outward_z"))):
        if not isinstance(c[k],(list,tuple)) or len(c[k])!=2 or not all(egal(a,row[b]) for a,b in zip(c[k],names)):
            raise ValueError("Repère non concordant: "+k)
    if not egal(float(row["door_local_x"]),0):raise ValueError("Porte non centrée hors contrat")
    vols=c["VOLS"]
    if not isinstance(vols,(tuple,list)) or len(vols)!=int(row["storeys"])-1:
        raise ValueError("Nombre de trémies/volées incorrect")
    for v in vols:
        if not isinstance(v,(tuple,list)) or len(v)!=4 or not all(nombre(x) for x in v):
            raise ValueError("Volée invalide")
        a,b,z,w=v
        if w<1.173 or abs(a-b)<2.0 or any(abs(x)>=c["W"]/2-.2 for x in (a,b)) or not -c["D"]+.2<z-w/2<z+w/2<-.2:
            raise ValueError("Volée hors coque ou trop étroite")
    return key


def head(key):
    return '"""'+key.upper()+' — recette native originale, non canonique."""\n'


def assembler(fragment,modele,row):
    key=verifier(fragment,row)
    source=head(key)+modele+fragment+TAIL
    compile(source,"interieur_"+key+".py","exec")
    return source


def extraire(source,modele,key):
    prefix=head(key)+modele
    if not source.startswith(prefix) or not source.endswith(TAIL):
        raise ValueError("Recette différente du tronc exact; ne pas modifier ou reconstruire aveuglément")
    fragment=source[len(prefix):-len(TAIL)]
    if constants(fragment)["CLE"]!=key:raise ValueError("Identité du fragment incorrecte")
    return fragment


def lire(path):return path.read_text(encoding="utf-8-sig")
def empreinte(s):return hashlib.sha256(s.encode("utf-8")).hexdigest()


TEMPLATE_CAPSULE=TEMPLATE.with_name("recette_native_001_tronc_capsule.py.txt")
TEMPLATE_CAPSULE_STRICT=TEMPLATE.with_name("recette_native_001_tronc_capsule_exact.py.txt")
TEMPLATES={"v1":TEMPLATE,"capsule":TEMPLATE_CAPSULE,"capsule-exact":TEMPLATE_CAPSULE_STRICT}

def extraire_version(source,key,version="auto"):
    versions=list(TEMPLATES) if version=="auto" else [version]
    matches=[]
    for v in versions:
        try:matches.append((v,extraire(source,lire(TEMPLATES[v]),key)))
        except ValueError:pass
    if len(matches)!=1:raise ValueError("Recette différente du tronc exact ou version ambiguë")
    return matches[0]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    q=p.add_subparsers(dest="action",required=True)
    s=q.add_parser("generer")
    s.add_argument("--fragment",type=Path,required=True);s.add_argument("--inventaire",type=Path,required=True)
    s.add_argument("--sortie",type=Path,required=True);s.add_argument("--tronc",choices=tuple(TEMPLATES),default="capsule-exact")
    s=q.add_parser("extraire");s.add_argument("--recette",type=Path,required=True);s.add_argument("--cle",required=True);s.add_argument("--sortie",type=Path,required=True);s.add_argument("--tronc",choices=("auto",*TEMPLATES),default="auto")
    a=p.parse_args()
    try:
        if a.action=="generer":
            m=lire(TEMPLATES[a.tronc])
            f=lire(a.fragment);key=constants(f)["CLE"]
            with a.inventaire.open(encoding="utf-8-sig",newline="") as flux:
                rows=[r for r in csv.DictReader(flux) if r["origin"]==key.upper()]
            if len(rows)!=1:raise ValueError("Adresse introuvable ou dupliquée")
            if a.sortie.name!="interieur_"+key+".py":raise ValueError("Nom de recette incorrect")
            out=assembler(f,m,rows[0])
        else:
            version,out=extraire_version(lire(a.recette),a.cle,a.tronc)
            print("Tronc",version)
        # Sortie nouvelle, jamais écraser une recette auteur.
        with a.sortie.open("x",encoding="utf-8",newline="\n") as f:f.write(out)
        print("SHA-256 LF",empreinte(out),"; aucune fabrication ou publication")
        return 0
    except (OSError,ValueError,TypeError,SyntaxError,KeyError) as e:
        print(str(e),file=sys.stderr);return 2

if __name__=="__main__":raise SystemExit(main())
