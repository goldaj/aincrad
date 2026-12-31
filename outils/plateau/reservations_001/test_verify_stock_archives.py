from pathlib import Path
import tempfile,unittest,zipfile,copy,struct
from verify_stock_archives import *
class T(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)/'stock.zip';key='e00001';self.files={f'jeu/art/interieurs_001/{key}.glb':struct.pack('<4sIIII',b'glTF',2,24,4,0x4e4f534a)+b'{}  ',f'jeu/monde/interieurs_001_additions/{key}.json':b'{}',f'outils/plateau/interieur_{key}.py':b'# test',f'docs/atelier/001/{key}.md':b'# fixture',f'sources/plateau/Maison{key.upper()}.blend':b'blend'}
  with zipfile.ZipFile(self.p,'w')as z:
   for n,b in self.files.items():z.writestr('candidate/'+n,b)
  h=sha(self.p.read_bytes());self.x={'schema':S,'owner':'fixture-owner','reservation_pin':'1'*40,'reservation_sha256':'2'*64,'toolkit_pin':'3'*40,'shared_sources':{'outils/plateau/interieurs_001_batch_tronc.py':'4'*64},'archives':{h:{'bytes':self.p.stat().st_size,'members':{'candidate/'+n:{'sha256':sha(b),'bytes':len(b)}for n,b in self.files.items()}}},'records':{key:{n:{'archive_sha256':h,'member':'candidate/'+n,'sha256':sha(b),'bytes':len(b)}for n,b in self.files.items()}}};self.r={'schema':'aincrad.reservations/1','entries':{key:{'owner':'fixture-owner','status':'reserved','pin':None}}};self.h=h
 def test_good(self):
  y=verify(self.x,self.r,{self.h:self.p});self.assertEqual(len(y['members']),5);self.assertFalse(y['candidate_registered'])
 def test_tamper(self):
  a=copy.deepcopy(self.x);v=next(iter(a['records']['e00001'].values()));v['sha256']='f'*64;a['archives'][self.h]['members'][v['member']]['sha256']='f'*64
  with self.assertRaisesRegex(ValueError,'SHA mismatch'):verify(a,self.r,{self.h:self.p})
 def test_wrong_owner(self):
  self.r['entries']['e00001']['owner']='foreign'
  with self.assertRaisesRegex(ValueError,'reserved owner'):verify(self.x,self.r,{self.h:self.p})
 def test_path(self):
  a=copy.deepcopy(self.x);v=next(iter(a['records']['e00001'].values()));v['member']='../'+v['member']
  with self.assertRaisesRegex(ValueError,'member path'):verify(a,self.r,{self.h:self.p})
 def test_archive_bad(self):
  with self.p.open('ab')as f:f.write(b'x')
  with self.assertRaisesRegex(ValueError,'archive size'):verify(self.x,self.r,{self.h:self.p})
 def test_incomplete(self):
  a=copy.deepcopy(self.x);a['records']['e00001'].pop(next(iter(self.files)))
  with self.assertRaisesRegex(ValueError,'exact five'):verify(a,self.r,{self.h:self.p})
 def test_duplicate_extra_path(self):
  with zipfile.ZipFile(self.p,'a')as z:z.writestr('CANDIDATE/'+next(iter(self.files)).upper(),b'extra')
  h=sha(self.p.read_bytes());a=copy.deepcopy(self.x);a['archives']={h:{'bytes':self.p.stat().st_size,'members':a['archives'][self.h]['members']}}
  for v in a['records']['e00001'].values():v['archive_sha256']=h
  with self.assertRaisesRegex(ValueError,'duplicate ZIP path'):verify(a,self.r,{h:self.p})
 def test_unlisted_member(self):
  with zipfile.ZipFile(self.p,'a')as z:z.writestr('metadata.txt',b'other')
  h=sha(self.p.read_bytes());a=copy.deepcopy(self.x);a['archives']={h:{'bytes':self.p.stat().st_size,'members':a['archives'][self.h]['members']}}
  for v in a['records']['e00001'].values():v['archive_sha256']=h
  with self.assertRaisesRegex(ValueError,'file list differs'):verify(a,self.r,{h:self.p})
  a['archives'][h]['members']['metadata.txt']={'bytes':5,'sha256':sha(b'other')}
  y=verify(a,self.r,{h:self.p});self.assertEqual(len(y['members']),6);self.assertEqual(y['selected_artifacts'],5)
 def test_json(self):
  for b in (b'{"x":1e309}',b'{"x":1,"x":2}',b'{"x":NaN}'):
   with self.assertRaises(ValueError):parse(b)
if __name__=='__main__':unittest.main()
