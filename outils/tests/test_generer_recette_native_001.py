"""Fixtures de génération et des deux algorithmes hors Blender/Godot."""
import ast
import heapq
import math
from pathlib import Path
import tempfile
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"plateau"))
import generer_recette_native_001 as q
FRAGMENT='''CLE="e00100";SCENE="E00100";ID=100100;VARIANTE=2
SEUIL=(20,30);DEHORS=(0,1)
W=16.;D=11.;H=4.;U=3.11
SX=1.;SY=1.;SZ=1.;DW=2.26;DH=2.742
VOLS=((-2,4,-7,1.56),)
def construire(cle=CLE): return None
'''
ROW={"origin":"E00100","entrance_id":"100100","model":"Cite2","status":"a_faire","qa_status":"non_commence",
     "shell_width":"16","shell_depth":"11","ground_storey_height":"4","upper_storey_height":"3.11",
     "sx":"1","sy":"1","sz":"1","door_width":"2.26","door_height":"2.742","threshold_x":"20","threshold_z":"30",
     "outward_x":"0","outward_z":"1","door_local_x":"0","storeys":"2"}

class FakeLot:
    # in Blender x,-z,y; intentionally asymmetric footprint
    sommets=[(-1,-.5,0),(.7,.3,1.7),(.7,-.5,1.7),(-1,.3,0)]

class Fake:
    def __init__(self):
        self.lots={};self.boxes=[];self.plan={"pieces":[[0,0,20,20,0],[0,0,20,20,4]],"murs":[]}
    def serie(self,n,p,a,f):self.lots["Serie"+n]=FakeLot()
    def bloc(self,center,size):self.boxes.append((center,size))
    def repere(self,*a):pass
    def vue(self,*a):pass

def fonction(name,env,template=q.TEMPLATE):
    astree=ast.parse(q.lire(template))
    node=next(n for n in astree.body if isinstance(n,ast.FunctionDef) and n.name==name)
    ns=dict(env)
    exec(compile(ast.Module(body=[node],type_ignores=[]),"<fixture>","exec"),ns)
    return ns[name]

class Test(unittest.TestCase):
    def test_roundtrip(self):
        m=q.lire(q.TEMPLATE);source=q.assembler(FRAGMENT,m,ROW)
        self.assertEqual(q.extraire(source,m,"e00100"),FRAGMENT)
        self.assertEqual(source,q.assembler(FRAGMENT,m,ROW))
    def test_id_width_and_state(self):
        with self.assertRaisesRegex(ValueError,"Cote"):q.verifier(FRAGMENT.replace("W=16.","W=12."),ROW)
        with self.assertRaisesRegex(ValueError,"disponible"):q.verifier(FRAGMENT,dict(ROW,status="qa_valide"))
        with self.assertRaisesRegex(ValueError,"Identifiant"):q.verifier(FRAGMENT.replace("ID=100100","ID=100200"),ROW)
    def test_wrong_frames_vols_and_duplicate(self):
        with self.assertRaisesRegex(ValueError,"Repère"):q.verifier(FRAGMENT.replace("DEHORS=(0,1)","DEHORS=(1,0)"),ROW)
        with self.assertRaisesRegex(ValueError,"hors coque"):q.verifier(FRAGMENT.replace("-7,1.56","-11,1.56"),ROW)
        with self.assertRaisesRegex(ValueError,"dupliquée"):q.verifier(FRAGMENT+"\nW=16\n",ROW)
    def test_refuse_modified_template(self):
        source=q.assembler(FRAGMENT,q.lire(q.TEMPLATE),ROW)
        with self.assertRaisesRegex(ValueError,"différente"):q.extraire(source.replace("import math","import cmath",1),q.lire(q.TEMPLATE),"e00100")
    def test_auto_appui_from_asymmetric_rotated_mesh(self):
        fake=Fake();f=fonction("poser_auto",{"cos":math.cos,"sin":math.sin})
        mn,mx=f(fake,"test",None,10,20,4,math.pi/2)
        pts=[(10+zb,4+yb,20+u) for u,zb,yb in FakeLot.sommets]
        self.assertEqual(len(fake.boxes),1)
        for i in range(3):
            self.assertLessEqual(mn[i],min(p[i] for p in pts)+1e-8)
            self.assertGreaterEqual(mx[i],max(p[i] for p in pts)-1e-8)
        self.assertAlmostEqual(mn[1],4)
        self.assertAlmostEqual(mx[1],5.718)
    def test_direct_return_keeps_stairs_and_stations(self):
        d=Fake();f=fonction("chemin",{"LEVELS":(0,4),"CLE":"test","heapq":heapq,"math":math})
        entries=[("A","a",0,-1.,0,(1,1,1)),("B","b",-3.,-4.,0,(1,1,1)),("C","c",3.,-3.,4,(1,5,1)),("D","d",2.,-2.,4,(1,5,1))]
        f(d,entries,((-2.,2.,-7.,1.56),))
        r=d.plan["parcours"]
        self.assertEqual(r[0],r[-1])
        for _,_,x,z,y,_ in entries:self.assertIn([x,z,y],r)
        self.assertEqual(r.count([-2.,-7.,0]),2)
        self.assertEqual(r.count([2.,-7.,4]),2)
        self.assertEqual(r.count([3.,-3.,4]),1)
        self.assertEqual(r.count([-3.,-4.,0]),1)
    def test_path_negative_station(self):
        d=Fake();d.plan["murs"]=[[-3.,-4.,2.,2.,0,2.]]
        f=fonction("chemin",{"LEVELS":(0,4),"CLE":"test","heapq":heapq,"math":math})
        entries=[("A","a",0,-1.,0,(1,1,1)),("B","b",-3.,-4.,0,(1,1,1)),("C","c",3.,-3.,4,(1,5,1))]
        with self.assertRaisesRegex(ValueError,"bloquée"):f(d,entries,((-2.,2.,-7.,1.56),))


    def test_explicit_v1_and_capsule_reversible(self):
        for version,t in q.TEMPLATES.items():
            src=q.assembler(FRAGMENT,q.lire(t),ROW)
            self.assertEqual(q.extraire_version(src,"e00100"),(version,FRAGMENT))
            self.assertEqual(q.extraire_version(src,"e00100",version),(version,FRAGMENT))
            with self.assertRaisesRegex(ValueError,"différente"):
                q.extraire_version(src,"e00100","capsule" if version=="v1" else "v1")

    def test_capsule_avoids_stair_rectangle_before_planned_ascent(self):
        d=Fake();d.plan["volees"]=[[-2.,.001,-7.,2.,4.001,-7.,1.56]]
        f=fonction("chemin",{"LEVELS":(0,4),"CLE":"test","heapq":heapq,"math":math},q.TEMPLATE_CAPSULE)
        entries=[("A","a",0,-1.,0,(1,1,1)),("B","b",3.1,-7.,0,(2,1,-7)),("C","c",3.,-3.,4,(1,5,1))]
        f(d,entries,((-2.,2.,-7.,1.56),))
        r=d.plan["parcours"]
        # Horizontal path cannot cut across the flight footprint, except explicit foot edge.
        for a,b in zip(r,r[1:]):
            if a[2]!=b[2] or a[:2]==[-2.,-7.] or b[:2]==[-2.,-7.] or a[:2]==[2.,-7.] or b[:2]==[2.,-7.]:continue
            for i in range(101):
                x,z=(a[j]+(b[j]-a[j])*i/100 for j in (0,1))
                self.assertFalse(-2.53<x<2.53 and -8.31<z<-5.69,(a,b))
        self.assertIn([3.1,-7.,0],r)
        self.assertEqual(r[0],r[-1])
    def test_capsule_blocks_near_station_in_stair_projection(self):
        d=Fake();d.plan["volees"]=[[-2.,.001,-7.,2.,4.001,-7.,1.56]]
        f=fonction("chemin",{"LEVELS":(0,4),"CLE":"test","heapq":heapq,"math":math},q.TEMPLATE_CAPSULE)
        entries=[("A","a",0,-1.,0,(1,1,1)),("B","b",0,-6.0,0,(1,1,1)),("C","c",3.,-3.,4,(1,5,1))]
        with self.assertRaisesRegex(ValueError,"bloquée"):f(d,entries,((-2.,2.,-7.,1.56),))

if __name__=="__main__":unittest.main()
