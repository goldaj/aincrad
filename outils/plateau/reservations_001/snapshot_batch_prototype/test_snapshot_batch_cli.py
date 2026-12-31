import json,pathlib,tempfile,unittest
from unittest.mock import patch
from snapshot_exclusions import Git,snapshot,write_out
from snapshot_batch import BatchTreeGit
from snapshot_batch_cli import run,rename_noreplace
from test_snapshot_batch import Fixture
class Test(unittest.TestCase):
 def setUp(self):self.f=Fixture();self.t=tempfile.TemporaryDirectory();self.p=pathlib.Path(self.t.name)
 def tearDown(self):self.t.cleanup();self.f.close()
 def test_exact_published_bytes(self):
  i,b,r=snapshot(Git(self.f.repo),self.f.inventory,self.f.summary);write_out(self.p/'original',i,b,r)
  with BatchTreeGit(self.f.repo) as g:result=run(g,self.f.inventory,self.f.summary,self.p/'batch')
  self.assertEqual(result['mode'],'explicit-batch-opt-in')
  for f in (self.p/'original').iterdir():self.assertEqual(f.read_bytes(),(self.p/'batch'/f.name).read_bytes())
 def test_third_head_drift_no_output(self):
  class Drift(BatchTreeGit):
   def __init__(self,repo):super().__init__(repo);self.calls=0
   def heads(self):
    d,r=super().heads();self.calls+=1
    return (d,r) if self.calls<3 else ('0'*64,r)
  with Drift(self.f.repo) as g:
   with self.assertRaisesRegex(ValueError,'during staging'):run(g,self.f.inventory,self.f.summary,self.p/'batch')
  self.assertEqual(list(self.p.iterdir()),[])
 def test_existing_destination_untouched(self):
  p=self.p/'batch';p.mkdir();(p/'sentinel').write_text('keep')
  with BatchTreeGit(self.f.repo) as g:
   with self.assertRaisesRegex(ValueError,'already exists'):run(g,self.f.inventory,self.f.summary,p)
  self.assertEqual((p/'sentinel').read_text(),'keep')
 def test_raced_empty_destination_not_overwritten(self):
  p=self.p/'batch'
  def race(source,target):
   target.mkdir();rename_noreplace(source,target)
  with patch('snapshot_batch_cli.rename_noreplace',side_effect=race):
   with BatchTreeGit(self.f.repo) as g:
    with self.assertRaises(FileExistsError):run(g,self.f.inventory,self.f.summary,p)
  self.assertTrue(p.is_dir());self.assertEqual(list(p.iterdir()),[]);self.assertEqual(list(self.p.iterdir()),[p])
 def test_initial_ref_drift_no_output(self):
  class Drift(BatchTreeGit):
   def __init__(self,repo):super().__init__(repo);self.calls=0
   def heads(self):
    d,r=super().heads();self.calls+=1
    return (d,r) if self.calls==1 else ('0'*64,r)
  with Drift(self.f.repo) as g:
   with self.assertRaisesRegex(ValueError,'during snapshot'):run(g,self.f.inventory,self.f.summary,self.p/'batch')
  self.assertEqual(list(self.p.iterdir()),[])
if __name__=='__main__':unittest.main()
