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
