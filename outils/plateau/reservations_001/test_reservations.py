import concurrent.futures, pathlib,tempfile,subprocess,sys,unittest,copy
from reservations import *
def git(*args):return subprocess.check_output(['git',*map(str,args)],stderr=subprocess.DEVNULL).decode().strip()
class Test(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.root=P(self.t.name);self.remote=self.root/'remote.git';git('init','--bare',self.remote)
  self.repos=[]
  for i in range(2):
   r=self.root/f'repo{i}';git('init',r);git('-C',r,'remote','add','origin',self.remote);self.repos.append(Git(r))
  # Explicit test-only bootstrap on isolated bare remote.
  g=self.repos[0];c=g.make(None,{'schema':SCHEMA,'entries':{}});self.assertEqual(g.publish(c).returncode,0)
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
 def test_ambiguous_push_same_tip(self):
  g=self.repos[0];publish=g.publish
  def masked(commit):
   assert publish(commit).returncode==0
   return subprocess.CompletedProcess(args=[],returncode=1,stdout=b'',stderr=b'transport lost after success')
  g.publish=masked; c=transaction(g,'e00133','owner0','reserve');self.assertEqual(g.read()[0],c);self.assertEqual(len(g.read()[1]['entries']['e00133']['history']),1)
 def test_ambiguous_push_descendant(self):
  g,other=self.repos;publish=g.publish
  def masked(commit):
   assert publish(commit).returncode==0
   transaction(other,'e00134','owner1','reserve')
   return subprocess.CompletedProcess(args=[],returncode=1,stdout=b'',stderr=b'transport lost after other writer')
  g.publish=masked;c=transaction(g,'e00133','owner0','reserve');latest,d=g.read();self.assertNotEqual(c,latest);self.assertEqual(set(d['entries']),{'e00133','e00134'});self.assertEqual(len(d['entries']['e00133']['history']),1)
 def test_unassigned_immutable(self):
  g=self.repos[0];transaction(g,'e00133','unassigned','seed',pin='a'*40)
  for op in ('candidate','merge','heartbeat','release'):
   with self.assertRaises(Conflict):transaction(g,'e00133','unassigned',op,pin='b'*40,reason='no')
 def test_generic_exclusion_release(self):
  g=self.repos[0];transaction(g,'e00133','owner0','reserve')
  with self.assertRaises(Conflict):transaction(g,'e00133','owner0','release',reason='tried',known_pins=['e00133'])
 def test_registry_disappears_refuses_recreate(self):
  g=self.repos[0];g.get('push','origin',':'+REF) # isolated synthetic remote only
  with self.assertRaises(Conflict):transaction(g,'e00133','owner0','reserve')
  self.assertIsNone(g.read()[0])
 def test_bootstrap_dry_then_explicit(self):
  g=self.repos[0];initial,_=g.read();g.get('push','origin',initial+':refs/heads/main');g.get('push','origin',':'+REF)
  d={'schema':SCHEMA,'entries':{}};apply(d,'e00133','owner0','reserve');f=self.root/'review.json';f.write_text(json.dumps(d));sha=hashlib.sha256(f.read_bytes()).hexdigest();rs,refs=refs_snapshot(g)
  self.assertTrue(bootstrap(g,f,sha,initial,rs)['dry_run']);self.assertIsNone(g.read()[0])
  with self.assertRaises(Conflict):bootstrap(g,f,sha,initial,rs,True,False)
  with self.assertRaises(Conflict):bootstrap(g,f,sha,'0'*40,rs,True,True)
  x=bootstrap(g,f,sha,initial,rs,True,True);self.assertEqual(g.read()[0],x['commit']);self.assertEqual(g.read()[1],d)
  with self.assertRaises(Conflict):bootstrap(g,f,sha,initial,rs,True,True)
 def test_bootstrap_changed_refs_or_file(self):
  g=self.repos[0];initial,_=g.read();g.get('push','origin',initial+':refs/heads/main');g.get('push','origin',':'+REF);f=self.root/'review.json';f.write_text(json.dumps({'schema':SCHEMA,'entries':{}}));sha=hashlib.sha256(f.read_bytes()).hexdigest();rs,_=refs_snapshot(g)
  g.get('push','origin',initial+':refs/heads/new-branch')
  with self.assertRaises(Conflict):bootstrap(g,f,sha,initial,rs)
  with self.assertRaises(Conflict):bootstrap(g,f,'0'*64,initial,rs)
  self.assertIsNone(g.read()[0])
 def test_exact_ref_protection_model(self):
  # Disposable bare hook models the desired exact-ref behavior, not GitHub settings.
  g=self.repos[0];initial,_=g.read();hook=self.remote/'hooks/pre-receive';hook.write_text('#!/bin/sh\nwhile read old new ref; do\n  if [ "$ref" = "refs/heads/dot/interieurs001-reservations" ]; then\n    if [ "$new" = "0000000000000000000000000000000000000000" ]; then exit 1; fi\n    if [ "$old" != "0000000000000000000000000000000000000000" ] && ! git merge-base --is-ancestor "$old" "$new"; then exit 1; fi\n  fi\ndone\nexit 0\n');hook.chmod(0o755)
  c=transaction(g,'e00133','owner0','reserve');d=transaction(g,'e00134','owner1','reserve');self.assertEqual(g.read()[0],d)
  self.assertNotEqual(g.run('push','origin',':'+REF,check=False).returncode,0)
  self.assertNotEqual(g.run('push','--force','origin',initial+':'+REF,check=False).returncode,0)
  g.get('push','origin',initial+':refs/heads/other');g.get('push','origin',':refs/heads/other');self.assertEqual(g.read()[0],d)
if __name__=='__main__':unittest.main(verbosity=2)
