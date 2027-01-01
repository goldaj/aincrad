"""E07755 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Petit poinçon et étiquettes à cordes, support de gravure; Casiers de plaques et ficelles; Comptoir de tri de commandes.
"""
import math
ROW={'origin': 'E07755', 'entrance_id': '107755', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1338.850000000', 'plan_z': '2997.220000000', 'game_x': '4172.850097656', 'game_y': '0.370000005', 'game_z': '2779.219970703', 'angle_rad': '-0.194080612', 'sx': '1.240000011', 'sy': '0.952475727', 'sz': '0.812068936', 'threshold_x': '4173.651988297', 'threshold_z': '2783.299702759', 'outward_x': '0.192864490', 'outward_z': '0.981225401', 'shell_width': '20.633600175', 'shell_depth': '8.315585907', 'ground_storey_height': '3.647029557', 'upper_storey_height': '2.962199510', 'storeys': '2', 'door_width': '2.802400024', 'door_height': '2.611688442', 'door_local_x': '0.000000000', 'door_local_z': '4.157792954', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des étiquettes de coffre'
SEED=0
WOOD='7a5841'
FLOOR='ba9b69'
FLOOR2='7a5841'
WALL='e9d8b7'
ASSETS=[['PosteMetier', 0, -4.8, -2.636993083085, [[-0.855, 0.35500000000000004, -0.33, 0.085, 0.7100000000000001, 0.085, '7a5841', 'BOIS', 'bevel'], [-0.855, 0.35500000000000004, 0.33, 0.085, 0.7100000000000001, 0.085, '7a5841', 'BOIS', 'bevel'], [0.855, 0.35500000000000004, -0.33, 0.085, 0.7100000000000001, 0.085, '7a5841', 'BOIS', 'bevel'], [0.855, 0.35500000000000004, 0.33, 0.085, 0.7100000000000001, 0.085, '7a5841', 'BOIS', 'bevel'], [0, 0.75, 0, 1.93, 0.08, 0.88, 'ba9b69', 'BOIS', 'bevel'], [-0.65, 0.8350000000000001, -0.13, 0.28, 0.09, 0.19, 'e9d8b7', 'PLEIN', 'ticket_stack'], [-0.22, 0.88, 0.13, 0.13, 0.18, 0.13, 'b8a16b', 'LAITON', 'seal'], [0.23, 0.8200000000000001, -0.13, 0.33, 0.06, 0.23, '4d4741', 'ETOFFE', 'folded_pack'], [0.63, 0.8075, 0.13, 0.25, 0.035, 0.035, 'b8a16b', 'FER', 'awl_tip']]], ['RayonsPieces', 0, 4.95, -1.38, [[-0.735, 0.765, -0.195, 0.075, 1.53, 0.075, '7a5841', 'BOIS', 'bevel'], [-0.735, 0.765, 0.195, 0.075, 1.53, 0.075, '7a5841', 'BOIS', 'bevel'], [0.735, 0.765, -0.195, 0.075, 1.53, 0.075, '7a5841', 'BOIS', 'bevel'], [0.735, 0.765, 0.195, 0.075, 1.53, 0.075, '7a5841', 'BOIS', 'bevel'], [0, 0.2, 0, 1.57, 0.065, 0.49000000000000005, 'ba9b69', 'BOIS', 'bevel'], [-0.5233333333333333, 0.2622, 0, 0.18480000000000002, 0.0594, 0.1254, 'e9d8b7', 'PLEIN', 'ticket_stack'], [0.0, 0.2523, 0, 0.21780000000000002, 0.0396, 0.15180000000000002, '4d4741', 'ETOFFE', 'folded_pack'], [0.5233333333333333, 0.24405000000000002, 0, 0.165, 0.023100000000000002, 0.023100000000000002, 'b8a16b', 'FER', 'awl_tip'], [0, 0.69, 0, 1.57, 0.065, 0.49000000000000005, 'ba9b69', 'BOIS', 'bevel'], [-0.5233333333333333, 0.7881999999999999, 0, 0.0949, 0.1314, 0.0949, 'b8a16b', 'LAITON', 'seal'], [0.0, 0.7352749999999999, 0, 0.1825, 0.025550000000000003, 0.025550000000000003, 'b8a16b', 'FER', 'awl_tip'], [0.5233333333333333, 0.75535, 0, 0.20440000000000003, 0.0657, 0.1387, 'e9d8b7', 'PLEIN', 'ticket_stack'], [0, 1.15, 0, 1.57, 0.065, 0.49000000000000005, 'ba9b69', 'BOIS', 'bevel'], [-0.5233333333333333, 1.2023, 0, 0.21780000000000002, 0.0396, 0.15180000000000002, '4d4741', 'ETOFFE', 'folded_pack'], [0.0, 1.2122, 0, 0.18480000000000002, 0.0594, 0.1254, 'e9d8b7', 'PLEIN', 'ticket_stack'], [0.5233333333333333, 1.2418999999999998, 0, 0.0858, 0.1188, 0.0858, 'b8a16b', 'LAITON', 'seal']]], ['CommandesRoute', 0, 4.8999999999999995, -3.916993083085, [[-0.745, 0.3825, -0.21499999999999997, 0.085, 0.765, 0.085, '7a5841', 'BOIS', 'bevel'], [-0.745, 0.3825, 0.21499999999999997, 0.085, 0.765, 0.085, '7a5841', 'BOIS', 'bevel'], [0.745, 0.3825, -0.21499999999999997, 0.085, 0.765, 0.085, '7a5841', 'BOIS', 'bevel'], [0.745, 0.3825, 0.21499999999999997, 0.085, 0.765, 0.085, '7a5841', 'BOIS', 'bevel'], [0, 0.8049999999999999, 0, 1.71, 0.08, 0.6499999999999999, 'ba9b69', 'BOIS', 'bevel'], [-0.48, 0.8674999999999999, 0.02, 0.38, 0.045, 0.26, 'e9d8b7', 'PLEIN', 'ticket_stack'], [0.05, 0.859, -0.1, 0.2, 0.028000000000000004, 0.028000000000000004, 'b8a16b', 'FER', 'awl_tip'], [0.47, 0.9125, 0.1, 0.0975, 0.135, 0.0975, 'b8a16b', 'LAITON', 'seal']]], ['LitFoyer', 1, 4.7, -2.22, [[-0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '7a5841', 'BOIS', 'bevel'], [-0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '7a5841', 'BOIS', 'bevel'], [0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '7a5841', 'BOIS', 'bevel'], [0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '7a5841', 'BOIS', 'bevel'], [0, 0.35, 0, 1.45, 0.1, 2.0500000000000003, 'ba9b69', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.3699999999999999, 0.18, 1.9050000000000002, 'e9d8b7', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.45, 0.52, 0.09, '7a5841', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3499999999999999, 0.066, 1.47, '727c56', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'e9d8b7', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -4.8, -1.15, [[-0.506, 0.1, -0.215, 0.09, 0.2, 0.09, '7a5841', 'BOIS', 'bevel'], [-0.506, 0.1, 0.215, 0.09, 0.2, 0.09, '7a5841', 'BOIS', 'bevel'], [0.506, 0.1, -0.215, 0.09, 0.2, 0.09, '7a5841', 'BOIS', 'bevel'], [0.506, 0.1, 0.215, 0.09, 0.2, 0.09, '7a5841', 'BOIS', 'bevel'], [0, 0.4, 0, 1.162, 0.39999999999999997, 0.58, '7a5841', 'BOIS', 'bevel'], [0, 0.635, 0, 1.192, 0.07, 0.61, 'ba9b69', 'BOIS', 'bevel'], [-0.23, 0.705, 0, 0.4, 0.07, 0.31, 'e9d8b7', 'ETOFFE', 'folded_pack'], [0.24, 0.71, 0, 0.3, 0.08, 0.3, '727c56', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, -4.8, -3.616993083085, [[-0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '7a5841', 'BOIS', 'bevel'], [-0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '7a5841', 'BOIS', 'bevel'], [0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '7a5841', 'BOIS', 'bevel'], [0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '7a5841', 'BOIS', 'bevel'], [0, 0.72, 0, 1.28, 0.08, 0.83, 'ba9b69', 'BOIS', 'bevel'], [-0.28, 0.78, 0, 0.31, 0.04, 0.3, 'e9d8b7', 'GRÈS', 'plate'], [-0.28, 0.806, 0, 0.17, 0.06, 0.16, 'ba9b69', 'PLEIN', 'bread'], [0.28, 0.78, 0, 0.31, 0.04, 0.3, 'e9d8b7', 'GRÈS', 'plate'], [0.28, 0.806, 0, 0.15, 0.06, 0.17, '4d4741', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '727c56', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', -2.9899999999999998, -2.636993083085, 0.0], ['Pièces et stock', 3.3200000000000003, -1.38, 0.0], ['Comptoir et commande', 3.1999999999999993, -3.916993083085, 0.0], ['Couchage du foyer', 3.1300000000000003, -2.22, 3.647029557], ['Linge et effets personnels', -3.359, -1.15, 3.647029557], ['Repas privé', -3.315, -3.616993083085, 3.647029557]]
LAMPS=[[-2.55, -2.62, 2.791029557, 3.345029557, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.791029557, 3.345029557, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 5.907229067, 6.461229067, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 5.907229067, 6.461229067, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
