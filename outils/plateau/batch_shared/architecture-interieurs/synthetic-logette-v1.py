"""Portable synthetic two/three-level Logette V1 witness (no actual city address)."""
import sys,os,json,math,hashlib,types
from pathlib import Path
HERE=Path(__file__).resolve().parent;sys.path.insert(0,str(HERE));sys.path.extend([os.environ['AINCRAD_RECETTES']]);import architecture_logette_batch_v1 as B
import interieurs_001_blender as A
from ensembles_blender import SCENES
# IDs deliberately outside all 1688 real Logettes. No actual inventory row is consumed.
roles=[['Synthetic reading cabinet','Synthetic witness','prototype','pochettes_carnet','volumes','réserve','lettres','5e4637','ac7e59','517a75','ded3b6','694c51','atelier'],['Synthetic household rack','Synthetic witness','prototype','rideaux_attaches','textile','réserve','cordes','4c3b2b','9b7856','784d6f','e2d5b9','5f5272','atelier']]
out=Path(sys.argv[sys.argv.index('--')+1]);out.mkdir(parents=True,exist_ok=True);data=[]
for j,model in enumerate(('Logette1','Logette0')):
 key=f'l999{j}';scene=key.upper();count=2 if j==0 else 3;sx=1.4;sy=1.07;sz=1.4;doorx=(-3.007 if j==0 else 0)*sx
 row=dict(origin=scene,entrance_id=309990+j,model=model,sx=sx,sy=sy,sz=sz,shell_width=9.3284*sx,shell_depth=6.304*sz,ground_storey_height=4.049*sy,upper_storey_height=3.311*sy,storeys=count,door_width=1.846*sx,door_height=2.877*sy,door_local_x=doorx,threshold_x=0.,threshold_z=0.,outward_x=0.,outward_z=1.)
 module=f'synthetic_logette_fixture_{j}';m=types.ModuleType(module);m.construire=lambda cle,row=row,profile=roles[j],j=j:B.construire(row,profile,j);sys.modules[module]=m;SCENES[scene]='interieurs_001';A.RECETTES[key]=(scene,module)
 plan=A.fabriquer(key,out);assert len(plan['volees'])==count-1 and len({x[4]for x in plan['pieces']})==count;assert plan['parcours'][0]==plan['parcours'][-1];assert len(plan['stations'])>=count*3;assert any(x.startswith('SerieHero')for x in plan['series']);
 g=out/'jeu/art/interieurs_001'/f'{key}.glb';assert g.exists();data.append({'synthetic':True,'model':model,'levels':count,'volees':len(plan['volees']),'stations':len(plan['stations']),'route_points':len(plan['parcours']),'glb_sha256':hashlib.sha256(g.read_bytes()).hexdigest(),'glb_bytes':g.stat().st_size});print('WITNESS',json.dumps(data[-1]),flush=True)
(out/'witness.json').write_text(json.dumps(data,indent=2)+'\n')
