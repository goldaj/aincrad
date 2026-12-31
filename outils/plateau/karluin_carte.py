"""Fond du plan du 005 calculé sur les cotes du jeu, à quatre mètres par pixel."""
import argparse
from io import BytesIO
import zlib

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree

from secteurs_plan import lire, lisse
from karluin_plan import PAS, DEMI, N, RAYON, RACINE


def carte():
    pas=4
    n=PAS//pas
    axe=(np.arange(n)+.5)*pas
    q=np.stack(np.meshgrid(axe,axe),axis=-1).reshape(-1,2)
    hauteur=np.zeros((n*N,)*2,dtype="f4")
    pres=np.zeros_like(hauteur)
    plan=lire(RACINE/"jeu/monde/karluin.json")
    with (RACINE/"jeu/monde/karluin.bin").open("rb") as f:
        for index,fiche in plan["secteurs"].items():
            j,i=divmod(int(index),N)
            offset,taille,brut,m=fiche[:4]
            f.seek(offset)
            b=zlib.decompress(f.read(taille))
            if len(b)!=brut: raise ValueError(f"Secteur tronqué · {index}")
            p=np.frombuffer(b,dtype="<f4",count=m*3).reshape(m,3)
            uv=np.frombuffer(b,dtype="<f4",offset=m*12,count=m*2).reshape(m,2)
            d,k=cKDTree(p[:,::2]).query(q+(i*PAS-DEMI,j*PAS-DEMI),k=6)
            a=1./np.maximum(d*d,.0001)
            a/=np.sum(a,axis=1)[:,None]
            for champ,valeur in [(hauteur,p[:,1]),(pres,uv[:,1])]:
                champ[j*n:(j+1)*n,i*n:(i+1)*n]=np.sum(valeur[k]*a,axis=1).reshape(n,n)
    z,x=np.ogrid[-DEMI+pas/2:DEMI:pas,-DEMI+pas/2:DEMI:pas]
    r=np.hypot(x,z).astype("f4")
    y=gaussian_filter(hauteur,1.3)
    v,u=np.gradient(y,pas)
    lumiere=(.91+.58*u+.57*v)/np.sqrt(1.+u*u+v*v)
    impression=.59+lumiere*.456
    impression-=.097*np.exp(-((y%10.-4.7)**2)*1.5)
    impression+=.021*np.cos(x*.411-z*.335)
    cendre=np.hypot((x-1970)/1190,(z+1620)/658)
    ocre=1.-lisse(180.,460.,r)
    sol=np.empty((*y.shape,4),dtype=np.uint8)
    palette=np.array([[41,49,71],[81,80,87],[91,92,104],[112,108,109],
                      [143,136,127],[182,166,141]],dtype="f4")
    for k in range(3):
        niveau=np.interp(y,[0.,9.,24.,34.,55.,80.],palette[:,k])
        niveau=niveau*(1.-pres)+[71,132,99][k]*pres+ocre*[61,18,0][k]
        niveau*=1.-(1.-lisse(.42,1.1,cendre))*[.29,.19,.08][k]
        sol[:,:,k]=(niveau*impression).clip(0,255).astype(np.uint8)
    sol[:,:,3]=255*(1.-lisse(RAYON-1.6*pas,RAYON,r))
    sol[r>=RAYON,:]=0
    f=BytesIO()
    Image.fromarray(sol).save(f,"PNG",compress_level=6)
    return f.getvalue()


if __name__=="__main__":
    parse=argparse.ArgumentParser(description=__doc__)
    parse.add_argument("--verifier",action="store_true")
    options=parse.parse_args()
    sortie=RACINE/"jeu/art/karluin/carte.png"
    contenu=carte()
    if options.verifier:
        if contenu!=sortie.read_bytes(): raise SystemExit("Fond du 005 à régénérer")
    else:
        sortie.parent.mkdir(exist_ok=True,parents=True)
        sortie.write_bytes(contenu)
    print("Carte des ruines",len(contenu),"octets")
