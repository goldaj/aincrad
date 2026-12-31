import pathlib,tempfile,unittest,sys,hashlib
from cache_air1_natif import *
class Cache(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();r=P(self.tmp.name);self.root=r/'cache';self.src=r/'source.scn';self.src.write_bytes(b'12345678')
  self.record={'key':'e00003','source_sha256':'a'*64,'plan_sha256':'b'*64,'cache_sha256':sha(self.src.read_bytes()),'cache_bytes':8,'errors':[],'lots':30,'engine':'4.8'}
  self.args=(self.root,self.src,self.record,'c'*64,'engine-build','linux-x86_64')
 def tearDown(self):self.tmp.cleanup()
 def test_install_hit(self):
  q=install(*self.args,100);self.assertEqual(q['status'],'installed');self.assertEqual(install(*self.args,100)['status'],'hit');self.assertEqual(usage(self.root),8)
 def test_budget(self):
  q=install(*self.args,7);self.assertEqual(q['status'],'budget_refused');self.assertEqual(usage(self.root),0)
 def test_corruption(self):
  q=install(*self.args,100);P(q['file']).write_bytes(b'evil')
  with self.assertRaises(ValueError):install(*self.args,100)
  self.assertEqual(P(q['file']).read_bytes(),b'evil')
 def test_partial(self):
  self.root.mkdir();x=identity(self.record,'c'*64,'engine-build','linux-x86_64');f=self.root/(key_for(x)+'.scn');f.write_bytes(self.src.read_bytes());q=install(*self.args,8);self.assertEqual(q['status'],'hit');self.assertEqual(q['metadata_status'],'installed')
 def test_version(self):
  q=install(*self.args,100);x=identity(self.record,'c'*64,'different-engine','linux-x86_64');self.assertIsNone(lookup(self.root,x))
 def test_source_error(self):
  self.record['errors']=['bad']
  with self.assertRaises(ValueError):install(*self.args,100)
if __name__=='__main__':unittest.main()
