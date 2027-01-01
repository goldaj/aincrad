"""Lac annulaire. Profils calculés sur la voie entière, en mètres, X est, Z sud."""
from math import cos,pi
from lexio_ponts_plan import Travee as Tablier
from passerelles_plan import Axe

CULÉE=4.
EAU=.55
HALLE=9.84
VIGIE=16.4
CRIQUE=2.812
TOIT=25.704
POSÉS={
    "pont-sud":(0.,HALLE,3310.,0.,3200.,.025),
    "controle":(0.,CULÉE,2919.,0.,2900.,.113),
    "pont-nord":(0.,VIGIE,-3310.,0.,-3390.,.053),
    "garde":(0.,CULÉE,-2882.,0.,-2900.,.112)
}


def normaliser(d):
    """Tracés V1 en atelier ou plan de marche compilé."""
    if isinstance(d["voies"][0],dict):
        return dict(voies=[r["trace"] for r in d["voies"]],largeurs=[r["largeur"] for r in d["voies"]],
                    ponts=d["ponts"])
    return d


class Travee(Tablier):
    def __init__(self,d,indice):
        d=normaliser(d)
        self.nord=bool(indice)
        self.cle,self.voie,self.cime,self.palier,self.n=(
            ("pont-sud",1,HALLE,42.,20),("pont-nord",3,VIGIE,52.,14))[indice]
        self.fleche=self.cime-CULÉE
        pont=d["ponts"][indice]
        self.largeur=pont["largeur"]
        ligne=d["voies"][self.voie]
        i,j=(ligne.index(pont["trace"][k]) for k in (0,-1))
        if i>=j or ligne[i:j+1]!=pont["trace"] or any(x!=0 for x,z in ligne):
            raise ValueError(f"{self.cle} · revoir le tracé")
        self.libre=d["largeurs"][self.voie]
        if (self.libre,self.largeur)!=((10.,11.5),(8.,9.5))[indice]:
            raise ValueError(f"{self.cle} · revoir les gabarits")
        self.axe=Axe([(x,0.,z) for x,z in ligne])
        self.a=self.axe.s[i]-3.
        self.b=self.axe.s[j]+3.
        self.longueur=self.b-self.a
        self.r=self.largeur*.5
        self.milieu=self.repere(0.,POSÉS[self.cle][2])
        self.rythme=self.n*5
        self.pas=self.longueur/self.rythme
        if abs(self.longueur-(627.44,659.86)[indice])>.012:
            raise ValueError("Portée modifiée")

    def hauteur(self,s):
        # Trois centimètres d'engagement sous le sol aux quatre raccords.
        d=s if s<=self.milieu else self.longueur-s
        if d<5.:return CULÉE-.03+.132*max(0.,d)*.2
        l=self.milieu if s<=self.milieu else self.longueur-self.milieu
        u=max(0.,min(1.,(d-10.)/(l-self.palier-10.)))
        return CULÉE+.102+(self.fleche-.102)*(.5-.5*cos(u*pi))

    def pose(self,x,z,direction=1):
        self.repere(x,z)
        if (x,z)!=(0.,POSÉS[self.cle][2]):raise ValueError("Aplomb à revoir")
        return POSÉS[self.cle]

    def ouverture(self,signe):
        if self.nord:
            return ((-38.4,-30.6),) if signe==1 else ((30.6,38.4),)
        return ((-21.42,-12.49),) if signe<0 else ((7.41,19.82),)

    def passage(self,x,y,d):
        return x,y,POSÉS[self.cle][2]-d

    def axe_utile(self):
        return [self.section(s) for s in self.sections(2.814)]


# Les coordonnées locales d sont positives vers le nord pour les deux ouvrages.
ANSE=((-4.,HALLE,-16.773),(-10.211,HALLE,-16.773),(-10.211,HALLE,-12.614),
       (-10.211,CRIQUE,9.671),(-10.211,CRIQUE,13.251),(-13.764,CRIQUE,13.251),
       (-13.764,CRIQUE,22.341),(-17.316,CRIQUE,22.341),(-17.316,CRIQUE,9.671),
       (-17.316,HALLE,-12.614),(-17.316,HALLE,-17.721),(-4.,HALLE,-17.721))
LOGE=((4.,HALLE,13.411),(13.926,HALLE,13.411),(13.926,HALLE,17.842))
CROIX=((3.,VIGIE,-34.617),(8.64,VIGIE,-34.617),(8.64,VIGIE,-30.866),
       (8.64,TOIT,-3.417),(8.64,TOIT,0.),(-8.64,TOIT,0.),(-8.64,TOIT,3.417),
       (-8.64,VIGIE,30.866),(-8.64,VIGIE,34.617),(-3.,VIGIE,34.617))


def portes(i):
    s,z,w=((1,2900.,20.25),(-1,-2900.,17.55))[i]
    return s,z,w
