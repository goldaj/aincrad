from pathlib import Path
import unittest,os,subprocess
from unittest.mock import patch
from test_verify_stock_archives import T
from materialize_stock_address import materialize,safe_win
from verify_stock_archives import parse
class Materialize(T):
 def test_materialize(self):
  d=self.p.parent/'selected';x=materialize(self.x,self.r,{self.h:self.p},'e00001',d);self.assertEqual(len(x['artifacts']),5);self.assertFalse(x['candidate_registered'])
  for n,b in self.files.items():self.assertEqual((d/n).read_bytes(),b)
  with self.assertRaisesRegex(ValueError,'fresh destination'):materialize(self.x,self.r,{self.h:self.p},'e00001',d)
 def test_logette_materialize(self):
  a,r,h=self.logette();d=self.p.parent/'selected-logette';x=materialize(a,r,{h:self.p},'l0000',d);self.assertEqual(len(x['artifacts']),5);self.assertTrue((d/'jeu/monde/interieurs_001_additions/l0000.json').is_file());self.assertEqual(parse((d/'jeu/monde/interieurs_001_additions/l0000.json').read_bytes())['id'],300000)
 def test_rue_materialize(self):
  for key,i in [('r0000',200000),('r1809',201809)]:
   a,r,h=self.logette(key,i);d=self.p.parent/('selected-'+key);x=materialize(a,r,{h:self.p},key,d);self.assertEqual(len(x['artifacts']),5);self.assertEqual(parse((d/f'jeu/monde/interieurs_001_additions/{key}.json').read_bytes())['id'],i)
 def test_wrong_directory(self):
  d=self.p.parent/'checkout';d.mkdir();(d/'.git').mkdir()
  with self.assertRaisesRegex(ValueError,'inside Git'):materialize(self.x,self.r,{self.h:self.p},'e00001',d/'selected')
  self.assertFalse((d/'selected').exists())
 def test_ancestor_race_before_create(self):
  d=self.p.parent/'selected'
  real=__import__('materialize_stock_address').verify
  def change(*a,**k):
   result=real(*a,**k);d.mkdir();return result
  with patch('materialize_stock_address.verify',side_effect=change):
   with self.assertRaisesRegex(ValueError,'fresh destination'):materialize(self.x,self.r,{self.h:self.p},'e00001',d)
  self.assertFalse(any(d.iterdir()))
 def test_symlink_ancestor(self):
  real=self.p.parent/'real';real.mkdir();alias=self.p.parent/'alias'
  try:alias.symlink_to(real,target_is_directory=True)
  except OSError:
   if os.name!='nt':self.skipTest('platform symlink not available')
   command="New-Item -ItemType Junction -Path '%s' -Target '%s' | Out-Null"%(str(alias).replace("'","''"),str(real).replace("'","''"))
   result=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',command],capture_output=True)
   if result.returncode:self.skipTest('platform symlink/junction not available')
  with self.assertRaisesRegex(ValueError,'symlink/reparse'):materialize(self.x,self.r,{self.h:self.p},'e00001',alias/'selected')
  self.assertFalse((real/'selected').exists())
 def test_devices(self):
  for n in ('CON.txt','a/LPT1','a/hello?','a/x.'):
   self.assertFalse(safe_win(n))
if __name__=='__main__':unittest.main()
