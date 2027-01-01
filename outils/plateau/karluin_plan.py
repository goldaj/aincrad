"""Construire le pays des ruines depuis le dessin 005-v1 et relire ses appuis.

Le plan est en mètres (est, sud), le jeu en (est, haut, sud). Le relief de
l'atlas devient porteur. Les réservations des descentes restent de vrais
vides dans le maillage commun à l'affichage et au contact.
"""
from __future__ import annotations

import argparse
import json
from math import cos, hypot, sin, tau
from pathlib import Path
import struct
import tempfile

import numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.spatial import cKDTree

from secteurs_plan import Atlas, Tuile, decouper, meler, lisse, verifier_joint
from karluin_lieux import completer
from rovia_normales import lisser

RACINE = Path(__file__).resolve().parents[2]
RAYON, PAS, N = 4840, 320, 32
DEMI = PAS*N//2
# Chaque ouvraison tombe sur les lignes de la grille de 1,25 m.
VIDES = {
    "catacombes": (557.5, 3400., 562.5, 3430.),
    "logis": (285.,3155.,290.,3165.),
    "remontee": (-247.5, 332.5, -232.5, 347.5),
    "mine": (-22.5, -22.5, 22.5, 22.5),
    "vieux": (1282.5, 3500., 1287.5, 3525.),
    "citerne": (-1640., -3867.5, -1620., -3852.5),
}
# Terrasses ajoutées au relief V1. Reporter tout changement dans les
# niveaux des pas de porte et les plans de coupe des scènes concernées.
TERRASSES = (
    (-180,4510, 58., 19, 222), (1260,3520, 49., 150, 282),
    (190,4160, 19., 62, 135),
    (285,3160, 32., 26, 83), (-240,340, 32., 33, 99),
    (-700,-2650, 26., 161, 303), (1960,-1630, 33., 39, 114),
    (3201.28,-3590.22, 17., 551, 730),
    (-3330,-1490, 31., 83, 163), (-2680,1405, 39., 105, 235),
    (3460,820, 32., 124, 219), (2040,2480, 29., 80, 145),
    (-1630,-3860, 31., 53, 117), (-3950,120, 43., 68, 139),
)
# Cinq ressauts entre les rues circulaires dont les cotes restent stables.
# La rampe de terre reste accessible hors du bâti.
COURONNES = (68.5, 113.5, 158.5, 203.5, 248.5)

# Accès aménagés dans le jeu, hors des 50 rues du relevé. Lier le départ
# au chemin pratiqué sans modifier les points de la carte de référence.
SENTIERS = [
    ([(360,3540),(360,3499)],3.),
    ([(-700,-2650),(-748,-2664),(-757,-2691)],3.),
    ([(145,-84),(150,-92),(160,-96)],3.),
    ([(199,4252),(190,4223),(190,4160),(190,4122),(206,4103),(275,4095)],4.6),
    ([(285,3170),(285,3190),(302,3214),(312,3219),(322,3235),(322,3262),
      (320.63,3283),(320.63,3365)],3.81),
]


def cellule(x, z):
    return int((z+DEMI)//PAS)*N+int((x+DEMI)//PAS)


def ecrire(f, d):
    f.write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":"), allow_nan=False)+"\n",
                 encoding="utf-8", newline="\n")


def plans(atlas):
    """Les deux départs du dédale ont chacun leur altitude et leur seuil."""
    v = [a["trace"][:] for a in atlas.voies]
    # La V1 conduit jusqu'aux gonds. La capsule doit s'arrêter devant
    # les battants sans faire demi-tour dans le relief de la porte.
    v[0] = v[0][:-3]+[[3140.0,-3481.2],[3138.75,-3485.0]]
    v[3] = [[-229.5,340.],[-227.25,335.5]]+v[3][3:]
    v[10] = v[10][:192]+[[3165.,-3488.75]]
    return v


class Pays:
    def __init__(self):
        a = self.a = Atlas(5)
        assert a.rayon == RAYON and a.pas == 10
        assert a.raccord("entree",4) == (-180,4510)
        assert a.raccord("sortie",6) == (3150,-3500)
        # -64 m est l'absence de cote hors du dessin. Étendre uniquement
        # pour l'interpolation du dernier pas, puis former la lèvre du disque.
        manque = a.h == -64.
        ids = distance_transform_edt(manque, return_distances=False, return_indices=True)
        a.h[manque] = a.h[tuple(ids[:,manque])]
        self.voies = plans(a)
        self.rues = [r["trace"] for r in a.traces["rues"]]
        self.axes = []
        for i, voie in enumerate(self.voies):
            if i == 2: continue  # le tunnel ne s'imprime pas au soleil
            p = voie if i != 10 else voie[:147]
            self.axes.append((p, a.voies[i]["largeur"]))
        for rue in a.traces["rues"]:
            self.axes.append((rue["trace"], rue["largeur"]))
        self.axes.extend(SENTIERS)
        lignes = [decouper(p,.7) for p,_ in self.axes]
        self.chemins = cKDTree(np.concatenate(lignes))
        self.demis = np.repeat([w*.5 for _,w in self.axes],[len(p) for p in lignes])

    def voie(self,q,limite=180.):
        d,k = self.chemins.query(q,distance_upper_bound=limite)
        return np.minimum(d,limite)-self.demis[np.minimum(k,len(self.demis)-1)]

    def choix(self,q,pas):
        x,z=q.T
        r=np.hypot(x,z)
        bord=abs(r-RAYON)
        if pas==10:
            retenir=(self.voie(q,115)<91)|(bord<51)|(r<449)|(np.hypot(x+700,z+2650)<651)
        elif pas==5:
            retenir=(self.voie(q,62)<41)|(bord<22)|(r<345)|(np.hypot(x+700,z+2650)<299)
        elif pas==2.5:
            retenir=(self.voie(q,32)<14)|(bord<11)|(r<299)|(np.hypot(x+700,z+2650)<190)
        else:
            retenir=(self.voie(q,15)<4.4)|(bord<4.2)|(r<282)
        marge=4*pas+2
        for a,b,c,d in VIDES.values():
            retenir|=(x>=a-marge)&(x<=c+marge)&(z>=b-marge)&(z<=d+marge)
        return retenir

    def hauteur(self,q):
        x,z=q.T
        r=np.hypot(x,z)
        d=self.voie(q)
        # Les dalles anciennes s'enfoncent au-delà du bas-côté. À l'écart
        # des voies, les lignes de ruines sont rompues par des affleurements.
        h = self.a.hauteur(q)
        houle=np.sin(x*.022+np.sin(z*.019))*np.cos(z*.036-x*.008)
        nervures=np.cos(.049*x+.017*z)*np.sin(.083*z)+.45*np.cos(.096*x-.106*z)
        h+=lisse(1.,50.,d)*(4.1*houle+1.23*nervures)
        for a,b,y,r1,r2 in TERRASSES:
            if min(x)>a+r2 or max(x)<a-r2 or min(z)>b+r2 or max(z)<b-r2: continue
            h=meler(h,y,lisse(r2,r1,np.hypot(x-a,z-b)))
        # La pente de la mine est interrompue au droit des maisons. Les
        # changements de niveau sont centrés entre deux couronnes de l'atlas.
        fosse=np.full(len(q),9.)
        for t in COURONNES: fosse+=4.2*lisse(t-8.5,t+8.5,r)
        h=meler(h,fosse,lisse(361.,274.,r))
        # Une butte douce entre les trois sentes du pré épargne les façades.
        h+=2.1*lisse(26.,0.,np.hypot(x+700,z+2650))
        ville=np.maximum(abs(x-640.),abs(z-3730.))
        h=meler(h,19.,lisse(476.,379.,ville))
        # Fenêtre sur le couchant de l'auberge. La rue transversale demeure
        # à son niveau et le creux commence à l'ouest du dernier îlot.
        h-=lisse(267.,113.,x)*lisse(170.,35.,abs(z-3800.))*14.
        # Les angles du dernier rang débordent légèrement du cercle. Le
        # sommet utile s'arrête côté intérieur. Le chant sombre descend au vide.
        h=meler(h,-58.,lisse(RAYON-.6,RAYON+3.1,r))
        return h,d

    def tuile(self,i,j):
        t=Tuile([i*PAS-DEMI,j*PAS-DEMI],PAS,[20,10,5,2.5,1.25],self.choix)
        h,d=self.hauteur(t.q)
        x,z=t.q.T
        t.xyz[:,1]=np.round(h,3)
        # 0 = limite du chemin, valeurs négatives dans le ruban. Deuxième
        # voie de texture réservée à l'enclave des prés et à ses lisières.
        pres=np.hypot((x+695)/890,(z+2640)/710)
        t.masques=np.stack((d.clip(-9.,51.),lisse(1.13,.46,pres)),axis=1)
        for nom,(a,b,c,e) in VIDES.items():
            if a>=t.bas[0]+PAS or c<=t.bas[0] or b>=t.bas[1]+PAS or e<=t.bas[1]: continue
            p=t.q[t.faces]
            u,v=p.mean(axis=1).T
            retire=(u>a)&(u<c)&(v>b)&(v<e)
            coins=p[retire]
            assert ((coins>=[a,b])&(coins<=[c,e])).all(),nom
            if len(coins):
                # Supprimer les sommets non reliés, que les normales ne
                # pourraient pas éclairer. Garder les coordonnées des joints.
                gardes,renvoi=np.unique(t.faces[~retire],return_inverse=True)
                t.faces=renvoi.reshape(-1,3)
                t.xyz=t.xyz[gardes]
                t.masques=t.masques[gardes]
                t.q=t.q[gardes]
        return t


def carte(pays,secteurs):
    a=pays.a
    d=dict(format="aincrad.karluin/1",nom="005   ·   Le pays des ruines",
           centre=[0,0,0],rayon=RAYON,taille=PAS,cote=N,secteurs=secteurs,
           stations=a.stations(a.lieux),poses=[],batiments=a.bati,pieces=[],lumieres=[],
           contour=[[round(RAYON*cos(i*tau/360),3),round(RAYON*sin(i*tau/360),3)] for i in range(360)],
           voies=pays.voies,axe=pays.voies[0],annexes=pays.rues,ouvertures=VIDES,
           sentiers=[chemin for chemin,_ in SENTIERS],
           largeurs=[v["largeur"] for v in a.voies],modes=[v["mode"] for v in a.voies],
           titres=[v["titre"] for v in a.voies],sous_roche=[],premier=601)
    d["longueurs"]=[round(np.linalg.norm(np.diff(p,axis=0),axis=1).sum(),2) for p in pays.voies]
    d["longueur"]=d["longueurs"][0]
    completer(d)
    return d


def fabriquer(cible):
    p=Pays()
    secteurs={}
    bords={}
    tmp=cible/"terrain.tmp"
    with tmp.open("wb") as f:
        # Conteneur commun avec le 004. Sa signature temporaire permet de
        # réutiliser le calcul des normales sur les deux éventails du joint.
        f.write(struct.pack("<4sIII",b"RV04",PAS,N,RAYON))
        for j in range(N):
            for i in range(N):
                if hypot((i+.5)*PAS-DEMI,(j+.5)*PAS-DEMI)>RAYON+PAS*.708: continue
                t=p.tuile(i,j)
                verifier_joint(t,PAS,i,j,bords)
                secteurs[str(j*N+i)]=t.ecrire(f,t.masques,[])+[False,[]]
            if j%4==3: print(j+1,"rangées",f.tell(),"octets",flush=True)
    lisser(tmp,cible/"karluin.bin",secteurs)
    tmp.unlink()
    with (cible/"karluin.bin").open("r+b") as f: f.write(b"KR5N")
    d=carte(p,secteurs)
    ecrire(cible/"karluin.json",d)
    print(len(secteurs),"secteurs",sum(x[3] for x in secteurs.values()),"sommets",
          sum(x[4]//3 for x in secteurs.values()),"triangles",d["longueur"],"m")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier",action="store_true")
    parser.add_argument("--sortie",type=Path,default=RACINE/"jeu/monde")
    args=parser.parse_args()
    args.sortie.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(prefix="relief-005-") as tmp:
        cible=Path(tmp)
        fabriquer(cible)
        for fichier in cible.iterdir():
            sortie=args.sortie/fichier.name
            if args.verifier:
                if sortie.read_bytes()!=fichier.read_bytes():
                    raise ValueError(f"{sortie.name} à régénérer")
            else: fichier.replace(sortie)


if __name__=="__main__":
    main()
