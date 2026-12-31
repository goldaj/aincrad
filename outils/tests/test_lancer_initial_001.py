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

if __name__=='__main__': unittest.main()
