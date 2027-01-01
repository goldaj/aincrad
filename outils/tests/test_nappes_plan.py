"""Petites surfaces témoins. Exécuter avec python -B outils/tests/test_nappes_plan.py."""
from pathlib import Path
import sys
from types import SimpleNamespace
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"plateau"))
from nappes_plan import aval, emprise, eloignement  # noqa: E402


def carre(x=0.):
    q = np.array([[x, 0.], [x+1, 0.], [x+1, 1.], [x, 1.]])
    xyz = np.column_stack((q[:, 0], np.ones(4), q[:, 1]))
    return SimpleNamespace(xyz=xyz, q=q, faces=np.array([[0, 1, 2], [0, 2, 3]]))


class Nappes(unittest.TestCase):
    def test_distance_aux_caps_et_aux_rives(self):
        def cuvette(x, z):
            return 0. if max(abs(x-10.), abs(z+3.)) < 3. or x == 6. else 2.

        image = eloignement(cuvette, (10., -3.), 9., 1., pixels=9, saturation=3.)
        self.assertEqual(list(image[4]), [0, 0, 85, 170, 255, 170, 85, 0, 0])
        self.assertEqual(image.dtype, np.uint8)

    def test_centre_et_cote(self):
        for valeur in (0., 1., float("nan")):
            with self.assertRaises(ValueError):
                eloignement(lambda x,z: valeur, (0., 0.), 10., 1., pixels=8)

    def test_rebord_du_plateau(self):
        t = carre(10.)
        t.xyz[:, 1] = -58.
        self.assertEqual(emprise(t, .55, 9.), [])

    def test_terre_seche(self):
        self.assertEqual(emprise(carre(), .55, 9.), [])

    def test_joint_et_berge(self):
        t, u = carre(), carre(1.)
        t.xyz[1, 1] = u.xyz[0, 1] = .2
        a, b = emprise(t, .55, 9.), emprise(u, .55, 9.)
        self.assertEqual(a[1:3], [b[0], b[-1]])
        self.assertEqual(a[0], [0., 0.])

    def test_source_en_biais(self):
        t = carre()
        t.xyz[:, 1] = .1
        self.assertEqual(emprise(t, .55, 9., ([0., 1.], [1., 1.])),
                         [[1., 0.], [1., 1.], [0., 1.]])

    def test_coupe_sans_sommet_commun(self):
        coins = aval(carre().q, [0., .4], [.2, 1.])
        self.assertEqual(len(coins), 4)
        self.assertAlmostEqual(min(coins[:, 1]+.2*coins[:, 0]), .4)
        np.testing.assert_allclose(coins, [[0., .4], [1., .2], [1., 1.], [0., 1.]])

    def test_coupe_et_vasque(self):
        t = carre()
        t.xyz[:, 1] = .1
        self.assertEqual(emprise(t, .55, 9., ([0., 3.], [0., 1.])), [])
        with self.assertRaises(ValueError):
            aval(t.q, [0., 0.], [0., 0.])


if __name__ == "__main__":
    unittest.main()
