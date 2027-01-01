"""E06649 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Étaux à encoches, charnières en bois, rubans; Casier à plumiers ouverts; Comptoir de mesures et commandes.
"""
import math
ROW={'origin': 'E06649', 'entrance_id': '106649', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '827.590000000', 'plan_z': '2802.750000000', 'game_x': '3661.590087891', 'game_y': '0.620000005', 'game_z': '2584.750000000', 'angle_rad': '2.598969778', 'sx': '1.014999975', 'sy': '0.978492677', 'sz': '0.810344823', 'threshold_x': '3659.447628937', 'threshold_z': '2581.197003479', 'outward_x': '-0.516383884', 'outward_z': '-0.856357218', 'shell_width': '16.889599577', 'shell_depth': '8.297930982', 'ground_storey_height': '3.746648461', 'upper_storey_height': '3.043112226', 'storeys': '2', 'door_width': '2.293899943', 'door_height': '2.683026921', 'door_local_x': '0.000000000', 'door_local_z': '4.148965491', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des plumiers de messager'
SEED=1
WOOD='785d43'
FLOOR='b99a72'
FLOOR2='785d43'
WALL='ecdbbf'
ASSETS=[['PosteMetier', 0, 4.368847994839999, -2.63602206221, [[-0.875, 0.35500000000000004, -0.325, 0.085, 0.7100000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [-0.875, 0.35500000000000004, 0.325, 0.085, 0.7100000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [0.875, 0.35500000000000004, -0.325, 0.085, 0.7100000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [0.875, 0.35500000000000004, 0.325, 0.085, 0.7100000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.75, 0, 1.97, 0.08, 0.87, 'b99a72', 'BOIS', 'bevel'], [-0.65, 0.8450000000000001, -0.13, 0.4, 0.11, 0.14, '613c30', 'ETOFFE', 'folded_pack'], [-0.22, 0.8300000000000001, 0.13, 0.32, 0.08, 0.19, 'b99a72', 'BOIS', 'bevel'], [0.23, 0.8500000000000001, -0.13, 0.14, 0.12, 0.14, 'a98c53', 'BOIS', 'spool'], [0.63, 0.8150000000000001, 0.13, 0.26, 0.05, 0.05, '785d43', 'BOIS', 'awl_handle']]], ['RayonsPieces', 0, -4.51884799484, -1.38, [[-0.7449999999999999, 0.775, -0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [-0.7449999999999999, 0.775, 0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [0.7449999999999999, 0.775, -0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [0.7449999999999999, 0.775, 0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [0, 0.2, 0, 1.5899999999999999, 0.065, 0.47000000000000003, 'b99a72', 'BOIS', 'bevel'], [-0.5299999999999999, 0.27265, 0, 0.292, 0.0803, 0.10220000000000001, '613c30', 'ETOFFE', 'folded_pack'], [0.0, 0.2763, 0, 0.10220000000000001, 0.0876, 0.10220000000000001, 'a98c53', 'BOIS', 'spool'], [0.5299999999999999, 0.25075000000000003, 0, 0.1898, 0.0365, 0.0365, '785d43', 'BOIS', 'awl_handle'], [0, 0.69, 0, 1.5899999999999999, 0.065, 0.47000000000000003, 'b99a72', 'BOIS', 'bevel'], [-0.5299999999999999, 0.7488999999999999, 0, 0.21120000000000003, 0.05280000000000001, 0.1254, 'b99a72', 'BOIS', 'bevel'], [0.0, 0.7389999999999999, 0, 0.1716, 0.033, 0.033, '785d43', 'BOIS', 'awl_handle'], [0.5299999999999999, 0.7587999999999999, 0, 0.264, 0.0726, 0.09240000000000001, '613c30', 'ETOFFE', 'folded_pack'], [0, 1.15, 0, 1.5899999999999999, 0.065, 0.47000000000000003, 'b99a72', 'BOIS', 'bevel'], [-0.5299999999999999, 1.2263, 0, 0.10220000000000001, 0.0876, 0.10220000000000001, 'a98c53', 'BOIS', 'spool'], [0.0, 1.2226499999999998, 0, 0.292, 0.0803, 0.10220000000000001, '613c30', 'ETOFFE', 'folded_pack'], [0.5299999999999999, 1.2116999999999998, 0, 0.2336, 0.0584, 0.1387, 'b99a72', 'BOIS', 'bevel']]], ['CommandesRoute', 0, -4.468847994839999, -3.9160220622099997, [[-0.725, 0.3825, -0.20999999999999996, 0.085, 0.765, 0.085, '785d43', 'BOIS', 'bevel'], [-0.725, 0.3825, 0.20999999999999996, 0.085, 0.765, 0.085, '785d43', 'BOIS', 'bevel'], [0.725, 0.3825, -0.20999999999999996, 0.085, 0.765, 0.085, '785d43', 'BOIS', 'bevel'], [0.725, 0.3825, 0.20999999999999996, 0.085, 0.765, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.8049999999999999, 0, 1.67, 0.08, 0.6399999999999999, 'b99a72', 'BOIS', 'bevel'], [-0.48, 0.8674999999999999, 0.02, 0.38, 0.045, 0.26, 'ecdbbf', 'PLEIN', 'ticket_stack'], [0.05, 0.889, -0.1, 0.32000000000000006, 0.08800000000000001, 0.11200000000000002, '613c30', 'ETOFFE', 'folded_pack'], [0.47, 0.89, 0.1, 0.10500000000000001, 0.09, 0.10500000000000001, 'a98c53', 'BOIS', 'spool']]], ['LitFoyer', 1, -4.26884799484, -2.22, [[-0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [-0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [0, 0.35, 0, 1.45, 0.1, 2.0500000000000003, 'b99a72', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.3699999999999999, 0.18, 1.9050000000000002, 'ecdbbf', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.45, 0.52, 0.09, '785d43', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3499999999999999, 0.066, 1.47, '7a6854', 'ETOFFE', 'quilt'], [-0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'ecdbbf', 'ETOFFE', 'pillow'], [0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'ecdbbf', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, 4.368847994839999, -1.15, [[-0.5165, 0.1, -0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [-0.5165, 0.1, 0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [0.5165, 0.1, -0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [0.5165, 0.1, 0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [0, 0.4, 0, 1.1829999999999998, 0.39999999999999997, 0.58, '785d43', 'BOIS', 'bevel'], [0, 0.635, 0, 1.2129999999999999, 0.07, 0.61, 'b99a72', 'BOIS', 'bevel'], [-0.23, 0.705, 0, 0.4, 0.07, 0.31, 'ecdbbf', 'ETOFFE', 'folded_pack'], [0.24, 0.71, 0, 0.3, 0.08, 0.3, '613c30', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, 4.368847994839999, -3.61602206221, [[-0.5700000000000001, 0.34, -0.305, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [-0.5700000000000001, 0.34, 0.305, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0.5700000000000001, 0.34, -0.305, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0.5700000000000001, 0.34, 0.305, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.72, 0, 1.36, 0.08, 0.83, 'b99a72', 'BOIS', 'bevel'], [-0.28, 0.78, 0, 0.31, 0.04, 0.3, 'ecdbbf', 'GRÈS', 'plate'], [-0.28, 0.806, 0, 0.17, 0.06, 0.16, 'b99a72', 'PLEIN', 'bread'], [0.28, 0.78, 0, 0.31, 0.04, 0.3, 'ecdbbf', 'GRÈS', 'plate'], [0.28, 0.806, 0, 0.15, 0.06, 0.17, '613c30', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '7a6854', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', 2.5388479948399993, -2.63602206221, 0.0], ['Pièces et stock', -2.87884799484, -1.38, 0.0], ['Comptoir et commande', -2.7888479948399993, -3.9160220622099997, 0.0], ['Couchage du foyer', -2.69884799484, -2.22, 3.746648461], ['Linge et effets personnels', 2.9173479948399996, -1.15, 3.746648461], ['Repas privé', 2.8438479948399995, -3.61602206221, 3.746648461]]
LAMPS=[[-2.55, -2.62, 2.8906484609999996, 3.444648461, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.8906484609999996, 3.444648461, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.087760686999999, 6.641760686999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.087760686999999, 6.641760686999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
def draw(m,q):
 import maillage
 from profils import tour,cercle
 x,y,z,w,h,d,c,mat,kind,*args=q;M=getattr(maillage,'ÉTOFFE' if mat=='ETOFFE' else mat)
 if kind=='ring':
  ep=h/2;radius=min(w,d)/2-ep
  if radius<=ep:raise ValueError('ring too small')
  cercle(m,(x,y,z),radius,ep,c,M,32,frontal=False,pans=8);return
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

def construire():
 import interieurs_001_batch_tronc_v2 as V2
 import interieurs_001_batch_tronc as T
 from charpente_logis import suspension
 s=T.MaisonSpec.from_row(ROW);state=V2.configurer_coque(s,SEED,(WALL,WALL),WOOD)
 d=T.Interieur(s.id,NAME,'Porte de '+NAME,s.seuil,s.dehors,ambiance='logis',recul=2.3)
 hero=ASSETS[0];yaw=math.atan2(hero[2],-hero[3]-1.72)
 d.plan.update(superpose=True,court=NAME[:26],largeur_entree=max(.48,min(1.32,s.dw*.43)),largeur_sortie=max(.48,min(1.32,s.dw*.43)),portee=3.45,accueil=1.72,orientation_accueil=yaw,eclairage={'fond':WALL,'ambiant':'d9d5c7','energie':.32,'brume':WALL,'densite':.0019,'lueur':.34})
 V2.coque_batch(d,(WALL,WALL),WOOD,(FLOOR,FLOOR2),(FLOOR2,FLOOR))
 for lamp in LAMPS:
  x,z,haut,plafond,taille,teinte,niveau,rayon,mouvement=lamp;suspension(d,x,z,haut,plafond,taille=taille,teinte=teinte,niveau=niveau,rayon=rayon,mouvement=mouvement)
 for key,level,x,z,descs in ASSETS:
  def build(m,descs=descs):
   for q in descs:draw(m,q)
  T.poser_auto(d,key,build,x,z,state['level_y'][level])
 entries=[]
 for i,(title,x,z,y) in enumerate(STATIONS):
  if i==0:target=(hero[2],.80,hero[3])
  else:
   obj=ASSETS[i-1];target=(obj[2],y+.80,obj[3])
  entries.append((title,'entree' if i==0 else 'station'+str(i),x,z,y,target))
 T.chemin(d,entries,state['vols']);return d
# Source-only; no automatic export.
