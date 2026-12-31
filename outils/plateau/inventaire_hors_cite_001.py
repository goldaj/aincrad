"""Read-only inventory of non-City 001 building candidates from exact Git blobs."""
import argparse, ast, collections, csv, hashlib, io, json, math, re, struct, subprocess
from pathlib import Path
OFF=(2834.,-218.)
BASIS={'Tol':(14.,10.),'Med':(17.,11.),'Reze':(19.,12.)}
KNOWN={'TolPignon':'lueurs','TolBeffroi':'beffroi','LogisTerrasse':'reliure','PainChaud':'carillon','Eolienne0':'carillon','Eolienne1':'huilerie','Eolienne2':'papeterie','Ferme':'ferme','Ecurie':'ecurie','Grange':'grange'}
SPECIAL={'Cantons':('a_relever_composite','Each LOD0 lot is three roof bodies; exact independent access not evidenced'),
'LogeHaute':('hors_perimetre_galerie','Elevated covered gallery, not an independent residence'),
'Boutique':('hors_perimetre_lieu_atteste','Medai item shop attested L034; fictional facade not anonymous'),
'Cabane':('a_relever_annexe_fanon','F005 fisher hut; not canonical; distinctive annex, door check required'),
'Remise':('a_relever_annexe_fanon','F003 port shed; not canonical; door check required'),
'Remise1':('a_relever_annexe_fanon','F003 port shed; not canonical; door check required'),
'Roulotte':('hors_perimetre_mobile','Mobile cart, not a house')}
SOURCE=('jeu/monde/bati.json','jeu/monde/bati.bin','jeu/monde/interieurs_001.json','jeu/monde/quartier.json','jeu/monde/logis.json','jeu/monde/pieces.json','outils/plateau/bati_plan.py','outils/plateau/bati_bourgs.py','outils/plateau/bati_rezeru.py','outils/plateau/bati_tilleul.py','outils/plateau/logis_tilleul.py','outils/plateau/tour_meuniere.py','outils/plateau/bati_maisons.py','docs/cartes/001-v2/donnees/implantations.csv','docs/cartes/001-v2/donnees/reperes.csv','outils/horunka/blender.py')
def assignments(data, names):
 t=ast.parse(data.decode('utf-8-sig'))
 return {n.targets[0].id:ast.literal_eval(n.value) for n in t.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in names}
def point(g,x,y,z):return (g[0]*x+g[1]*y+g[2]*z+g[3],g[4]*x+g[5]*y+g[6]*z+g[7],g[8]*x+g[9]*y+g[10]*z+g[11])
def exact_match(lots,x,z,model):
 m=[(i,b,n,g) for i,b,n,g in lots if model(n) and math.hypot(g[3]-x,g[11]-z)<.01]
 if len(m)!=1:raise ValueError(f'Expected unique model at {x},{z}; got {len(m)}')
 return m[0]
def decode(idx,data):
 if len(data)!=idx['octets'] or idx['plateau']!=1: raise ValueError('invalid LOD0 source')
 lots=[]
 for _,_,ph,_ in idx['secteurs']:
  k,size,num=ph[0]; end=k+size
  for _ in range(num):
   i,nb=struct.unpack_from('<II',data,k); k+=8
   n=idx['noms'][i]; b=idx['banques'][i]
   if not n.endswith('_0'):raise ValueError('LOD0 model')
   for _ in range(nb):
    g=struct.unpack_from('<16f',data,k);k+=64
    lots.append((len(lots),b,n[:-2],g))
  if k!=end:raise ValueError('invalid sector extent')
 return lots
def identity(n,g):return f'X-{n}-{round(g[3]*100):+d}-{round(g[11]*100):+d}'
def base_row(b,n,g):
 sx,sy,sz=math.hypot(g[0],g[8]),g[5],math.hypot(g[2],g[10])
 return dict(model=n,bank=b,game_x=g[3],game_y=g[7],game_z=g[11],angle_rad=math.atan2(g[8],g[0]),sx=sx,sy=sy,sz=sz)
def stable_digest(rows):return hashlib.sha256(''.join(i+'\n' for i in sorted(r['origin'] for r in rows)).encode()).hexdigest()
def audit(root,ref,out):
 def git(*args):return subprocess.check_output(['git','-C',str(root),*args])
 sha=git('rev-parse',ref).decode().strip()
 raw={p:git('show',sha+':'+p) for p in SOURCE}
 addr='jeu/monde/interieurs_001_adresses.json'
 raw[addr]=git('show',sha+':'+addr)
 claimed_ids={x['id'] for x in json.loads(raw[addr])['lieux'].values()}
 for p in git('ls-tree','-r','--name-only',sha,'jeu/monde/interieurs_001_additions').decode().splitlines():
  raw[p]=git('show',sha+':'+p)
  f=json.loads(raw[p]); assert f['format']=='aincrad.interieur/1'
  claimed_ids.add(f['id'])
 idx=json.loads(raw[SOURCE[0]]); lots=decode(idx,raw[SOURCE[1]])
 registry=json.loads(raw[SOURCE[2]])['lieux']
 plan=assignments(raw['outils/plateau/bati_plan.py'],{'QUAIS','JARDINS','PIERRES'})
 prof=assignments(raw['outils/plateau/bati_bourgs.py'],{'TOL','MED'})
 reze=assignments(raw['outils/plateau/bati_rezeru.py'],{'RUE'})['RUE']
 rows=[];used=set()
 def add(row,lot):
  if lot in used:raise ValueError('duplicate LOD0 coverage')
  used.add(lot); rows.append(row)
 for i,c in enumerate(csv.reader(io.StringIO(raw[SOURCE[-3]].decode('utf-8-sig')))):
  if c[0] not in ('toit','tolbana-maison','medai-maison'):continue
  x,z,w,d,a=map(float,c[1:6])
  if w>45:continue
  if x < -3800: family='Reze'
  elif c[0]=='tolbana-maison':family='Tol'
  elif c[0]=='medai-maison':family='Med'
  else:continue
  dx,dz=plan['QUAIS'].get((x,z),(0,0))
  lot,b,n,g=exact_match(lots,x+dx+OFF[0],z+dz+OFF[1],lambda n:n.startswith(family))
  r=base_row(b,n,g);r.update(origin=f'E{i:05d}',proposed_entrance_id=100000+i,region={'Tol':'Tolbana','Med':'Medai','Reze':'Rezeru'}[family],source='implantations.csv / bati_plan._parcelles',provenance='extrapolation_project',known_key='',status='candidat',scope='parcelle',note='Exterior design values only; independent entrance, internal level and walking QA still required.')
  if n in KNOWN:
   k=KNOWN[n];assert k in registry;r.update(status='hors_perimetre_equipe',known_key=k,note='Exact model/centroid in logis_tilleul.LISTE')
  else:
   v=int(n[len(family):]);sx,sy,sz=r['sx'],r['sy'],r['sz']
   bw,bd=BASIS[family]
   if family=='Reze':
    vi,lx,ly,steps=plan['PIERRES'][x];assert vi==v
    lz=5.32; dw=1.641 if v%2 else 1.916;dh=2.34
    r.update(shell_width=17.64*sx,shell_depth=10.64*sz,wall_height=reze[v][0]*sy,role_hint='habitation_pierre',roof=reze[v][3],note='Exterior wall height only. Number of habitable levels must be surveyed; variable threshold and steps source PIERRES.')
   else:
    met,nlev,rez,roof,*_=prof[family.upper()][v];lx=ly=0.;lz=bd/2-.68
    dw=2.86 if met=='grenier' else 1.821 if bw-1.36<15 else 1.6;dh=min(rez-.659,2.753)
    r.update(shell_width=(bw-1.36)*sx,shell_depth=(bd-1.36)*sz,ground_storey_height=rez*sy,upper_storey_height=3.185*sy,storeys=nlev,role_hint=met,roof=roof)
   ax,ay,az=point(g,lx,ly,lz)
   r.update(threshold_x=ax,threshold_y=ay,threshold_z=az,door_width=dw*sx,door_height=dh*sy,outward_x=g[2]/sz,outward_z=g[10]/sz)
  add(r,lot)
 for lot,b,n,g in lots:
  if lot in used:continue
  if re.fullmatch(r'(Tol|Med|Reze)\d+|TolPignon|TolBeffroi',n):raise ValueError(f'unmatched regional parcel {n} {g[3]},{g[11]}')
  if n not in KNOWN and n not in SPECIAL:continue
  if n in KNOWN:
   k=KNOWN[n]; assert k in registry
   status,note='hors_perimetre_equipe','Existing interior: model-specific source logis_tilleul/tour_meuniere/interieurs_001_blender'
  else:k='';status,note=SPECIAL[n]
  r=base_row(b,n,g);r.update(origin=identity(n,g),region='Medai' if n=='Boutique' else 'Confins' if n in ('Cabane','Remise','Remise1') else 'Tolbana',source='bati_plan.bourgs/confins',provenance='fanon_project' if n in ('Cabane','Remise','Remise1') else 'project',status=status,known_key=k,scope='special',note=note)
  add(r,lot)
 excluded=collections.Counter(b+'/'+n for i,b,n,g in lots if i not in used and b in ('vallee','fontainiers','medai','rezeru','confins','theatre','tour'))
 allowed={'confins':{'Soutien','Aqueduc','Vestige','Cadran','Belvedere'},'rezeru':{'Buches','Etabli','MuretSec0','MuretSec1','MuretSec2','MuretSec3','Tombereau','SeuilBois','Treuil'},'tour':{'Tour','Seuil'},'vallee':{'Portique','Bac','Court0','Court1','Court2','Court3','Fontaine','Huche','Muret0','Muret1','Quai0','Quai1','Quai2','Quai3','Table1','Table2','Abreuvoir','Enclos','Meule'},'fontainiers':{'FontaineTilleul','ToileCarmin','Verger'},'medai':{'Claie','Pilastre','Venelle'},'theatre':{'Gradins','Scene'}}
 assert not set(excluded)-{b+'/'+n for b,v in allowed.items() for n in v},'unreviewed model in outside bank'
 q=json.loads(raw[SOURCE[3]]); log=json.loads(raw[SOURCE[4]])
 assert len(q['batis'])==len({p['id'] for p in q['batis']})
 for p in q['batis']:
  k=p['id'];x,z,w,d,a=p['plan']
  rows.append(dict(origin='H-'+k,region='Horunka',model='Maison_'+k,bank='hameau.glb',game_x=x,game_z=z,angle_rad=a,shell_width=w,shell_depth=d,source='quartier.json / logis.json',status='hors_perimetre_equipe' if k in log else 'a_relever_horunka',known_key=k if k in log else '',scope='horunka',provenance='project',note='Horunka independent runtime; existing dedicated logis entry, not a new separated interior.'))
 assert set(log)=={p['id'] for p in q['batis']}
 glb='jeu/art/hameau.glb'; glb_blob=git('rev-parse',sha+':'+glb).decode().strip()
 # Read only JSON chunk, after proving unchanged local file matches selected Git blob.
 if git('hash-object',glb).decode().strip()!=glb_blob:raise ValueError('Horunka GLB differs from ref')
 with (root/glb).open('rb') as f:
  magic,version,length,n,kind=struct.unpack('<4sIIII',f.read(20))
  assert magic==b'glTF' and version==2 and kind==0x4e4f534a and n<2_000_000
  header=json.loads(f.read(n))
 houses={x['name'] for x in header['nodes'] if x.get('name','').startswith('Maison_')}
 assert houses=={'Maison_'+k for k in log}

 assert len({r['origin'] for r in rows})==len(rows)
 proposed={r['proposed_entrance_id'] for r in rows if r['status']=='candidat'}
 assert len(proposed)==sum(r['status']=='candidat' for r in rows)
 assert not proposed.intersection(claimed_ids|{p['id'] for p in registry.values()})
 rows.sort(key=lambda r:r['origin'])
 out.mkdir(parents=True,exist_ok=True)
 fields=list(dict.fromkeys(k for r in rows for k in r))
 with (out/'hors_cite_001.csv').open('w',encoding='utf-8',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=fields);wr.writeheader();wr.writerows(rows)
 report=dict(source_commit=sha,horunka_glb_git_blob=glb_blob,horunka_mesh_nodes=sorted(houses),occupied_ids_checked=len(claimed_ids|{p['id'] for p in registry.values()}),proposed_id_collisions=0,all_lod0_banks=dict(collections.Counter(b for _,b,_,_ in lots)),outside_banks_excluded_models=dict(excluded),source_sha256={p:hashlib.sha256(v).hexdigest() for p,v in raw.items()},lod0_total=len(lots),regional_matches=len(used),horunka=len(q['batis']),counts=dict(collections.Counter(r['status'] for r in rows)),regions={reg:dict(collections.Counter(r['status'] for r in rows if r['region']==reg)) for reg in sorted({r['region'] for r in rows})},origin_sha256=stable_digest(rows),city_baseline_unchanged=19745,finished_new=0)
 (out/'hors_cite_001.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in report.items() if k!='source_sha256'},indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--ref',default='origin/main');p.add_argument('--sortie',type=Path,required=True);a=p.parse_args();audit(a.repo,a.ref,a.sortie)
