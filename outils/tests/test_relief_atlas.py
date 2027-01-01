"""Petites sondes du générateur commun. Option --atlas pour les plans 007 à 100."""
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"plateau"))
from relief_atlas import ReliefAtlas, ecart, indexer, prolonger, publier_secteurs
from stachion_galey_plan import vers_event


class Reliefs(unittest.TestCase):
    def test_confins(self):
        a = SimpleNamespace(h=np.array([[-64., 6., 6.], [2., 2., -64.]]))
        prolonger(a)
        self.assertIn(a.h[0, 0], [2., 6.])
        self.assertIn(a.h[-1, -1], [2., 6.])
        np.testing.assert_equal(a.h[:, 1], [6., 2.])
        a.h.fill(-64.)
        with self.assertRaises(ValueError):
            prolonger(a)

    def test_largeur_et_borne(self):
        voie = indexer([dict(trace=[[0., 0.], [10., 0.]], largeur=4.)], pas=1.)
        q = np.array([[0., 0.], [5., 2.], [7., 2.3], [150., 40.]])
        np.testing.assert_allclose(ecart(voie, q, 5.), [-2., 0., .3, 5.])
        np.testing.assert_equal(ecart(indexer([]), q, 2.), np.full(4, 2.))
        with self.assertRaises(ValueError):
            indexer([dict(trace=[[0., 0.], [10., 0.]], largeur=0.)])

    def test_couverture(self):
        pays = SimpleNamespace(a=SimpleNamespace(rayon=300))
        for taille, cote, tag in [(300, 3, b"TEST"), (245, 2, b"TEST"), (300, 2, b"T")]:
            with self.assertRaises(ValueError):
                publier_secteurs(pays, None, taille, cote, .55, tag)

    def test_event(self):
        ligne = np.array(vers_event())
        np.testing.assert_allclose(ligne[0], [-2570., 32.12, -3662.31])
        self.assertEqual(ligne[:, 1].max(), 62.12)
        self.assertAlmostEqual(ligne[-1, 1], 59.02)
        pas = np.diff(ligne, axis=0)
        self.assertTrue(np.all(np.linalg.norm(pas[:, ::2], axis=1) > 0.))
        self.assertTrue(np.all(abs(pas[:, 1]) <= np.linalg.norm(pas[:, ::2], axis=1)*.34))


def valider_cartes():
    n_voies = n_toits = n_lieux = 0
    erreurs = []
    for numero in range(7, 101):
        try:
            p = ReliefAtlas(numero)
            q = np.array([s[1:3] for s in p.a.stations(p.a.lieux)])
            h, distances = p.hauteur(q)
            if not (np.isfinite(h).all() and np.isfinite(distances).all() and
                    p.demi >= p.rayon and p.cote%2 == 0):
                raise ValueError("Grille ou profil à reprendre")
            if numero < 100 and not p.sortie:
                raise ValueError("Sortie manquante")
            if not p.entree:
                raise ValueError("Entrée manquante")
            n_voies += len(p.voies)
            n_toits += len(p.a.bati)
            n_lieux += len(h)
        except (ValueError, KeyError, TypeError, IndexError, AssertionError) as err:
            erreurs.append((numero, type(err).__name__, str(err)))
    if erreurs:
        raise ValueError(erreurs)
    print("94 cartes,", n_voies, "voies,", n_toits, "implantations,", n_lieux, "repères sondés")


if __name__ == "__main__":
    if "--atlas" in sys.argv:
        sys.argv.remove("--atlas")
        valider_cartes()
    unittest.main()
