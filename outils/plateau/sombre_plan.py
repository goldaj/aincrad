"""Tour du 003. Plans de projet en aval du parvis de la carte 003-v1."""
from collections import defaultdict
from itertools import pairwise
from math import hypot, dist, sin, cos, tau, fsum
from random import Random
from pathlib import Path
import json

from ascension_plan import Etage, PORTEE, avancer, sens

ROOT=Path(__file__).resolve().parents[2]
CENTRE=(-1080,-4140)
FACADE=(-1090,-4032.5)
# Coordonnées de chaque rotonde sur la grille au pas de 23 m.
PALIERS=[None,(2,-2),(-2,0),(2,2),(-1,-3),(3,1),(-2,2),(1,-3),
         (3,0),(-2,-2),(0,3),(3,-1),(0,-3),(-2,1),(3,2),(-2,-1),
         (1,3),(-1,-3),(3,0),(0,3)]
MARCHES=96
RAYON=4.83
AXE=(-RAYON,6.69)
AMBIANCES=(
    ("Seuil de basalte","605974","ffe3ae","b58b51"),
    ("Les feuilles d’étain","48686c","9cf9cd","e3bc70"),
    ("L’atelier des luthiers","806055","ffcd8d","d9924e"),
    ("La serre de pierre","537460","b9f4ab","ca9756"),
    ("Les sept miroirs","576783","94f4fe","cddfa2"),
    ("Le moulin des heures","866947","ffc46f","95d9ce"),
    ("Les gousses d’or","776943","ffe786","dba24e"),
    ("Chemin des lucioles","58507e","dcbeff","b699ef"),
    ("Cloître des fontaines","386477","a5eff2","dc9152"),
    ("Les ailes rouges","764651","ffbb83","f5ba66"),
    ("La bibliothèque des semis","615646","ffca83","e6bd77"),
    ("Verrière des fougères","436f54","c3ffbc","cc9e5d"),
    ("La pleine lune","486085","c7ddff","fff0ae"),
    ("Les jarres d’écume","306673","a6fafa","e1cf9d"),
    ("La rose et l’épine","745064","ffb8df","e7c674"),
    ("Le givre bleu","4e6483","b2efff","c5e1fc"),
    ("La volière d’ambre","86614d","ffe5a0","de9b56"),
    ("Les feuilles mortes","844b3c","ffcb67","da9134"),
    ("La longue nuit","3c455f","abaeff","c59951"),
    ("La nef des sources","35385a","78efe6","dba65c"),
)


def metres(q):
    return [q[0]*23-10,q[1]*23]


def galeries(n,entree):
    """Réserver les deux paliers, tracer le chemin puis greffer les impasses."""
    d=(0,4) if n==1 else PALIERS[n-1]
    f=PALIERS[n]
    cases={(i,j) for i in range(-4,5) for j in range(-4,5) if hypot(*metres((i,j)))<88.}
    assert d in cases or n==1
    assert f in cases
    r=Random(377+2399*n)
    def voisins(q):
        x,z=q
        return [(x+u,z+v) for u,v in [(0,1),(0,-1),(-1,0),(1,0)] if (x+u,z+v) in cases]
    chemin=None
    for essai in range(600):
        pile=[d]
        vus={d}
        while pile:
            a=pile[-1]
            if a==f: break
            choix=[b for b in voisins(a) if b not in vus]
            if a==d:
                choix=[b for b in choix if (b[0]-d[0],b[1]-d[1])!=entree or n==1]
                if n==1: choix=[(0,3)]
            if not choix:
                pile.pop()
                continue
            b=r.choice(choix)
            vus.add(b)
            pile.append(b)
        if pile and 14+n%4<=len(pile)<=20+n%6:
            chemin=pile
            break
    if not chemin: raise ValueError(f"Axe introuvable au niveau {n}")
    faits=set(chemin)
    branches=[]
    # Une feuille sur chaque palier évite de couper une branche avec la volée.
    while cases-faits:
        choix=[(a,b) for a in sorted(faits-{d,f}) for b in voisins(a) if b not in faits]
        if not choix: raise ValueError(f"Cellules isolées au {n}")
        a,b=r.choice(choix)
        ligne=[a,b]
        faits.add(b)
        while len(ligne)<5:
            suite=[k for k in voisins(ligne[-1]) if k not in faits]
            if not suite: break
            a=r.choice(suite)
            ligne.append(a)
            faits.add(a)
        branches.append([metres(k) for k in ligne])
    axe=[metres(v) for v in chemin]
    if n==1: axe[0]=[-10,100]
    return axe,branches


class Niveau003(Etage):
    """Une seule salle chargée. Les hauteurs intérieures partent du seuil bas."""
    def __init__(self,n,entree):
        self.n=n
        self.id=f"sombre{n:02}"
        self.titre,self.pierre,self.lueur,self.metal=AMBIANCES[n-1]
        self.h=round((n-1)*4.6,2)
        self.centre=[CENTRE[0],self.h,CENTRE[1]]
        self.entree=entree
        self.largeur=5.8 if n in (1,7,9,14,19,20) else 5.25
        self.annexes=[]
        self.pieces=[]
        self.rectangles=[]
        self.trajets=[]
        if n==20:
            self.terminal()
            return
        self.axe,self.annexes=galeries(n,entree)
        self.sortie=sens(*self.axe[-2:])
        self.bas=avancer(self.axe[0],entree,-6.23 if n==1 else PORTEE)
        self.haut=avancer(self.axe[-1],self.sortie,PORTEE)
        self.cotes=[0.]*len(self.axe)
        milieu=self.axe[len(self.axe)//2]
        self.stations=[
            ["Parvis de la tour" if n==1 else "Palier bas",*self.bas,
             "Vers les bois de Dessell." if n==1 else f"Descente au niveau {n-1}."],
            [self.titre,*milieu,"Deux pièces sculptées de part et d’autre du passage. Les chevrons continuent vers la montée."],
            ["Volée haute",*self.haut,f"Vingt-six marches avant de rejoindre le niveau {n+1}."],
        ]
        voisins=defaultdict(set)
        for chemin,largeur in [(self.axe,self.largeur)]+[(a,4.5) for a in self.annexes]:
            r=largeur/2
            for a,b in pairwise(chemin):
                voisins[tuple(a)].add(tuple(b))
                voisins[tuple(b)].add(tuple(a))
                self.trajets.append((a,b,r))
                self.rectangles.append((min(a[0],b[0])-r,min(a[1],b[1])-r,
                                        max(a[0],b[0])+r,max(a[1],b[1])+r))
        for j,(x,z) in enumerate(voisins):
            p=[x,z]
            if p==self.axe[0]: w,h,typ=15.,15.,"down"
            elif p==self.axe[-1]: w,h,typ=15.,15.,"up"
            elif p==milieu: w,h,typ=15.6,13.43,"repos"
            elif len(voisins[(x,z)])==2 and j%4: continue
            else:
                w,h=10.2+(n+j)%3,9.78+(n+3*j)%4
                typ="rot" if j%2 else "salle"
            self.pieces.append([x,z,w,h,typ])
            self.rectangles.append((x-w/2,z-h/2,x+w/2,z+h/2))
        assert len(voisins)==len(self.trajets)+1
        assert len(voisins[tuple(self.axe[0])])==len(voisins[tuple(self.axe[-1])])==1

    def terminal(self):
        # Deux tours de 48 marches. Au sommet, la passerelle revient à
        # l'aplomb du centre du disque de la tour, sur la butte du 004.
        self.bas=avancer(metres(PALIERS[-1]),self.entree,PORTEE)
        self.haut=[0.,0.]
        self.sortie=(0.,-1.)
        self.axe=[self.bas,metres(PALIERS[-1]),[-10,56],[0,56],[0,44],[0,23],[0,15]]
        if self.entree==(0.,-1.): del self.axe[1]
        self.cotes=[0.]*len(self.axe)
        self.depart=len(self.axe)
        for j in range(MARCHES+1):
            t=tau*j/48
            self.axe.append([round(AXE[0]+RAYON*cos(t),5),round(AXE[1]-RAYON*sin(t),5)])
            self.cotes.append(round(12.6*j/MARCHES,6))
        self.axe+= [[0.,3.3],self.haut]
        self.cotes+= [12.6,12.6]
        # Traverser les collatéraux entre les piles et dégager leurs socles.
        self.annexes=[[[0.,53.],[cote,53.],[cote,27.5],[0.,27.5]] for cote in (-20.,20.)]
        self.pieces=[[-10,69,15,15,"down"],[0,38.,52.,46.,"nef_rectangulaire"],
                     [0.,1.5,52.,27.,"spirale"]]
        self.stations=[
            ["Palier bas",*self.bas,"Retour vers le niveau 19."],
            ["La nef des sources",0.,44.,"Longer les rigoles entre les deux rangées de piliers."],
            ["La dernière volée",0.,15.,"Continuer droit pour monter autour du fût à gauche de l’allée."],
            ["La spirale",0.,6.69,"Deux tours autour du grand fût portent jusqu’à la passerelle."],
            ["La porte à la barque",0.,0.,"Le seuil du plateau 004 reste fermé. Descendre par la même spirale."],
        ]

    def plan(self):
        if self.n<20:
            d=super().plan()
            # Dans le vestibule, le point de départ est placé côté porte.
            if self.n==1: d["seuil"]=[-10.,107.5]
        else:
            d=dict(axe=self.axe,cotes=self.cotes,centre=self.centre,annexes=self.annexes,
                   pieces=self.pieces,largeur=self.largeur,secondaire=4.5,stations=self.stations,
                   bas=self.bas,haut=self.haut,lueur=self.lueur,pierre=self.pierre,numero=self.n,
                   escaliers=[],volees=[],lumieres=[],motifs=defaultdict(list),bassins=[],
                   depart_spirale=self.depart)
        d.update(nom=f"Tour du 003 · {self.n:02} · {self.titre}",reperes=[435],
                 longueur=round(fsum(dist(a,b) for a,b in pairwise(d["axe"])),3))
        return d


def niveaux():
    bas,haut=json.loads((ROOT/"docs/cartes/003-v1/atelier.json").read_text("utf8")),json.loads(
        (ROOT/"docs/cartes/004-v1/atelier.json").read_text("utf8"))
    assert bas["etage"]==3 and haut["etage"]==4
    assert tuple(bas["raccords"]["sortie"]["aplomb_m"])==CENTRE
    assert tuple(haut["raccords"]["entree"]["aplomb_m"])==CENTRE
    entree=(0.,-1.)
    precedent=None
    for n in range(1,21):
        niveau=Niveau003(n,entree)
        if precedent:
            assert precedent.haut==niveau.bas
            assert round(precedent.h+4.6,3)==niveau.h
        precedent=niveau
        entree=niveau.sortie
        yield niveau


if __name__=="__main__":
    total=0.
    for p in niveaux():
        d=p.plan()
        if p.n<20: p.decouper()
        print(p.id,d["longueur"],p.bas,p.haut,len(p.pieces),len(p.annexes))
        total+=d["longueur"]
    print(round(total,3),"m")
