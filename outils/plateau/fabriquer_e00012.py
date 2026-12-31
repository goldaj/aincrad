"""Run with repository-native Blender and pinned Agent Toolkit: blender -b --python ... -- OUTPUT_REPO [SOURCE_REPO]."""
import json,sys
from pathlib import Path
import bpy
HERE=Path(__file__).resolve().parent
args=sys.argv[sys.argv.index('--')+1:];output=Path(args[0]).resolve();project=Path(args[1]).resolve() if len(args)>1 else HERE.parents[1]
sys.path.insert(0,str(project/'outils/plateau'));sys.path.append(str(HERE))
import ensembles_blender as ens
from interieurs_001_blender import exemplaires
from contact_logis import preparer as contact
from tremies import verifier,verifier_passages
from surfaces import verifier_surfaces
import interieur_e00012 as recipe
mats=ens.preparer();d=recipe.construire(HERE/'e00012_blueprint.json');contact(d.plan)
objects=[o.finir(mats) for o in d.lots.values()];exemplaires(objects,d.plan)
# Native checks execute on all placed, visible geometry including collision appuis.
print('E00012 PORTES',verifier_passages(d.passages),'sondes',flush=True)
print('E00012 VOLEES',verifier(d.plan['volees']),'sondes',flush=True)
ens.SCENES['MaisonE00012']='interieurs_001'
ens.livrer('MaisonE00012','interieurs_001',{recipe.CLE:objects},(0,4.0,4.0),11.,masques=('Appuis',))
asset=output/'jeu/art/interieurs_001/e00012.glb';verifier_surfaces(asset)
p=output/'jeu/monde/interieurs_001_additions/e00012.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d.plan,ensure_ascii=False,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n',encoding='utf-8')
print('E00012 PASS NATIVE',len(objects),'objets',sum(len(o.faces) for o in d.lots.values()),'faces',asset.stat().st_size,'octets')
