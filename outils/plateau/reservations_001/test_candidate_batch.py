import copy, json, os, struct, tempfile, subprocess, unittest
from types import SimpleNamespace
from unittest.mock import patch
from candidate_batch import *
from snapshot_exclusions import STATIC

def run(repo,*a):
 return subprocess.check_output(['git','-c','gc.auto=0','-c','maintenance.auto=false','-C',str(repo),*a],stderr=subprocess.DEVNULL).decode().strip()
def raw(x):return json.dumps(x,sort_keys=True,allow_nan=False).encode()
class Fixture:
 def __init__(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=P(self.tmp.name);self.repo=self.root/'repo';self.bare=self.root/'origin.git';self.repo.mkdir();self.bare.mkdir();run(self.bare,'init','--bare');run(self.repo,'init','-b','main');run(self.repo,'config','user.name','Fixture');run(self.repo,'config','user.email','fixture@example.invalid');run(self.repo,'remote','add','origin',str(self.bare))
  for n in STATIC:self.put(n,b'synthetic static')
  for n in ('jeu/monde/interieurs_001.json','jeu/monde/interieurs_001_adresses.json'):self.put(n,raw({'lieux':{}}))
  self.put(QA_PATH,raw({'validations':{}}));self.put(TOOLKIT,raw({'revision':'1'*40}));self.put(TRONC,b'# common\n');geom=self.commit('geometry')
  inv={'e00001','e00002','e00003'};csv=b'synthetic exact inventory';summ={'source_commit':geom,'inventory_sha256':sha(csv)};summary=raw(summ);self.put(CSV,csv);self.put(SUMMARY,summary);self.main=self.commit('inventory');run(self.repo,'push','origin','main');self.inventory=(inv,summ,sha(summary),csv,summary)
  self.owner='fixture-owner';self.writer=WriteGit(self.repo);self.seed={'schema':'aincrad.reservations/1','entries':{k:{'owner':self.owner if k!='e00003'else 'other','status':'reserved','pin':None,'history':[{'op':'reserve','owner':self.owner if k!='e00003'else 'other','utc_ns':1000+i,'nonce':f'{i+1:032x}'}]}for i,k in enumerate(sorted(inv))}};self.reg=self.writer.make(None,self.seed);assert self.writer.publish(self.reg).returncode==0
  self.path='outils/plateau/batch_shared/'+self.owner+'/module_v1.py';self.put(self.path,b'# common module\n');s=self.commit('module');c=[]
  for key in ('e00001','e00002'):
   plan={'format':'aincrad.interieur/1','id':100000+int(key[1:]),'nom':'Fixture','rue':'Rue','seuil':[1.,2.],'dehors':[0.,1.],'recul':1.,'centre':[0.,850.,0.],'ambiance':'boutique','axe':[],'annexes':[],'pieces':[[0,0,1,1]],'stations':[['A',0,0]],'lumieres':[],'murs':[],'piliers':[],'volees':[],'vues':{'entree':[0,0,0]},'parcours':[[0,-1]]}
   self.put(f'jeu/monde/interieurs_001_additions/{key}.json',raw(plan));self.put(f'jeu/art/interieurs_001/{key}.glb',struct.pack('<4sIIII',b'glTF',2,24,4,0x4e4f534a)+b'{}  ');self.put(f'outils/plateau/interieur_{key}.py',b'# fixture\n');self.put(f'sources/plateau/Maison{key.upper()}.blend',b'fixture');self.put(f'docs/atelier/001/{key}.md',b'# fixture\n');c.append({'cle':key,'commits':[self.commit(key)]})
  self.tip=c[-1]['commits'][0];self.source='refs/heads/dot/interieurs001-batch-'+self.owner+'-test';run(self.repo,'push','origin',self.tip+':'+self.source)
  self.inp={'schema':INPUT,'owner':self.owner,'base_main':self.main,'source_ref':self.source,'tip':self.tip,'toolkit_pin':'1'*40,'shared_commits':[s],'shared_paths':[TRONC,self.path],'candidates':c}
  self.manifest=build_manifest(self.repo,self.inp,sha(raw(self.inp)));self.msha=sha(raw(self.manifest))
  with WaveAudit(self.repo)as g:self.refs=g.heads()[0];self.proposal=plan_candidate(g,self.inventory,self.manifest,self.msha,self.main,self.reg,self.refs)
 def put(self,n,b):p=self.repo/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 def commit(self,msg):run(self.repo,'add','.');run(self.repo,'commit','-m',msg);return run(self.repo,'rev-parse','HEAD')
 def close(self):self.tmp.cleanup()
 def apply(self,d=None,confirm=True,writer=None):
  r=raw(self.proposal if d is None else d)
  with WaveAudit(self.repo)as g:return apply_candidate(g,writer or self.writer,self.inventory,self.manifest,self.msha,r,sha(r),self.main,self.reg,self.refs,confirm)
class T(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.f=Fixture()
 @classmethod
 def tearDownClass(cls):cls.f.close()
 def test_01_exact(self):
  f=self.f;self.assertEqual(len(f.manifest['candidates']),2);self.assertEqual(len(f.manifest['shared_artifacts']),2);self.assertFalse(f.manifest['native_qa']);self.assertEqual(f.writer.read()[0],f.reg);self.assertEqual(f.proposal['proposed_registry']['entries']['e00003'],f.seed['entries']['e00003']);self.assertTrue(all(f.proposal['proposed_registry']['entries'][k]['pin']==f.tip for k in ('e00001','e00002')))
 def test_02_source_guard(self):
  f=self.f
  for mutate in (lambda x:x.update(source_ref='refs/heads/main'),lambda x:x['shared_paths'].remove(TRONC),lambda x:x['shared_paths'].remove(f.path),lambda x:x.update(toolkit_pin='2'*40),lambda x:x['candidates'][0].update(commits=x['candidates'][1]['commits']),lambda x:x['candidates'].pop(0)):
   x=copy.deepcopy(f.inp);mutate(x)
   with self.assertRaises((ValueError,TypeError)):build_manifest(f.repo,x,sha(raw(x)))
 def test_03_typed_tamper(self):
  f=self.f
  for mut in (lambda d:d.update(dry_run_only=1),lambda d:d['events']['e00001'].update(utc_ns=True),lambda d:d['proposed_registry']['entries']['e00003']['history'][0].update(utc_ns=1002.0),lambda d:d['proposed_registry']['entries']['e00001'].update(pin=f.main)):
   bad=copy.deepcopy(f.proposal);mut(bad)
   with self.assertRaises(ValueError):f.apply(bad)
  with self.assertRaises(ValueError):f.apply(confirm=False)
  self.assertEqual(f.writer.read()[0],f.reg)
 def test_04_competing_ref(self):
  f=self.f;run(f.repo,'push','origin',f.tip+':refs/heads/competing')
  try:
   with self.assertRaises(ValueError):f.apply()
   with WaveAudit(f.repo)as g:
    with self.assertRaisesRegex(ValueError,'competing'):plan_candidate(g,f.inventory,f.manifest,f.msha,f.main,f.reg,g.heads()[0])
  finally:run(f.repo,'push','origin','--delete','competing')
 def test_05_wrong_owner(self):
  f=self.f;m=copy.deepcopy(f.manifest);m['input']['owner']='foreign';m['input']['source_ref']='refs/heads/dot/interieurs001-batch-foreign-test';run(f.repo,'push','origin','--delete',f.source);run(f.repo,'push','origin',f.tip+':'+m['input']['source_ref'])
  try:
   with WaveAudit(f.repo)as g:
    with self.assertRaisesRegex(ValueError,'not exact active reserved producer'):plan_candidate(g,f.inventory,m,sha(raw(m)),f.main,f.reg,g.heads()[0])
  finally:run(f.repo,'push','origin','--delete',m['input']['source_ref']);run(f.repo,'push','origin',f.tip+':'+f.source)
 def test_06_ambiguous_success(self):
  f=self.f
  class W:
   calls=0
   def __getattr__(self,k):return getattr(f.writer,k)
   def publish(self,c):self.calls+=1;assert f.writer.publish(c).returncode==0;return SimpleNamespace(returncode=1)
  w=W();r=f.apply(writer=w);self.assertEqual(w.calls,1);self.assertTrue(r['only_registry_ref_changed']and r['transport_recovered']);self.assertEqual(r['count'],2);self.assertEqual(canonical(f.writer.read()[1]),canonical(f.proposal['proposed_registry']))
if __name__=='__main__':unittest.main()
