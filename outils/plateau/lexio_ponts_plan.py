"""Travées en courbe, échantillonnées sur les mêmes axes que les chemins de marche."""
from math import cos, pi, sin
from passerelles_plan import Axe

# Clé du pont, voie, hauteur de la flèche, travées porteuses, cadence des montants.
PROFILS = (("aval",2,1.31,5,26), ("torrent",4,2.284,3,22), ("median",11,1.057,6,24))


class Travee:
    def __init__(self, d, indice):
        self.cle, self.voie, self.fleche, self.n, self.rythme = PROFILS[indice]
        b = d["ponts"][indice]
        self.largeur = b["largeur"]
        ligne = d["voies"][self.voie]
        i = ligne.index(b["trace"][0])
        j = ligne.index(b["trace"][-1])
        if i>=j or ligne[i:j+1]!=b["trace"]:
            raise ValueError(f"Vérifier les deux raccords de {self.cle}")
        self.axe = Axe([(x,0.,z) for x,z in ligne])
        self.a = self.axe.s[i] - (12.2,8.5,4.7)[indice]
        self.b = self.axe.s[j] + 4.5
        self.longueur = self.b-self.a
        self.pas = self.longueur/self.rythme
        self.r = self.largeur*.5
        if d["largeurs"][self.voie] > self.largeur-.85:
            raise ValueError(f"Marge insuffisante sous les parapets de {self.cle}")

    def hauteur(self, s):
        # Les premiers et derniers décimètres se fondent sous le terrain.
        t = min(1.,max(0.,s/self.longueur))
        return 2.992 + .118*min(1.,(min(t,1.-t)*self.longueur)/1.73) + self.fleche*sin(t*pi)**2

    def section(self, s, cote=0., h=0.):
        x,_,z = self.axe.rive(self.a+s,cote,portee=1.86)
        return x,self.hauteur(s)+h,z

    def sections(self, pas):
        return [s-self.a for s in self.axe.decoupe(self.a,self.b,pas)]

    def repere(self,x,z):
        j = next(i for i,t in enumerate(self.axe.points) if t[0]==x and t[2]==z)
        return self.axe.s[j]-self.a

    def pose(self, x, z, direction):
        s = self.repere(x,z)
        p = self.section(s+direction*15., self.r*.35)
        q = self.section(s-direction*5., 0.)
        return *p,q[0],q[2],.013
