"""Capture high-level native commands, never vertex clouds. Native Blender only
at authoring time; the consumer replays parametric primitives in Godot CPU.
Reference: Appuis entire E16 and one workbench from native shared furniture.
"""
import sys,inspect,json,gzip,math,hashlib,importlib.util
from pathlib import Path
import bpy
from mathutils import Vector
args=sys.argv[sys.argv.index('--')+1:];dest=Path(args[0]);root=Path(args[1]);recipe=Path(args[2]);dest.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(root/'outils/plateau'));import ensembles_blender as ens
ens.preparer();from maillage import Lot,rgb,BOIS
from bati_formes import Facade
from mobilier_variantes import Meuble,Palette,signature_modele
spec=importlib.util.spec_from_file_location('recette_e16',recipe);mod=importlib.util.module_from_spec(spec);sys.modules[spec.name]=mod;spec.loader.exec_module(mod)
from export_interieur_additif import identite,construire as lancer_construction
cle,scene=identite(mod);commands={};depth={}

print('capture native',cle,scene)

def encode(x):
 if isinstance(x,Vector):return list(x)
 if isinstance(x,(list,tuple)):return [encode(a) for a in x]
 if isinstance(x,(int,float,str,bool,type(None))):return x
 raise TypeError(type(x))

def wrap(cls,name):
 orig=getattr(cls,name);sig=inspect.signature(orig)
 def wrapped(self,*args,**kw):
  commands.setdefault(self.nom,[]);depth.setdefault(self.nom,0)
  top=depth[self.nom]==0
  if top:
   bound=sig.bind(self,*args,**kw);bound.apply_defaults();par={k:encode(v) for k,v in bound.arguments.items() if k!='self'}
   # Use the exact native linear RGB; formulas for per-face shading are replayed.
   for k in ('ton','teinte'):
    if k in par:par[k]=list(rgb(bound.arguments[k]))
   if 'tons' in par and par['tons'] is not None:par['tons']=[list(rgb(v))for v in bound.arguments['tons']]
   if name=='bloc' and par['mat'] in (2,5):
    a,b,c=(q*size*.5 for q,size in zip(bound.arguments['axes'],bound.arguments['taille']))
    # Native mathutils length tie-break can differ by one float ulp in Godot.
    # Preserve the three discrete grain-orientation decisions, not vertices.
    par['grain_swaps']=[(u.length<v.length)==(par['mat']==2) for u,v in ((a,b),(c,b),(c,a))]
   record=dict(op=name,p=par,decal=list(self.decal),base=encode(self.base) if getattr(self,'base',None) else None,vitrine=self.vitrine,code=getattr(self,'code',''))
   start=len(self.faces)
  depth[self.nom]+=1
  try:return orig(self,*args,**kw)
  finally:
   depth[self.nom]-=1
   if top:
    record['face_count']=len(self.faces)-start;commands[self.nom].append(record)
 setattr(cls,name,wrapped)
for name in ('bloc','taille_douce','fut','boule'):wrap(Lot,name)
wrap(Facade,'face')
import charpente_logis as cl
# Compress the actual native curtain function to its physical dimensions, color,
# fold profile and side; all 336 textile quads are reconstructed on the consumer.
retombe_native=cl.retombe;retombe_sig=inspect.signature(retombe_native)
def retombe_record(m,*args,**kw):
 commands.setdefault(m.nom,[]);depth.setdefault(m.nom,0)
 if depth[m.nom]:return retombe_native(m,*args,**kw)
 b=retombe_sig.bind(m,*args,**kw);b.apply_defaults();par={k:encode(v)for k,v in b.arguments.items()if k!='m'};par['ton']=list(rgb(b.arguments['ton']));par['or']=list(rgb(cl.OR));par['bronze']=list(rgb(cl.BRONZE));par['gland']=list(rgb('dfa84b'))
 rec=dict(op='retombe',p=par,decal=list(m.decal),base=encode(m.base) if m.base else None,vitrine=m.vitrine,code=m.code);before=len(m.faces);depth[m.nom]+=1
 try:return retombe_native(m,*args,**kw)
 finally:
  depth[m.nom]-=1;rec['face_count']=len(m.faces)-before;commands[m.nom].append(rec)
cl.retombe=retombe_record
# Lathed balusters, shades and brass rings are one dimensioned profile command.
import profils,mobilier_interieur
tour_native=profils.tour;tour_sig=inspect.signature(tour_native)
def tour_record(m,*args,**kw):
 commands.setdefault(m.nom,[]);depth.setdefault(m.nom,0)
 if depth[m.nom]:return tour_native(m,*args,**kw)
 b=tour_sig.bind(m,*args,**kw);b.apply_defaults();par={k:encode(v)for k,v in b.arguments.items()if k!='m'};par['ton']=list(rgb(b.arguments['ton']))
 rec=dict(op='tour',p=par,decal=list(m.decal),base=encode(m.base)if m.base else None,vitrine=m.vitrine,code=m.code);before=len(m.faces);depth[m.nom]+=1
 try:return tour_native(m,*args,**kw)
 finally:
  depth[m.nom]-=1;rec['face_count']=len(m.faces)-before;commands[m.nom].append(rec)
profils.tour=tour_record;cl.tour=tour_record;mobilier_interieur.tour=tour_record
if getattr(mod,"tour",None)==tour_native:mod.tour=tour_record
# Native floor tile geometry is procedural. Capture the sampled tone choices and
# exact discrete grain orientation while preserving the original RNG state.
pavage_native=cl.pavage;pavage_sig=inspect.signature(pavage_native)
def pavage_record(m,*args,**kw):
 commands.setdefault(m.nom,[]);depth.setdefault(m.nom,0);assert depth[m.nom]==0
 bound=pavage_sig.bind(m,*args,**kw);bound.apply_defaults();par={k:encode(v)for k,v in bound.arguments.items()if k!='o'};palette=[list(rgb(t))for t in bound.arguments['teintes']];par.pop('teintes');par['palette']=palette
 rec=dict(op='pavage',p=par,decal=list(m.decal),base=encode(m.base)if m.base else None,vitrine=m.vitrine,code=m.code);start=len(commands[m.nom]);before=len(m.faces);ret=pavage_native(m,*args,**kw);chunk=commands[m.nom][start:];assert chunk and all(q['op']=='bloc' for q in chunk);par['base_tone']=chunk[0]['p']['ton'];seq=[]
 for q in chunk[1:]:
  tone=q['p']['ton'];best=None
  for i,t in enumerate(palette):
   k=max(range(3),key=lambda j:t[j]);ratio=tone[k]/t[k];dif=max(abs(a-min(1.,b*ratio))for a,b in zip(tone,t))
   if best is None or dif<best[0]:best=(dif,i,ratio)
  assert best[0]<1e-10,best
  flags=q['p'].get('grain_swaps',[]);bits=sum((1<<i) for i,x in enumerate(flags)if x) if flags else -1;seq.append([best[1],best[2],bits])
 par['seq']=seq;rec['face_count']=len(m.faces)-before;commands[m.nom][start:]=[rec];return ret
cl.pavage=pavage_record
if getattr(mod,"pavage",None)==pavage_native:mod.pavage=pavage_record
# Keep provenance code only where it changes the native glass atlas sector.
d=lancer_construction(mod,cle);validator=getattr(mod,'verifier',None)
if callable(validator):validator(d)
else:d.verifier()
lots={o.nom:o for o in d.lots.values()};sample=next((k for k in sorted(lots)if k.startswith('SerieMV')),next(k for k in sorted(lots)if k!='Appuis_0')); assert set(commands)==set(lots),(set(commands)-set(lots),set(lots)-set(commands));targets=set(lots)
result=dict(format='aincrad.recette-compacte/1',source=cle+' native complete high-level capture',shape={},plan_fields=d.plan,sample=sample)
for name in sorted(targets):
 o=lots[name];mesh=bpy.data.meshes.new('TRIANGULATION_REFERENCE');mesh.from_pydata(o.sommets,[],o.faces);mesh.calc_loop_triangles();patterns=[];faces=[[]for _ in o.faces]
 for tri in mesh.loop_triangles:
  p=o.faces[tri.polygon_index][0];faces[tri.polygon_index].append(tuple(v-p for v in tri.vertices))
 ids=[]
 for pat in faces:
  if pat not in patterns:patterns.append(pat)
  ids.append(patterns.index(pat))
 print(name, type(o), len(commands[name]), sum(v['face_count'] for v in commands[name]),len(o.faces),flush=True);assert sum(v['face_count'] for v in commands[name])==len(o.faces)
 for cmd in commands[name]:
  if cmd['code'] not in ('Armes','Boutique','Occasion','Auberge','Ferme','Grange','Ecurie','Remise','Remise1','Cabane'):cmd['code']=''
 result['shape'][name]=dict(commands=commands[name],patterns=patterns,pattern_ids=ids,faces=len(o.faces),triangles=len(mesh.loop_triangles),centre=list(o.centre),angle=o.angle,group=o.groupe)
 print(name,'commands',len(commands[name]),'faces',len(o.faces),'triangles',len(mesh.loop_triangles),'opcounts',{k:sum(v['op']==k for v in commands[name]) for k in sorted({v['op'] for v in commands[name]})},'unique triangulations',len(patterns))
 bpy.data.meshes.remove(mesh)
result['sample_pose']=d.plan['series'][sample][0]
data=json.dumps(result,ensure_ascii=False,allow_nan=False,separators=(',',':'),sort_keys=True).encode('utf-8');(dest/(cle+'_highlevel_recipe.json')).write_bytes(data);(dest/(cle+'_highlevel_recipe.json.gz')).write_bytes(gzip.compress(data,compresslevel=9,mtime=0));print('raw',len(data),'gzip',(dest/(cle+'_highlevel_recipe.json.gz')).stat().st_size,hashlib.sha256(data).hexdigest())
