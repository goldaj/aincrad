"""Ancrer les bâtiments, les deux chaussées et les ponts sur le disque final."""
from argparse import ArgumentParser
from pathlib import Path
import json

import numpy as np
from friben_plan import CULÉES, TERRASSES
from relief_jeu import Relief


def verifier(dossier):
    d = json.loads((dossier/"friben.json").read_bytes())
    if (d["premier"],len(d["poses"]),len(d["stations"])) != (901,30,30):
        raise ValueError("Nombre ou origine des repères du 008")
    r = Relief.depuis_disque(dossier/"friben.bin",d)
    controles = 0

    def eprouver(x,z,y,tol=.006):
        nonlocal controles
        marche = r.hauteur(x,z)
        if not abs(marche-y)<tol:
            raise ValueError(f"{x:.3f}, {z:.3f} à {marche:.3f} m, attendu {y:.3f} m")
        controles += 1

    for a,b in CULÉES:
        for milieu in (a,b):
            for x in range(-13,14):
                for z in range(-12,13):
                    eprouver(x,z+milieu,4.)
        for z in np.arange(a+29.,b-29.,1.5):
            for x in (-6.,0.,6.):
                eprouver(x,z,.13,.02)
    for x,z,y,rayon,_ in (*TERRASSES,(0,2900,4,26,77),(0,-2900,4,26,77)):
        eprouver(x,z,y)
        for t in np.arange(0.,2*np.pi,.035):
            # Laisser une rangée entre le bord des triangles et le raccord.
            rad = min(rayon-2.,24. if abs(z)==2900. else .71*rayon)
            eprouver(x+rad*np.cos(t),z+rad*np.sin(t),y)
    print(controles,"appuis. Deux culées par pont, portes, quartiers et sommet du 008.")
    print("Départs à vérifier",[(s[4],round(q[1],3)) for s,q in zip(d["stations"],d["poses"]) if q[1]<.59])


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--monde",type=Path,default=Path(__file__).resolve().parents[2]/"jeu/monde")
    verifier(p.parse_args().monde)
