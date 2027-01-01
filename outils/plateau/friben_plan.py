"""Des deux rives de la couronne aux seuils de la cité du 008."""
from argparse import ArgumentParser
from pathlib import Path
import numpy as np
from scipy.ndimage import distance_transform_edt

from relief_atlas import ReliefAtlas, lisse, meler
from relief_jeu import Relief
from friben_departs import appliquer, enregistrer

# La ville creusée dans le rocher monte de 50 m depuis la traversée.
# Son sommet appartient à la maçonnerie, jamais au terrain sous le tunnel.
TERRASSES = (
    (-2568.,3624.,12.,44.,96.), (-1920.,3900.,7.,37.,103.),
    (-1670.,4110.,7.,72.,163.), (-1480.,4230.,9.4,8.,33.),
    (0.,-4140.,13.,85.,166.), (0.,-320.,24.,187.,373.),
    (0.,130.,10.,30.,89.), (0.,1700.,10.,448.,587.),
    (1470.,-475.,38.,57.,138.), (-1350.,-1780.,38.,49.,105.),
    (-4020.,828.,18.5,26.,57.), (0.,806.,8.35,57.,104.),
)
CULÉES = ((2942.37,3563.81),(-3702.89,-3049.03))


class Friben(ReliefAtlas):
    def __init__(self):
        super().__init__(8)
        # Mesurer le cœur des plans d'eau sur la carte, îlots compris.
        self.distance_rive = self.a.pas*distance_transform_edt(self.a.h==1.)
        if self.entree != (-2568.,3624.) or self.sortie != (0.,-4140.):
            raise ValueError("Aplombs à reprendre")
        bouts = sorted([sorted((p["trace"][0][1],p["trace"][-1][1])) for p in self.a.traces["ponts"]])
        if not np.allclose(bouts,sorted(CULÉES),rtol=0.,atol=.01):
            raise ValueError("Plans et portées des ponts à rapprocher")

    def affiner(self,q,pas):
        raffiner = super().affiner(q,pas)
        x,z = q.T
        # Au milieu d'une nappe de hauteur constante, loin des premières
        # variations, la subdivision ne change ni l’appui ni la rive.
        i,j = np.rint((q+self.rayon)/self.a.pas).astype(int).clip(0,len(self.a.h)-1).T
        raffiner &= self.distance_rive[j,i] <= 20.+3.*pas
        raffiner |= (abs(x)<26.+3.*pas) & (abs(z)>2830.) & (abs(z)<3780.)
        raffiner |= np.hypot(x+1920.,z-3900.) < 45.+3.*pas
        return raffiner

    def hauteur(self,q):
        x,z = q.T
        h,d = super().hauteur(q)
        for u,v,y,r,s in TERRASSES:
            if u-s<=x.max() and x.min()<=u+s and v-s<=z.max() and z.min()<=v+s:
                h = meler(h,y,lisse(s,r,np.hypot(x-u,z-v)))
        # La géométrie des ponts et la hauteur des remparts sont indépendantes.
        # Laisser le lit à découvert sous le tablier entre les culées.
        h = meler(h,4.,lisse(77.,26.,np.hypot(x,abs(z)-2900.)))
        for a,b in CULÉES:
            if a-79.>z.max() or b+79.<z.min() or x.max() < -60. or x.min()>60.:
                continue
            r = np.minimum(z-a,b-z)
            couverture = lisse(55.,15.,abs(x))*lisse(-76.,-13.,r)
            h = meler(h,4.-3.87*lisse(13.,27.,r),couverture)
        return h,d


def fabriquer(cible):
    p = Friben()
    d = p.ecrire(cible,"friben")
    relief = Relief.depuis_disque(cible/"friben.bin",d)
    d.update(format="aincrad.friben/1", nom="008   ·   Le lac annulaire",
             stations=p.a.stations(p.a.lieux))
    appliquer(d, relief)
    enregistrer(cible/"friben.json",d)
    print("Friben",len(d["secteurs"]),"secteurs,",len(d["stations"]),"repères")


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--sortie",type=Path,required=True)
    fabriquer(p.parse_args().sortie)
