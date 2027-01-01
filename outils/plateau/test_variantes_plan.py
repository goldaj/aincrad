"""Voisinage des entrées en série et contre-épreuve des 64 logis du 005."""
import json
from itertools import combinations
from math import cos, dist, sin
from pathlib import Path
import unittest

from karluin_shiyaya_plan import maisons, devantures, decalage, LONGUEUR
from variantes_plan import repartition


class Voisinage(unittest.TestCase):
    def test_decoupage_et_ordre(self):
        points=[(-110.,-45.),(-50.,0.),(-.1,0.),(.1,0.),(-.8,-1.),(46.,46.)]
        motifs=[(0,0),(1,0),(1,1)]
        def indices(axes):
            return dict(zip(axes,repartition(axes,motifs,20.)))
        choix=indices(points)
        self.assertEqual(choix,indices(points[::-1]))
        self.assertEqual(len(set(choix[p] for p in points[2:5])),3)

    def test_saturation(self):
        self.assertEqual(repartition([(0,0),(1,0),(2,0)],[(1,),(2,)],50.),[0,1,0])
        self.assertEqual(repartition([],[(0,)],30.),[])

    def test_refus(self):
        for points,formes,r in (([],[],1),([],[(1,),()],1),([],[(1,)],0),
                                ([(1,2),(1,2)],[()],1),([(0,float("inf"))],[()],1)):
            with self.assertRaises(ValueError):
                repartition(points,formes,r)

    def test_import_et_eclairage(self):
        monde=Path(__file__).resolve().parents[2]/"jeu/monde"
        lot=json.loads((monde/"quartiers_karluin.json").read_bytes())["chantiers"]["ToituresDeShiyaya005"]
        series=lot["instances"]
        poses=set()
        lampes=lot["lumieres"]
        self.assertEqual(len(lampes),64)
        for cle,cellule in series["porches_des_simples"].items():
            for nom,rayons in cellule.items():
                n=int(nom.removeprefix("Simples"))
                lignes=series["herbiers"+str(n//4)][cle]["Porte"+nom]
                self.assertEqual(rayons["247"],lignes["106"])
                bloc=rayons["247"]
                for i in range(0,len(bloc),7):
                    x,y,z,a,w,h,_=bloc[i:i+7]
                    poses.add((n,round(x,2),round(z,2)))
                    dx=decalage(n)*w
                    point=(x+cos(a)*dx-sin(a)*.889,y+2.232*h,z+sin(a)*dx+cos(a)*.889)
                    self.assertEqual(sum(dist(point,l[:3])<.003 for l in lampes),1)
        logis=list(maisons(json.loads((monde/"karluin.json").read_bytes())))
        self.assertEqual(len(poses),64)
        for (*_,x,z),n in zip(logis,devantures(logis),strict=True):
            self.assertTrue(any(k==n and dist((x,z),(a,b))<.009 for k,a,b in poses))

    def test_seuils_shiyaya(self):
        lieu=Path(__file__).resolve().parents[2]/"jeu/monde/karluin.json"
        logis=list(maisons(json.loads(lieu.read_bytes())))
        choix=devantures(logis)
        seuils=[]
        for (_,_,_,angle,largeur,_,_,x,z),n in zip(logis,choix,strict=True):
            ecart=decalage(n)*largeur/LONGUEUR
            seuils.append((x+cos(angle)*ecart,z+sin(angle)*ecart))
        self.assertEqual(len(seuils),64)
        self.assertEqual(set(choix),set(range(12)))
        for i,j in combinations(range(len(seuils)),2):
            if choix[i]==choix[j]:
                self.assertGreaterEqual(dist(seuils[i],seuils[j]),72.,(i,j))


if __name__=="__main__":
    unittest.main()
