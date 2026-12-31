"""Pure Python contract and exact legacy shader preservation; no Godot execution."""
from pathlib import Path
from copy import deepcopy
import unittest,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'plateau'))
from finition_locale_001 import verifier,variante,ANCHOR,CALL
from index_interieurs_additions import adresse
ROOT=Path(__file__).resolve().parents[2]
FIX={'format':'aincrad.interieur/1','id':100001,'nom':'fixture','rue':'test','court':'test','seuil':[0.,0.],'dehors':[1.,0.],'recul':2.,'centre':[0.,850.,0.],'ambiance':'boutique','axe':[],'annexes':[],'pieces':[1],'stations':[1],'lumieres':[],'murs':[],'piliers':[],'volees':[],'vues':{'x':[1]},'series':{'Table':[[0,0,0,0]],'Appuis':[[0,0,0,0]]}}
QUALITY={'couche':2,'echelle_uv':[2.,3.],'albedo':.15,'rugosite':.12,'relief':.005,'variation':.3}
class Tests(unittest.TestCase):
 def test_no_change_legacy_index(self):
  p=deepcopy(FIX);old=adresse('e00001',p);p['finitions_locales']={'Table':QUALITY};self.assertEqual(adresse('e00001',p),old);self.assertNotIn('finitions_locales',old);p['finitions_locales']['Table']=dict(QUALITY,couche=43);self.assertEqual(adresse('e00001',p),old)
 def test_invalid_profiles(self):
  for v in ({},{'unknown':QUALITY},{'Appuis':QUALITY},{'Table':dict(QUALITY,couche=6)},{'Table':dict(QUALITY,couche=True)},{'Table':dict(QUALITY,couche=2.0)},{'Table':dict(QUALITY,echelle_uv=[0.,2.])},{'Table':dict(QUALITY,rough=1)},{'Table':dict(QUALITY,rugosite=.3)},{'Table':dict(QUALITY,albedo=float('nan'))},{'Table':dict(QUALITY,relief=.08)}):
   p=deepcopy(FIX);p['finitions_locales']=v;self.assertRaises(ValueError,verifier,p)
 def test_shader_generation_exact(self):
  base=(ROOT/'jeu/plateau/interieurs_001.gdshader').read_text(encoding='utf-8');detail=(ROOT/'jeu/plateau/interieurs_001_detail.gdshader').read_text(encoding='utf-8');self.assertEqual(variante(base),detail);self.assertNotIn('finition_locale',base);self.assertEqual(detail.replace('\n#include "res://plateau/finition_locale_001.gdshaderinc"\n','').replace('\tif(lieu>=2) finition_locale(p,UV,couche,c,n,rug);\n',''),base);self.assertRaises(ValueError,variante,base.replace(ANCHOR,''));self.assertRaises(ValueError,variante,base.replace(CALL,''))
 def test_optin_wiring_static(self):
  gd=(ROOT/'jeu/plateau/interieurs_001.gd').read_text(encoding='utf-8');self.assertIn('if d.has("finitions_locales"): mat.shader=load(FinitionsLocales.DETAIL)',gd);self.assertIn('FinitionsLocales.valide(d,p.banques[cle])',gd);self.assertIn('FinitionsLocales.appliquer(objet,p.plan,nom,i)',gd)
  helper=(ROOT/'jeu/plateau/finitions_locales_001.gd').read_text(encoding='utf-8');self.assertIn('if f.is_empty(): return',helper);self.assertIn('if not d.has("finitions_locales"): return true',helper)
  shader=(ROOT/'jeu/plateau/finition_locale_001.gdshaderinc').read_text(encoding='utf-8');self.assertIn('if(fini_detail.w < .5) return;',shader);self.assertIn('if(type_couche != fini_detail.x) return;',shader);self.assertNotIn('VERTEX',shader)
if __name__=='__main__':unittest.main()
