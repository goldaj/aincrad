import json,pathlib,tempfile,unittest,zipfile,zlib
from test_snapshot_batch import Fixture,run
from forensic_snapshot import capture,replay,restore
class Test(unittest.TestCase):
 def setUp(self):
  self.f=Fixture(4,4);self.tmp=tempfile.TemporaryDirectory();self.p=pathlib.Path(self.tmp.name);self.bundle=self.p/'witness.zip'
  self.m=capture(self.f.repo,'origin',self.f.inventory,self.f.summary,self.bundle)
 def tearDown(self):self.tmp.cleanup();self.f.close()
 def edit(self,op):
  with zipfile.ZipFile(self.bundle)as z:d={n:z.read(n)for n in z.namelist()}
  op(d);q=self.p/'altered.zip'
  with zipfile.ZipFile(q,'w')as z:
   for k,v in d.items():z.writestr(k,v)
  return q
 def test_exact_parity_incomplete(self):
  r=replay(self.bundle,self.p/'bare');self.assertEqual(r['result_sha256'],self.m['result_sha256']);self.assertEqual(r['head_count'],22)
  # Candidate JSON blob deliberately absent: only its tree entry is read by snapshot policy.
  oid=run(self.f.repo,'rev-parse',self.f.base+':jeu/monde/interieurs_001_additions/e00001.json');self.assertFalse((self.p/'bare/objects'/oid[:2]/oid[2:]).exists())
 def test_content_corruption(self):
  def op(d):
   n=next(n for n in d if n.startswith('objects/'));d[n]=zlib.compress(b'blob 1\0x')
  with self.assertRaisesRegex(ValueError,'SHA mismatch'):restore(self.edit(op),self.p/'bare')
  self.assertFalse((self.p/'bare').exists())
 def test_missing_object_count(self):
  def op(d):del d[next(n for n in d if n.startswith('objects/'))]
  with self.assertRaisesRegex(ValueError,'count mismatch'):restore(self.edit(op),self.p/'bare')
 def test_unsafe_path(self):
  def op(d):n=next(n for n in d if n.startswith('objects/'));d['../escape']=d.pop(n)
  with self.assertRaisesRegex(ValueError,'unsafe'):restore(self.edit(op),self.p/'bare')
 def test_ref_change(self):
  def op(d):m=json.loads(d['manifest.json']);m['heads']['refs/heads/main']='0'*40;d['manifest.json']=json.dumps(m).encode()
  with self.assertRaisesRegex(ValueError,'heads evidence mismatch'):restore(self.edit(op),self.p/'bare')
 def test_tampered_result(self):
  def op(d):m=json.loads(d['manifest.json']);m['result_sha256']='0'*64;d['manifest.json']=json.dumps(m).encode()
  with self.assertRaisesRegex(ValueError,'parity mismatch'):replay(self.edit(op),self.p/'bare')
 def test_frozen_ref_drift_after_capture(self):
  self.f.write('different.txt',b'x');self.f.commit('changed after witness');r=replay(self.bundle,self.p/'bare');self.assertEqual(r['result_sha256'],self.m['result_sha256']);self.assertTrue(r['not_live'])
if __name__=='__main__':unittest.main()
