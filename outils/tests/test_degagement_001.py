"""Distances exactes sur plan, indépendantes du jeu et de Blender."""

from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
from math import hypot
from pathlib import Path
from random import Random
import sys
import unittest

RACINE = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RACINE / "outils/plateau"))
import degagement_001 as outil


def plan(**valeurs):
    return dict({"format": "aincrad.interieur/1", "accueil": 1.,
                 "parcours": [[0, -1], [4, -1, 0]],
                 "murs": [[2, -.5, .4, .4, 0, 1]]}, **valeurs)


class Degagement(unittest.TestCase):
    def test_pied_et_numerotation(self):
        r = outil.diagnostic(plan())
        self.assertEqual((r["immobiles"], r["plats"], r["transitions"]), (1, 1, 0))
        alerte, = r["alertes"]
        self.assertEqual(alerte, dict(segment=1, famille="murs", indice=0,
                                      distance_m=.3, pied=[1.8, -1., 0.]))

    def test_angle_entre_deux_sondes(self):
        d, t = outil.minimum(-2., .2, 4., 4., 1., 1.)
        self.assertAlmostEqual(d, hypot(.1, .1))
        self.assertAlmostEqual(t, .225)

    def test_traversee_et_retour(self):
        r = outil.diagnostic(plan(parcours=[[4, -1], [0, -1]], murs=[[2, -1, .001, 1, 0, 2]]))
        self.assertEqual([a["distance_m"] for a in r["alertes"]], [0., 0.])

    def test_tangence_et_altitudes(self):
        for mur in [[2, -.49, .4, .4, 0, 2], [2, -1, .4, .4, 1.79, 1],
                    [2, -1, .4, .4, -1, 1], [2, -.5, .4, .4, 0, .1]]:
            self.assertEqual(outil.diagnostic(plan(murs=[mur]))["alertes"], [])
        self.assertEqual(len(outil.diagnostic(plan(murs=[[2, -1, .4, .4, 1.78, 1]]))["alertes"]), 1)

    def test_pilier_et_volees(self):
        r = outil.diagnostic(plan(murs=[], piliers=[[2, -.5, .21, 0, 1]],
                                 parcours=[[4, -1], [0, -1, 3.8], [4, -1, 3.8]]))
        a, = r["alertes"]
        self.assertEqual((a["famille"], a["distance_m"], r["transitions"]), ("piliers", .29, 1))

    def test_entrees_invalides(self):
        for p in (plan(parcours=[]), plan(parcours=[[1]]), plan(accueil=True),
                  plan(murs=[[2, 0, 1, -1, 0, 2]]), plan(piliers=[[1, 0, 1, 0, float("nan")]])):
            with self.assertRaises(ValueError):
                outil.diagnostic(p)

    def test_comparaison_par_reduction_intervalle(self):
        rng = Random(1073)
        for _ in range(256):
            x, z, u, v = [rng.uniform(-7., 7.) for _ in range(4)]
            w, h = rng.random()*2, rng.random()*2

            def distance(t):
                return hypot(max(0., abs(x+t*u)-w), max(0., abs(z+t*v)-h))

            a, b = 0., 1.
            for _ in range(78):
                m, n = (a+a+b)/3, (a+b+b)/3
                if distance(m) < distance(n):
                    b = n
                else:
                    a = m
            d, t = outil.minimum(x, z, u, v, w, h)
            self.assertAlmostEqual(d, distance((a+b)/2), places=9)
            self.assertAlmostEqual(d, distance(t), places=12)

    def test_sortie_par_lot(self):
        sortie = StringIO()
        with redirect_stdout(sortie):
            self.assertEqual(outil.main(["--json", str(RACINE / "jeu/monde/interieurs_001_additions")]), 0)
        resultats = json.loads(sortie.getvalue())
        self.assertTrue(resultats)
        self.assertTrue(all(v["plats"] > 0 for v in resultats.values()))
        with redirect_stderr(StringIO()):
            self.assertEqual(outil.main([str(Path(__file__))]), 2)


if __name__ == "__main__":
    unittest.main()
