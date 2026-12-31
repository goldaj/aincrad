"""Synthetic fixtures only: stable IDs, fragment validation and deterministic index."""
import ast
import re
import importlib.util
import json
import math
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

PATH = Path(__file__).resolve().parents[1] / "plateau" / "index_interieurs_additions.py"
SPEC = importlib.util.spec_from_file_location("interior_index", PATH)
MOD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MOD)


def exemple(id=100001):
    return {
        "id": id, "format": "aincrad.interieur/1", "nom": "Maison", "rue": "Rue",
        "seuil": [1., 2.], "dehors": [0., 1.], "recul": 2., "centre": [1., 850., 2.],
        "ambiance": "boutique", "axe": [[0., 0.], [0., -2.]], "annexes": [],
        "pieces": [[0., -2., 4., 4., 0.]], "stations": [["Poste", 0., -2., 0.]],
        "lumieres": [], "murs": [], "piliers": [], "volees": [], "vues": {"vue": [0.]*8},
    }


class RegistreTest(unittest.TestCase):
    def test_legacy_arrival_regression(self):
        default = PATH.parents[2] / "jeu/monde/interieurs_001.json"
        source = Path(os.environ.get("AINCRAD_LEGACY_REGISTRY", default))
        legacy = json.loads(source.read_text("utf-8"))
        acces = []
        for plan in sorted(legacy["lieux"].values(), key=lambda p: p["id"]):
            acces.extend([plan, *plan.get("issues", []), *plan.get("traverses", [])])

        def possible(p, q):
            dx, dz = (a-b for a, b in zip(q, p["seuil"]))
            a, b = p["dehors"]
            recul = a*dx+b*dz
            return (dx*dx+dz*dz <= 64
                    and recul >= (-.064 if "ancre" in p or "autre_cote" in p else -1.05)
                    and recul <= p.get("portee", 4.48)
                    and abs(a*dz-b*dx) <= p.get("largeur_entree", 2.44))

        for p in acces:
            with self.subTest(id=p["id"]):
                q = [a + p["recul"]*b for a, b in zip(p["seuil"], p["dehors"])]
                candidats = [x for x in acces if possible(x, q)]
                self.assertEqual(candidats[0]["id"], p["id"])
                proche = min(candidats, key=lambda x: (math.dist(x["seuil"], q), x["id"]))
                self.assertEqual(proche["id"], p["id"])

    def test_namespace(self):
        for cle, id in (("e00001", 100001), ("e17454", 117454), ("r0611", 200611), ("l1687", 301687), ("r0000", 200000), ("l0000", 300000)):
            self.assertEqual(MOD.identifiant(cle), id)
        for cle in ("a00001", "e00000", "e0001", "e+0001", "r00000", "l00000", "../x"):
            with self.assertRaises(ValueError):
                MOD.identifiant(cle)

    def test_scene_editable(self):
        source = (PATH.parent / "ensembles_blender.py").read_text("utf-8")
        # Isoler la règle de nommage pour la tester sans ouvrir Blender.
        fn = next(x for x in ast.parse(source).body
                  if isinstance(x, ast.FunctionDef) and x.name == "dossier_scene")
        scope = {"re": re, "SCENES": {"Palais001": "interieurs_001"}}
        exec(compile(ast.Module(body=[fn], type_ignores=[]), "<fixture>", "exec"), scope)
        dossier = scope["dossier_scene"]
        self.assertEqual(dossier("E00003", ["e00003", "e00003_series"]), "interieurs_001")
        self.assertEqual(dossier("Palais001", ["palais"]), "interieurs_001")
        self.assertEqual(dossier("R0000", ["r0000"]), "interieurs_001")
        self.assertEqual(dossier("L1687", ["l1687", "l1687_series"]), "interieurs_001")
        with self.assertRaises(ValueError):
            dossier("E00003", ["e00003", "palais"])
        with self.assertRaises(KeyError):
            dossier("E00000", ["e00000"])

    def test_plan_invalide(self):
        p = exemple(100002)
        with self.assertRaises(ValueError):
            MOD.adresse("e00001", p)
        for k, v in (("dehors", [2., 0.]), ("centre", [1., 0., 2.]), ("issues", [{"id": 1100}]), ("recul", 8.0)):
            p = exemple()
            p[k] = v
            with self.assertRaises(ValueError):
                MOD.adresse("e00001", p)

    def test_manifest(self):
        with TemporaryDirectory() as temp:
            racine = Path(temp)
            monde = racine / "jeu" / "monde"
            ajouts = monde / "interieurs_001_additions"
            ajouts.mkdir(parents=True)
            assets = racine / "jeu" / "art" / "interieurs_001"
            assets.mkdir(parents=True)
            (monde / "interieurs_001.json").write_text(json.dumps({"lieux": {"ancien": {"id": 1001}}}))
            (ajouts / "e00001.json").write_text(json.dumps(exemple()))
            with self.assertRaises(ValueError):
                MOD.construire(racine)
            (assets / "e00001.glb").touch()
            contenu = MOD.construire(racine)
            self.assertEqual(contenu, MOD.construire(racine))
            self.assertNotIn("pieces", json.loads(contenu)["lieux"]["e00001"])
            p = exemple(100002)
            (ajouts / "e00002.json").write_text(json.dumps(p))
            (assets / "e00002.glb").touch()
            with self.assertRaises(ValueError):
                MOD.construire(racine)


if __name__ == "__main__":
    unittest.main()
