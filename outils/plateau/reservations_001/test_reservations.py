import concurrent.futures, pathlib,tempfile,subprocess,sys,unittest,copy
from reservations import *
def git(*args):return subprocess.check_output(['git',*map(str,args)],stderr=subprocess.DEVNULL).decode().strip()
class Test(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.root=P(self.t.name);self.remote=self.root/'remote.git';git('init','--bare',self.remote)
  self.repos=[]
  for i in range(2):
   r=self.root/f'repo{i}';git('init',r);git('-C',r,'remote','add','origin',self.remote);self.repos.append(Git(r))
 def tearDown(self): self.t.cleanup()
 def race(self,keys):
  from threading import Barrier
  b=Barrier(2)
  def contender(i):
   g=self.repos[i];parent,d=g.read();apply(d,keys[i],f'owner{i}','reserve');c=g.make(parent,d);b.wait();r=g.publish(c)
   if r.returncode==0:return 'won'
   try:transaction(g,keys[i],f'owner{i}','reserve');return 'retried'
   except Conflict:return 'conflict'
  with concurrent.futures.ThreadPoolExecutor(2) as pool:return list(pool.map(contender,range(2)))
 def test_same_address(self):
  self.assertEqual(sorted(self.race(['e00133','e00133'])),['conflict','won']);_,d=self.repos[0].read();self.assertEqual(len(d['entries']),1)
 def test_disjoint_addresses(self):
  self.assertEqual(sorted(self.race(['e00133','e00134'])),['retried','won']);_,d=self.repos[0].read();self.assertEqual(len(d['entries']),2)
 def test_owner_and_expiry(self):
  g=self.repos[0];transaction(g,'e00133','owner0','reserve');
  with self.assertRaises(Conflict):transaction(g,'e00133','owner1','release',reason='tried')
  with self.assertRaises(Conflict):transaction(g,'e00133','owner1','reserve')
  transaction(g,'e00133','owner0','heartbeat');transaction(g,'e00133','owner0','release',reason='explicitly abandoned');transaction(g,'e00133','owner1','reserve');_,d=g.read();self.assertEqual(len(d['entries']['e00133']['history']),4)
 def test_known_candidate_no_release(self):
  g=self.repos[0];transaction(g,'e00133','owner0','seed',pin='a'*40)
  with self.assertRaises(Conflict):transaction(g,'e00133','owner1','reserve')
  with self.assertRaises(Conflict):transaction(g,'e00133','owner0','release',reason='unsafe')
 def test_branch_detection(self):
  g=self.repos[0];transaction(g,'e00134','owner0','reserve');parent,d=g.read();g.get('push','origin',parent+':refs/heads/dot/interieurs001-architecture-e00133')
  with self.assertRaises(Conflict):transaction(g,'e00133','owner1','reserve')
 def test_inventory(self):
  with self.assertRaises(Conflict):transaction(self.repos[0],'e00001','owner0','reserve',inventory={'e00002'})
if __name__=='__main__':unittest.main(verbosity=2)
