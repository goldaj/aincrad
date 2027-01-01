"""Lexio. Orées de la forêt, bruyères de la crête et pâturages sous le vent."""
from pathlib import Path
import numpy as np
from relief_atlas import ecart, indexer, lisse
from secteurs_plan import lire
from semis_atlas import semer

# Sol des bourgs, émergences de roche, pontons et stations de détail.
RESERVES = (
    (4192,-1056,69),(3860,180,334),(-2330,-2640,188),(-1760,-2930,245),
    (2810,1720,216),(565,3480,137),(565,3690,118),(800,3560,122),
    (-2270,2700,224),(-2370,3072,67),(-145,5,159),(50,920,54),
    (-4440,120,105),(-2850,100,103),(2180,3250,118),(520,-4040,83),
    (2950,-2110,118),(-880,-3840,67),(-3370,2010,73),
)


def composer(d):
    digues = indexer([{"trace":d["voies"][10],"largeur":30.}])
    ouvrages = indexer([{"trace":v,"largeur":20.} for v in d["voies"][12:16]])
    def profil(q,h):
        x,z = q.T
        interdit = (ecart(digues,q)<.9)|(ecart(ouvrages,q)<.9)
        interdit |= (x>2135.) & (x<2225.) & (z>3335.)
        interdit |= (x>224.) & (x<2246.) & (z>3520.) & (h<4.2)
        interdit |= (x>239.) & (x<466.) & (z>3840.)
        interdit |= (x< -2200.) & (x> -2390.) & (z>2800.) & (z<3095.)
        for a,b,r in RESERVES:
            interdit |= (x-a)**2+(z-b)**2<(r+6.)**2
        n = .28*np.cos(.0068*x-.0142*z)+.27*np.sin(.018*x+.015*z)+.18*np.cos(.043*x+.012*z)
        bois = lisse(1741.,1040.,np.hypot((x+143)*.89,z-432))
        nord = lisse(-1480.,-3080.,z)
        secheresse = lisse(-1204.,-2210.,x)*lisse(1320.,490.,np.abs(z-111.))
        pente = lisse(57.,161.,h)
        humidite = ((h<3.1)&(z<3440.)) | (bois>.66)
        sec = (secheresse>.53)|(pente>.52)
        densite = (.22+.23*nord+.49*bois+.52*n)*(1.-.84*secheresse)*(1.-.74*pente)
        ligne = (.38+.55*n+.29*bois+.21*nord)*(1.-.36*secheresse)
        pins = np.clip(.11+.68*nord+.57*pente+.22*n,.03,.96)
        return np.where(interdit,0.,densite),pins,np.where(interdit,0.,ligne),humidite,sec
    return profil


if __name__=="__main__":
    dossier = Path(__file__).resolve().parents[2]/"jeu/monde"
    semer(dossier,"lexio",70017,composer(lire(dossier/"lexio.json")))
