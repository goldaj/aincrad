"""Friben. Fermer les futaies vers l'est, dégager l'axe du palais et les prés."""
from pathlib import Path
import numpy as np
from relief_atlas import lisse
from secteurs_plan import lire
from semis_atlas import semer

# Rangs du dessin V1, avant déplacement des pieds sur les rives et les ponts.
EMPRISES = {
    0:78, 1:38, 3:96, 4:96, 5:96, 6:96, 7:96, 10:37, 11:63, 12:453,
    16:70, 17:459, 19:77, 20:71, 22:37, 23:108, 24:102, 25:102,
    26:134, 27:88, 28:102, 29:76,
}


def composer(d):
    lots = [(*d["stations"][i][1:3],r+6.) for i,r in EMPRISES.items()]
    def profil(q,h):
        x,z = q.T
        a,b = np.abs(x),np.abs(z)
        r = np.hypot(x,z)
        pres = lisse(3780.,4010.,z)*lisse(-920.,-1340.,x)
        lisiere = lisse(2240.,3060.,r)
        est = lisse(820.,3250.,x)
        interdit = ((a<40.)&(b>2854.)&(b<3750.))
        interdit |= ((a<50.)&(z>96.)&(z<1260.))
        interdit |= ((a<260.)&(z>692.)&(z<885.))
        interdit |= ((x>-3776.)&(x<-3475.)&(z>-300.)&(z<-148.))
        for u,v,rayon in lots:
            interdit |= (x-u)**2+(z-v)**2<rayon**2
        n = .29*np.cos(.0121*x+.008*z)+.27*np.cos(.015*x-.017*z)+.13*np.sin(.028*x-.037*z)
        # Feuillus et fougères au bord. Poches d'épicéas dans les hauteurs.
        berge = lisse(5.3,1.3,h)
        sylve = .28+.2*est+.26*lisiere+.51*n-.26*berge
        massif = lisse(32.,69.,h)
        pins = np.clip(.037+.16*n+.52*massif+.27*lisse(-980.,-3900.,z),.03,.86)
        ligne = .59+.4*n+.16*berge+.10*pres
        return (np.where(interdit,0.,sylve*(1.-.94*pres)),pins,
                np.where(interdit,0.,ligne),berge>.29,(massif>.67)&(z<-2270.))
    return profil


if __name__=="__main__":
    dossier = Path(__file__).resolve().parents[2]/"jeu/monde"
    semer(dossier,"friben",80019,composer(lire(dossier/"friben.json")),largeur=21)
