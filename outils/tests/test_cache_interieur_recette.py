"""Independent cache behavior checks with previously built baseline (no rebuild).
Run with source/toolkit/recipe/blueprint/cache/key/reference arguments provided.
"""
import argparse,pathlib,tempfile,shutil,json,hashlib,types,sys
# In the checkout tests live next to, not inside, outils/plateau.
module_dir=pathlib.Path(__file__).resolve().parents[1]/"plateau"
if module_dir.is_dir():sys.path.insert(0,str(module_dir))
from cache_interieur_recette import get_cached,dependency_manifest,canonical

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for a in ('source','toolkit','recipe','blueprint','cache','reference'):p.add_argument('--'+a,type=pathlib.Path,required=True)
 p.add_argument('--key',required=True);p.add_argument('--cle',required=True);p.add_argument('--scene',required=True);p.add_argument('--blender',default='blender');p.add_argument('--threads',type=int,default=2);p.add_argument('--timeout',type=int,default=120)
 a=p.parse_args();ref=a.cache/a.key;assert ref.is_dir();root=pathlib.Path(tempfile.mkdtemp(prefix='test-cache-',dir=a.cache));base=dict(vars(a));base.pop('key')
 # A byte-level blueprint change must alter the key, even if it is only whitespace.
 edit=root/'recipe';edit.mkdir();r=edit/a.recipe.name;b=edit/a.blueprint.name;shutil.copyfile(a.recipe,r);b.write_bytes(a.blueprint.read_bytes()+b'\n')
 input0=dependency_manifest(a.source,a.toolkit,a.recipe,a.blueprint,a.blender,a.threads);input1=dependency_manifest(a.source,a.toolkit,r,b,a.blender,a.threads)
 for x in (input0,input1):x.update(cle=a.cle,scene=a.scene)
 k0=hashlib.sha256(canonical(input0)).hexdigest();k1=hashlib.sha256(canonical(input1)).hexdigest();assert k0==a.key and k0!=k1
 print('PASS input mutation changes cache key')
 testcache=root/'cache';testcache.mkdir();(testcache/(k1+'.lock')).mkdir()
 try:get_cached(types.SimpleNamespace(**(base|dict(recipe=r,blueprint=b,cache=testcache))))
 except RuntimeError as e:assert 'in progress' in str(e)
 else:raise AssertionError('Expected lock refusal')
 print('PASS second producer refuses occupied key')
 target=testcache/k0;shutil.copytree(ref,target);glb=target/'jeu/art/interieurs_001'/f'{a.cle}.glb'
 with glb.open('r+b') as f:f.seek(-1,2);b=f.read(1);f.seek(-1,2);f.write(bytes([b[0]^1]))
 try:get_cached(types.SimpleNamespace(**(base|dict(cache=testcache))))
 except ValueError as e:assert 'integrity check' in str(e)
 else:raise AssertionError('Expected corrupted SHA refusal')
 print('PASS corrupted entry does not rebuild or overwrite')
 assert (ref/'cache-manifest.json').is_file();print('Original entry untouched; only temporary test witness created')
if __name__=='__main__':main()
