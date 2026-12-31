import copy,json,pathlib,subprocess,tempfile,unittest,os
from types import SimpleNamespace
from unittest.mock import patch
from reserve_wave import *
from snapshot_exclusions import STATIC

def run(repo,*a):return subprocess.check_output(['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',str(repo),*a],stderr=subprocess.DEVNULL).decode().strip()
def raw(x):return json.dumps(x,sort_keys=True,allow_nan=False).encode()
def spec120():
 return {'schema':SPEC,'reason':'synthetic wave','batches':[{'owner':'producer-'+str(i),'partition':{'prefix':'e','first':i*30+1,'last':i*30+30},'keys':[f'e{j:05}'for j in range(i*30+1,i*30+31)]}for i in range(4)]}
class Fixture:
 def __init__(self):
  self.tmp=tempfile.TemporaryDirectory();base=P(self.tmp.name);self.repo=base/'work';self.bare=base/'origin.git';self.repo.mkdir();self.bare.mkdir();run(self.bare,'init','--bare');run(self.repo,'init','-b','main');run(self.repo,'config','user.name','Fixture');run(self.repo,'config','user.email','fixture@example.invalid');run(self.repo,'remote','add','origin',str(self.bare))
  def put(n,b):p=self.repo/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
  self.put=put
  for n in STATIC:put(n,b'synthetic static')
  for n in ('jeu/monde/interieurs_001.json','jeu/monde/interieurs_001_adresses.json'):put(n,raw({'lieux':{}}))
  put(QA_PATH,raw({'validations':{}}));run(self.repo,'add','.');run(self.repo,'commit','-m','geometry');geom=run(self.repo,'rev-parse','HEAD')
  self.spec=spec120();self.spec_sha=sha(raw(self.spec));inv=set(spec_check(self.spec))|{'e00999'};csv=b'synthetic exact inventory';summ={'source_commit':geom,'inventory_sha256':sha(csv)};summary=raw(summ);put(CSV,csv);put(SUMMARY,summary);run(self.repo,'add','.');run(self.repo,'commit','-m','inventory');self.main=run(self.repo,'rev-parse','HEAD');run(self.repo,'push','origin','main');self.inventory=(inv,summ,sha(summary),csv,summary)
  self.writer=WriteGit(self.repo);self.seed={'schema':'aincrad.reservations/1','entries':{'e00999':{'owner':'prior','status':'reserved','pin':None,'history':[{'op':'reserve','owner':'prior','utc_ns':1000,'nonce':'1'*32}]},'e00010':{'owner':'prior','status':'released','pin':None,'history':[{'op':'release','owner':'prior','utc_ns':2000,'nonce':'2'*32}]}}};self.reg=self.writer.make(None,self.seed);assert self.writer.publish(self.reg).returncode==0
  with WaveAudit(self.repo)as g:self.refs=g.heads()[0];self.proposal=plan_wave(g,self.inventory,self.spec,self.spec_sha,self.main,self.reg,self.refs)
 def close(self):self.tmp.cleanup()
 def apply(self,proposal=None,writer=None,confirm=True):
  d=self.proposal if proposal is None else proposal;rr=raw(d)
  with WaveAudit(self.repo)as g:return apply_wave(g,writer or self.writer,self.inventory,self.spec,self.spec_sha,rr,sha(rr),self.main,self.reg,self.refs,confirm)
class T(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.f=Fixture()
 @classmethod
 def tearDownClass(cls):cls.f.close()
 def test_01_spec_constraints(self):
  s=spec120();self.assertEqual(len(spec_check(s)),120)
  for mutate in (lambda s:s['batches'][0]['keys'].pop(),lambda s:s['batches'][0].update(owner='unassigned'),lambda s:s['batches'][1]['partition'].update(first=20),lambda s:s['batches'][0]['keys'].__setitem__(1,'e00001'),lambda s:s['batches'][0]['partition'].update(first=True),lambda s:s['batches'][0]['keys'].__setitem__(0,'e03937')):
   # first mutate is still 29 valid, explicitly use slice below for cardinality case.
   x=spec120();mutate(x)
   if len(x['batches'][0]['keys'])==29:x['batches'][0]['keys']=x['batches'][0]['keys'][:9]
   with self.assertRaises(ValueError):spec_check(x)
  x=spec120();x['batches'][0]['partition'].update(last=3937);x['batches']=x['batches'][:1];x['batches'][0]['keys'][0]='e03937'
  with self.assertRaisesRegex(ValueError,'iconic'):spec_check(x)
 def test_02_dry_exact_no_mutation(self):
  f=self.f;d=f.proposal;self.assertEqual(len(d['events']),120);self.assertEqual(f.writer.read()[0],f.reg);self.assertEqual(d['proposed_registry']['entries']['e00999'],f.seed['entries']['e00999']);self.assertEqual(d['proposed_registry']['entries']['e00010']['history'][:-1],f.seed['entries']['e00010']['history']);self.assertTrue(all(d['proposed_registry']['entries'][k]['status']=='reserved'and d['proposed_registry']['entries'][k]['pin']is None for k in d['events']))
 def test_03_tampering_and_typed_event(self):
  f=self.f
  for change in (lambda d:d['proposed_registry']['entries']['e00999']['history'][0].update(utc_ns=1000.0),lambda d:d['events']['e00001'].update(utc_ns=True),lambda d:d.update(dry_run_only=1),lambda d:d['proposed_registry']['entries']['e00001'].update(owner='foreign')):
   bad=copy.deepcopy(f.proposal);change(bad)
   with self.assertRaises(ValueError):f.apply(bad)
  self.assertEqual(f.writer.read()[0],f.reg)
 def test_04_stale_and_confirm(self):
  f=self.f
  with self.assertRaises(ValueError):f.apply(confirm=False)
  run(f.repo,'push','origin',f.main+':refs/heads/drift')
  try:
   with self.assertRaisesRegex(ValueError,'stale'):f.apply()
  finally:run(f.repo,'push','origin','--delete','drift')
 def test_05_orphan_generic_branch(self):
  f=self.f;f.put('outils/plateau/e00001_blueprint.json',b'{}');run(f.repo,'add','.');run(f.repo,'commit','-m','orphan draft');pin=run(f.repo,'rev-parse','HEAD');run(f.repo,'push','origin',pin+':refs/heads/generic-draft')
  try:
   with WaveAudit(f.repo)as g:
    refs=g.heads()[0]
    with self.assertRaisesRegex(ValueError,'orphan'):plan_wave(g,f.inventory,f.spec,f.spec_sha,f.main,f.reg,refs)
  finally:run(f.repo,'push','origin','--delete','generic-draft')
  self.assertEqual(f.writer.read()[0],f.reg)
 def test_06_inventory_and_output(self):
  f=self.f;bad=(*f.inventory[:3],b'changed',f.inventory[4])
  with WaveAudit(f.repo)as g:
   with self.assertRaisesRegex(ValueError,'inventory differs'):plan_wave(g,bad,f.spec,f.spec_sha,f.main,f.reg,f.refs)
   with self.assertRaises(ValueError):external_output(g,f.repo/'bad.json')
  with patch.dict(os.environ,{'GIT_DIR':'untrusted'}):
   with self.assertRaisesRegex(ValueError,'inherited'):WaveAudit(f.repo)
 def test_07_drift_before_cas(self):
  f=self.f
  class Race:
   def __getattr__(self,k):return getattr(f.writer,k)
   def make(self,p,d):
    c=f.writer.make(p,d);run(f.repo,'push','origin',f.main+':refs/heads/drift-before-cas');return c
   def publish(self,*a):raise AssertionError('must not push after drift')
  try:
   with self.assertRaisesRegex(ValueError,'drift before CAS'):f.apply(writer=Race())
  finally:run(f.repo,'push','origin','--delete','drift-before-cas')
  self.assertEqual(f.writer.read()[0],f.reg)
 def test_08_atomic_success_and_ambiguous_transport(self):
  f=self.f
  class Ambiguous:
   calls=0
   def __getattr__(self,k):return getattr(f.writer,k)
   def publish(self,c):
    self.calls+=1;p=f.writer.publish(c);assert p.returncode==0;return SimpleNamespace(returncode=1)
  w=Ambiguous();r=f.apply(writer=w);self.assertTrue(r['applied_registry_verified']and r['only_registry_ref_changed']and r['transport_recovered']);self.assertEqual(w.calls,1);self.assertEqual(r['count'],120);tip,actual=f.writer.read();self.assertEqual(tip,r['commit']);self.assertEqual(run(f.repo,'rev-parse',tip+'^'),f.reg);self.assertEqual(canonical(actual),canonical(f.proposal['proposed_registry']))
if __name__=='__main__':unittest.main()
