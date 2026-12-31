"""Fixtures indépendantes des recettes du jeu."""
from pathlib import Path
import sys,unittest,os
from math import pi
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import audit_interieurs_poses as a
CORE=a.toolkit(os.environ.get("AGENT_TOOLKIT"))
# Triangle horizontal et triangle traversant transversalement.
H=[((0,0,0),(2,0,0),(0,2,0))]
V=[((.4,.4,-1),(.4,.4,1),(.9,.6,1))]
COP=[((.1,.1,0),(.9,.1,0),(.1,.9,0))]
def config(**kw):return dict(schema=a.SCHEMA,static=["wall"],**kw)
def simple(mesh=V,pose=(0,0,0,0),contract=None):
    return a.audit({"wall":H,"A":mesh},{"A":[list(pose)]},contract or config(),CORE)
class Tests(unittest.TestCase):
    def assertCoords(self,x,y):
        for v,w in zip(x,y):self.assertAlmostEqual(v,w)
    def test_rotations(self):
        self.assertCoords(a.pose_point((1,2,3),(0,0,0,0)),(1,2,3))
        self.assertCoords(a.pose_point((1,2,3),(0,0,0,pi/2)),(-3,2,1))
        self.assertCoords(a.pose_point((1,2,3),(0,0,0,pi)),(-1,2,-3))
        self.assertCoords(a.pose_point((0,0,1),(0,0,0,-pi/2)),(1,0,0))
    def test_translations_et_niveaux(self):
        self.assertCoords(a.pose_point((1,2,3),(7,8,9,pi/2),(2,3,4)),(6,13,14))
        expected=[tuple(a.pose_point(p,(7,8,9,pi/2),(2,3,4)) for p in t) for t in H]
        self.assertEqual(a.transform(H,(7,8,9,pi/2),(2,3,4)),expected)
        self.assertEqual(simple(pose=(0,7,0,0))["static_crossings"],0)
    def test_positif_negatif_et_contact(self):
        self.assertGreater(simple()["static_crossings"],0)
        self.assertEqual(simple(pose=(10,0,0,0))["static_crossings"],0)
        self.assertEqual(simple(mesh=COP)["static_crossings"],0)
    def test_origine_commune(self):
        self.assertEqual(simple()["static_crossings"],simple(contract=config(origin=[100,850,-20]))["static_crossings"])
    def test_entre_instances(self):
        meshes={"wall":H,"A":H,"B":V}
        region=config()
        p={"A":[[8,0,0,0]],"B":[[8,0,0,0]]}
        r=a.audit(meshes,p,region,CORE)
        self.assertEqual(r["static_crossings"],0)
        self.assertGreater(r["dynamic_crossings"],0)
        p["B"]=[[8.9,0,-.6,pi/2]]
        r=a.audit(meshes,p,region,CORE)
        # le programme prend en compte la rotation et pas seulement l'origine.
        self.assertGreater(r["dynamic_crossings"],0)
        p["B"]=[[9,0,0,pi]]
        self.assertGreater(a.audit(meshes,p,region,CORE)["dynamic_crossings"],0)
        p["B"]=[[15,0,0,pi]]
        self.assertEqual(a.audit(meshes,p,region,CORE)["dynamic_crossings"],0)
    def test_instances_meme_maillage(self):
        r=a.audit({"wall":H,"A":H},{"A":[[8,0,0,0],[8.5,.1,-.5,pi/2]]},config(),CORE)
        self.assertGreater(r["dynamic_crossings"],0)
        self.assertEqual(r["static_crossings"],0)
    def test_exclusions_et_exceptions(self):
        r=simple(contract=config(allowed=[{"pair":["A#0","wall"],"region":[[0,0,-.1],[2,2,.1]],"reason":"témoins de contact volontaire"}]))
        self.assertEqual(r["static_crossings"],0);self.assertGreater(r["allowed_crossings"],0)
        r=simple(contract=config(allowed=[{"pair":["A#0","wall"],"region":[[8,0,-.1],[10,2,.1]],"reason":"région éloignée"}]))
        self.assertGreater(r["static_crossings"],0)
        with self.assertRaises(ValueError):simple(contract=config(exclude_series=[{"prefix":"A","reason":""}]))
        r=a.audit({"wall":H,"A":V,"B":V},{"A":[[0,0,0,0]],"B":[[9,0,0,0]]},
                  config(exclude_series=[{"prefix":"A","reason":"pièce encastrée volontaire"}]),CORE)
        self.assertEqual(r["retained_poses"],1);self.assertEqual(r["static_crossings"],0)
    def test_invalides(self):
        for pose in [(0,1,2,True),(1,0,float("nan"),0),(1,2,3)]:
            with self.assertRaises(ValueError):a.pose_point((0,0,0),pose)
        with self.assertRaises(ValueError):simple(contract=config(allowed=[{"pair":["inconnu","A#0"],"region":[[0,0,0],[1,1,1]],"reason":"x"}]))
if __name__=="__main__":unittest.main()
