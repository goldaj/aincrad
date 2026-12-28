"""Usure au sol des chemins. Distance latérale signée et nature de la trace."""
from __future__ import annotations

from argparse import ArgumentParser
import json
import math
from pathlib import Path

import numpy as np

from terrain import MONDE, ORIGINE, save_bin, lisse

# Une trace positive réunit deux bandes de roulage, une négative fait
# réapparaître la litière sur les côtés d'une sente. La largeur physique et
# le talus du plan à 1:1 restent inchangés. Tous les choix sont interprétés.
INTENSITES = {"ouest": .92, "col": .87, "direct": .95, "nord-raccord": .48,
             "est": .79, "ferme": .97, "traverse": .81, "quai": .75, "est-raccord": .56,
             "pente": -.68, "tour": -.71, "sortie": -.56,
             "nord-bois": -.97, "peche": -.83}
GRILLE = 2048
CODE = 14.


def profil(nom, s, longueur):
    """Les traces se perdent sous la voûte, au bord des mares et aux bifurcations."""
    niveau = INTENSITES[nom]
    if nom=="ouest":
        foret = lisse((s-321.)/120.)*lisse((1562.-s)/198.)
        niveau = niveau*(1.-foret)-foret*.93
    if nom=="direct":
        marais = lisse((s-1200.)/196.)*lisse((2150.-s)/221.)
        niveau = niveau*(1.-marais)-marais*.76
    return niveau*lisse((s-9.)/18.)*lisse((longueur-9.-s)/18.)


# « fin-est » suit le même chemin que les derniers mètres de « sortie ».
# Une seule lecture protège la trace continue jusqu'au col.
def chemins(source):
    d = json.loads((source/"chemins.json").read_text(encoding="utf-8"))
    return {k: np.array(d["routes"][k], dtype=float) for k in INTENSITES}


def compiler(source=MONDE, n=GRILLE):
    pas = 10240./n
    resultat = np.full((n,n,2),128,dtype="u1")
    proximite = np.full((n,n),100.,dtype="f4")
    ox, oz = ORIGINE
    # Une personne peut arriver d'un autre chemin au croisement. Effacer
    # la jonction sur les deux branches avant de fusionner le reste.
    for nom,pts in chemins(source).items():
        cotes = np.r_[0.,np.linalg.norm(np.diff(pts,axis=0),axis=1).cumsum()]
        u,v = ((pts-ORIGINE)/pas-.5).T
        bord = math.ceil(12./pas)+1
        a, b = int(u.min())-bord, int(v.min())-bord
        sl = np.s_[b:int(v.max())+bord+2,a:int(u.max())+bord+2]
        carte, proche = resultat[sl], proximite[sl]
        distance = np.full(proche.shape, 48.)
        abscisse = np.zeros_like(distance)
        x = ox+pas*(a+.5+np.arange(distance.shape[1]))[None,:]
        z = oz+pas*(b+.5+np.arange(distance.shape[0]))[:,None]
        for j,((x0,z0),(x1,z1)) in enumerate(zip(pts,pts[1:])):
            longueur = cotes[j+1]-cotes[j]
            if longueur < .0001: continue
            h = slice(int(min(u[j],u[j+1]))-a-bord,int(max(u[j],u[j+1]))-a+bord+2)
            v0 = slice(int(min(v[j],v[j+1]))-b-bord,int(max(v[j],v[j+1]))-b+bord+2)
            p, q = x[:,h]-x0,z[v0,:]-z0
            c, s = (x1-x0)/longueur,(z1-z0)/longueur
            t = np.clip(p*c+q*s, 0., longueur)
            d = np.copysign(np.hypot(p-c*t,q-s*t),q*c-p*s)
            ancien = distance[v0,h]
            ecrire = abs(d)<abs(ancien)
            np.copyto(ancien,d,where=ecrire)
            np.copyto(abscisse[v0,h],cotes[j]+t,where=ecrire)
        r = np.abs(distance)
        coefficient = profil(nom,abscisse,cotes[-1])
        coefficient *= lisse((13.5-r)/3.7)
        croise = lisse((np.maximum(proche,r)-6.3)/6.7)
        garder = r<proche
        intensite = np.where(garder,coefficient*127.,carte[...,1].astype(float)-128)
        carte[...,1] = 128+np.rint(croise*intensite)
        carte[...,0][garder] = np.clip(128+np.rint(CODE*distance[garder]),1,255)
        np.minimum(proche,r,out=proche)
    resultat[proximite>13.5]=128
    return resultat


def ecart(image, source=MONDE):
    """Rejouer les lectures bilinéaires à l'axe du tracé et à 76 cm de part et d'autre."""
    pas = 10240./len(image)
    def lire(p):
        u,v = ((p-ORIGINE)/pas-.5).T
        i,j=u.astype(int),v.astype(int)
        x,z=(u-i)[:,None],(v-j)[:,None]
        e = (image[j,i]*(1-x)+image[j,i+1]*x)*(1-z)+(image[j+1,i]*(1-x)+image[j+1,i+1]*x)*z
        return (e[:,0]-128.)/CODE, (e[:,1]-128.)/127.
    for nom,points in chemins(source).items():
        ax=np.diff(points,axis=0)
        norme=np.linalg.norm(ax,axis=1)
        normal=np.stack([-ax[:,1],ax[:,0]],axis=1)/norme[:,None]
        milieu=points[:-1]+ax*.5
        ecarts=[]
        for i in [-.76,0.,.76]:
            d,niveau=lire(milieu+normal*i)
            ecarts.extend(abs(d-i)[abs(niveau)>.35].tolist())
        yield nom, np.quantile(ecarts,[.5,.95,1.]), len(ecarts)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--sol", type=Path, default=MONDE)
    cli.add_argument("--sortie", type=Path, default=MONDE/"usure.bin")
    args = cli.parse_args()
    save_bin(args.sortie, compiler(args.sol))
