"""Les deux routes du vent. Extrait du plan 007 vers les secteurs de marche."""
from argparse import ArgumentParser
from pathlib import Path
import numpy as np

from relief_atlas import ReliefAtlas, ecart, indexer, meler, lisse
from relief_jeu import Relief
from lexio_departs import appliquer, enregistrer

RACINE = Path(__file__).resolve().parents[2]
TERRASSES = (
    (4192.,-1056.,17.,52.,85.), (3860.,180.,18.,325.,404.),
    (-4440.,120.,11.,67.,143.), (-2330.,-2640.,12.,182.,269.),
    (-2270.,2700.,15.,221.,301.), (2950.,-2110.,20.,107.,167.),
    (800.,3600.,12.,94.,132.), (565.,3480.,17.,88.,123.),
)


# X bas, X haut, Z bas, Z haut, profondeur de la transition horizontale.
# La réserve touche le bord commun de deux secteurs, les deux y reçoivent
# exactement les mêmes sommets. La maçonnerie masquera les talus.
CAVES = ((831.5,864.,3573.,3581.8,1.4), (805.5,823.,3509.,3520.,1.2))


def marge(q, boite):
    a,b,c,d,_ = boite
    x,z = q.T
    return np.maximum(np.maximum(a-x,x-b), np.maximum(c-z,z-d))


class Lexio(ReliefAtlas):
    PAS = ReliefAtlas.PAS + (.625, .3125, .15625)

    def __init__(self):
        super().__init__(7)
        if self.entree != (4192.,-1056.) or self.sortie != (-4440.,120.):
            raise ValueError("Aplombs à reprendre")
        self.racines = indexer([v for v in self.a.voies if v["mode"]=="variable"])
        self.torrent = indexer([dict(trace=self.a.traces["rivieres"][0][1], largeur=51.)])

    def affiner(self,q,pas):
        proches = super().affiner(q,pas) if pas>=1.25 else np.zeros(len(q),dtype=bool)
        if q[:,0].max()>765. and q[:,0].min()<906. and q[:,1].max()>3466. and q[:,1].min()<3625.:
            for boite in CAVES:
                proches |= marge(q,boite) < max(3.*pas,boite[-1]+.65)
        if pas>=2.5:
            proches |= ecart(self.racines,q)<16.
            proches |= ecart(self.ponts,q)<23.
        return proches

    def hauteur(self,q):
        x,z = q.T
        h,d = super().hauteur(q)
        sec = lisse(1.33,9.,h)
        vent = np.sin(.017*x-.024*z+.43*np.sin(.022*z))*np.cos(.025*x+.033*z)
        h += sec*lisse(3.,46.,d)*(2.92*vent+.47*np.sin(.145*x-.103*z))
        for u,v,cote,dedans,dehors in TERRASSES:
            if x.min()>u+dehors or x.max()<u-dehors or z.min()>v+dehors or z.max()<v-dehors:
                continue
            h = meler(h,cote,lisse(dehors,dedans,np.hypot(x-u,z-v)))
        # Volupta. La rue suit les mêmes paliers que les trois volées.
        if x.min()<707. and x.max()>200. and z.max()>3130. and z.min()<4000.:
            couloir = lisse(380.,465.,x)*lisse(707.,665.,x)
            ligne = np.interp(z,
                [3180,3254,3268,3299,3311,3343,3355,3385,3574,3605,3617,3649,3661,
                 3692,3705,3736,3749,3763,3785,3880,3900,3924],
                [31,31,31,26.8,26.8,22.2,22.2,17,17,14.4,14.4,11.4,11.4,
                 8.4,8.4,5.4,5.4,4,4,1.15,.55,.11])
            h = meler(h,ligne,couloir*lisse(3130.,3180.,z)*lisse(3935.,3924.,z))
            plage = lisse(200.,271.,x)*lisse(455.,387.,x)
            sable = np.interp(z,[3850,3910,3950,3974,3995],[3.6,2.4,1.4,.68,.11])
            h = meler(h,sable,plage*lisse(3800.,3850.,z)*lisse(4000.,3995.,z))
        # Assise des trois tabliers. Garder l'eau sous le pont et remonter
        # progressivement au contact des quatre talus vers la route.
        t = ecart(self.torrent,q)
        portee = ecart(self.ponts,q)
        culee = .105+2.945*lisse(-3.1,3.8,t)
        h = meler(h,culee,lisse(28.,6.,portee))
        # La voie des pierres basses longe la surface de l'eau. Les pierres
        # praticables et la galerie de l'arbre seront des ouvrages distincts.
        humide = ecart(self.racines,q)
        h = meler(h,np.minimum(h,.113),lisse(2.,-3.,humide)*lisse(3.,1.,h))
        if x.max()>800. and x.min()<870. and z.max()>3500. and z.min()<3590.:
            for boite in CAVES:
                h = meler(h,6.65,lisse(boite[-1]-.21,.21,marge(q,boite)))
        return h,d


def fabriquer(cible):
    p = Lexio()
    d = p.ecrire(cible,"lexio")
    relief = Relief.depuis_disque(cible/"lexio.bin",d)
    d.update(format="aincrad.lexio/1", nom="007   ·   Les routes du vent",
             stations=p.a.stations(p.a.lieux))
    appliquer(d, relief)
    enregistrer(cible/"lexio.json",d)
    print("Lexio", len(d["secteurs"]), "secteurs,", len(d["stations"]), "repères")


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--sortie",type=Path,required=True)
    fabriquer(p.parse_args().sortie)
