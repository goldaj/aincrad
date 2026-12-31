from pathlib import Path
import unittest,tempfile,sys,json,subprocess
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
import regression_native_001 as reg
class Test(unittest.TestCase):
 def setUp(self):
  self.t=tempfile.TemporaryDirectory();self.addCleanup(self.t.cleanup);r=Path(self.t.name);self.repo=r/'repo';self.repo.mkdir();self.qa=r/'qa';self.qa.mkdir();self.out=r/'reg';self.godot=r/'engine';self.godot.write_text('fictional binary');(self.repo/'jeu/monde').mkdir(parents=True)
  reg.write(self.repo/'jeu/monde/interieurs_001_validation.json',{'validations':{'E00001':{}}})
  self.pin={'commit':'a'*40,'arbre_jeu':'b'*64,'godot_sha256':reg.sha(self.godot),'empreintes':{'f':'d'*64},'outil_regression_sha256':'c'*64}
  reg.write(self.qa/'plan.json',{'cles':['e00002'],'repo':str(self.repo),'commit':self.pin['commit'],'godot_sha256':self.pin['godot_sha256'],'godot':str(self.godot)})
  self.p=patch.object(reg,'source_pin',side_effect=lambda *a:dict(self.pin));self.p.start();self.addCleanup(self.p.stop)
 def launcher(self,*a,**b):
  # Only synthetic test fixtures, no real execution or real proof.
  self.assertTrue(self.out.with_name(self.out.name+'-plan-regression.json').exists());self.out.mkdir()
  (self.out/'sortie.log').write_text('Seuil e00001 - 10 contr\u00f4les cumul\u00e9s, 0 \u00e9carts, 1.0 m \u00e0 pied\nAcc\u00e8s 001    10 contr\u00f4les, 0 \u00e9carts\n',encoding='utf-8');(self.out/'erreurs.log').write_bytes(b'')
  return subprocess.CompletedProcess(args=[],returncode=0,stdout=b'fixture',stderr=b'')
 def build(self):
  with patch.object(reg.subprocess,'run',side_effect=self.launcher):reg.run(self.repo,self.qa,self.out,'e00001',10)
  return reg.sha(self.out/'recu-regression.json')
 def check(self,h):return reg.verify(self.repo,self.qa,self.out,'e00001',10,h)
 def test_valid(self):self.assertEqual(self.check(self.build())['code'],0)
 def test_faked_log(self):
  h=self.build();p=self.out/'sortie.log';p.write_bytes(p.read_bytes()+b'\nchanged');self.assertRaises(ValueError,self.check,h)
 def test_wrong_head(self):
  h=self.build();self.pin['commit']='f'*40;self.assertRaises(ValueError,self.check,h)
 def test_changed_import(self):
  h=self.build();self.pin['empreintes']={'f':'9'*64};self.assertRaises(ValueError,self.check,h)
 def test_missing_prospective_plan(self):
  h=self.build();self.out.with_name(self.out.name+'-plan-regression.json').unlink();self.assertRaises(FileNotFoundError,self.check,h)
 def test_existing_logs_no_retroactive(self):
  self.out.mkdir();self.assertRaises(ValueError,reg.run,self.repo,self.qa,self.out,'e00001',10)
 def test_wrong_counter(self):
  h=self.build();self.assertRaises(ValueError,reg.verify,self.repo,self.qa,self.out,'e00001',11,h)
 def test_wrong_source_during_process(self):
  def changed(*a,**b):
   p=self.launcher(*a,**b);self.pin['commit']='f'*40;return p
  with patch.object(reg.subprocess,'run',side_effect=changed):self.assertRaises(ValueError,reg.run,self.repo,self.qa,self.out,'e00001',10)
  self.assertFalse((self.out/'recu-regression.json').exists())
 def test_missing_sha(self):self.build();self.assertRaises(ValueError,self.check,None)
 def test_false_native_count_with_new_hash(self):
  self.build();p=self.out/'sortie.log';p.write_text('Seuil e00001 x\nAcc\u00e8s 001 10 contr\u00f4les, 2 \u00e9carts\n',encoding='utf-8');d=reg.read(self.out/'recu-regression.json');d['journaux']['sortie.log']=reg.sha(p);(self.out/'recu-regression.json').write_text(json.dumps(d),encoding='utf-8');h=reg.sha(self.out/'recu-regression.json');self.assertRaises(ValueError,self.check,h)
if __name__=='__main__':unittest.main()
