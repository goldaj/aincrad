"""Contrôler la projection des appuis et chaque cour conservée sur les plans."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import shapely as sh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"plateau"))
from emprises_secteurs import (  # noqa: E402
    HAUT, PIERRE, RACINE, enregistrer, produire, projeter, trianguler,
)


def dalle(x, y, z, cote):
    s = np.array([[x, y, z], [x+cote, y, z], [x+cote, y, z+cote], [x, y, z+cote]])
    return s[[[0, 1, 2], [2, 3, 0]]].astype(float)


def aire_double(points, indices, fins):
    """Deux calculs entiers indépendants, sur les anneaux puis les triangles."""
    xy = list(zip(points[::2], points[1::2]))
    if len(points) % 2 or not fins or len(xy) != fins[-1]:
        raise ValueError("Sommets incomplets")
    if len(indices) % 3 or not indices or min(indices) < 0 or max(indices) >= len(xy):
        raise ValueError("Indices de triangle invalides")
    debut = aire = 0
    for fin in fins:
        if fin-debut < 3:
            raise ValueError("Anneau absent")
        q = xy[debut:fin]
        surface = abs(sum(x*v-u*z for (x, z), (u, v) in zip(q, q[1:]+q[:1])))
        aire += surface if not debut else -surface
        debut = fin
    grille = 0
    for i in range(0, len(indices), 3):
        (x, z), (u, v), (r, s) = [xy[k] for k in indices[i:i+3]]
        grille += abs((u-x)*(s-z)-(v-z)*(r-x))
    if aire <= 0 or aire != grille:
        raise ValueError("Aire du contour différente du remplissage")
    return aire


class Emprises(unittest.TestCase):
    def test_cour_ouverte(self):
        plan = sh.box(-5., -4., 5., 4.) - sh.box(-2., -2., 2., 2.)
        points, indices, fins = trianguler(plan)
        self.assertEqual(len(fins), 2)
        self.assertEqual(aire_double(points, indices, fins), 2*64*10_000)
        triangles = np.asarray(points).reshape(-1, 2)[np.asarray(indices).reshape(-1, 3)]*.01
        self.assertFalse(sh.covers(sh.polygons(triangles), sh.Point(0., 0.)).any())
        with self.assertRaises(ValueError):
            aire_double(points, indices[:-3], fins)

    def test_socle_et_partie_haute(self):
        v = [dalle(-5., 0., -5., 10.), dalle(1., 4., 1., 2.)]
        t = projeter("Site", "maison", v)
        self.assertEqual([x[0] for x in t], [PIERRE, HAUT])
        self.assertEqual([aire_double(*x[1:]) for x in t], [2_000_000, 80_000])

    def test_verticales_et_artefacts(self):
        t = dalle(0., 1., 0., 2.)
        self.assertFalse(projeter("Site", "mur", [t[:, :, [0, 2, 1]]]))
        self.assertFalse(projeter("Site", "vide", []))
        t[0, 1, 2] = np.nan
        with self.assertRaises(ValueError):
            projeter("Site", "manque", [t])

    def test_fin_de_ligne_windows_et_derives(self):
        with tempfile.TemporaryDirectory() as dossier:
            f = Path(dossier)/"test.json"
            attendu = b"[1,2]\n"
            for fin in (b"\n", b"\r\n"):
                f.write_bytes(b"[1,2]"+fin)
                enregistrer(f, attendu, True)
            for autre in (b"[1,2]", b"[1,2]\r\n\r\n", b"[1,3]\n", b"[1,\r\n2]\n"):
                f.write_bytes(autre)
                with self.assertRaises(ValueError):
                    enregistrer(f, attendu, True)
                self.assertEqual(f.read_bytes(), autre)

    def test_nom_de_site(self):
        for nom in ("", "Friben", "karluin/..", "../jeu", "karluin.json"):
            with self.assertRaises(ValueError):
                produire(RACINE, nom)

    def test_scenes_publiees(self):
        for site in ("karluin", "stachion", "lexio", "friben"):
            with self.subTest(site=site):
                dossier = RACINE/"jeu/monde"
                plan = json.loads((dossier/f"emprises_{site}.json").read_bytes())
                source = json.loads((dossier/f"quartiers_{site}.json").read_bytes())["chantiers"]
                lots = {cle for famille in source.values() for cle in famille["lots"]}
                self.assertTrue(plan)
                self.assertEqual(len(plan), len({f[1] for f in plan}))
                for bas, cle, (x, z, u, v), formes in plan:
                    self.assertIn(cle, lots)
                    self.assertFalse(cle.startswith("goskai_roche"))
                    self.assertIn(bas, (0, 1))
                    self.assertTrue(formes and x < u and z < v)
                    for style, pts, tri, fins in formes:
                        self.assertIn(style, range(6))
                        self.assertLessEqual(x, min(pts[::2]))
                        self.assertLessEqual(z, min(pts[1::2]))
                        self.assertGreaterEqual(u, max(pts[::2]))
                        self.assertGreaterEqual(v, max(pts[1::2]))
                        self.assertGreater(aire_double(pts, tri, fins), 0)


if __name__ == "__main__":
    unittest.main()
