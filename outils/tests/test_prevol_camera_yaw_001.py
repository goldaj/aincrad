"""Camera adapter yaw convention: GLB native asymmetric synthetic witness."""
import json,math,os,struct,tempfile,sys
from pathlib import Path
import unittest
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'plateau'))
import prevol_recette_native_001 as pre
from audit_interieurs_poses import pose_point

def fixture(path):
    doc={'asset':{'version':'2.0'},'buffers':[],'bufferViews':[],'accessors':[],'meshes':[],'nodes':[],'scenes':[{'nodes':[0,1]}],'scene':0};data=b''
    for i,(name,pts) in enumerate((('Appuis_0',[(-2,-3,-2),(2,-3,-2),(2,-3,2)]),('SerieAsym_0',[(.8,1.20,.2),(1.04,1.20,.2),(1.04,1.44,.2),(.8,1.20,.2),(1.04,1.44,.2),(.8,1.44,.2)]))):
        b=b''.join(struct.pack('<3f',*p) for p in pts);doc['bufferViews'].append({'buffer':0,'byteOffset':len(data),'byteLength':len(b)});data+=b
        doc['accessors'].append({'bufferView':i,'count':len(pts),'type':'VEC3','componentType':5126})
        doc['meshes'].append({'name':name,'primitives':[{'attributes':{'POSITION':i}}]});doc['nodes'].append({'mesh':i})
    doc['buffers']=[{'byteLength':len(data)}];s=json.dumps(doc).encode();s+=b' '*(-len(s)%4)
    path.write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(s)+len(data),len(s),0x4E4F534A)+s+struct.pack('<I4s',len(data),b'BIN\0')+data)

def contract(a,g):
    v=[3.2,.7,-2.4,a]
    eye=pose_point((.92,1.32,1.4),v);target=pose_point((.92,1.32,.2),v)
    p={'series':{'SerieAsym_0':[v]},'vues':{'eye':[*eye,*target,40,0]}}
    return json.loads(json.dumps(pre.camera_contract(p,g,{'eye':'SerieAsym_0#0'},set()))),v,target

class CameraYaw(unittest.TestCase):
    def test_native_formula_and_identity(self):
        class G:meshes={'Appuis_0':{},'SerieAsym_0':{}}
        for a in (-.65,0.,-.0,.65):
            c,v,target=contract(a,G())
            item=next(o for o in c['objects'] if o['id']=='SerieAsym_0#0')
            self.assertEqual(item['yaw'],(-a if a!=0 else a))
            self.assertEqual(item['translation'],v[:3])
            # Toolkit right-handed formula x=c*u+s*w, z=-s*u+c*w.
            yaw=item['yaw'];cc,ss=math.cos(yaw),math.sin(yaw)
            calculated=(v[0]+cc*.92+ss*.2,v[1]+1.32,v[2]-ss*.92+cc*.2)
            for x,y in zip(calculated,target):self.assertAlmostEqual(x,y,places=14)
            if a==0:self.assertEqual(math.copysign(1.,item['yaw']),math.copysign(1.,a))

    def test_asymmetric_actual_toolkit(self):
        root=os.getenv('AINCRAD_TEST_TOOLKIT')
        if not root:self.skipTest('Set AINCRAD_TEST_TOOLKIT to pinned toolkit checkout')
        sys.path.insert(0,str(Path(root)/'tools/game-development/scene-3d'))
        from interior_audit import GLB
        from camera_diagnostic import audit
        with tempfile.TemporaryDirectory() as t:
            q=Path(t)/'fixture.glb';fixture(q);g=GLB(q)
            for a in (-.65,0.,.65):
                good,_,_=contract(a,g);bad=json.loads(json.dumps(good))
                next(o for o in bad['objects'] if o['id']=='SerieAsym_0#0')['yaw']=a
                ra=audit(g,bad)['views']['eye'];rb=audit(g,good)['views']['eye']
                self.assertEqual(rb['center']['object_id'],'SerieAsym_0#0')
                self.assertAlmostEqual(rb['center']['distance'],1.2,places=6)
                if a==0:
                    self.assertEqual(good,bad);self.assertEqual(ra,rb)
                else:self.assertFalse(ra['center'])

if __name__=='__main__':unittest.main()
