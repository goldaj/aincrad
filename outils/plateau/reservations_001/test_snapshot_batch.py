"""Local synthetic fixtures, no real repo/registry/remote operations."""
import hashlib,json,pathlib,stat,subprocess,tempfile,time,threading,unittest,zlib
from unittest.mock import patch
from snapshot_exclusions import Git,REF,REG,FRAG,STATIC,snapshot
from snapshot_batch import BatchTreeGit,ObjectReader
P=pathlib.Path
def run(repo,*a,data=None):
 return subprocess.run(["git","-c","gc.auto=0","-c","maintenance.auto=false","-C",str(repo),*a],input=data,capture_output=True,check=True).stdout.decode().strip()
class Fixture:
 def __init__(self,groups=3,per_group=3):
  self.tmp=tempfile.TemporaryDirectory();self.repo=P(self.tmp.name);run(self.repo,"init","-b","main");run(self.repo,"config","user.name","Fixture");run(self.repo,"config","user.email","fixture@example.invalid");run(self.repo,"remote","add","origin",str(self.repo))
  self.inventory={f"e{i:05}"for i in range(1,groups+3)}
  for path in STATIC:self.write(path,b"static fixture\n")
  self.write("jeu/monde/interieurs_001.json",b'{"lieux":{}}');self.write("jeu/monde/interieurs_001_adresses.json",b'{"lieux":{}}')
  self.write(FRAG+"/e00001.json",b'{"id":100001}');self.write(FRAG+"/ignored.txt",b"x")
  self.write(FRAG+"/nested/e99999.json",b"ignored nested")
  self.base=self.commit("base");self.summary={"source_commit":self.base,"inventory_sha256":"synthetic"}
  lines=[]
  for group in range(groups):
   key=f"e{group+2:05}";self.write(FRAG+"/"+key+".json",b"fixture")
   run(self.repo,"add",".");tree=run(self.repo,"write-tree")
   for i in range(per_group):
    c=run(self.repo,"commit-tree",tree,"-p",self.base,"-m",f"candidate {group}/{i}")
    lines.append(f"create refs/heads/dot/interieurs001-fixture-{group}-{i} {c}\n")
    # duplicate ref same commit tests exact dedup in snapshot.
    if i==0:lines.append(f"create refs/heads/dot/interieurs001-duplicate-{group} {c}\n")
   (self.repo/(FRAG+"/"+key+".json")).unlink()
  # reset working/index only within disposable fixture, no real data.
  run(self.repo,"reset","--hard",self.base)
  registry={"schema":"aincrad.reservations/1","entries":{"e00002":{"status":"known_candidate","owner":"unassigned","pin":"0"*40,"history":[{"op":"seed"}]}}}
  self.write(REG,json.dumps(registry).encode());self.reg=self.commit("registry fixture");run(self.repo,"update-ref",REF,self.reg);run(self.repo,"reset","--hard",self.base)
  run(self.repo,"update-ref","--stdin",data="".join(lines).encode())
 def write(self,path,b):
  p=self.repo/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 def commit(self,msg):
  run(self.repo,"add",".");run(self.repo,"commit","-m",msg);return run(self.repo,"rev-parse","HEAD")
 def close(self):self.tmp.cleanup()
class Tests(unittest.TestCase):
 def setUp(self):self.f=Fixture()
 def tearDown(self):self.f.close()
 def test_full_snapshot_parity(self):
  a=snapshot(Git(self.f.repo),self.f.inventory,self.f.summary)
  with BatchTreeGit(self.f.repo)as g:b=snapshot(g,self.f.inventory,self.f.summary);stats=g.stats()
  self.assertEqual(a,b);self.assertGreater(stats["batch_cache_hits"],0)
 def test_immutable_objects(self):
  with BatchTreeGit(self.f.repo)as g:
   a=g.fragments(self.f.base);a.add("e99999");b=g.fragments(self.f.base)
   self.assertNotIn("e99999",b);self.assertEqual(b,{"e00001"})
 def test_missing_object(self):
  with BatchTreeGit(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"missing/exact object"):g.fragments("0"*40)
 def test_static_change_rejected(self):
  self.f.write(STATIC[0],b"changed");self.f.commit("bad")
  for factory in (Git,BatchTreeGit):
   g=factory(self.f.repo)
   try:
    with self.assertRaisesRegex(ValueError,"baseline geometry source changed"):snapshot(g,self.f.inventory,self.f.summary)
   finally:
    if isinstance(g,BatchTreeGit):g.close()
 def test_ref_drift_rejected(self):
  class Drift(BatchTreeGit):
   def __init__(self,repo):super().__init__(repo);self.calls=0
   def heads(self):
    d,r=super().heads();self.calls+=1
    return (d,r) if self.calls==1 else ("0"*64,r|{"refs/heads/drift":"0"*40})
  with Drift(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"refs advanced"):snapshot(g,self.f.inventory,self.f.summary)
 def test_missing_fragment_root(self):
  for f in (self.f.repo/FRAG).glob("*"):
   if f.is_file():f.unlink()
  (self.f.repo/FRAG/"nested/e99999.json").unlink();self.f.commit("no fragment subtree")
  a=Git(self.f.repo).fragments(run(self.f.repo,"rev-parse","HEAD"))
  with BatchTreeGit(self.f.repo)as g:b=g.fragments(run(self.f.repo,"rev-parse","HEAD"))
  self.assertEqual(a,b);self.assertEqual(a,set())
 def test_non_tree_root_fail_closed(self):
  q=self.f.repo/FRAG
  for f in q.rglob("*"):
   if f.is_file():f.unlink()
  (q/"nested").rmdir();q.rmdir();q.write_bytes(b"not tree")
  self.f.commit("wrong path mode")
  with BatchTreeGit(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"non-tree fragment root"):g.fragments(run(self.f.repo,"rev-parse","HEAD"))
 def test_symlink_key_blocked(self):
  try:(self.f.repo/FRAG/"e00009.json").symlink_to("elsewhere")
  except OSError:self.skipTest("symlink fixture unsupported on this host")
  self.f.commit("symlink named candidate")
  pin=run(self.f.repo,"rev-parse","HEAD")
  a=Git(self.f.repo).fragments(pin)
  with BatchTreeGit(self.f.repo)as g:b=g.fragments(pin)
  self.assertEqual(a,b);self.assertIn("e00009",b)
 def test_object_wrong_expected_type(self):
  with BatchTreeGit(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"missing/exact object type"):g.reader.get(self.f.base,"tree")
 def test_cache_portable_exact(self):
  with BatchTreeGit(self.f.repo)as g:
   tree=g.reader.root_tree(self.f.base);x=g.reader.tree(tree)
   self.assertIsInstance(x,tuple);self.assertEqual(g.reader.tree(tree),x)

class Adversarial(unittest.TestCase):
 def setUp(self):self.f=Fixture(groups=3,per_group=3)
 def tearDown(self):self.f.close()
 def test_all_ref_names_and_duplicate_evidence(self):
  self.f.write(FRAG+"/e00005.json",b"unrelated generic branch fixture")
  c=self.f.commit("candidate in non-dot branch");run(self.f.repo,"update-ref","refs/heads/other-producer",c);run(self.f.repo,"update-ref","refs/heads/another-producer",c);run(self.f.repo,"reset","--hard",self.f.base)
  with BatchTreeGit(self.f.repo)as g:a=snapshot(g,self.f.inventory,self.f.summary)
  b=snapshot(Git(self.f.repo),self.f.inventory,self.f.summary)
  self.assertEqual(a,b);self.assertIn("e00005",a[1]);refs=a[2]["candidate_ref_evidence"]["e00005"]
  self.assertEqual(sorted(x[0]for x in refs),["refs/heads/another-producer","refs/heads/other-producer"])
 def test_corrupt_content_verified(self):
  p=self.f.repo
  oid=run(p,"rev-parse",self.f.base+":"+FRAG+"/e00001.json")
  loose=p/".git/objects"/oid[:2]/oid[2:]
  self.assertTrue(loose.is_file())
  # SHA chosen for original; replace bytes only inside disposable fixture.
  loose.chmod(0o644);loose.write_bytes(zlib.compress(b"blob 7\0corrupt"))
  with BatchTreeGit(p)as g:
   with self.assertRaises((ValueError,OSError)):g.file(self.f.base,FRAG+"/e00001.json")
   self.assertTrue(g.reader.closed)
   with self.assertRaisesRegex(ValueError,"closed"):g.reader.get(self.f.base,"commit")
 def test_missing_nested_tree_aborts(self):
  p=self.f.repo;oid=run(p,"rev-parse",self.f.base+":"+FRAG+"/nested")
  self.assertRegex(oid,r"^[0-9a-f]{40}$")
  object_store=(p/".git/objects").resolve();loose=object_store/oid[:2]/oid[2:]
  self.assertTrue(loose.is_file() and not loose.is_symlink() and loose.resolve().is_relative_to(object_store))
  # Git may mark loose objects read-only on Windows. Only this disposable
  # exact fixture blob is made writable before deliberately removing it.
  loose.chmod(loose.stat().st_mode | stat.S_IWUSR);loose.unlink()
  with BatchTreeGit(p)as g:
   with self.assertRaises(ValueError):snapshot(g,self.f.inventory,self.f.summary)
 def test_immutable_cache_no_external_return(self):
  with BatchTreeGit(self.f.repo)as g:
   oid=g.reader.root_tree(self.f.base);a=g.reader.tree(oid);b=dict(a);b.clear()
   self.assertEqual(g.reader.tree(oid),a)
 def test_registry_ref_missing(self):
  run(self.f.repo,"update-ref","-d",REF)
  with BatchTreeGit(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"registry absent"):snapshot(g,self.f.inventory,self.f.summary)
 def test_missing_commit_in_ref_snapshot(self):
  class Missing(BatchTreeGit):
   def heads(self):
    d,r=super().heads();return d,r|{"refs/heads/missing-object":"0"*40}
  with Missing(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"missing exact commits"):snapshot(g,self.f.inventory,self.f.summary)
 def test_parent_ref_changed_only(self):
  base=self.f.base
  class RegistryDrift(BatchTreeGit):
   def __init__(self,repo):super().__init__(repo);self.calls=0
   def heads(self):
    d,r=super().heads();self.calls+=1
    return (d,r) if self.calls==1 else ("0"*64,r|{REF:base})
  with RegistryDrift(self.f.repo)as g:
   with self.assertRaisesRegex(ValueError,"refs advanced"):snapshot(g,self.f.inventory,self.f.summary)

 def test_cache_bounds_preserve_parity(self):
  with patch("snapshot_batch.MAX_CACHE_OBJECTS",2),patch("snapshot_batch.MAX_PARSED_ENTRIES",1):
   with BatchTreeGit(self.f.repo)as g:a=snapshot(g,self.f.inventory,self.f.summary);stats=g.stats()
  self.assertEqual(a,snapshot(Git(self.f.repo),self.f.inventory,self.f.summary))
  self.assertLessEqual(stats["batch_parsed_entries"],1)
 def test_replace_ref_refused_for_original_parity(self):
  self.f.write(FRAG+"/e00005.json",b"replacement candidate")
  replacement=self.f.commit("replacement")
  run(self.f.repo,"replace",self.f.base,replacement)
  self.assertIn("e00005",Git(self.f.repo).fragments(self.f.base))
  with self.assertRaisesRegex(ValueError,"replacement refs unsupported"):BatchTreeGit(self.f.repo)

 def test_batch_deadline(self):
  r=ObjectReader(self.f.repo,max_seconds=.02)
  try:
   time.sleep(.08)
   with self.assertRaisesRegex(ValueError,"deadline exceeded"):r.get(self.f.base,"commit")
  finally:r.close()
class RepositoryGuards(unittest.TestCase):
 def setUp(self):self.f=Fixture(groups=1,per_group=1)
 def tearDown(self):self.f.close()
 def test_partial_config_refused_before_cat_file(self):
  run(self.f.repo,"config","remote.origin.promisor","true")
  with self.assertRaisesRegex(ValueError,"partial/promisor"):BatchTreeGit(self.f.repo)
 def test_partial_filter_even_without_promisor_refused(self):
  run(self.f.repo,"config","remote.origin.partialclonefilter","blob:none")
  with self.assertRaisesRegex(ValueError,"partial/promisor"):BatchTreeGit(self.f.repo)
 def test_promisor_pack_refused(self):
  p=self.f.repo/".git/objects/pack/test.promisor";p.touch()
  with self.assertRaisesRegex(ValueError,"promisor pack"):BatchTreeGit(self.f.repo)
 def test_alternates_refused(self):
  p=self.f.repo/".git/objects/info/alternates";p.write_text("/unknown/store\n")
  with self.assertRaisesRegex(ValueError,"alternate object store"):BatchTreeGit(self.f.repo)
 def test_unicode_digits_default_quote_parity(self):
  self.f.write(FRAG+"/e１２３４５.json",b"out-of-scope fixture")
  pin=self.f.commit("unicode decimal name")
  self.assertEqual(Git(self.f.repo).fragments(pin),{"e00001"})
  with BatchTreeGit(self.f.repo) as g:self.assertEqual(g.fragments(pin),{"e00001"})
  run(self.f.repo,"config","core.quotePath","false")
  self.assertIn("e１２３４５",Git(self.f.repo).fragments(pin))
  with self.assertRaisesRegex(ValueError,"quotePath=false"):BatchTreeGit(self.f.repo)
 def test_sha256_refused(self):
  with tempfile.TemporaryDirectory() as d:
   r=subprocess.run(["git","init","--object-format=sha256",d],capture_output=True)
   if r.returncode:self.skipTest("Git does not support SHA256 fixture")
   with self.assertRaisesRegex(ValueError,"SHA1 repositories only"):BatchTreeGit(d)
 def test_custom_replace_ref_base_refused(self):
  with patch.dict("os.environ",{"GIT_REPLACE_REF_BASE":"refs/custom-replace/"}):
   with self.assertRaisesRegex(ValueError,"custom replacement ref namespace"):BatchTreeGit(self.f.repo)
 def test_external_object_env_refused(self):
  with patch.dict("os.environ",{"GIT_ALTERNATE_OBJECT_DIRECTORIES":"/unknown/store"}):
   with self.assertRaisesRegex(ValueError,"external object stores"):BatchTreeGit(self.f.repo)
if __name__=="__main__":unittest.main()
