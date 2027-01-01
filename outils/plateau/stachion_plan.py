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
from nappes_plan import eloignement, emprise
from relief_jeu import Relief
from galeries_plan import bouches, gabarits
from galeries_relief import Galeries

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
    "galerie1": (-372.45, -6., -3295.93, -390., -3300., .076),
    "passage": (-2570., 32., -3456., -2570., -3578., .089),
    "porte": (-2570., 32., -3560., -2570., -3578., .251),
    "galey": (-2570., 32.12, -3638., -2570., -3680., .317),
    "arbre": (-2570., 32.12, -3662.31, -2570., -3680., .312),
    "event": (-2505.75944, 62.12, -3771.74503, -2570., -3680., -.201),
    "cactus": (-1880., 14.64, -1570., -1865., -1540., -.052),
    "galerie2": (-3544.66, -8., -1267.84, -3550., -1250., .088),
    "galerie3": (-2420., 13., 2570., -2400., 2597., .082),
    "goskai": (20.01, -36., 3247.45, 35., 3230., .228),
    "caverne": (-438.13, -36., 2714.95, -440., 2720., .248),
    "entree": (35., 18., 664., 29., 679., .091),
    "galerie4": (2210., 11.5, 2510., 2191., 2528., -.043),
    "lanterne": (1208.95, -23., 3734.66, 1210., 3740., .154),
    "blanche": (2230., 15., -2476., 2240., -2497., .20),
    "marches": (2200., 9., -2220., 2181., -2249.24, .085),
    "greve": (-314., 1.385, -287., 220., 316., -.052),
    "talpha": (-410., 8.667, -344., -433., -369., .128),
    "marais": (-3050., 13.46, 430., -3110., 468., -.092),
    "roseaux": (-4180., 2.10, 1170., -4195., 1189., .081),
    "relais": (3233.21, 13., 1728.65, 3240., 1720., .114),
    "oasis": (3216.24, 13., 1710.18, 3210., 1700., .066),
    "sable": (3102.46, 14.857, 1270.86, 3100., 1210., .073),
    "gypse": (3908.22, 6.54, 454.94, 3970., 440., .228),
    "strates": (-3710., 14.17, -2210., -3715.969, -2210.605, .366),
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
        self.coupes = Galeries(gabarits(self.voies), bouches(self.voies))
        self.rues = [r["trace"] for r in a.traces["rues"]]
        rues = [r for r in a.traces["rues"] if not self.sous_voute(r["trace"][0])]
        self.voirie = self.index([v for v in a.voies if v["mode"] != "souterrain"] + rues)
        self.levees = cKDTree(np.vstack([decouper(self.voies[i], .85) for i in (4, 15)]))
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
        if pas >= 2.5:
            u, v = x+2570., z+3680.
            seuil |= (np.hypot(u, v) < 144.) | ((abs(u)<167.) & (v>130.) & (v<230.))
        if pas >= 2.5:
            seuil |= np.hypot(x+4180.,z-1170.) < 101.
            seuil |= np.hypot(x+3050.,z-430.) < 221.
        return seuil | self.coupes.affiner(q, pas)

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
        # À son embouchure la rivière ne doit jamais recréer deux digues
        # dans le lac. Le fondu se termine avant les quais de Suribus.
        lit = .27 + .48*lisse(6., 12., eau)
        lit = meler(lit, np.minimum(h, lit), lisse(820., 680., np.hypot(x, z)))
        h = meler(h, lit, lisse(15., 10., eau))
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
        # Galey. Le socle cache la cuvette des bains sous la cour haute.
        u, v = x+2570., z+3680.
        r = np.hypot(u, v)
        h = meler(h, 32., lisse(194., 142., r))
        h = meler(h, 32., lisse(75., 38., abs(u))*lisse(108., 130., v)*lisse(278., 230., v))
        h = meler(h, 18., lisse(112., 102., r))
        gorge = abs(v-180.-5.*np.sin(.033*u))
        h = meler(h, 12.+.46*np.cos(.146*u), lisse(30., 17., gorge)*lisse(154., 93., abs(u)))
        # Deux bras d'eau originaux prolongent la levée et les derniers
        # pilotis. Le cœur des routes reste sec au milieu du premier bassin.
        if x.min() < -2810. and z.max()>200. and z.min()<1280.:
            cuve = np.minimum(h, .17+.08*np.sin(.09*x)*np.cos(.083*z))
            h = meler(h, cuve, lisse(94., 52., np.hypot(x+4180., z-1170.)))
            reserve = self.levees.query(q, distance_upper_bound=39.)[0]
            h = meler(h, cuve, lisse(211., 132., np.hypot(x+3050., z-430.))*lisse(6., 38., reserve))
        h = self.coupes.hauteur(q, h)
        return meler(h, -58., lisse(RAYON-.76, RAYON+3.1, rayon)), d

    def tuile(self, i, j):
        t = Tuile([i*PAS-DEMI, j*PAS-DEMI], PAS, [20, 10, 5, 2.5, 1.25], self.choix)
        h, d = self.hauteur(t.q)
        t.xyz[:, 1] = np.round(h, 3)
        x, z = t.q.T
        jardin = lisse(344., 326., np.maximum(abs(x-VILLE[0]), abs(z-VILLE[1])))
        jardin = np.maximum(jardin, .58*lisse(239., 197., np.hypot(x-735.,z+2720.)))
        t.masques = np.column_stack((d.clip(-9., 51.), jardin))
        self.coupes.ouvrir(t)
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
                batiments=a.bati, pieces=[], lumieres=[], premier=701,
                sous_roche=[701+i for i,k in enumerate(DEPARTS) if DEPARTS[k][1]<0. or k in ("galerie3","galerie4","entree")],
                voutes=gabarits(pays.voies),
                contour=[[round(RAYON*cos(i*tau/360), 3), round(RAYON*sin(i*tau/360), 3)] for i in range(360)],
                voies=pays.voies, annexes=pays.rues, axe=axe[:centre+1],
                largeurs=[v["largeur"] for v in a.voies], modes=[v["mode"] for v in a.voies],
                titres=[v["titre"] for v in a.voies],
                rivieres=a.traces["rivieres"], lacs=a.traces["lacs"], massifs=a.traces["massifs"])


def sondes(d, fichier):
    sondes=Relief.depuis_disque(fichier,d).sondes_trajets(tabliers=QUAIS)
    for i, ligne in d["voutes"].items():
        sondes[str(i)]=round(ligne[0][1]+1.15,3)
    for i, rue in enumerate(d["annexes"]):
        if Pays.sous_voute(rue[0]):
            sondes["rue_"+str(i)]=-34.85
    return sondes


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
    d["sondes"]=sondes(d,cible/"stachion.bin")
    rives(cible, d)
    (cible/"stachion.json").write_text(json.dumps(d, ensure_ascii=False, separators=(",", ":"), allow_nan=False)+"\n", encoding="utf-8", newline="\n")
    print(len(secteurs),"secteurs",sum(x[3] for x in secteurs.values()),"sommets",
          sum(x[4]//3 for x in secteurs.values()),"triangles",len(d["poses"]), "départs")


def rives(cible, d):
    terrain = Relief.depuis_disque(cible/"stachion.bin", d)
    large = eloignement(terrain.hauteur, (0., 0.), 1536., EAU)
    (cible/"talpha.bin").write_bytes(large.tobytes())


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
            nouveau["sondes"]=sondes(nouveau,args.sortie/"stachion.bin")
            # Refuser une mise à jour partielle si le plan ou le tracé a changé.
            for cle, valeur in nouveau.items():
                if cle not in {"poses", "stations", "sondes", "sous_roche", "voutes", "titres"} and ancien.get(cle) != json.loads(json.dumps(valeur)):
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
