"""Contrôles des maillages de l'atelier sur de petites surfaces en mémoire."""

from io import BytesIO
import json
from pathlib import Path
import struct
from types import SimpleNamespace
import sys
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "plateau"))
import surfaces


class Surfaces(unittest.TestCase):
    def setUp(self):
        self.pts = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [-0., 0, 0], [1, 0, 0]], dtype="f4")
        self.banque = Path("exemple.glb")

    def bilan(self, triangles):
        tri = np.asarray(triangles, dtype="u2").reshape(-1, 3)
        with patch.object(surfaces, "surfaces", return_value=[("Arche", self.pts, tri, None)]):
            return surfaces.bilan_surfaces(self.banque)

    def test_faces_de_contact_opposees(self):
        self.assertEqual(self.bilan([[0, 1, 2], [3, 2, 4]]), (1, 2))

    def test_couture_et_origine_decalee(self):
        tri = np.array([[0, 1, 2], [4, 2, 3], [2, 0, 1], [1, 0, 2]])
        self.assertEqual(surfaces.faces_reprises(self.pts, tri), 2)
        with self.assertRaisesRegex(ValueError, r"2 faces superposées dans Arche · triangle 0, centre XYZ \(0\.3333, 0\.3333, 0\.0000\)"):
            self.bilan(tri)

    def test_triangle_ecrase(self):
        with self.assertRaisesRegex(ValueError, "écrasé dans Arche · triangle 1"):
            self.bilan([[0, 1, 2], [3, 4, 1]])

    def test_surface_vide(self):
        with self.assertRaisesRegex(ValueError, "surface vide"):
            self.bilan([])

    def test_aucun_maillage(self):
        with patch.object(surfaces, "surfaces", return_value=[]):
            with self.assertRaisesRegex(ValueError, "aucune surface"):
                surfaces.verifier_surfaces(self.banque)

    def test_coordonnees_non_finies(self):
        self.pts[4, 0] = np.nan
        with self.assertRaisesRegex(ValueError, "triangle 0"):
            self.bilan([[3, 4, 2]])


class Appuis(unittest.TestCase):
    def glb(self, *, nom="AppuisSol", x=1., ordre=(0, 1, 2), mat=4., pose=None):
        noeud = {"name": nom, "mesh": 0, **(pose or {})}
        prim = {"attributes": {"POSITION": 0, "TEXCOORD_1": 1}, "indices": 2}
        doc = {"asset": {"version": "2.0"}, "scenes": [{"nodes": [0]}], "nodes": [noeud],
               "meshes": [{"name": nom, "primitives": [prim]}],
               "accessors": [], "bufferViews": []}
        data = bytearray()
        for type_, valeurs in (
            ("VEC3", [0., 0., 0., x, 0., 0., 0., 0., 1.]),
            ("VEC2", [mat, 0.] * 3),
            ("SCALAR", ordre),
        ):
            i = len(doc["accessors"])
            code, fmt = (5125, "I") if i == 2 else (5126, "f")
            doc["accessors"].append({"type": type_, "count": 3, "componentType": code, "bufferView": i})
            doc["bufferViews"].append({"buffer": 0, "byteOffset": len(data), "byteLength": 4 * len(valeurs)})
            data.extend(struct.pack(f"<{len(valeurs)}{fmt}", *valeurs))
        doc["buffers"] = [{"byteLength": len(data)}]
        texte = json.dumps(doc).encode()
        texte += b" " * (-len(texte) % 4)
        return (struct.pack("<4sIII4s", b"glTF", 2, 28 + len(texte) + len(data), len(texte), b"JSON")
                + texte + struct.pack("<I4s", len(data), b"BIN\0") + data)

    def comparer(self, avant, apres):
        with patch.object(Path, "read_bytes", return_value=apres):
            return surfaces.comparer_appuis(Path("banc.glb"), avant)

    def test_trois_familles_et_decor_seul(self):
        for nom in ("AppuisSol", "ContactsMarche", "Relief2"):
            glb = self.glb(nom=nom)
            self.assertEqual(self.comparer(glb, glb), (1, 1))
        self.assertEqual(self.comparer(self.glb(nom="Fer"), self.glb(nom="Fer", x=2.)), (0, 0))

    def test_mutations(self):
        for message, changement in (("sommets", dict(x=1.00001)), ("triangles", dict(ordre=(1, 0, 2))),
                                    ("matériaux", dict(mat=5.)), ("retiré", dict(nom="Sol")),
                                    ("nœud", dict(pose={"name": "Invisible"})),
                                    ("à plat", dict(pose={"translation": [0, 1, 0]}))):
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                self.comparer(self.glb(), self.glb(**changement))

    def test_faces_uniques(self):
        points = np.asarray([[0, 0, 0], [1, 0, 0], [0, 1, 0], [0, -0., 0]], dtype="f4")
        tri = np.array([[0, 1, 2], [1, 2, 3]], dtype="u2")
        mat = np.array([3, 5, 6, 3], dtype="f4")
        avant = points, tri, mat
        apres = points[:3], np.array([[2, 0, 1]], dtype="u4"), mat[:3]
        self.assertTrue(surfaces._copies_seules(avant, apres))
        self.assertFalse(surfaces._copies_seules(avant, avant))
        self.assertFalse(surfaces._copies_seules(avant, (points, tri[:1, ::-1], mat)))
        self.assertFalse(surfaces._copies_seules(avant, (points, tri[:1], mat+1)))
        self.assertFalse(surfaces._copies_seules(avant, (points+.00001, tri[:1], mat)))
        deux_sens = (points, np.array([[0, 1, 2], [2, 1, 0]]), mat)
        self.assertFalse(surfaces._copies_seules(deux_sens, apres))

    def test_flux_git(self):
        git = SimpleNamespace(stdin=BytesIO(), stdout=BytesIO(b"abc blob 3\na\nb\nabc blob 1\nc\n"))
        for nom, donnees in [("lac bleu", b"a\nb"), ("tour", b"c")]:
            self.assertEqual(surfaces._origine(git, "123", nom), donnees)
        self.assertEqual(git.stdin.getvalue(), b"123:lac bleu\n123:tour\n")

    def test_absence_ou_lecture_partielle(self):
        for message in (b"123:sol missing\n", b"abc blob 7\nxx", b"abc blob 2\nxx"):
            git = SimpleNamespace(stdin=BytesIO(), stdout=BytesIO(message))
            with self.assertRaises(ValueError):
                surfaces._origine(git, "123", "sol")


if __name__ == "__main__":
    unittest.main()
