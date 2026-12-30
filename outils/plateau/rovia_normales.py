"""Ombrage commun aux tuiles d'un même sol, à partir de ses triangles.

L'arête géométrique est inchangée. À la jonction de deux secteurs, les
angles des deux éventails de triangles contribuent à la même normale.
"""
from pathlib import Path
import json
import zlib
import struct
import tempfile

import numpy as np


def normales(position,faces):
    a=position[faces].astype(np.float64)
    e=np.roll(a,-1,axis=1)-a
    croix=np.cross(e[:,0],e[:,1])
    aire=np.linalg.norm(croix,axis=1)
    if np.min(aire)<1.e-9: raise ValueError("Triangle plat")
    croix*=np.sign(croix[:,1:2])/aire[:,None]
    n=np.zeros(position.shape,dtype=np.float64)
    for k in range(3):
        angle=np.arctan2(aire,-np.sum(e[:,k]*e[:,k-1],axis=1))
        np.add.at(n,faces[:,k],angle[:,None]*croix)
    return n


def triangles(f,fiche):
    debut,taille,brut,n,i,eau,lots=fiche
    f.seek(debut)
    bloc=zlib.decompress(f.read(taille))
    if len(bloc)!=brut: raise ValueError(f"Taille du secteur à {debut}")
    fin=20*n+4*i+64*sum(lots[2::3])
    if len(bloc) not in (fin,fin+12*n): raise ValueError("Bloc de normales tronqué")
    xyz=np.frombuffer(bloc,dtype="<f4",count=3*n).reshape(n,3)
    faces=np.frombuffer(bloc,dtype="<i4",count=i,offset=20*n).reshape(-1,3)
    return bloc[:fin],xyz,faces


def lisser(source,cible,secteurs):
    """Mettre à jour les adresses. L'ordre des secteurs est celui du fichier."""
    adresses=sorted(secteurs,key=lambda k:secteurs[k][0])
    joints={}
    par_secteur={}
    with source.open("rb") as f,cible.open("wb") as sortie:
        code,pas,nombre,rayon=struct.unpack("<4sIII",f.read(16))
        if code not in (b"RV04",b"RV4N"): raise ValueError("Code de plateau")
        sortie.write(struct.pack("<4sIII",b"RV4N",pas,nombre,rayon))
        for cle in adresses:
            b,p,t=triangles(f,secteurs[cle])
            n=normales(p,t)
            # Les postes à la même cote sont exactement les mêmes au mètre
            # binaire. Les bords de la grille sont des coordonnées entières.
            masque=np.any((p[:,::2]+pas*nombre*.5)%pas==0.,axis=1)
            ids=np.flatnonzero(masque)
            for i in ids:
                q=(float(p[i,0]),float(p[i,2]))
                if q in joints:
                    joints[q]+=n[i]
                else: joints[q]=n[i].copy()
            par_secteur[cle]=n,ids
        for cle in adresses:
            b,p,t=triangles(f,secteurs[cle])
            n,ids=par_secteur.pop(cle)
            for i in ids:
                n[i]=joints[(float(p[i,0]),float(p[i,2]))]
            n/=np.linalg.norm(n,axis=1)[:,None]
            if not np.all(np.isfinite(n)) or np.min(n[:,1])<=0.: raise ValueError(f"Normale en défaut {cle}")
            # Quantification au 1/1024, puis lecture vectorielle par Godot.
            n=np.rint(n*1024.)/1024.
            n[n==0]=0.
            b+=n.astype("<f4").tobytes()
            paquet=zlib.compress(b,3)
            secteurs[cle][:3]=[sortie.tell(),len(paquet),len(b)]
            sortie.write(paquet)
    print(len(joints),"sommets de bord réunis sur",len(adresses),"secteurs")


def recompiler(dossier):
    plan=dossier/"rovia.json"
    d=json.loads(plan.read_text(encoding="utf-8"))
    src=dossier/"rovia.bin"
    with tempfile.TemporaryDirectory() as temporaire:
        p=Path(temporaire)/src.name
        q=p.with_name(plan.name)
        lisser(src,p,d["secteurs"])
        q.write_text(json.dumps(d,separators=(",",":"),ensure_ascii=False)+"\n",encoding="utf-8",newline="\n")
        p.replace(src)
        q.replace(plan)


if __name__=="__main__":
    recompiler(Path(__file__).resolve().parents[2]/"jeu/monde")
