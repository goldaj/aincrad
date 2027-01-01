import copy,json,hashlib,unittest
from read_stock_index import *
def j(x):return json.dumps(x,sort_keys=True).encode()
class Fake:
 def __init__(self,keys=('e00001','l0000')):
  self.main='a'*40;self.registry='b'*40;self.stock='c'*40;self.hist='d'*40;self.digest='e'*64;self.ref='refs/heads/dot/interieurs001-stock-wave1';self.before={MAIN:self.main,REGREF:self.registry,self.ref:self.stock};self.data={};self.files={};self.corpus={}
  owner='fixture-owner';reg={'schema':'aincrad.reservations/1','entries':{k:{'owner':owner,'status':'reserved','pin':None}for k in keys}};self.files[(self.hist,REG)]=j(reg);self.reg=copy.deepcopy(reg);self.qa={'validations':{}}
  mod='outils/plateau/batch_shared/fixture-owner/commerce_v1.py';tr='outils/plateau/interieurs_001_batch_tronc.py';shared={mod:sha(b'# module'),tr:sha(b'# trunk')}
  prefix='stock/interieurs001/wave1/fixture-owner/';dep_root='stock/interieurs001/source-dependencies/';deps={}
  for n,b in ((mod,b'# module'),(tr,b'# trunk')):
   path=dep_root+sha(b)+'/'+PurePosixPath(n).name;self.data[path]=b;deps[n]={'sha256':sha(b),'bytes':len(b),'stock_path':path}
  self.data[dep_root+'INDEX.json']=j({'modules':deps})
  records={};members={};selected={};archive='f'*64
  for i,key in enumerate(keys):
   ident=expected_id(key);plan={'format':'aincrad.interieur/1','id':ident,'nom':'Fixture '+key,'volees':[[]]*(i+1),'pieces':[[0,0,1,1,float(y)*3.2]for y in range(i+2)]};self.corpus[key]=plan
   recipe=f'import commerce_v1 as C\nROW={{"origin":"{key.upper()}","entrance_id":"{ident}"}}\nPROFILE={{"role":"store"}}\n'.encode()
   files={f'jeu/monde/interieurs_001_additions/{key}.json':j(plan),f'outils/plateau/interieur_{key}.py':recipe,f'docs/atelier/001/{key}.md':b'# fixture',f'jeu/art/interieurs_001/{key}.glb':b'glb',f'sources/plateau/Maison{key.upper()}.blend':b'blend'}
   records[key]={}
   for n,b in files.items():
    member='candidate/'+n;a={'sha256':sha(b),'bytes':len(b),'archive_sha256':archive,'member':member};records[key][n]=a;members[member]={'sha256':sha(b),'bytes':len(b)};selected[member]=n
    if not n.endswith(('.glb','.blend')):self.data[prefix+'sources/'+n]=b
  x={'schema':'aincrad.authored-stock/2','owner':owner,'reservation_pin':self.hist,'reservation_sha256':sha(j(reg)),'toolkit_pin':'1'*40,'shared_sources':shared,'archives':{archive:{'bytes':100,'members':members}},'records':records}
  self.manifest=x;self.mp=prefix+'manifests/fixture.json';self.rp=prefix+'receipts/fixture.json';self.data[self.mp]=j(x);self.data[self.rp]=j({'manifest_sha256':sha(j(x)),'reservation_sha256':sha(j(reg)),'reservation_pin':self.hist,'owner':owner,'keys':sorted(keys),'native_qa':False,'art_qa':False,'candidate_registered':False,'publication_autorisee':False,'complete_archives':[archive],'selected_artifacts':len(keys)*5,'members':[{'artifact':selected[n],'archive_sha256':archive,'member':n,**a}for n,a in members.items()]})
 def heads(self):return self.digest,self.before
 def tree(self,pin,prefix):return {n:(hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),len(b))for n,b in self.data.items()}
 def blobs(self,ds):return {hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest():b for b in self.data.values()}
 def file(self,pin,n):
  if (pin,n)==(self.registry,REG):return j(self.reg)
  if (pin,n)==(self.main,QA):return j(self.qa)
  return self.files[(pin,n)]
 def run(self):return index_stock(self,self.main,self.registry,self.digest,1)
class T(unittest.TestCase):
 def test_mixed_queue(self):
  f=Fake();x=f.run();self.assertEqual(x['record_count'],2);self.assertEqual(x['preserved_dependency_count'],2);self.assertEqual(x['records']['l0000']['id'],300000);self.assertEqual(x['advisory_qa_queue'][0]['batches'],[['e00001'],['l0000']]);self.assertEqual(x['records']['e00001']['recipe']['role'],'store')
 def test_current_qa_and_candidate(self):
  f=Fake();k='e00001';n=f'jeu/art/interieurs_001/{k}.glb';f.qa['validations'][k.upper()]={'checks':{v:True for v in CHECKS},'assets_sha256':{n:f.manifest['records'][k][n]['sha256']},'plan_sha256':sha(canonical(f.corpus[k]))};f.reg['entries'][k]['status']='merged';f.reg['entries']['l0000']['status']='candidate';x=f.run();self.assertTrue(x['records'][k]['stock_glb_plan_match_record']);self.assertEqual(len(x['advisory_qa_queue']),0);f.qa['validations'][k.upper()]['plan_sha256']='0'*64;self.assertFalse(f.run()['records'][k]['stock_glb_plan_match_record'])
 def test_invalid_main_record_no_queue(self):
  f=Fake();f.qa['validations']['E00001']={'checks':{'collisions':False}};x=f.run();self.assertEqual(x['skipped_queue']['e00001'],'main_qa_record_present_or_incomplete');self.assertEqual(x['records']['e00001']['qa_state'],'main_record_invalid_or_incomplete')
 def test_active_family_candidate(self):
  f=Fake();f.reg['entries']['e00001']['status']='candidate';x=f.run();self.assertEqual(x['advisory_qa_queue'][0]['existing_candidate_keys'],['e00001'])
 def test_tamper(self):
  f=Fake();r=parse(f.data[f.rp]);r['members'][0]['sha256']='0'*64;f.data[f.rp]=j(r)
  with self.assertRaisesRegex(ValueError,'receipt member differs'):f.run()
 def test_bad_source(self):
  f=Fake();n=next(n for n in f.data if '/sources/' in n);f.data[n]+=b'x'
  with self.assertRaisesRegex(ValueError,'stock text artifact differs'):f.run()
 def test_family_extensions(self):
  self.assertTrue(FAMILY.fullmatch('architecture_publique_fix_v2'));self.assertTrue(FAMILY.fullmatch('architecture_publique_layout_top_v2'))
 def test_recovered_families(self):
  for name in ('commerce_r8','commerce_v9_1','artisan_r11','foyers_batch_v9_1','architecture_logette_batch_r8'):
   self.assertTrue(FAMILY.fullmatch(name),name)
  for name in ('commerce_finish_r1','commerce_v9r','commerce_r0','commerce_r10000','commerce_r8_extra','commerce_r8_1_2'):
   self.assertIsNone(FAMILY.fullmatch(name),name)
  p='outils/plateau/batch_shared/fixture-owner/'
  m=recipe_meta(b'import commerce_r8 as C\nimport commerce_finish_r1 as F\n',b'# fixture',{'pieces':[[0,0,1,1,0]]}, {p+'commerce_r8.py':'a'*64,p+'commerce_finish_r1.py':'b'*64})
  self.assertEqual(m['recipe_family']['family'],'commerce_r8')
  m=recipe_meta(b'import commerce_v9r\n',b'# fixture',{'pieces':[[0,0,1,1,0]]}, {})
  self.assertIsNone(m['recipe_family'])
 def test_null_and_malformed_qa(self):
  for r in (None,{'checks':{v:True for v in CHECKS},'assets_sha256':[]}):
   f=Fake();f.qa['validations']['E00001']=r;x=f.run();self.assertEqual(x['skipped_queue']['e00001'],'main_qa_record_present_or_incomplete');self.assertEqual(x['records']['e00001']['qa_state'],'main_record_invalid_or_incomplete')
  f=Fake();f.qa['validations']=[]
  with self.assertRaisesRegex(ValueError,'QA validations'):f.run()
 def test_folded_storeys(self):
  raw=b"ROW={'storeys':'3'}\n"
  plan={'pieces':[[0,0,1,1,y]for y in (0.,4.,4.,7.2)],'volees':[[]]*4}
  self.assertEqual(recipe_meta(raw,b'# fixture',plan,{})['storeys'],3)
  for y in (True,float('inf'),float('nan'),-1,'4',10**1000):
   with self.assertRaisesRegex(ValueError,'invalid stock piece elevation'):piece_storeys({'pieces':[[0,0,1,1,0],[0,0,1,1,y]]},{})
  for p in ({},{'pieces':[]},{'pieces':[[0,0,1,1]]},{'pieces':[[0,0,1,1,4]]}):
   with self.assertRaises(ValueError):piece_storeys(p,{})
  for declared in ('03',3.0,True,2):
   with self.assertRaisesRegex(ValueError,'declared storeys differ'):piece_storeys(plan,{'storeys':declared})
 def test_stale(self):
  f=Fake()
  with self.assertRaisesRegex(ValueError,'stale exact heads'):index_stock(f,f.main,f.registry,'0'*64)
if __name__=='__main__':unittest.main()
