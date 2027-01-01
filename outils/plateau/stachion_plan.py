"""Stachion et les cinq secteurs du 006. Un seul sol pour l'image et pour la marche."""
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

from secteurs_plan import Atlas, Tuile, decouper, lisse, meler, verifier_joint
from rovia_normales import lisser
from nappes_plan import emprise
from relief_jeu import Relief

# Départs des quatre traversées, rues longitudinales et venelles raccordées
# aux deux quais. Même cote que les surfaces de stachion_quais.py.
QUAIS = {f"rue_{i}": 2.227 for i in (28,29,30,31,32,38,39,40,41,42,43,50,52,53,54,55)}

RACINE = Path(__file__).resolve().parents[2]
RAYON, PAS, N = 4800, 320, 32
DEMI = PAS*N//2
VILLE = (2200., -2420.)
SEUIL = (3150., -3500.)
TOUR = (3360., 2720.)
EAU = .55

# Est, hauteur d'appui, sud, point visé dans le plan et inclinaison.
DEPARTS = {
    "seuil": (3147.6745, 7.04, -3498.8372, 3139.15, -3494.7, -.033),
    "stachion": (2188., 15.052, -2402., 2200., -2420., .09),
    "residence": (2200., 24., -2621.48, 2200., -2675., .191),
    "auberge": (2436., 15., -2438., 2432., -2438., .048),
    "cascade": (556., 2.24, -4270., 551.1, -4395., .231),
    "pilier": (570.39, 10.048, -4394.74, 559.15, -4436.09, .12),
    "tour": (3340.35, 13., 2705.4, 3342.09287, 2706.71029, .036),
    "lisiere": (3385., 11.218, -1450.16, 3385.8, -1432.95, .135),
    "suribus": (735., 2.2, -2720., 709., -2754., .066),
    "pont": (689., 2.227, -2732., 708., -2760., .119),
    "rive": (791.65, 2.227, -2879.58, 797.91, -2879.58, .056),
    "aralo": (-1475., 15., -2656.7, -1460., -2670., .076),
}


class Pays:
    def __init__(self):
        a = self.a = Atlas(6)
        if a.rayon != RAYON or a.pas != 10 or a.raccord("entree", 5) != SEUIL:
            raise ValueError("Édition ou arrivée du 006 modifiée")
        if a.raccord("sortie", 7) != TOUR:
            raise ValueError("Revoir le débouché du désert")
        # Étendre la dernière mesure de la carte uniquement pour interpoler
        # la lèvre avant la coupe circulaire finale du shader.
        masque = a.h == -64.
        ids = distance_transform_edt(masque, return_distances=False, return_indices=True)
        a.h[masque] = a.h[tuple(ids[:, masque])]
        self.voies = [v["trace"] for v in a.voies]
        self.rues = [r["trace"] for r in a.traces["rues"]]
        rues = [r for r in a.traces["rues"] if not self.sous_voute(r["trace"][0])]
        self.voirie = self.index([v for v in a.voies if v["mode"] != "souterrain"] + rues)
        self.galeries = self.index([v for v in a.voies if v["mode"] == "souterrain"])
        self.eau = cKDTree(decouper(a.traces["rivieres"][0][1], 1.))
        self.villes = [v for v in a.traces["villes"] if not v["couvert"]]

    @staticmethod
    def sous_voute(point):
        return hypot(point[0]-35, point[1]-3230) < 400

    @staticmethod
    def index(voies):
        lignes = [decouper(v["trace"], .85) for v in voies]
        return cKDTree(np.concatenate(lignes)), np.repeat(
            [v["largeur"]*.5 for v in voies], [len(v) for v in lignes])

    @staticmethod
    def distance(reseau, q, limite=100.):
        arbre, largeurs = reseau
        d, k = arbre.query(q, distance_upper_bound=limite+6.)
        return np.minimum(limite, d-largeurs[np.minimum(k, len(largeurs)-1)])

    def choix(self, q, pas):
        x, z = q.T
        bord = np.abs(np.hypot(x, z)-RAYON)
        largeur = {10: 71., 5: 31., 2.5: 11., 1.25: 3.9}[pas]
        seuil = (self.distance(self.voirie, q, largeur) < largeur) | (bord < pas*3.4)
        seuil |= self.distance(self.galeries, q, largeur) < largeur
        seuil |= self.eau.query(q, distance_upper_bound=largeur+17)[0] < largeur+14
        if pas >= 5:
            for v in self.villes:
                seuil |= np.hypot(x-v["x"], z-v["y"]) < v["r"]*1.4
        return seuil

    def hauteur(self, q):
        x, z = q.T
        rayon = np.hypot(x, z)
        d = self.distance(self.voirie, q)
        h = self.a.hauteur(q)
        # Affleurements et talus s'éteignent sur l'axe des chemins.
        bancs = np.sin(.021*x + .018*z) * np.cos(.034*z + np.sin(.024*x))
        mousses = np.cos(.084*z + .07*x) * np.sin(.077*x - .062*z)
        h += lisse(.55, 37., d) * (2.77*bancs + .58*mousses) * lisse(1.5, 9., h)
        # Le plan en relief marque les cuvettes à +1 m. Dégager l'épaisseur
        # immergée uniquement au voisinage des bassins de cette édition.
        cuvette = np.zeros_like(h)
        for _, u, v, a, b, _ in self.a.traces["lacs"]:
            r = max(a, b)
            if u-1.42*r <= x.max() and x.min() <= u+1.42*r and v-1.42*r <= z.max() and z.min() <= v+1.42*r:
                cuvette = np.maximum(cuvette, lisse(1.42, 1.12, np.hypot(x-u, z-v)/r))
        h -= .93 * cuvette * lisse(3., 1., h)
        eau = self.eau.query(q, distance_upper_bound=55.)[0]
        h = meler(h, .27 + .48*lisse(6., 12., eau), lisse(15., 10., eau))
        # Lit de 24 m au droit des quais. Le sommet du mur de rive
        # prolonge exactement le trottoir. Fond assez bas pour rester sous l'eau.
        bord = lisse(10.75, 12.35, eau)
        port = np.hypot(x-735., z+2720.)
        h = meler(h, .14+2.06*bord, lisse(307., 242., port))
        ville = np.maximum(abs(x-VILLE[0]), abs(z-VILLE[1]))
        plateau = 15. + 9.*lisse(-2490., -2576., z) - 6.*lisse(-2330., -2265., z)
        h = meler(h, plateau, lisse(403., 335., ville))
        for a, b, y, interieur, exterieur in (
                (*SEUIL, 7., 32., 64.), (*TOUR, 13., 61., 140.),
                (3240., 1720., 13., 78., 136.), (-1460., -2670., 15., 112., 181.)):
            if a-exterieur <= x.max() and x.min() <= a+exterieur and b-exterieur <= z.max() and z.min() <= b+exterieur:
                h = meler(h, y, lisse(exterieur, interieur, np.hypot(x-a, z-b)))
        return meler(h, -58., lisse(RAYON-.76, RAYON+3.1, rayon)), d

    def tuile(self, i, j):
        t = Tuile([i*PAS-DEMI, j*PAS-DEMI], PAS, [20, 10, 5, 2.5, 1.25], self.choix)
        h, d = self.hauteur(t.q)
        t.xyz[:, 1] = np.round(h, 3)
        x, z = t.q.T
        jardin = lisse(344., 326., np.maximum(abs(x-VILLE[0]), abs(z-VILLE[1])))
        jardin = np.maximum(jardin, .58*lisse(239., 197., np.hypot(x-735.,z+2720.)))
        t.masques = np.column_stack((d.clip(-9., 51.), jardin))
        return t


def carte(pays, secteurs, nappes):
    a = pays.a
    stations = {t[4]: t for t in a.stations(a.lieux)}
    axe = pays.voies[0]
    cible = [stations["stachion"][1], stations["stachion"][2]]
    centre = next(i for i, t in enumerate(axe) if list(t) == cible)
    return dict(format="aincrad.stachion/1", nom="006   ·   Les cinq rives de Talpha",
                centre=[0, 0, 0], rayon=RAYON, nappes=nappes, niveau_eau=EAU, taille=PAS, cote=N, secteurs=secteurs,
                stations=[stations[k] for k in DEPARTS], poses=list(DEPARTS.values()),
                batiments=a.bati, pieces=[], lumieres=[], premier=701, sous_roche=[],
                contour=[[round(RAYON*cos(i*tau/360), 3), round(RAYON*sin(i*tau/360), 3)] for i in range(360)],
                voies=pays.voies, annexes=pays.rues, axe=axe[:centre+1],
                largeurs=[v["largeur"] for v in a.voies], modes=[v["mode"] for v in a.voies],
                rivieres=a.traces["rivieres"], lacs=a.traces["lacs"], massifs=a.traces["massifs"])


def fabriquer(cible):
    p=Pays()
    secteurs={}
    nappes={}
    debut, suite=p.a.traces["rivieres"][0][1][:2]
    amont=(debut,np.subtract(suite,debut))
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
                surface=emprise(t,EAU,RAYON-80.,amont if j*PAS-DEMI<-4320 else None)
                if surface: nappes[str(j*N+i)]=surface
                verifier_joint(t,PAS,i,j,bords)
                secteurs[str(j*N+i)]=t.ecrire(f,t.masques,[])+[False,[]]
            if j%4==3: print(j+1,"rangées",f.tell(),"octets",flush=True)
    lisser(tmp,cible/"stachion.bin",secteurs)
    tmp.unlink()
    with (cible/"stachion.bin").open("r+b") as f: f.write(b"ST6N")
    d=carte(p,secteurs,nappes)
    d["sondes"]=Relief.depuis_disque(cible/"stachion.bin",d).sondes_trajets(tabliers=QUAIS)
    (cible/"stachion.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":"), allow_nan=False)+"\n", encoding="utf-8", newline="\n")
    print(len(secteurs),"secteurs",sum(x[3] for x in secteurs.values()),"sommets",
          sum(x[4]//3 for x in secteurs.values()),"triangles",len(d["poses"]), "départs")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier",action="store_true")
    parser.add_argument("--departs",action="store_true",help="Reprendre les poses sans reconstruire le disque")
    parser.add_argument("--sortie",type=Path,default=RACINE/"jeu/monde")
    args=parser.parse_args()
    args.sortie.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(prefix="relief-006-", dir=args.sortie) as tmp:
        cible=Path(tmp)
        if args.departs:
            ancien = json.loads((args.sortie/"stachion.json").read_bytes())
            nouveau = carte(Pays(), ancien["secteurs"], ancien["nappes"])
            nouveau["sondes"]=Relief.depuis_disque(args.sortie/"stachion.bin",nouveau).sondes_trajets(tabliers=QUAIS)
            # Refuser une mise à jour partielle si le plan ou le tracé a changé.
            for cle, valeur in nouveau.items():
                if cle not in {"poses", "stations", "sondes"} and ancien.get(cle) != json.loads(json.dumps(valeur)):
                    raise ValueError(f"{cle} modifié, refaire le relief")
            (cible/"stachion.json").write_text(json.dumps(nouveau, ensure_ascii=False, separators=(",", ":"), allow_nan=False)+"\n", encoding="utf-8", newline="\n")
        else:
            fabriquer(cible)
        for fichier in cible.iterdir():
            sortie=args.sortie/fichier.name
            if args.verifier:
                if sortie.read_bytes()!=fichier.read_bytes():
                    raise ValueError(f"{sortie.name} à régénérer")
            else: fichier.replace(sortie)


if __name__=="__main__":
    main()
