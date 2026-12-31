import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace
import sys
if (Path(__file__).resolve().parents[1] / 'plateau').is_dir():
    sys.path.insert(0,str(Path(__file__).resolve().parents[1] / 'plateau'))
import lancer_initial_001 as runner


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.key='e00001'; self.commit='a'*40
        self.logs=self.root/self.key/'marche';self.logs.mkdir(parents=True)
        (self.logs/'sortie.log').write_text('Seuil e00001 : ok\nAcc\u00e8s 001 10 contr\u00f4les, 0 \u00e9carts\n',encoding='utf-8')
        (self.logs/'erreurs.log').write_bytes(b'')
        hashes={name:runner.sha(self.logs/name) for name in ('sortie.log','erreurs.log')}
        self.report={'format':runner.FORMAT,'commit':self.commit,'provenance_verifiee':True,'maisons':{self.key:{'statut':'revue_visuelle_requise','controles':999,'phases':[{'cle':self.key,'phase':phase,'statut':'technique_ok','ecarts':0,'controles':10 if phase=='marche' else 99,'preuves':hashes.copy(),'recu':{'code':0,'commit':self.commit,'empreintes_verifiees':True,'preuves':hashes.copy()}} for phase in ('geometrie','marche','jour','soir')]}}}
    def check(self):
        p=self.root/'rapport.json'; p.write_text(json.dumps(self.report),encoding='utf-8'); return runner.prior_count(self.root,self.key,runner.sha(p))
    def test_only_walk(self): self.assertEqual(self.check(),(10,self.commit))
    def test_wrong_report_sha(self):
        self.check()
        with self.assertRaisesRegex(ValueError,'SHA mismatch'): runner.prior_count(self.root,self.key,'f'*64)
    def test_missing_phase(self):
        self.report['maisons'][self.key]['phases'].pop()
        with self.assertRaisesRegex(ValueError,'four distinct'): self.check()
    def test_duplicate_phase(self):
        self.report['maisons'][self.key]['phases'][0]['phase']='marche'
        with self.assertRaisesRegex(ValueError,'four distinct'): self.check()
    def test_wrong_commit(self):
        self.report['maisons'][self.key]['phases'][1]['recu']['commit']='b'*40
        with self.assertRaisesRegex(ValueError,'receipt invalid'): self.check()
    def test_wrong_log(self):
        (self.logs/'sortie.log').write_text('forged',encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'log hash mismatch'): self.check()
    def test_wrong_count_even_with_matching_hashes(self):
        self.report['maisons'][self.key]['phases'][1]['controles']=999
        with self.assertRaisesRegex(ValueError,'raw walk'): self.check()
    def test_false_provenance(self):
        self.report['provenance_verifiee']=False
        with self.assertRaisesRegex(ValueError,'provenance invalid'): self.check()
    def test_wrong_scope(self):
        with self.assertRaisesRegex(ValueError,'selected address'): runner.spec_check([{'cle':'e00002','commits':[self.commit]}],self.key)
    def test_short_pin(self):
        with self.assertRaisesRegex(ValueError,'full candidate'): runner.spec_check([{'cle':self.key,'commits':['1234567']}],self.key)
    def test_remaps(self):
        self.assertEqual(runner.expected_remaps({'artefacts':{'jeu/art/interieurs_001/e00001.glb':{},'jeu/monde/x.json':{}}}),['jeu/art/interieurs_001/e00001.glb.import'])
        with self.assertRaisesRegex(ValueError,'GLB bank'): runner.expected_remaps({'artefacts':{}})
    def test_retry_existing(self):
        with patch.object(runner,'git',side_effect=['refs/heads/dot/interieurs001-qa-pub-e00001','']):
            self.assertEqual(runner.choose_branch(self.root,self.key,'initial-retry'),'dot/interieurs001-qa-pub-e00001-initial-retry')
        with patch.object(runner,'git',side_effect=['branch','retry']):
            with self.assertRaisesRegex(ValueError,'already exists'): runner.choose_branch(self.root,self.key,'initial-retry')
    def test_isolation(self):
        with self.assertRaises(ValueError): runner.isolation(self.root/'qa',[self.root])


class ImportEolTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.root=Path(temp.name).resolve(); self.repo=self.root/'repo'; self.repo.mkdir()
        self.backup=self.root/'qa-backup'; self.a='jeu/art/interieurs_001/e00001.glb.import';self.b='jeu/art/interieurs_001/l0001.glb.import';self.new='jeu/art/interieurs_001/e00002.glb.import'
        self.raw=b'[remap]\nuid="uid://abc"\n'
        runner.git(self.repo,'init','-q');runner.git(self.repo,'config','user.name','Synthetic');runner.git(self.repo,'config','user.email','synthetic@example.invalid');runner.git(self.repo,'config','core.autocrlf','false')
        (self.repo/'.gitattributes').write_bytes(b'*.glb.import text eol=lf\n')
        for n in (self.a,self.b):
            q=self.repo/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(self.raw)
        runner.git(self.repo,'add','--','.');runner.git(self.repo,'commit','-qm','fixture');self.head=runner.git(self.repo,'rev-parse','HEAD');(self.repo/self.new).write_bytes(self.raw)
    def fake_status(self,*extra):
        # Git normally normalizes away CRLF; force the observed post-import
        # porcelain anomaly while retaining real index/blob/hash/restore checks.
        first=sorted(['?? '+self.new,*extra]);last=['?? '+self.new]
        return patch.object(runner,'import_status',side_effect=[first,first,first,last])
    def eol(self,n): (self.repo/n).write_bytes(self.raw.replace(b'\n',b'\r\n'))
    def run_reconcile(self): return runner.reconcile_import_remaps(self.repo,self.head,[self.new],self.backup)
    def test_normal_no_backup(self):
        self.assertEqual(self.run_reconcile(),[]); self.assertFalse(self.backup.exists())
    def test_two_eol_only_restore_backups(self):
        self.eol(self.a);self.eol(self.b)
        with self.fake_status(' M '+self.a,' M '+self.b): result=self.run_reconcile()
        self.assertEqual(len(result),2); self.assertEqual((self.repo/self.a).read_bytes(),self.raw);self.assertEqual((self.repo/self.b).read_bytes(),self.raw)
        self.assertEqual((self.backup/self.a).read_bytes(),self.raw.replace(b'\n',b'\r\n'));self.assertEqual((self.backup/self.b).read_bytes(),self.raw.replace(b'\n',b'\r\n'));self.assertEqual(runner.read(self.backup/'manifest.json')['head'],self.head)
        self.assertEqual(runner.import_status(self.repo),['?? '+self.new]); self.assertEqual(runner.git(self.repo,'rev-parse','HEAD'),self.head)
    def test_raw_equal_blob_checkout_expects_crlf(self):
        # Reproduce the actual import anomaly: clean index expects CRLF, but
        # Godot rewrites exact LF blob bytes. Git may report this as modified.
        runner.git(self.repo,'config','core.autocrlf','true')
        (self.repo/'.gitattributes').write_bytes(b'*.glb.import text eol=crlf\n')
        runner.git(self.repo,'add','--','.gitattributes');runner.git(self.repo,'commit','-qm','crlf policy')
        self.head=runner.git(self.repo,'rev-parse','HEAD')
        (self.repo/self.a).write_bytes(self.raw)
        with self.fake_status(' M '+self.a): result=self.run_reconcile()
        self.assertEqual(len(result),1)
        self.assertEqual((self.backup/self.a).read_bytes(),self.raw)
        self.assertEqual(result[0]['raw_sha256'],result[0]['head_sha256'])
        # Git may skip rewriting a canonically identical file. The required
        # postcondition is clean status and exact normalized blob, not raw EOL.
        self.assertIn((self.repo/self.a).read_bytes(),(self.raw,self.raw.replace(b'\n',b'\r\n')))
        self.assertEqual(runner.git(self.repo,'hash-object','--path='+self.a,str(self.repo/self.a)),runner.git(self.repo,'rev-parse',self.head+':'+self.a))
        self.assertEqual(runner.import_status(self.repo),['?? '+self.new])
    def test_uid_change_blocks_all(self):
        self.eol(self.a);(self.repo/self.b).write_bytes(self.raw.replace(b'abc',b'new'))
        with self.fake_status(' M '+self.a,' M '+self.b):
            with self.assertRaisesRegex(ValueError,'beyond CRLF'): self.run_reconcile()
        self.assertFalse(self.backup.exists());self.assertNotEqual((self.repo/self.a).read_bytes(),self.raw)
    def test_non_remap_blocks_all(self):
        self.eol(self.a)
        with self.fake_status(' M '+self.a,' M .gitattributes'):
            with self.assertRaisesRegex(ValueError,'unexpected import changes'):self.run_reconcile()
        self.assertFalse(self.backup.exists())
    def test_staged_change_blocks(self):
        self.eol(self.a)
        with self.fake_status('M  '+self.a):
            with self.assertRaisesRegex(ValueError,'unexpected import changes'): self.run_reconcile()
        self.assertFalse(self.backup.exists())
    def test_extra_untracked_blocks(self):
        self.eol(self.a)
        with self.fake_status(' M '+self.a,'?? other.txt'):
            with self.assertRaisesRegex(ValueError,'unexpected import changes'):self.run_reconcile()
        self.assertFalse(self.backup.exists())
    def test_missing_expected_blocks(self):
        self.eol(self.a)
        with patch.object(runner,'import_status',return_value=[' M '+self.a]):
            with self.assertRaisesRegex(ValueError,'unexpected import changes'):self.run_reconcile()
        self.assertFalse(self.backup.exists())
    def test_wrong_blob_hash_blocks(self):
        self.eol(self.a);real=runner.git
        def git(repo,*args): return '0'*40 if args[0]=='hash-object' else real(repo,*args)
        with self.fake_status(' M '+self.a),patch.object(runner,'git',side_effect=git):
            with self.assertRaisesRegex(ValueError,'normalized Git hash differs'):self.run_reconcile()
        self.assertFalse(self.backup.exists())
    def test_dirty_after_backup_blocks_restore(self):
        self.eol(self.a); first=sorted([' M '+self.a,'?? '+self.new]);last=sorted(first+['?? unexpected'])
        with patch.object(runner,'import_status',side_effect=[first,first,last]):
            with self.assertRaisesRegex(ValueError,'changed after EOL backup'):self.run_reconcile()
        self.assertTrue((self.backup/self.a).exists());self.assertNotEqual((self.repo/self.a).read_bytes(),self.raw)
    def test_existing_backup_blocks(self):
        self.backup.mkdir()
        with self.assertRaisesRegex(ValueError,'existing import EOL backup'):self.run_reconcile()

if __name__=='__main__': unittest.main()
