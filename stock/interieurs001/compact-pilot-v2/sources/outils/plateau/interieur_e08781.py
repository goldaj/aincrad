"""E08781 V2d source-only. Distinct artisan role; conservative extents locked to V1.
No Blender export or native/art claim. Each descriptor bounds actual primitive geometry.
"""
from types import SimpleNamespace
ROW={'origin': 'E08781', 'entrance_id': '108781', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+11', 'plan_x': '-2075.730000000', 'plan_z': '3174.740000000', 'game_x': '758.270019531', 'game_y': '0.153039992', 'game_z': '2956.739990234', 'angle_rad': '2.599667919', 'sx': '0.654999977', 'sy': '0.930276692', 'sz': '0.781896559', 'threshold_x': '756.205168457', 'threshold_z': '2953.310284119', 'outward_x': '-0.515785900', 'outward_z': '-0.856717518', 'shell_width': '10.899199620', 'shell_depth': '8.006620760', 'ground_storey_height': '3.749945345', 'upper_storey_height': '2.893160512', 'storeys': '2', 'door_width': '1.480299948', 'door_height': '2.550818689', 'door_local_x': '0.000000000', 'door_local_z': '4.003310380', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
WOOD='855c40';EDGE='a27d54';LEATHER='6b4437';BRASS='b49a62';LINEN='e3d8bd';PAPER='efe2bc';RED='784e40';OLIVE='69754b';BED='586b69'
def box(x,y,z,w,h,d,c,mat):return (x,y,z,w,h,d,c,mat)
def table(w,d,h=.82):
 return [box(x,(h-.08)/2,z,.085,h-.08,.085,WOOD,'BOIS') for x in (-w/2+.11,w/2-.11) for z in (-d/2+.11,d/2-.11)]+[box(0,h-.04,0,w,.08,d,EDGE,'BOIS')]
def craft():
 b=table(2.2,.9);b += [box(-.70,.85,0,.42,.06,.36,LEATHER,'ETOFFE'),box(-.70,.91,0,.36,.06,.31,LEATHER,'ETOFFE'),box(-.1,.88,-.10,.48,.12,.32,WOOD,'BOIS'),box(-.1,1.02,-.10,.34,.16,.08,BRASS,'LAITON'),box(.55,.88,.12,.37,.11,.26,LEATHER,'ETOFFE'),box(.55,.95,.12,.19,.035,.18,PAPER,'PLEIN'),box(.55,.98,.12,.09,.03,.025,BRASS,'LAITON')];return b
def stock():
 w,d,h=1.65,.55,1.58;b=[box(x,h/2,z,.085,h,.085,WOOD,'BOIS') for x in(-w/2+.06,w/2-.06) for z in(-d/2+.06,d/2-.06)]
 for y in (.22,.73,1.27):
  b+=[box(0,y,0,w,.07,d,EDGE,'BOIS')]
  for i in range(3):b+=[box(-.53+i*.53,y+.12,-.02,.37,.17,.35,[LEATHER,PAPER,OLIVE][i],'ETOFFE')]
 return b
def counter():
 b=table(1.75,.72,.92);b += [box(-.44,.95,.06,.52,.06,.32,PAPER,'PLEIN'),box(.2,.97,-.08,.32,.10,.26,WOOD,'BOIS'),box(.2,1.05,-.08,.08,.08,.08,RED,'ETOFFE'),box(.55,.96,.08,.32,.075,.22,LEATHER,'ETOFFE')];return b
def bed():
 w,d=1.52,2.1;b=[box(x,.18,z,.12,.36,.12,WOOD,'BOIS') for x in(-.65,.65)for z in(-.89,.89)];b += [box(0,.35,0,w,.12,d,WOOD,'BOIS'),box(0,.51,0,1.42,.20,1.98,LINEN,'ETOFFE'),box(0,.64,.12,1.40,.06,1.64,BED,'ETOFFE'),box(0,.70,-.70,1.12,.12,.37,LINEN,'ETOFFE'),box(0,.61,-1.0,1.52,.62,.10,EDGE,'BOIS')];return b
def linen():
 b=[box(x,.10,z,.10,.2,.1,WOOD,'BOIS') for x in(-.50,.50)for z in(-.23,.23)];b += [box(0,.43,0,1.20,.50,.60,WOOD,'BOIS'),box(0,.72,0,1.26,.08,.64,EDGE,'BOIS'),box(-.28,.77,0,.46,.05,.38,LINEN,'ETOFFE'),box(-.28,.82,0,.40,.05,.32,OLIVE,'ETOFFE'),box(.33,.80,0,.32,.10,.26,LEATHER,'ETOFFE')];return b
def meal():
 b=table(1.4,.85,.76);b += [box(-.34,.78,0,.33,.04,.30,PAPER,'PLEIN'),box(-.34,.83,0,.19,.06,.18,EDGE,'BOIS'),box(.35,.78,0,.33,.04,.30,PAPER,'PLEIN'),box(.35,.83,0,.18,.06,.16,LEATHER,'ETOFFE'),box(0,.84,-.23,.18,.12,.17,OLIVE,'ETOFFE')];return b
# Coordinates are independent of donor and chosen at full asset size; y is the level, not a rescaling.
ASSETS=[('EtabliEtuis','Poste de fabrication',0,-3.65,-2.62,craft),('RayonsPieces','Pièces et stock',0,3.8,-1.38,stock),('CommandesRoute','Comptoir et commande',0,3.75,-3.90,counter),('LitFoyer','Couchage du foyer',1,3.65,-2.22,bed),('MalleVoyage','Linge et effets personnels',1,-3.65,-1.15,linen),('RepasFoyer','Repas privé',1,-3.65,-3.60,meal)]
# Planned stations are clear side approaches, not centres of occupied volumes.
STATIONS=[('Entrée et métier',0,0.,-1.72),('Poste de fabrication',0,-1.9,-2.62),('Pièces et stock',0,2.35,-1.38),('Comptoir et commande',0,2.2,-3.9),('Couchage du foyer',1,1.95,-2.22),('Linge et effets personnels',1,-2.2,-1.15),('Repas privé',1,-2.1,-3.60)]


old=SimpleNamespace(ASSETS=ASSETS,craft=craft,stock=stock,counter=counter,bed=bed,linen=linen,meal=meal)
import math

def shape(b,kind='bevel',*args):return (*b,kind,*args)
def base(make):return [shape(b,'bevel' if b[7] in ('BOIS','ETOFFE') else 'box') for b in make()]
def add(x,y,z,w,h,d,c,mat,kind='bevel',*args):return (x,y,z,w,h,d,c,mat,kind,*args)
def craft():
 b=base(old.craft); b[5]=shape(old.craft()[5],'bevel');b[6]=shape(old.craft()[6],'bevel')
 # Folding jig fork, replacing the plain brass volume; upright strips and cross cap touch only.
 j=b.pop(8);x,y,z,w,h,d,c,mat,*_=j
 b += [add(x-w/2+.033,y,z,.066,h,d,c,mat,'bevel'),add(x+w/2-.033,y,z,.066,h,d,c,mat,'bevel')]
 # Two fork uprights stop below cap, cap covers full width. Avoid positive overlap.
 for i in (-2,-1):
  q=b[i]; b[i]=(*q[:1],y-.018,*q[2:4],h-.036,*q[5:])
 b+=[add(x,y+h/2-.018,z,w,.036,d,c,mat,'bevel')]
 # Thin sewn-border stitched segments on the upper hide; all lie above actual hide face, 0.3mm compressed.
 for xx in (-.845,-.795,-.745,-.695,-.645,-.595,-.545):
  b+=[add(xx,.941,-.121,.028,.0026,.0048,'cbad77','ETOFFE','stitch'),add(xx,.941,.121,.028,.0026,.0048,'cbad77','ETOFFE','stitch')]
 # Scribed folds and narrow latch on ticket case; small brass fastener remains below jig top.
 for xx in (.42,.48,.54,.60,.66):b+=[add(xx,.936,.228,.026,.004,.004,'cbad77','ETOFFE','stitch')]
 # Distinct spool, awl, carved handle laid on worktable in untouched area, no floating tools.
 b+=[add(.85,.875,-.28,.13,.11,.13,EDGE,'BOIS','spool'),add(.32,.844,-.28,.24,.048,.045,WOOD,'BOIS','awl_handle'),add(.49,.838,-.28,.10,.036,.028,BRASS,'LAITON','awl_tip')]
 return b
def stock():
 b=base(old.stock)
 # Each old parcel envelope becomes shaped leather/ticket stack; no new cross-slot boundaries.
 for i,q in enumerate(b):
  if q[7]=='ETOFFE':b[i]=(*q[:8],'ticket_stack' if q[6]==PAPER else 'folded_pack')
 return b
def counter():
 b=base(old.counter)
 # Ticket ledger stack with pages and cover, recessed order-pad, carved wooden seal and leather pouch.
 b[5]=(*b[5][:8],'ticket_stack');b[6]=(*b[6][:8],'bevel');b[7]=(*b[7][:8],'seal');b[8]=(*b[8][:8],'folded_pack')
 return b
def bed():
 b=base(old.bed)
 # Shorten cloth to leave 15mm separation to pillow; bottom remains actual mattress y=.61.
 q=b[6];b[6]=(*q[:2],(.94-.50)/2,*q[3:5],1.44,*q[6:8],'quilt')
 q=b[7];b[7]=(q[0],.67,*q[2:8],'pillow')
 return b
def linen():
 b=base(old.linen)
 for i in (6,7,8):b[i]=(*b[i][:8],'folded_pack')
 return b
def meal():
 b=base(old.meal)
 # Hollow turned earthenware plates and small bowl, two distinct small rolls seated on floor of plate.
 # Replace plate envelope (.33,.04,.30) with exact radial limit .15, no larger footprint.
 for i in (5,7):b[i]=(*b[i][:8],'plate')
 for i in (6,8):
  q=b[i];b[i]=(q[0],.806,*q[2:8],'bread')
 q=b[9];b[9]=(q[0],.83,q[2],q[3],.14,*q[5:8],'bowl')
 return b
ASSETS=[(*a[:-1],fn) for a,fn in zip(old.ASSETS,(craft,stock,counter,bed,linen,meal))]

def draw(m,q):
 import maillage
 from profils import tour
 x,y,z,w,h,d,c,mat,kind,*args=q;M=getattr(maillage,'ÉTOFFE' if mat=='ETOFFE' else mat)
 if kind=='box':m.bloc((x,y,z),(w,h,d),c,M);return
 if kind in ('bevel','pillow'):
  m.taille_douce((x,y,z),(w,h,d),c,M,k=1 if h>max(w,d) else 0,coupe=min(.022 if kind=='bevel' else .04,w*.15,h*.32,d*.15));return
 if kind=='stitch':m.fut((x-w/2,y,z),(x+w/2,y,z),min(h,d)/2,min(h,d)/2,c,M,n=6);return
 if kind in ('ticket_stack','folded_pack'):
  # Closed, individually bevelled thickness layers; abutting without positive overlap.
  layers=7 if kind=='ticket_stack' else 3
  for i in range(layers):
   yy=y-h/2+h*(i+.5)/layers;color=c if i in (0,layers-1) or kind=='folded_pack' else 'e9d8b2'
   m.taille_douce((x,yy,z),(w*(1-.025*(i%2)),h/layers,d*(1-.02*(i%2))),color,M,k=0,coupe=min(.008,h/layers*.22));
  return
 if kind in ('seal','spool','awl_handle','awl_tip'):
  if kind.startswith('awl'):
   m.fut((x-w/2,y,z),(x+w/2,y,z),min(h,d)/2,min(h,d)/2*(.15 if kind=='awl_tip' else .72),c,M,n=12);return
  r=min(w,d)/2;profile=[(-h/2,r*.88),(-h*.37,r),(-h*.22,r*.55),(h*.22,r*.55),(h*.37,r),(h/2,r*.88)]
  tour(m,(x,y,z),profile,c,M,24,boucher=True);return
 if kind in ('plate','bowl'):
  r=min(w,d)/2;profile=[(-h/2,r*.58),(-h*.30,r*.72),(h*.26,r*.96),(h/2,r),(h/2,r*.83),(h*.12,r*.74),(-h*.10,r*.52)]
  tour(m,(x,y,z),profile,'c3a778' if kind=='plate' else '77896c',maillage.GRÈS,32,boucher=True)
  # Exact tour(boucher=True) already closes the inner floor; no second disc.
  return
 if kind=='bread':m.boule((x,y,z),(w/2,h/2,d/2),c,maillage.PLEIN,n=18,etages=8);return
 if kind=='quilt':
  # Fabric volume with shallow drape. Piecewise ruled top, closed matching underside, no mattress crossing.
  nx,nz=12,16;top=[];bot=[]
  for i in range(nx+1):
   a=i/nx;tr=[];br=[]
   for j in range(nz+1):
    b=j/nz;xx=x+(a-.5)*w;zz=z+(b-.5)*d;yy=y+h/2-h*.38*(math.sin(a*math.tau*2)**2)*(math.sin(b*math.pi)**2);tr.append((xx,yy,zz));br.append((xx,y-h/2,zz))
   top.append(tr);bot.append(br)
  for i in range(nx):
   for j in range(nz):m.face([top[i][j],top[i][j+1],top[i+1][j+1],top[i+1][j]],c,M);m.face([bot[i][j],bot[i+1][j],bot[i+1][j+1],bot[i][j+1]],c,M)
  for i in range(nx):
   for j in (0,nz):m.face([bot[i][j],top[i][j],top[i+1][j],bot[i+1][j]] if j==0 else [bot[i+1][j],top[i+1][j],top[i][j],bot[i][j]],c,M)
  for j in range(nz):
   for i in (0,nx):m.face([bot[i][j+1],top[i][j+1],top[i][j],bot[i][j]] if i==0 else [bot[i][j],top[i][j],top[i][j+1],bot[i][j+1]],c,M)
  return
 raise ValueError(kind)

def lamp_specs(H,U):
 # Lowest lower slab surface H-.306; upper ceiling face H+U-.152 away from beams/crossbars.
 lo=H-.306;hi=H+U-.152
 return [(-2.55,-2.62,lo-.55,lo+.004,.44,'ffca81',2.24,5.45,1.151),(2.55,-2.05,lo-.55,lo+.004,.44,'ffd39b',2.02,5.15,.823),(-3.05,-2.05,hi-.55,hi+.004,.42,'f6cf9e',1.80,4.85,.713),(3.05,-2.05,hi-.55,hi+.004,.42,'ffd49a',1.73,4.65,.661)]
def construire():
 import interieurs_001_batch_tronc_v2 as V2
 import interieurs_001_batch_tronc as T
 s=T.MaisonSpec.from_row(ROW);name='Atelier des étuis cousus de billets de route';pal=('e0cba6','dfc9ad'); state=V2.configurer_coque(s,0,pal,WOOD)
 d=T.Interieur(s.id,name,'Porte de '+name,s.seuil,s.dehors,ambiance='logis',recul=2.3)
 d.plan.update(superpose=True,court=name[:26],largeur_entree=max(.48,min(1.32,s.dw*.43)),largeur_sortie=max(.48,min(1.32,s.dw*.43)),portee=3.45,accueil=1.72,orientation_accueil=math.atan2(-3.65,2.62-1.72),eclairage={'fond':pal[0],'ambiant':'d9d5c7','energie':.32,'brume':pal[0],'densite':.0019,'lueur':.34})
 V2.coque_batch(d,pal,WOOD,('9f7d55','bc9668'),('98714f','b48c61'))
 from charpente_logis import suspension
 for lamp in lamp_specs(s.ground,s.upper):
  x,z,haut,plafond,taille,teinte,niveau,rayon,mouvement=lamp;suspension(d,x,z,haut,plafond,taille=taille,teinte=teinte,niveau=niveau,rayon=rayon,mouvement=mouvement)
 for key,title,i,x,z,make in ASSETS:
  def build(m,make=make):
   for q in make():draw(m,q)
  T.poser_auto(d,key,build,x,z,state['level_y'][i])
 entries=[]
 for i,(title,level,x,z) in enumerate(STATIONS):
  y=state['level_y'][level];target=(x+(1 if x<0 else -1),y+.8,z) if i else (-3.65,y+.85,-2.62);entries.append((title,'entree' if i==0 else 'station'+str(i),x,z,y,target))
 T.chemin(d,entries,state['vols']);return d
# No exporter or executable entrypoint until authorization.
