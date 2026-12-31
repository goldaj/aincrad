import copy,json,struct,unittest
from split_glb import split,pack,unpack,accessor,sha,SCHEMA
NAME='SerieLens_0'
REQUEST={'schema':SCHEMA,'scope':'local-decoration','mesh_name':NAME,'layer':6}
PLAN={'series':{NAME:[[1,2,3,.65]]},'verre_local':[REQUEST]}
def fixture(layer=6.,mixed=False,layer_override=None):
    binary=bytearray();views=[];accessors=[]
    def push(fmt,kind,c,rows):
        binary.extend(b'\0'*(-len(binary)%4));offset=len(binary);raw=b''.join(struct.pack('<'+fmt,*r) for r in rows);binary.extend(raw);v=len(views);views.append({'buffer':0,'byteOffset':offset,'byteLength':len(raw)});a=len(accessors);accessors.append({'bufferView':v,'componentType':c,'count':len(rows),'type':kind});return a
    coords=[(-1.,-1.,0.),(-1.,1.,0.),(0.,1.,0.),(0.,-1.,0.),(0.,-1.,0.),(0.,1.,0.),(1.,1.,0.),(1.,-1.,0.)]
    pos=push('3f','VEC3',5126,coords);normal=push('3f','VEC3',5126,[(0.,0.,1.)]*8);tangent=push('4f','VEC4',5126,[(1.,0.,0.,1.)]*8);color=push('4f','VEC4',5126,[(.2+i*.05,.5,.75,1.) for i in range(8)]);uv0=push('2f','VEC2',5126,[(i/7.,i%2) for i in range(8)]);codes=[2. if i<4 or mixed and i==7 else layer for i in range(8)]
    if layer_override is not None:codes=layer_override
    uv2=push('2f','VEC2',5126,[(c,i%2)for i,c in enumerate(codes)]);ix=push('H','SCALAR',5123,[(i,)for i in [0,1,2,4,5,6,0,2,3,4,6,7]])
    p={'attributes':{'POSITION':pos,'NORMAL':normal,'TANGENT':tangent,'COLOR_0':color,'TEXCOORD_0':uv0,'TEXCOORD_1':uv2},'indices':ix,'material':0,'mode':4}
    doc={'asset':{'version':'2.0'},'scene':0,'scenes':[{'nodes':[0,1]}],'nodes':[{'name':NAME,'mesh':0,'translation':[1,2,3]},{'name':'SerieCroisee_0','mesh':1}],'meshes':[{'name':NAME,'primitives':[p]},{'name':'SerieCroisee_0','primitives':[copy.deepcopy(p)]}],'materials':[{'name':'Original','pbrMetallicRoughness':{'baseColorFactor':[.2,.3,.4,1.]}}],'accessors':accessors,'bufferViews':views,'buffers':[{'byteLength':len(binary)}]}
    return pack(doc,bytes(binary))
class Partition(unittest.TestCase):
    def test_legacy_identical(self):
        x=fixture();p={'series':{NAME:[[1,2,3,.65]]}};b,r=split(x,p);self.assertEqual(x,b);self.assertTrue(r['preserved_exact_bytes'])
    def test_exact(self):
        x=fixture();p=copy.deepcopy(PLAN);d0,b0=unpack(x);y,r=split(x,p);d1,b1=unpack(y);self.assertEqual(p,PLAN);self.assertEqual(b1[:len(b0)],b0)
        for k in ('nodes','scenes','materials'): self.assertEqual(d0[k],d1[k])
        for k in ('accessors','bufferViews'):self.assertEqual(d0[k],d1[k][:len(d0[k])])
        self.assertEqual(d0['meshes'][1],d1['meshes'][1]);old=d0['meshes'][0]['primitives'][0];new=d1['meshes'][0]['primitives'];self.assertEqual(len(new),2)
        for q in new:self.assertEqual(q['attributes'],old['attributes']);self.assertEqual(q['material'],old['material'])
        self.assertEqual([v[0]for v in accessor(d1,b1,new[0]['indices'],'index')],[0,1,2,0,2,3]);self.assertEqual([v[0]for v in accessor(d1,b1,new[1]['indices'],'index')],[4,5,6,4,6,7]);self.assertEqual(r['targets'][NAME]['source_primitives'][0]['assignment'],[0,1,0,1]);self.assertEqual(r['output_sha256'],sha(y))
    def test_noninteger_boundary(self):
        for value in (5.999999,6.000001,5.9992661476,6.5,float('nan'),float('inf')):
            with self.subTest(value=value),self.assertRaises(ValueError):split(fixture(value),PLAN)
    def test_mixed(self):
        with self.assertRaisesRegex(ValueError,'mixed'):split(fixture(6.,True),PLAN)
    def test_missing_layer(self):
        with self.assertRaisesRegex(ValueError,'not present'):split(fixture(7.),PLAN)
    def test_window(self):
        p={'series':{'SerieCroisee_0':[[0,0,0,0]]},'verre_local':[dict(REQUEST,mesh_name='SerieCroisee_0')]}
        with self.assertRaisesRegex(ValueError,'architectural'):split(fixture(),p)
    def test_malformed_contract(self):
        for rule in (dict(REQUEST,layer=6.),dict(REQUEST,layer=True),dict(REQUEST,mesh_name='Unknown'),dict(REQUEST,scope='global')):
            with self.subTest(rule=rule),self.assertRaises(ValueError):split(fixture(),{'series':PLAN['series'],'verre_local':[rule]})
    def test_duplicate(self):
        with self.assertRaises(ValueError):split(fixture(),dict(PLAN,verre_local=[REQUEST,REQUEST]))
    def test_morph_and_skin(self):
        for field in ('skin','targets'):
            d,b=unpack(fixture())
            if field=='skin':d['nodes'][0]['skin']=0
            else:d['meshes'][0]['primitives'][0]['targets']=[{'POSITION':0}]
            with self.assertRaises(ValueError):split(pack(d,b),PLAN)
    def test_bad_indices(self):
        d,b=unpack(fixture());p=d['meshes'][0]['primitives'][0];a=d['accessors'][p['indices']];v=d['bufferViews'][a['bufferView']];z=bytearray(b);struct.pack_into('<H',z,v['byteOffset'],65535)
        with self.assertRaisesRegex(ValueError,'invalid index range'):split(pack(d,bytes(z)),PLAN)
    def test_multiple_codes(self):
        # Whole triangle code need not be glass; two homogeneous classes are kept.
        d,b=unpack(fixture(layer_override=[42]*4+[6]*4));y,r=split(pack(d,b),PLAN);self.assertEqual(r['targets'][NAME]['source_primitives'][0]['layer_codes'],[6,42])
if __name__=='__main__':unittest.main()
