import json,tempfile,pathlib,unittest,sys
import numpy as np
from PIL import Image
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/"plateau"))
from compare_air1_ab import compare,pixel_metrics
class PixelAB(unittest.TestCase):
 def fixture(self,root,edit=None):
  ref=root/'glb';air=root/'air';out=root/'out';ref.mkdir();air.mkdir();blank=np.zeros((20,20,3),dtype=np.uint8)
  for provider,base in [('glb',ref),('air1',air)]:
   for i in ('1','2'):
    m={'format':'aincrad.air1_ab/1','cle':'e00003','view':'view','repeat':i,'provider':provider,'plan_sha256':'1'*64,'shader_sha256':'2'*64,'fixed_shader_sha256':'3'*64,'camera':[[1.,2.,3.],[1,0,0],[0,1,0],[0,0,1]],'fov':74.,'near':.05,'far':1000.,'size':[20,20],'lights':[],'quality':2,'soir':0.,'uniform_names':['lieu'],'uniform_values':{'lieu':'4'},'environment':{'tonemap_mode':'0'},'texture_hashes':{k:{'sha256':'4'*64,'layers':[[16,16,5,False,1024]]} for k in ('bruit','pigments','normales','reponse','epaisseur')},'reference_glb_sha256':'5'*64,'native_import_sha256':'6'*64};img=blank.copy()
    if edit:edit(provider,i,m,img)
    name=base/f'e00003-view-{i}';Image.fromarray(img).save(name.with_suffix('.png'));name.with_suffix('.json').write_text(json.dumps(m))
  return ref,air,out
 def run_case(self,edit=None):
  with tempfile.TemporaryDirectory() as d:return compare(*self.fixture(pathlib.Path(d),edit))
 def test_exact(self):
  r=self.run_case();self.assertTrue(r['screen_pass']);self.assertTrue(r['review_required']);self.assertEqual(r['rows'][0]['metrics']['cross_1']['exact_pixel_fraction'],1)
 def test_different_camera(self):
  def edit(p,i,m,img):
   if p=='air1':m['camera'][0][0]+=.001
  r=self.run_case(edit);self.assertEqual(r['rows'][0]['status'],'METADATA_MISMATCH')
 def test_instability(self):
  def edit(p,i,m,img):
   if i=='2':img[:]=20
  r=self.run_case(edit);self.assertEqual(r['rows'][0]['status'],'TEMPORAL_INSTABILITY')
 def test_cross_difference(self):
  def edit(p,i,m,img):
   if p=='air1':img[0:4]=30
  r=self.run_case(edit);self.assertEqual(r['rows'][0]['status'],'PIXEL_DIFFER')
 def test_missing_repeat(self):
  with tempfile.TemporaryDirectory() as d:
   paths=self.fixture(pathlib.Path(d));(paths[1]/'e00003-view-2.png').unlink()
   with self.assertRaisesRegex(ValueError,'incomplete'):compare(*paths)
if __name__=='__main__':unittest.main()
