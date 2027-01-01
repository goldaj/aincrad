from pathlib import Path
import tempfile,unittest,zipfile,copy,struct
from verify_stock_archives import *
class T(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.p=Path(self.tmp.name)/'stock.zip';key='e00001';self.files={f'jeu/art/interieurs_001/{key}.glb':struct.pack('<4sIIII',b'glTF',2,24,4,0x4e4f534a)+b'{}  ',f'jeu/monde/interieurs_001_additions/{key}.json':b'{"format":"aincrad.interieur/1","id":100001}',f'outils/plateau/interieur_{key}.py':b'# test',f'docs/atelier/001/{key}.md':b'# fixture',f'sources/plateau/Maison{key.upper()}.blend':b'blend'}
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
 def test_el_domains(self):
  self.assertEqual(expected_id('e00001'),100001);self.assertEqual(expected_id('l0000'),300000);self.assertEqual(expected_id('l1687'),301687);self.assertEqual(expected_id('r0000'),200000);self.assertEqual(expected_id('r1809'),201809)
  for key in ('e00000','e03937','l1688','l9999','l00000','L0000','r1810','r9999','r00000','R0000','../r0000','../l0000'):
   with self.assertRaises(ValueError):expected_id(key)
 def logette(self,key='l0000',plan_id=300000):
  files={n.replace('e00001',key).replace('E00001',key.upper()):b for n,b in self.files.items()};files[f'jeu/monde/interieurs_001_additions/{key}.json']=json.dumps({'format':'aincrad.interieur/1','id':plan_id}).encode()
  with zipfile.ZipFile(self.p,'w')as z:
   for n,b in files.items():z.writestr('candidate/'+n,b)
  h=sha(self.p.read_bytes());a=copy.deepcopy(self.x);a['archives']={h:{'bytes':self.p.stat().st_size,'members':{'candidate/'+n:{'sha256':sha(b),'bytes':len(b)}for n,b in files.items()}}};a['records']={key:{n:{'archive_sha256':h,'member':'candidate/'+n,'sha256':sha(b),'bytes':len(b)}for n,b in files.items()}};r={'schema':'aincrad.reservations/1','entries':{key:{'owner':'fixture-owner','status':'reserved','pin':None}}}
  return a,r,h
 def test_logette_exact(self):
  for key,i in [('l0000',300000),('l1687',301687)]:
   a,r,h=self.logette(key,i);y=verify(a,r,{h:self.p});self.assertEqual(y['keys'],[key]);self.assertEqual(y['selected_artifacts'],5)
 def test_logette_wrong_plan(self):
  for i in (100000,300001,300000.0,True):
   a,r,h=self.logette('l0000',i)
   with self.assertRaisesRegex(ValueError,'plan ID/format'):verify(a,r,{h:self.p})
 def test_logette_cross_key(self):
  a,r,h=self.logette();files=a['records']['l0000'];n=next(k for k in files if k.endswith('.glb'));files[n.replace('l0000','e00001')]=files.pop(n)
  with self.assertRaisesRegex(ValueError,'outside exact address'):verify(a,r,{h:self.p})
 def test_rue_exact(self):
  for key,i in [('r0000',200000),('r1809',201809)]:
   a,r,h=self.logette(key,i);y=verify(a,r,{h:self.p});self.assertEqual(y['keys'],[key]);self.assertEqual(y['selected_artifacts'],5)
 def test_rue_wrong_plan_and_cross_key(self):
  for i in (100000,300000,200001,200000.0,True):
   a,r,h=self.logette('r0000',i)
   with self.assertRaisesRegex(ValueError,'plan ID/format'):verify(a,r,{h:self.p})
  a,r,h=self.logette('r0000',200000);files=a['records']['r0000'];n=next(k for k in files if k.endswith('.glb'));files[n.replace('r0000','l0000')]=files.pop(n)
  with self.assertRaisesRegex(ValueError,'outside exact address'):verify(a,r,{h:self.p})
 def test_shared_source_bound(self):
  for count in (32,33,128,129):
   a=copy.deepcopy(self.x);a['shared_sources'].update({f'outils/plateau/batch_shared/fixture-owner/module_{i}.py':f'{i+1:064x}'for i in range(count-1)})
   self.assertEqual(len(a['shared_sources']),count)
   if count==129:
    with self.assertRaisesRegex(ValueError,'explicit pinned shared source paths'):verify(a,self.r,{self.h:self.p})
   else:self.assertEqual(verify(a,self.r,{self.h:self.p})['selected_artifacts'],5)
 def test_shared_source_strict_at_33(self):
  a=copy.deepcopy(self.x);a['shared_sources'].update({f'outils/plateau/batch_shared/fixture-owner/module_{i}.py':f'{i+1:064x}'for i in range(32)})
  for n,h in (('outils/plateau/../unsafe.py','a'*64),('outils/plateau/unsafe.txt','a'*64),('outils/plateau/safe.py','z'*64),('outside.py','a'*64)):
   b=copy.deepcopy(a);b['shared_sources'][n]=h
   with self.assertRaisesRegex(ValueError,'explicit pinned shared source paths'):verify(b,self.r,{self.h:self.p})
  a['shared_sources'].pop('outils/plateau/interieurs_001_batch_tronc.py')
  with self.assertRaisesRegex(ValueError,'common trunk required'):verify(a,self.r,{self.h:self.p})
 def test_json_byte_bound_unchanged(self):
  self.assertEqual(MAX_JSON,16*1024*1024);f=self.p.parent/'byte-budget.json'
  with f.open('wb')as w:w.truncate(MAX_JSON)
  self.assertEqual(len(read(f,MAX_JSON)),MAX_JSON)
  with f.open('ab')as w:w.write(b'x')
  with self.assertRaisesRegex(ValueError,'input size limit'):read(f,MAX_JSON)
 def test_json(self):
  for b in (b'{"x":1e309}',b'{"x":1,"x":2}',b'{"x":NaN}'):
   with self.assertRaises(ValueError):parse(b)
if __name__=='__main__':unittest.main()
