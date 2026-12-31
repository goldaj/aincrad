import copy,unittest
from split_glb import split,pack,unpack,sha
from extract_local_bank import extract
from test_split_glb import fixture,PLAN,NAME
class Extract(unittest.TestCase):
    def test_exact(self):
        data=fixture();p=copy.deepcopy(PLAN);d,b=unpack(data);x,r=extract(data,p,NAME);self.assertEqual(p,PLAN);dx,bx=unpack(x);self.assertEqual(len(dx['meshes']),1);self.assertEqual(len(dx['nodes']),1);self.assertEqual(dx['nodes'][0],d['nodes'][0]);self.assertEqual(dx['materials'][0],d['materials'][0]);self.assertEqual(r['output_sha256'],sha(x))
        for q in r['view_proofs']:
            a=d['bufferViews'][q['source_view']];z=dx['bufferViews'][q['isolated_view']];self.assertEqual(b[a.get('byteOffset',0):a.get('byteOffset',0)+a['byteLength']],bx[z['byteOffset']:z['byteOffset']+z['byteLength']]);self.assertEqual(q['sha256'],sha(bx[z['byteOffset']:z['byteOffset']+z['byteLength']]))
        y,rr=split(x,p);self.assertEqual(rr['targets'][NAME]['glass_triangles'],2)
    def test_nonroot(self):
        d,b=unpack(fixture());d['nodes'][1]['children']=[0];d['scenes'][0]['nodes']=[1]
        with self.assertRaises(ValueError):extract(pack(d,b),PLAN,NAME)
    def test_texture_refused(self):
        d,b=unpack(fixture());d['materials'][0]['pbrMetallicRoughness']['baseColorTexture']={'index':0}
        with self.assertRaisesRegex(ValueError,'textured'):extract(pack(d,b),PLAN,NAME)
    def test_zero_skin_refused(self):
        d,b=unpack(fixture());d['nodes'][0]['skin']=0
        with self.assertRaises(ValueError):extract(pack(d,b),PLAN,NAME)
    def test_extension_refused(self):
        d,b=unpack(fixture());d['extensionsUsed']=['EXT_example']
        with self.assertRaises(ValueError):extract(pack(d,b),PLAN,NAME)
    def test_multiple_nodes_refused(self):
        d,b=unpack(fixture());d['nodes'][1]['mesh']=0
        with self.assertRaises(ValueError):extract(pack(d,b),PLAN,NAME)
    def test_undeclared_refused(self):
        with self.assertRaises(ValueError):extract(fixture(),{'series':{}},NAME)
if __name__=='__main__':unittest.main()
