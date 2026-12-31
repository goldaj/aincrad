"""Synthetic local bare-free Git fixtures for safe local publication. Never real proof."""
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import unittest,tempfile,sys,json,subprocess,csv,hashlib,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import publier_maison_001 as pub

FAKE_FINALIZER='''import argparse,json,os
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--repo');p.add_argument('--cle');p.add_argument('--fiche');p.add_argument('--mode');p.add_argument('--appliquer',action='store_true');a,_=p.parse_known_args();r=Path(a.repo);record={'plan_sha256':'a'*64,'checks':{'fixture':True}}
if a.appliquer:
 q=r/'jeu/monde/interieurs_001_validation.json';d=json.loads(q.read_text());d['validations'][a.cle.upper()]=record;q.write_text(json.dumps(d));
 if os.environ.get('FIXTURE_PARTIAL'):raise SystemExit(2)
 for n in ('docs/plateau/essais.md','docs/plateau/passages.md','docs/journal/README.md',a.fiche):
  q=r/n;q.write_text(q.read_text()+'fixture validation\\n')
 if os.environ.get('FIXTURE_EXTRA'):(r/'unrelated.txt').write_text('unexpected')
print(json.dumps({'record':record,'anchor':'fixture','count_after':2,'dry_run':not a.appliquer,'mode_controle':a.mode}))
'''
FAKE_INVENTORY='''import argparse,json,csv,hashlib,subprocess,os
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--repo');p.add_argument('--sortie');p.add_argument('--ref');a=p.parse_args();r=Path(a.repo);o=Path(a.sortie);o.mkdir();base=r/'docs/cartes/001-v2/donnees/interieurs_ordinaires.csv';q=r/'jeu/monde/interieurs_001_validation.json';sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
with base.open(newline='') as f:rows=list(csv.DictReader(f));row=next(x for x in rows if x['origin']=='E00002');row.update(status='qa_valide',qa_status='qa_valide',existing_key='e00002',existing_entrance_id='100002',entry_source='fragment:e00002.json',plan_sha256='a'*64)
if os.environ.get('FIXTURE_BAD_INVENTORY'):rows[0]['status']='a_faire'
with (o/'candidates_001.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
s={}
for name in ['jeu/monde/interieurs_001_validation.json','jeu/monde/interieurs_001_additions/e00002.json']:
 raw=subprocess.check_output(['git','-C',str(r),'show',a.ref+':'+name]);s[name]={'sha256_git':hashlib.sha256(raw).hexdigest(),'sha256_worktree':sha(r/name),'tracked_at_ref':True}
summary={'source_commit':a.ref,'qa_registry_sha256':sha(q),'baseline_origins_sha256':'baseline','scope_candidates':2,'completed_ordinary':2,'by_status':{'qa_valide':2},'awaiting_qa':0,'candidates':0,'inventory_sha256':sha(o/'candidates_001.csv'),'source_sha256':s};(o/'summary_001.json').write_text(json.dumps(summary));print(json.dumps(summary))
'''
class Tests(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);r=Path(self.t.name);self.repo=r/'repo';self.repo.mkdir();subprocess.run(['git','init','-b','main',str(self.repo)],check=True,capture_output=True);pub.git(self.repo,'config','user.name','fixture');pub.git(self.repo,'config','user.email','fixture@example.invalid');pub.git(self.repo,'config','core.autocrlf','false')
  self.fiche='docs/atelier/e00002.md'
  def make(n,s):p=self.repo/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s,encoding='utf-8');return p
  make(pub.DOCS[0],json.dumps({'validations':{'E00001':{'fixture':True}}}));
  for n in (*pub.DOCS[1:],self.fiche,'unrelated.txt'):make(n,'fixture existing\n')
  make('outils/plateau/finaliser_maison_001.py',FAKE_FINALIZER);make('outils/plateau/inventaire_001.py',FAKE_INVENTORY);make('jeu/monde/interieurs_001_additions/e00002.json','{}')
  c=make(pub.INV[0],'origin,status,qa_status,existing_key,existing_entrance_id,entry_source,plan_sha256\nE00001,qa_valide,qa_valide,e00001,100001,fragment:e00001.json,old\nE00002,a_faire,a_faire,,,,\n');make(pub.INV[1],json.dumps({'scope_candidates':2,'completed_ordinary':1,'baseline_origins_sha256':'baseline','inventory_sha256':pub.sha(c)}));pub.git(self.repo,'add','--all');pub.git(self.repo,'commit','-m','synthetic base');base=pub.head(self.repo);pub.git(self.repo,'update-ref','refs/remotes/origin/main',base);pub.git(self.repo,'checkout','-b','dot/interieurs001-qa-pub-e00002');make('candidate.txt','fixture');pub.git(self.repo,'add','candidate.txt');pub.git(self.repo,'commit','-m','fixture QA head');self.qahead=pub.head(self.repo)
  qa=r/'qa';qa.mkdir();(qa/'plan.json').write_text(json.dumps({'cles':['e00002'],'commit':self.qahead,'repo':str(self.repo)}));(qa/'rapport.json').write_text('fixture report');reg=r/'reg';reg.mkdir();(reg/'sortie.log').write_text('fixture');(reg/'erreurs.log').write_text('');review=r/'review.md';review.write_text('fixture');resume=r/'resume.md';resume.write_text('fixture');self.a=SimpleNamespace(repo=self.repo,qa=qa,regression=reg,state=r/'state',cle='e00002',regression_cle='e00001',expected_head=self.qahead,base_main=base,fiche=self.fiche,review=review,review_sha=pub.sha(review),resume=resume,mode='rejeu',regression_n=10,regression_proof_sha=None,appliquer=False)
 def apply(self):self.a.appliquer=True;return pub.orchestrate(self.a)
 def test_dry_apply_idempotent(self):
  self.assertEqual(pub.orchestrate(self.a)['phase'],'dry_ok');self.assertEqual(pub.head(self.repo),self.qahead);p=self.apply();self.assertEqual(p['inventory_result']['completed'],2);self.assertFalse(p['push']);self.assertEqual(pub.git(self.repo,'rev-parse',p['inventory_commit']+'^'),p['docs_commit']);self.assertEqual(p,self.apply())
 def test_partial_apply_preserved(self):
  with patch.dict(os.environ,{'FIXTURE_PARTIAL':'1'}):self.assertRaises(ValueError,self.apply)
  self.assertEqual(pub.head(self.repo),self.qahead);self.assertIn(pub.DOCS[0],pub.status(self.repo));self.assertRaises(ValueError,self.apply);self.assertIn(pub.DOCS[0],pub.status(self.repo))
 def test_unknown_edit_refused(self):
  with patch.dict(os.environ,{'FIXTURE_EXTRA':'1'}):self.assertRaises(ValueError,self.apply)
  self.assertEqual(pub.head(self.repo),self.qahead);self.assertIn('unrelated.txt',pub.status(self.repo))
 def test_commit_checkpoint_resume(self):
  store=pub.store
  def crash(p,d):
   if d.get('phase')=='docs_committed':raise RuntimeError('synthetic interruption after commit')
   store(p,d)
  with patch.object(pub,'store',side_effect=crash):self.assertRaises(RuntimeError,self.apply)
  self.assertNotEqual(pub.head(self.repo),self.qahead);self.assertFalse(pub.status(self.repo));p=self.apply();self.assertEqual(p['inventory_result']['completed'],2)
 def test_bad_inventory_refused(self):
  with patch.dict(os.environ,{'FIXTURE_BAD_INVENTORY':'1'}):self.assertRaises(ValueError,self.apply)
  self.assertEqual(pub.read(self.a.state/'etat.json')['phase'],'docs_committed');self.assertFalse(pub.status(self.repo));self.assertEqual(self.apply()['inventory_result']['completed'],2)
 def test_wrong_head_or_missing_regression_proof(self):
  self.a.expected_head='f'*40;self.assertRaises(ValueError,self.apply);self.a.expected_head=self.qahead;self.a.mode='initial';self.assertRaises(ValueError,self.apply)
 def test_initial_proof_pinned(self):
  self.a.mode='initial';d=self.a.regression
  (d/'recu-regression.json').write_text('fixture receipt');(d/'plan-regression.json').write_text('fixture plan');d.with_name(d.name+'-plan-regression.json').write_text('fixture plan')
  self.a.regression_proof_sha=pub.sha(d/'recu-regression.json');self.assertEqual(pub.orchestrate(self.a)['phase'],'dry_ok')
  (d/'plan-regression.json').write_text('changed plan');self.assertRaises(ValueError,self.apply);self.assertEqual(pub.head(self.repo),self.qahead)
 def test_retry_branch_exact(self):
  self.a.mode='initial';d=self.a.regression
  (d/'recu-regression.json').write_text('fixture receipt');(d/'plan-regression.json').write_text('fixture plan');d.with_name(d.name+'-plan-regression.json').write_text('fixture plan');self.a.regression_proof_sha=pub.sha(d/'recu-regression.json')
  for bad in ['dot/interieurs001-qa-pub-e00003-initial-v2','dot/interieurs001-qa-pub-e00002-other-v2','dot/interieurs001-qa-pub-e00002-initial-v2/sub']:
   pub.git(self.repo,'branch','-m',bad);self.assertRaises(ValueError,pub.spec_for,self.a)
  pub.git(self.repo,'branch','-m','dot/interieurs001-qa-pub-e00002-initial-v2');self.assertEqual(pub.orchestrate(self.a)['phase'],'dry_ok')
  self.a.mode='rejeu';self.assertRaises(ValueError,pub.spec_for,self.a)
if __name__=='__main__':unittest.main()
