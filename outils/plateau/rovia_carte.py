"""Fond hypsométrique de jeu. Lit les sommets effectivement joués, y compris les rives."""
from __future__ import annotations

import argparse
from io import BytesIO
import zlib

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree

from secteurs_plan import ROOT, lire, lisse
from rovia_plan import COTE, DEMI, EAU, NB, RAYON


def relief(dossier, pas):
    cote = COTE // pas
    axe = (np.arange(cote)+.5)*pas
    uv = np.stack(np.meshgrid(axe,axe),axis=-1).reshape(-1,2)
    hauteur = np.zeros((cote*NB,)*2, dtype=np.float32)
    plan = lire(dossier/"rovia.json")
    with (dossier/"rovia.bin").open("rb") as f:
        for index,adresse in plan["secteurs"].items():
            j,i = divmod(int(index),NB)
            offset,paquet,brut,n = adresse[:4]
            f.seek(offset)
            b = zlib.decompress(f.read(paquet))
            if len(b)!=brut: raise ValueError(f"Taille du secteur {index}")
            p = np.frombuffer(b,dtype="<f4",count=n*3).reshape(n,3)
            d,k = cKDTree(p[:,::2]).query(uv+(i*COTE-DEMI,j*COTE-DEMI),k=6)
            # L'inverse du carré garde les crêtes à cette échelle. Les tracés
            # fins en mètres se superposent dans les deux plans du moteur.
            a = 1./np.maximum(d*d,.0001)
            h = np.sum(p[:,1][k]*a,axis=1)/np.sum(a,axis=1)
            hauteur[j*cote:(j+1)*cote,i*cote:(i+1)*cote] = h.reshape(cote,cote)
    return hauteur


def carte():
    pas = 4
    h = relief(ROOT/"jeu/monde",pas)
    z,x = np.ogrid[-DEMI+pas/2:DEMI:pas,-DEMI+pas/2:DEMI:pas]
    r = np.hypot(x,z).astype("f4")
    y = gaussian_filter(h,1.3)
    v,u = np.gradient(y,pas)
    ombre = (.92+.39*u+.49*v)/np.sqrt(1.+u*u+v*v)
    ombre = .69+ombre*.39
    ombre -= .065*np.exp(-((y%10.-4.7)**2)*1.5)
    ombre += .022*np.cos((x*.55+z*.44))
    sol = np.empty((*h.shape,4),dtype=np.uint8)
    palette = np.array([[30,80,74],[54,111,85],[61,114,97],[72,113,99],[128,145,111],[171,164,132]],dtype="f4")
    eau = np.array([[27,94,115],[49,153,172],[145,210,191]],dtype="f4")
    l = lisse(EAU-.53,EAU+.5,h)
    for k in range(3):
        a = np.interp(y,[0.,9.,24.,34.,55.,80.],palette[:,k])*ombre
        b = np.interp(h,[-2.,-.3,1.],eau[:,k])
        sol[:,:,k] = (b+(a-b)*l).clip(0,255).astype(np.uint8)
    sol[:,:,3] = 255*(1.-lisse(RAYON-1.6*pas,RAYON,r))
    sol[r>=RAYON,:] = 0
    f = BytesIO()
    Image.fromarray(sol).save(f,"PNG",compress_level=6)
    return f.getvalue()


if __name__=="__main__":
    parse = argparse.ArgumentParser(description=__doc__)
    parse.add_argument("--verifier",action="store_true")
    options = parse.parse_args()
    sortie = ROOT/"jeu/art/rovia/carte.png"
    contenu = carte()
    if options.verifier:
        if contenu!=sortie.read_bytes(): raise SystemExit("Fond du 004 à régénérer")
    else:
        sortie.write_bytes(contenu)
    print("Carte des canaux",len(contenu),"octets")
