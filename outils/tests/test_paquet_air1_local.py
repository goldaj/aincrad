import gzip,json,pathlib,shutil,struct,sys,tempfile,unittest,os
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'plateau'))
import paquet_air1_local as p
P=pathlib.Path
def fixture(cle,synthetic=False):
 raw=p.canonical({'fixture':cle,'not_real_geometry':True,'records':list(range(200))})
 key=p.sha(raw);z=gzip.compress(raw,9,mtime=0);header={'format':'aincrad.recette-air/1','entries':{key:{'offset':0,'bytes':len(z),'raw_bytes':len(raw),'sha256':p.sha(z)}},'aliases':{'fixture':key},'payload_bytes':len(z),'sample':'SENTINEL_NOT_HOUSE' if synthetic else 'UNIT_TEST','plan_fields':{'format':'aincrad.synthetic-sentinel/1' if synthetic else 'aincrad.interieur/1','id':900001 if synthetic else 100000+int(cle[1:]),'synthetic':synthetic}}
 hb=p.canonical(header);b=b'AIR1'+struct.pack('<I',len(hb))+hb+z;return b
class Offline(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=P(self.tmp.name);self.src=self.root/'src';self.src.mkdir();entries={}
  for cle,s in [('e00001',False),('sentinel_0001',True)]:
   b=fixture(cle,s);(self.src/f'{cle}.air').write_bytes(b);e={'file':cle+'.air','sha256':p.sha(b)}
   if s:e['synthetic']=True
   else:e.update(id=100001,plan_sha256='1'*64,glb_sha256='2'*64)
   entries[cle]=e
  self.m=self.src/'manifest.json';self.m.write_bytes(p.canonical({'format':'aincrad.air1_offline_fixture/1','entries':entries}));self.arc=self.root/'test.ad01';self.info=p.pack(self.m,self.arc,True);self.cat=p.Catalog(self.arc,self.info['index_sha256']);self.cache=self.root/'cache'
 def tearDown(self):self.tmp.cleanup()
 def test_native_key(self):
  self.assertEqual(p.name_kind('r0000'),'native');self.assertEqual(p.name_kind('l0000'),'native')
  with self.assertRaises(ValueError):p.name_kind('e00000')
 def test_read_only_chunk(self):
  before=self.cat.bytes_read;b=self.cat.extract('e00001');self.assertEqual(b,(self.src/'e00001.air').read_bytes());self.assertEqual(self.cat.bytes_read-before,self.cat.entries['e00001']['chunk_bytes'])
 def test_cache_no_overwrite(self):
  r=self.cat.restore('e00001',self.cache);self.assertEqual(r['status'],'installed');self.assertEqual(self.cat.restore('e00001',self.cache)['archive_bytes_read'],0)
  f=self.cache/'e00001.air';f.write_bytes(b'wrong')
  with self.assertRaisesRegex(ValueError,'divergent'):self.cat.restore('e00001',self.cache)
  self.assertEqual(f.read_bytes(),b'wrong')
 def test_synthetic_guard(self):
  with self.assertRaisesRegex(ValueError,'synthetic'):self.cat.restore('sentinel_0001',self.cache)
  self.cat.restore('sentinel_0001',self.cache,True)
  with self.assertRaisesRegex(ValueError,'sentinel'):self.cat.native_manifest(['sentinel_0001'],self.cache,self.cache/'active.json')
 def test_malformed_index_with_matching_external_hash(self):
  b=self.arc.read_bytes();n=struct.unpack_from('<I',b,4)[0];m=p.jload(b[8:8+n]);m['entries']['e00001']['offset']=123;h=p.canonical(m);bad=self.root/'bad.ad01';bad.write_bytes(b'AD01'+struct.pack('<I',len(h))+h+b[8+n:])
  with self.assertRaisesRegex(ValueError,'bounds'):p.Catalog(bad,p.sha(h))
 def test_chunk_corrupt(self):
  b=bytearray(self.arc.read_bytes());e=self.cat.entries['e00001'];b[self.cat.offset+e['offset']+10]^=1;bad=self.root/'bad.ad01';bad.write_bytes(b);cat=p.Catalog(bad,self.info['index_sha256'])
  with self.assertRaisesRegex(ValueError,'chunk hash'):cat.extract('e00001')
  self.assertEqual(cat.extract('sentinel_0001',True),(self.src/'sentinel_0001.air').read_bytes())
 def test_portable_outer_xz(self):
  arc=self.root/'outer.ad01';info=p.pack(self.m,arc,True,'outer-xz');c=p.Catalog(arc,info['index_sha256']);self.assertEqual(c.extract('e00001'),(self.src/'e00001.air').read_bytes());self.assertEqual(c.extract('sentinel_0001',True),(self.src/'sentinel_0001.air').read_bytes())
 def test_gzip_wrapper_os_is_exact(self):
  raw=b'{"unit": true}'*10;z=gzip.compress(raw,9,mtime=0);different=255 if z[9]!=255 else 3;expected=z[:9]+bytes([different])+z[10:];entry={'bytes':len(expected),'sha256':p.sha(expected)};self.assertEqual(p.exact_gzip(raw,entry),expected)
 def test_no_overwrite_package(self):
  old=self.arc.read_bytes()
  with self.assertRaisesRegex(ValueError,'already exists'):p.pack(self.m,self.arc,True)
  self.assertEqual(self.arc.read_bytes(),old)
if __name__=='__main__':unittest.main()
