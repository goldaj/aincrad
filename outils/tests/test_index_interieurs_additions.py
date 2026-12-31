"""Synthetic fixtures only: stable IDs, fragment validation and deterministic index."""
import ast
import re
import importlib.util
import json
import math
import os
import struct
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



def glb_fixture(path, codes=(2.,2.,2.), indices=(0,1,2), name="Banc", sparse=False):
    """Minimal glTF binary, metre vertices, actual layer UV and indexed triangles."""
    n=len(codes)
    pos=b"".join(struct.pack("<3f", float(i%2),0.,float(i//2)) for i in range(n))
    uv=b"".join(struct.pack("<2f", c,0.) for c in codes)
    ind=b"".join(struct.pack("<H", i) for i in indices)
    binary=pos+uv+ind
    binary+=b"\0"*((-len(binary))%4)
    d={"asset":{"version":"2.0"},"buffers":[{"byteLength":len(binary)}],
       "bufferViews":[{"buffer":0,"byteOffset":0,"byteLength":len(pos)},
                      {"buffer":0,"byteOffset":len(pos),"byteLength":len(uv)},
                      {"buffer":0,"byteOffset":len(pos)+len(uv),"byteLength":len(ind)}],
       "accessors":[{"bufferView":0,"componentType":5126,"count":n,"type":"VEC3"},
                    {"bufferView":1,"componentType":5126,"count":n,"type":"VEC2"},
                    {"bufferView":2,"componentType":5123,"count":len(indices),"type":"SCALAR"}],
       "nodes":[{"name":name,"mesh":0}],"meshes":[{"name":name,"primitives":[{"attributes":{"POSITION":0,"TEXCOORD_1":1},"indices":2}]}]}
    if sparse:d["accessors"][1]["sparse"]={}
    j=json.dumps(d).encode();j+=b" "*((-len(j))%4)
    path.write_bytes(struct.pack("<4sIIII",b"glTF",2,28+len(j)+len(binary),len(j),0x4E4F534A)+j+
                     struct.pack("<II",len(binary),0x004E4942)+binary)


class FinitionsTest(unittest.TestCase):
    @staticmethod
    def plan():
        p=exemple();p["series"]={"Banc":[[0.,0.,0.,0.],[1.,0.,0.,0.]],"Autre":[[0.,0.,0.,0.]]}
        p["finitions_series"]=[{"serie":"Banc","instance":0,"bois_pente":0.}]
        return p

    def test_default_and_selected_address_identical(self):
        p=self.plan();base={k:v for k,v in p.items() if k!="finitions_series"}
        self.assertEqual(MOD.finitions_series("e00001",base),[])
        self.assertEqual(MOD.adresse("e00001",base),MOD.adresse("e00001",p))
        self.assertEqual(MOD.finitions_series("e00001",p),p["finitions_series"])
        self.assertNotIn("finitions_series",MOD.adresse("e00001",p))

    def test_invalid_records(self):
        for value in (None, {}, [], "Banc", [None], [{}], [{"serie":"Banc","instance":0,"bois_pente":0.,"extra":True}]):
            p=self.plan();p["finitions_series"]=value
            with self.subTest(value=value),self.assertRaises(ValueError):MOD.adresse("e00001",p)

    def test_unknown_series_reserved_and_indices(self):
        for field,value in (("serie","Unknown"),("serie","EauLogisX"),("serie","PerspectiveX"),("serie",[]),("instance",-1),("instance",2),("instance",True),("instance",0.),("instance",10**1000)):
            p=self.plan();p["finitions_series"][0][field]=value
            with self.subTest(field=field,value=str(value)[:20]),self.assertRaises(ValueError):MOD.adresse("e00001",p)

    def test_bounds_numeric(self):
        for value in (True,"0",None,-.001,1.001,math.nan,math.inf,-math.inf,10**1000):
            p=self.plan();p["finitions_series"][0]["bois_pente"]=value
            with self.subTest(value=str(value)[:20]),self.assertRaises(ValueError):MOD.adresse("e00001",p)
        for value in (0,0.,.5,1,1.):
            p=self.plan();p["finitions_series"][0]["bois_pente"]=value
            MOD.adresse("e00001",p)

    def test_duplicate_and_sibling(self):
        p=self.plan();p["finitions_series"].append(dict(p["finitions_series"][0]))
        with self.assertRaises(ValueError):MOD.adresse("e00001",p)
        p["finitions_series"][1]["instance"]=1
        self.assertEqual(len(MOD.finitions_series("e00001",p)),2)

    def test_real_triangle_layer_not_vertex_only(self):
        with TemporaryDirectory() as temp:
            assets=Path(temp);fp=assets/"e00001.glb";p=self.plan()
            glb_fixture(fp);MOD.verifier_bois("e00001",p,assets)
            for codes,indices in (((9.,9.,9.),(0,1,2)),((2.,9.,2.),(0,1,2)),((9.,9.,9.,2.),(0,1,2)),((2.,2.,2.),(0,1,99))):
                glb_fixture(fp,codes,indices)
                with self.subTest(codes=codes,indices=indices),self.assertRaises(ValueError):MOD.verifier_bois("e00001",p,assets)

    def test_unsupported_and_unknown_bank(self):
        with TemporaryDirectory() as temp:
            assets=Path(temp);fp=assets/"e00001.glb";p=self.plan()
            glb_fixture(fp,sparse=True)
            with self.assertRaises(ValueError):MOD.verifier_bois("e00001",p,assets)
            glb_fixture(fp,name="Autre")
            with self.assertRaises(ValueError):MOD.verifier_bois("e00001",p,assets)
            p["mobilier"]="e00001_series";glb_fixture(assets/"e00001_series.glb")
            MOD.verifier_bois("e00001",p,assets)
            glb_fixture(fp)
            with self.assertRaises(ValueError):MOD.verifier_bois("e00001",p,assets)

    def test_legacy_shader_default_and_local_assignment_contract(self):
        root=PATH.parents[2]
        shader=(root/"jeu/plateau/interieurs_001.gdshader").read_text("utf8")
        logis=(root/"jeu/plateau/logis_001.gdshaderinc").read_text("utf8")
        gd=(root/"jeu/plateau/interieurs_001.gd").read_text("utf8")
        self.assertIn("instance uniform float pente_bois_locale = 1.0;",shader)
        self.assertIn("if(type==2. && pente_bois_locale!=1.) n=normalize(n+pente*(.394*pente_bois_locale));\n\t\telse n=normalize(n+pente*(bois?.394:.146));",logis)
        self.assertEqual(gd.count('set_instance_shader_parameter("pente_bois_locale"'),1)
        self.assertIn('if finitions.has(nom) and finitions[nom].has(i):\n\t\t\t\tobjet.set_instance_shader_parameter("pente_bois_locale",finitions[nom][i])',gd)
        self.assertNotIn('set_shader_parameter("pente_bois_locale"',gd)


if __name__ == "__main__":
    unittest.main()
