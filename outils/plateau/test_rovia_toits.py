"""Sonder les accès sous les couvertures et les mêmes aplombs à ciel ouvert."""
import json
from pathlib import Path
import unittest

from appuis_visibles import Aplomb, dessus, confronter
from gabarit_trajet import Degagement

JEU=Path(__file__).resolve().parents[2]/"jeu"
ART=JEU/"art"/"rovia"
POSES=json.loads((JEU/"monde"/"rovia.json").read_text(encoding="utf-8"))["poses"]


def arrivee(ident):
    return POSES[ident-501][:3]


class ToitsDuQuatrieme(unittest.TestCase):
    def test_tablier(self):
        fichier=ART/"arche_des_pluies.glb"
        x,y,z=arrivee(547)
        fil=Aplomb(x,y+1.6,z)
        self.assertAlmostEqual(dessus(fichier,"Suspentes",fil),y,delta=.018)
        self.assertAlmostEqual(dessus(fichier,"AppuisArcheDePluie",fil),y,delta=.009)

    def test_cale_et_logis(self):
        fichier=ART/"atelier_naval.glb"
        q=[]
        for ident in (512,538):
            x,y,z=arrivee(ident)
            self.assertAlmostEqual(dessus(fichier,"AppuisFosse",Aplomb(x,y+1.79,z)),y,delta=.009)
            q.append((x,19.,z))
        # Deux versants sur la cale, quatre sur le corps de logis.
        q.extend((963.+dx,19.,-2683.+dz) for dx,dz in [
            (-4.,-20.721),(5.,-12.155),(11.098,-.22),(-11.105,-.188),
            (1.36,5.675),(-1.32,-5.610)])
        confronter(fichier,"EtablisEtPoulies","AppuisFosse",q)

    def test_aulnes(self):
        x,_,z=arrivee(545)
        y=9.881
        g=Degagement({"Corniche":[(x-.25,y,z),(x+.25,y,z)]})
        registre=json.loads((JEU/"monde"/"quartiers_rovia.json").read_text(encoding="utf-8"))
        g.lire(ART,["frondes"],{"chantiers":{"Goulets004":registre["chantiers"]["Goulets004"]}})
        g.verifier("l’arrivée au-dessus des Aulnes")

    def test_salons(self):
        x,y,z=arrivee(572)
        for sens,nom in [(1,"Porcelaine"),(-1,"Saphir")]:
            with self.subTest(nom=nom):
                fichier=ART/("salon_"+nom.lower()+".glb")
                centre,jardin=2610.+sens*42.476,2804.331
                q=[(centre+u,40.,jardin+v) for u,v in
                   [(8.16,-1.7),(-8.14,1.73),(1.72,6.17),(-1.71,-6.176)]]
                q.append((2610.+sens*(x-2610.),40.,z))
                confronter(fichier,"Salon"+nom,"AppuisSalon"+nom,q)


if __name__=="__main__":
    unittest.main()
