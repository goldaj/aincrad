"""Pure Python guards: no Blender, game or external accounts needed."""
import argparse,json,pathlib,struct,sys,tempfile,types,unittest
from unittest.mock import patch
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]/'plateau'))
import cache_interieur_recette as cache
CLE='e00001';SCENE='MaisonE00001';PLAN={'seuil':[0,0],'dehors':[0,1],'pieces':[],'murs':[],'piliers':[],'volees':[],'stations':[],'series':{}}
def create_glb(path,name,byte=1):
 path.parent.mkdir(parents=True,exist_ok=True);data=bytes([byte])*12
 g={'scene':0,'scenes':[{}],'nodes':[],'meshes':[{'name':name,'primitives':[{'indices':0,'attributes':{'POSITION':0}}]}],'accessors':[{'bufferView':0}],'bufferViews':[{'buffer':0,'byteLength':len(data)}],'buffers':[{'byteLength':len(data)}]};j=json.dumps(g,separators=(',',':')).encode();j+=b' '*((-len(j))%4);path.write_bytes(struct.pack('<4sII',b'glTF',2,12+8+len(j)+8+len(data))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(data),b'BIN\0')+data)
def native(root,secondary=True,byte=1):
 glb=root/'jeu/art/interieurs_001'/f'{CLE}.glb';create_glb(glb,'Appuis_0');p=root/'jeu/monde/interieurs_001_additions'/f'{CLE}.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(PLAN));b=root/'sources/plateau'/f'{SCENE}.blend';b.parent.mkdir(parents=True,exist_ok=True);b.write_bytes(b'editable')
 if secondary:create_glb(glb.with_name(f'{CLE}_series.glb'),'Mobilier_0',byte)
class Guards(unittest.TestCase):
 def test_secondary(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);a=p/'a';b=p/'b';native(a);native(b);r=cache.parity(a,b,CLE,SCENE);self.assertTrue(r['secondary_geometry']);self.assertTrue(r['secondary_bytes'])
   native(b,byte=2)
   with self.assertRaisesRegex(ValueError,'Secondary bank parity mismatch'):cache.parity(a,b,CLE,SCENE)
   (b/'jeu/art/interieurs_001'/f'{CLE}_series.glb').unlink()
   with self.assertRaisesRegex(ValueError,'presence mismatch'):cache.parity(a,b,CLE,SCENE)
 def test_git_exclusion(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);r=p/'repo';(r/'.git').mkdir(parents=True);src=r/'src';src.mkdir();t=p/'toolkit';t.mkdir();a=r/'recipe'/'a.py';a.parent.mkdir()
   for c in (src/'cache',r/'cache',t/'cache',a.parent/'cache'):
    with self.assertRaisesRegex(ValueError,'outside'):cache.validate_cache_location(c,src,t,a)
   cache.validate_cache_location(p/'separate-cache',src,t,a)
 def test_mutation_after_build(self):
  with tempfile.TemporaryDirectory() as d:
   p=pathlib.Path(d);src=p/'src';src.mkdir();toolkit=p/'toolkit';toolkit.mkdir();recipe_dir=p/'reviewed';recipe_dir.mkdir();recipe=recipe_dir/'build.py';recipe.touch();bp=recipe_dir/f'{CLE}_blueprint.json';bp.touch();destination=p/'cache';a=types.SimpleNamespace(source=src,toolkit=toolkit,recipe=recipe,blueprint=bp,cache=destination,cle=CLE,scene=SCENE,blender='fake',threads=2,timeout=1,reference=None)
   def run(cmd,stdout,**kwargs):
    root=pathlib.Path(cmd[cmd.index('--')+1]);native(root);stdout.write(b'BILAN_INTERIEUR_ADDITIF {}\n')
   with patch.object(cache,'dependency_manifest',side_effect=[{'hash':'old'},{'hash':'new'}]),patch.object(cache.subprocess,'run',side_effect=run):
    with self.assertRaisesRegex(RuntimeError,'changed during build'):cache.get_cached(a)
   self.assertEqual(len([x for x in destination.iterdir() if x.is_dir()]),1);self.assertTrue('.partial.' in next(destination.iterdir()).name);self.assertFalse(any(x.name.endswith('.lock') for x in destination.iterdir()));self.assertFalse(any((x/'cache-manifest.json').exists() for x in destination.iterdir()))
if __name__=='__main__':unittest.main()
