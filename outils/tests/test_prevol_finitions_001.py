import json,os,struct,tempfile,unittest
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
MODULE=HERE if (HERE/"prevol_finitions_001.py").is_file() else HERE.parent/"plateau"
sys.path.insert(0,str(MODULE))
from prevol_finitions_001 import *

def glb_fixture():
    groups=[('plane',[(0,.3,0),(1,.3,0),(1,.3,1),(0,.3,0),(1,.3,1),(0,.3,1)]),('wall',[(0,0,0),(1,0,0),(1,2.1,0),(0,0,0),(1,2.1,0),(0,2.1,0)])]
    doc={'asset':{'version':'2.0'},'scene':0,'scenes':[{'nodes':[0,1]}],'nodes':[],'meshes':[],'buffers':[],'bufferViews':[],'accessors':[]};binary=b''
    for i,(name,pts) in enumerate(groups):
        data=b''.join(struct.pack('<3f',*v) for v in pts);doc['bufferViews'].append({'buffer':0,'byteOffset':len(binary),'byteLength':len(data)});binary+=data
        doc['accessors'].append({'bufferView':i,'componentType':5126,'count':len(pts),'type':'VEC3'});doc['meshes'].append({'name':name,'primitives':[{'attributes':{'POSITION':i},'mode':4}]});doc['nodes'].append({'mesh':i})
    doc['buffers']=[{'byteLength':len(binary)}];j=json.dumps(doc).encode();j+=b' '*(-len(j)%4)
    return struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(binary))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(binary),b'BIN\0')+binary

class Contract(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name);self.stage=self.root/'candidate';self.key='e00001';self.glb=self.stage/'jeu/art/interieurs_001/e00001.glb';self.plan=self.stage/'jeu/monde/interieurs_001_additions/e00001.json';self.glb.parent.mkdir(parents=True);self.plan.parent.mkdir(parents=True);self.glb.write_bytes(glb_fixture());write(self.plan,{'format':'aincrad.interieur/1','id':100001});self.m={'schema':'aincrad.prevol-finitions/1','key':self.key,'glb_sha256':sha(self.glb),'plan_sha256':sha(self.plan),'contracts':{}};self.manifest=self.root/'manifest.json';self.out=self.root/'result';self.toolkit=Path(os.environ.get('AINCRAD_TEST_FINISH_TOOLKIT',str(self.root/'none')));self.rev=MODULE/'prevol_finitions_001_revision.json'
    def execute(self):
        write(self.manifest,self.m);return run(self.stage,self.key,self.manifest,self.toolkit,self.out,self.rev)
    def c(self,kind,obj):
        f=self.root/(kind+'.json');write(f,{'schema':TOOLS[kind][1],'asset_sha256':sha(self.glb),**obj});self.m['contracts'][kind]={'file':f.name,'sha256':sha(f),'purpose':'synthetic fixture'}
    def test_empty(self):
        self.assertEqual(self.execute(),0);r=parse((self.out/'rapport.json').read_bytes());self.assertEqual({x['status'] for x in r['diagnostics'].values()},{'not_requested'});self.assertFalse(r['publication_allowed']);self.assertIsNone(r['toolkit_revision'])
    def test_wrong_hash(self):
        self.m['glb_sha256']='0'*64
        with self.assertRaisesRegex(ValueError,'SHA mismatch'):self.execute()
        self.assertFalse(self.out.exists())
    def test_inside(self):
        self.out=self.stage/'nested'
        with self.assertRaises(ValueError):self.execute()
    def test_unavailable_source(self):
        self.c('variation',{'zones':[],'instances':[]});self.toolkit=self.root/'missing'
        with self.assertRaises(OSError):self.execute()
    def test_report_hash(self):
        with self.assertRaises(ValueError):verify_report({'schema':TOOLS['seam'][1],'asset_sha256':'a','contract_sha256':'b'},'seam','a','c')
    def test_requested_tool_failure_is_not_positive(self):
        if 'AINCRAD_TEST_FINISH_TOOLKIT' not in os.environ:self.skipTest('explicit exact toolkit required')
        self.c('variation',{'zones':[],'instances':[]})
        self.c('seam',{'regions':[{'id':'w','meshes':['wall'],'path':[[.1,1,-.2],[.9,1,-.2]],'normal':[0,1],'depth':[0,.4],'offsets_y':[0],'samples':5}]})
        self.assertEqual(self.execute(),2);r=parse((self.out/'rapport.json').read_bytes());self.assertEqual(r['diagnostics']['variation']['status'],'unavailable');self.assertEqual(r['diagnostics']['seam']['status'],'completed');self.assertFalse(r['publication_allowed'])
    def test_duplicate_manifest(self):
        with self.assertRaises(ValueError):parse(b'{"key":1,"key":2}')
    def test_plan_types(self):
        for data in (None,[],{'format':'aincrad.interieur/1','id':100001.0}):
            self.plan.write_text(json.dumps(data),encoding='utf8');self.m['plan_sha256']=sha(self.plan)
            with self.assertRaisesRegex(ValueError,'wrong plan identity'):
                if self.manifest.exists():self.manifest.unlink()
                self.execute()
            self.assertFalse(self.out.exists())
    def test_release_manifest_types(self):
        f=self.root/'bad-revision.json'
        for data in (None,[],{'revision':PIN,'files':[]}):
            f.write_text(json.dumps(data),encoding='utf8')
            with self.assertRaisesRegex(ValueError,'invalid release manifest'):verified_sources(self.toolkit,f)
    def test_git_output_forbidden(self):
        repo=self.root/'other-repo';repo.mkdir();(repo/'.git').write_text('gitdir: somewhere',encoding='utf8');self.out=repo/'scratch'
        with self.assertRaisesRegex(ValueError,'Git checkout'):self.execute()
        self.assertFalse(self.out.exists())
    def test_plan_budget_before_hash(self):
        self.plan.write_bytes(b' '*((16*1024*1024)+1))
        with self.assertRaisesRegex(ValueError,'input byte budget'):self.execute()
    def test_tampered_toolkit(self):
        if 'AINCRAD_TEST_FINISH_TOOLKIT' not in os.environ:self.skipTest('explicit exact toolkit required')
        copies=self.root/'copies';copies.mkdir()
        for name in DEP_NAMES:(copies/name).write_bytes((self.toolkit/name).read_bytes())
        (copies/'scene_assets.py').write_bytes(b'changed')
        self.toolkit=copies;self.c('seam',{'regions':[]})
        with self.assertRaisesRegex(ValueError,'source digest mismatch'):self.execute()
        self.assertFalse(self.out.exists())
    def test_real_tools(self):
        if 'AINCRAD_TEST_FINISH_TOOLKIT' not in os.environ:self.skipTest('explicit exact toolkit required')
        self.c('variation',{'zones':[{'id':'z','bounds':[[-2,-1,-1],[2,3,2]]}],'instances':[{'id':'x','mesh':'plane','anchor':[0,0,0],'zone':'z','role':'ordinary','reason':'synthetic'}]})
        self.c('topography',{'regions':[{'id':'p','mesh':'plane','bounds':[[0,0,0],[1,1,1]],'grid':[5,5]}]})
        self.c('seam',{'regions':[{'id':'w','meshes':['wall'],'path':[[.1,1,-.2],[.9,1,-.2]],'normal':[0,1],'depth':[0,.4],'offsets_y':[0],'samples':5}]})
        code=self.execute();r=parse((self.out/'rapport.json').read_bytes());self.assertEqual(code,0,r);self.assertEqual({x['status'] for x in r['diagnostics'].values()},{'completed'});self.assertTrue(r['inputs_unchanged']);self.assertFalse(r['visual_qa_passed']);self.assertEqual(parse((self.out/'seam-report.json').read_bytes())['regions'][0]['advisory_misses'],0);self.assertEqual(parse((self.out/'topography-report.json').read_bytes())['regions']['p']['hit_count'],25)
if __name__=='__main__':unittest.main()
