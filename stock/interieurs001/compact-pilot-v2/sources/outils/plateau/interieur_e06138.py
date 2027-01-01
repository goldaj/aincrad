"""E06138 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Petite presse à nœud, bobines de jute, cachets de colis; Trois casiers d’écheveaux et bobines; Comptoir à trois plateaux de reçus.
"""
import math
ROW={'origin': 'E06138', 'entrance_id': '106138', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+09', 'plan_x': '1628.680000000', 'plan_z': '2716.550000000', 'game_x': '4462.680175781', 'game_y': '0.719999969', 'game_z': '2498.550048828', 'angle_rad': '-2.883807522', 'sx': '0.690555566', 'sy': '0.967173934', 'sz': '1.081896567', 'threshold_x': '4464.092364807', 'threshold_z': '2493.193773804', 'outward_x': '0.254939496', 'outward_z': '-0.966957007', 'shell_width': '11.490844624', 'shell_depth': '11.078620850', 'ground_storey_height': '3.703308993', 'upper_storey_height': '3.007910935', 'storeys': '2', 'door_width': '1.560655580', 'door_height': '2.651990927', 'door_local_x': '0.000000000', 'door_local_z': '5.539310425', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des sceaux de cordelettes'
SEED=0
WOOD='8d6143'
FLOOR='d0ad73'
FLOOR2='8d6143'
WALL='dfcd9f'
ASSETS=[['PosteMetier', 0, -3.72099740048, -2.78896000495, [[-0.9450000000000002, 0.35500000000000004, -0.315, 0.085, 0.7100000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.9450000000000002, 0.35500000000000004, 0.315, 0.085, 0.7100000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0.9450000000000002, 0.35500000000000004, -0.315, 0.085, 0.7100000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0.9450000000000002, 0.35500000000000004, 0.315, 0.085, 0.7100000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.75, 0, 2.1100000000000003, 0.08, 0.85, 'd0ad73', 'BOIS', 'bevel'], [-0.65, 0.87, -0.13, 0.23, 0.16, 0.23, 'd0ad73', 'BOIS', 'spool'], [-0.22, 0.89, 0.13, 0.15, 0.2, 0.15, 'b88f55', 'LAITON', 'seal'], [0.23, 0.81, -0.13, 0.25, 0.04, 0.25, '6d4837', 'ETOFFE', 'ring'], [0.63, 0.8300000000000001, 0.13, 0.32, 0.08, 0.23, 'dfcd9f', 'PLEIN', 'ticket_stack']]], ['RayonsPieces', 0, 3.87099740048, -1.38, [[-0.725, 0.76, -0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [-0.725, 0.76, 0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0.725, 0.76, -0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0.725, 0.76, 0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0, 0.2, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 0.2853, 0, 0.15180000000000002, 0.10560000000000001, 0.15180000000000002, 'd0ad73', 'BOIS', 'spool'], [0.0, 0.2457, 0, 0.165, 0.026400000000000003, 0.165, '6d4837', 'ETOFFE', 'ring'], [0.5166666666666667, 0.2589, 0, 0.21120000000000003, 0.05280000000000001, 0.15180000000000002, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0, 0.69, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 0.7954999999999999, 0, 0.1095, 0.146, 0.1095, 'b88f55', 'LAITON', 'seal'], [0.0, 0.7516999999999999, 0, 0.2336, 0.0584, 0.1679, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.5166666666666667, 0.7808999999999999, 0, 0.1679, 0.1168, 0.1679, 'd0ad73', 'BOIS', 'spool'], [0, 1.15, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 1.1957, 0, 0.165, 0.026400000000000003, 0.165, '6d4837', 'ETOFFE', 'ring'], [0.0, 1.2352999999999998, 0, 0.15180000000000002, 0.10560000000000001, 0.15180000000000002, 'd0ad73', 'BOIS', 'spool'], [0.5166666666666667, 1.2485, 0, 0.099, 0.132, 0.099, 'b88f55', 'LAITON', 'seal']]], ['CommandesRoute', 0, 3.82099740048, -4.06896000495, [[-0.73, 0.3825, -0.22499999999999998, 0.085, 0.765, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.73, 0.3825, 0.22499999999999998, 0.085, 0.765, 0.085, '8d6143', 'BOIS', 'bevel'], [0.73, 0.3825, -0.22499999999999998, 0.085, 0.765, 0.085, '8d6143', 'BOIS', 'bevel'], [0.73, 0.3825, 0.22499999999999998, 0.085, 0.765, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.8049999999999999, 0, 1.68, 0.08, 0.6699999999999999, 'd0ad73', 'BOIS', 'bevel'], [-0.48, 0.8674999999999999, 0.02, 0.38, 0.045, 0.26, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.05, 0.925, -0.1, 0.12, 0.16000000000000003, 0.12, 'b88f55', 'LAITON', 'seal'], [0.47, 0.875, 0.1, 0.24, 0.06, 0.17250000000000001, 'dfcd9f', 'PLEIN', 'ticket_stack']]], ['LitFoyer', 1, 3.62099740048, -2.22, [[-0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [-0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0, 0.35, 0, 1.45, 0.1, 2.0500000000000003, 'd0ad73', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.3699999999999999, 0.18, 1.9050000000000002, 'dfcd9f', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.45, 0.52, 0.09, '8d6143', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3499999999999999, 0.066, 1.47, '74845e', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'dfcd9f', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -3.72099740048, -1.15, [[-0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [-0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0, 0.4, 0, 1.1199999999999999, 0.39999999999999997, 0.58, '8d6143', 'BOIS', 'bevel'], [0, 0.635, 0, 1.15, 0.07, 0.61, 'd0ad73', 'BOIS', 'bevel'], [-0.23, 0.705, 0, 0.4, 0.07, 0.31, 'dfcd9f', 'ETOFFE', 'folded_pack'], [0.24, 0.71, 0, 0.3, 0.08, 0.3, '74845e', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, -3.72099740048, -3.7689600049500003, [[-0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.72, 0, 1.28, 0.08, 0.83, 'd0ad73', 'BOIS', 'bevel'], [-0.28, 0.78, 0, 0.31, 0.04, 0.3, 'dfcd9f', 'GRÈS', 'plate'], [-0.28, 0.806, 0, 0.17, 0.06, 0.16, 'd0ad73', 'PLEIN', 'bread'], [0.28, 0.78, 0, 0.31, 0.04, 0.3, 'dfcd9f', 'GRÈS', 'plate'], [0.28, 0.806, 0, 0.15, 0.06, 0.17, '6d4837', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '74845e', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', -1.82099740048, -2.78896000495, 0.0], ['Pièces et stock', 2.2509974004799997, -1.38, 0.0], ['Comptoir et commande', 2.13599740048, -4.06896000495, 0.0], ['Couchage du foyer', 2.05099740048, -2.22, 3.703308993], ['Linge et effets personnels', -2.30099740048, -1.15, 3.703308993], ['Repas privé', -2.23599740048, -3.7689600049500003, 3.703308993]]
LAMPS=[[-2.55, -2.62, 2.8473089929999995, 3.401308993, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.8473089929999995, 3.401308993, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.009219928, 6.563219928, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.009219928, 6.563219928, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
