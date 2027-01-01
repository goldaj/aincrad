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
    def test_cadran(self):
        from rovia_cadran_plan import FUT, HAUT, VIS
        x,y,z=arrivee(590)
        self.assertAlmostEqual(y,HAUT)
        fichier=ART/"tour_des_heures.glb"
        self.assertAlmostEqual(dessus(fichier,"AppuisCadran",Aplomb(x,y+1.79,z)),y,delta=.009)
        self.assertAlmostEqual(dessus(fichier,"AppuisCadran",Aplomb(x,70.,z)),46.816,delta=.011)
        x,_,z=FUT
        confronter(fichier,"CadranDesPasses","AppuisCadran",
                   [(x+i,70.,z+j) for i,j in [(0.,-5.796),(5.76,.137),(-.352,4.632),(-5.448,.737)]])
        doc=json.loads((JEU/"monde"/"rovia.json").read_text(encoding="utf-8"))
        self.assertEqual(len(doc["cotes_marche"]["81"]),4*VIS.tours*3+8)

    def test_plans_du_puits(self):
        """Chaque liaison se lit en montant et en redescendant, aux deux bonnes cotes."""
        from rovia_cadran_plan import FUT, HAUT, VIS, axes

        doc=json.loads((JEU/"monde"/"niveaux_rovia.json").read_text(encoding="utf-8"))
        (coupe,)=[f["coupes"] for f in doc if f["coupes"][0]["titre"].startswith("Cadran ")]
        trajet=dict(axes())["cadran"]
        rampes=[]
        for (x,y,z),(a,b,c) in zip(trajet,trajet[1:]):
            if b>y:
                rampes.append([y,b,x,z,a,c,VIS.largeur])
        self.assertEqual(len(rampes),4*VIS.tours)
        self.assertEqual(len(coupe),len(rampes)+1)
        self.assertEqual([coupe[0]["hauteur"],coupe[-1]["hauteur"]],[FUT[1],HAUT])
        for i,niveau in enumerate(coupe):
            with self.subTest(palier=i):
                self.assertAlmostEqual(niveau["hauteur"],FUT[1]+i*VIS.levee)
                self.assertEqual(niveau["escaliers"],rampes[max(0,i-1):i+1])
                self.assertTrue(niveau["formes"][0] and niveau["formes"][2])

    def test_chaumes(self):
        from rovia_semences_plan import axes, postes
        from rovia_lieux import maison_usco
        for ident,_,_,point,_ in postes():
            self.assertListEqual(arrivee(591 if ident=="graineterie" else 592),list(point))
        for nom,pts in axes():
            self.assertLessEqual(max(abs(q[1]-p[1]) for p,q in zip(pts,pts[1:])),.31,nom)
        for i in range(12):
            x,h,z,a=maison_usco(i)
            f,s=("graineterie","Semences") if i==9 else ("usco_%d"%(i//4),"Hameau%d"%(i//4))
            haut=dessus(ART/(f+".glb"),"Appuis"+s,Aplomb(x,h+12.,z))
            self.assertGreater(haut,h+6.364)
            self.assertLess(haut,h+8.89)
        for id,fichier,surface,cote in ((591,"graineterie","Semences",9.033),
                                        (519,"usco","Restaurant",6.827)):
            x,h,z=arrivee(id)
            y=dessus(ART/(fichier+".glb"),"Appuis"+surface,Aplomb(x,h+12.,z),normale_min=.75)
            self.assertAlmostEqual(y,cote,delta=.014)

    def test_refuser_croupe_trop_raide(self):
        # Contre-épreuve. Cet ancien départ passe le test d'altitude seul
        # mais le rayon de Passages.appui refuse le retour du vol.
        fichier=ART/"usco.glb"
        sonde=Aplomb(-2039.,13.58,1605.16)
        self.assertAlmostEqual(dessus(fichier,"AppuisRestaurant",sonde),6.640,delta=.014)
        with self.assertRaisesRegex(ValueError,"normale Y"):
            dessus(fichier,"AppuisRestaurant",sonde,normale_min=.75)
        for valeur in (-.01,1.1,float("nan")):
            with self.assertRaisesRegex(ValueError,"Seuil"):
                dessus(fichier,"AppuisRestaurant",sonde,normale_min=valeur)

    def test_pignons(self):
        from rovia_calfat_plan import pignons
        d=json.loads((JEU/"monde"/"rovia.json").read_text(encoding="utf-8"))
        r=json.loads((JEU/"monde"/"quartiers_rovia.json").read_text(encoding="utf-8"))
        indices=[185,187,198,199]
        poses=list(pignons(d,r,indices))
        self.assertEqual([i for i,*_ in poses],indices)
        for i,k,c,a,(w,h,l) in poses:
            with self.subTest(palais=i):
                self.assertIn(k,(3,7,9))
                self.assertAlmostEqual(d["batiments"][i][3],w*11,delta=.001)
                self.assertAlmostEqual(d["batiments"][i][4],l*12,delta=.001)
        d["batiments"][185][4]+=.2
        with self.assertRaises(ValueError):
            list(pignons(d,r,indices))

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

    def test_mise_a_eau(self):
        fichier=ART/"atelier_naval.glb"
        # Le haut rejoint les dalles, le bas passe sous la nappe à un mètre.
        points=[(961.81,2.4,-2688.69+3.69*(j+.5)/22.) for j in range(22)]
        confronter(fichier,"EtablisEtPoulies","AppuisFosse",points)
        self.assertLess(dessus(fichier,"AppuisFosse",Aplomb(*points[0])),1.)
        self.assertAlmostEqual(dessus(fichier,"AppuisFosse",Aplomb(*points[-1])),1.48,delta=.015)

    def test_calfats(self):
        from rovia_calfat_plan import HANGAR, LOGIS
        maisons=[]
        for x,z,_,w,*_ in LOGIS:
            maisons.extend((x+.716,24.,z+s*.262*w) for s in (-1,1))
        confronter(ART/"chenal_des_rames.glb","Rames","AppuisRames",maisons)
        x,_,z=HANGAR
        confronter(ART/"sous_les_fermes.glb","Quille","AppuisQuille",
                   [(x+1.673,20.,z+s*3.411) for s in (-1,1)])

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
