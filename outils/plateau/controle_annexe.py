"""Audit indépendant d'une annexe de poses par cellules au format RP01."""
import json
from pathlib import Path
import struct
from verifier_quartiers import verifier_bloc, verifier_poses


def cellules(fichier):
    """Relire les paquets dans l'ordre physique et écarter toute lacune."""
    with Path(fichier).open("rb") as f:
        magie,pas,taille=struct.unpack("<4sII",f.read(12))
        if magie!=b"RP01" or pas!=76: raise ValueError(f"{fichier} · format ou maille")
        index=json.loads(f.read(taille))
        base=f.tell()
        for k,(offset,n,brut) in sorted(index.items(),key=lambda ligne:ligne[1][0]):
            donnees=json.loads(verifier_bloc(f,base+offset,n,brut,k))
            if not donnees: raise ValueError(f"{k} · paquet vide")
            yield k,donnees
        if f.read(1): raise ValueError("Cellule non référencée en fin de fichier")


def verifier_annexe(fichier,modeles,pris):
    nombre=0
    poses=0
    for cle,banques in cellules(fichier):
        nombre+=1
        for banque,table in banques.items():
            pris.add(banque)
            poses+=verifier_poses(cle,banque,table,modeles)
    if not poses: raise ValueError(f"{fichier} · aucune pose")
    return nombre,poses
