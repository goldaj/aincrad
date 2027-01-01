"""E07739 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Gabarit de montage, bras de tôle et anneaux; Petites lanternes inertes séparées; Comptoir à montures commandées.
"""
import math
ROW={'origin': 'E07739', 'entrance_id': '107739', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+10', 'plan_x': '-1629.930000000', 'plan_z': '2994.420000000', 'game_x': '1204.069946289', 'game_y': '0.374320000', 'game_z': '2776.419921875', 'angle_rad': '-2.510830690', 'sx': '0.662222243', 'sy': '0.949095607', 'sz': '0.975862078', 'threshold_x': '1207.016632690', 'threshold_z': '2772.384926147', 'outward_x': '0.589760275', 'outward_z': '-0.807578367', 'shell_width': '11.019378118', 'shell_depth': '9.992827682', 'ground_storey_height': '3.634087078', 'upper_storey_height': '2.951687337', 'storeys': '2', 'door_width': '1.496622268', 'door_height': '2.602420154', 'door_local_x': '0.000000000', 'door_local_z': '4.996413841', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des mini-lanternes de sac'
SEED=1
WOOD='674d39'
FLOOR='b48b60'
FLOOR2='674d39'
WALL='e7d2a4'
ASSETS=[['PosteMetier', 0, 3.66442141976, -2.72924138071, [[-0.9600000000000001, 0.36700000000000005, -0.295, 0.085, 0.7340000000000001, 0.085, '674d39', 'BOIS', 'bevel'], [-0.9600000000000001, 0.36700000000000005, 0.295, 0.085, 0.7340000000000001, 0.085, '674d39', 'BOIS', 'bevel'], [0.9600000000000001, 0.36700000000000005, -0.295, 0.085, 0.7340000000000001, 0.085, '674d39', 'BOIS', 'bevel'], [0.9600000000000001, 0.36700000000000005, 0.295, 0.085, 0.7340000000000001, 0.085, '674d39', 'BOIS', 'bevel'], [0, 0.774, 0, 2.14, 0.08, 0.8099999999999999, 'b48b60', 'BOIS', 'bevel'], [-0.65, 0.8315, -0.13, 0.26, 0.035, 0.26, 'be9b60', 'LAITON', 'ring'], [-0.22, 0.894, 0.13, 0.22, 0.16, 0.22, 'b48b60', 'GRÈS', 'bowl'], [0.23, 0.909, -0.13, 0.13, 0.19, 0.13, 'be9b60', 'LAITON', 'seal'], [0.63, 0.894, 0.13, 0.33, 0.16, 0.2, '674d39', 'BOIS', 'bevel']]], ['RayonsPieces', 0, -3.81442141976, -1.38, [[-0.72, 0.78, -0.2, 0.075, 1.56, 0.075, '674d39', 'BOIS', 'bevel'], [-0.72, 0.78, 0.2, 0.075, 1.56, 0.075, '674d39', 'BOIS', 'bevel'], [0.72, 0.78, -0.2, 0.075, 1.56, 0.075, '674d39', 'BOIS', 'bevel'], [0.72, 0.78, 0.2, 0.075, 1.56, 0.075, '674d39', 'BOIS', 'bevel'], [0, 0.2, 0, 1.54, 0.065, 0.5, 'b48b60', 'BOIS', 'bevel'], [-0.5133333333333333, 0.24527500000000002, 0, 0.1898, 0.025550000000000003, 0.1898, 'be9b60', 'LAITON', 'ring'], [0.0, 0.30185, 0, 0.0949, 0.1387, 0.0949, 'be9b60', 'LAITON', 'seal'], [0.5133333333333333, 0.2909, 0, 0.2409, 0.1168, 0.146, '674d39', 'BOIS', 'bevel'], [0, 0.69, 0, 1.54, 0.065, 0.5, 'b48b60', 'BOIS', 'bevel'], [-0.5133333333333333, 0.7752999999999999, 0, 0.1452, 0.10560000000000001, 0.1452, 'b48b60', 'GRÈS', 'bowl'], [0.0, 0.7752999999999999, 0, 0.21780000000000002, 0.10560000000000001, 0.132, '674d39', 'BOIS', 'bevel'], [0.5133333333333333, 0.7340499999999999, 0, 0.1716, 0.023100000000000002, 0.1716, 'be9b60', 'LAITON', 'ring'], [0, 1.15, 0, 1.54, 0.065, 0.5, 'b48b60', 'BOIS', 'bevel'], [-0.5133333333333333, 1.25185, 0, 0.0949, 0.1387, 0.0949, 'be9b60', 'LAITON', 'seal'], [0.0, 1.1952749999999999, 0, 0.1898, 0.025550000000000003, 0.1898, 'be9b60', 'LAITON', 'ring'], [0.5133333333333333, 1.2409, 0, 0.1606, 0.1168, 0.1606, 'b48b60', 'GRÈS', 'bowl']]], ['CommandesRoute', 0, -3.76442141976, -4.00924138071, [[-0.705, 0.3905, -0.235, 0.085, 0.781, 0.085, '674d39', 'BOIS', 'bevel'], [-0.705, 0.3905, 0.235, 0.085, 0.781, 0.085, '674d39', 'BOIS', 'bevel'], [0.705, 0.3905, -0.235, 0.085, 0.781, 0.085, '674d39', 'BOIS', 'bevel'], [0.705, 0.3905, 0.235, 0.085, 0.781, 0.085, '674d39', 'BOIS', 'bevel'], [0, 0.821, 0, 1.63, 0.08, 0.69, 'b48b60', 'BOIS', 'bevel'], [-0.48, 0.8835, 0.02, 0.38, 0.045, 0.26, 'e7d2a4', 'PLEIN', 'ticket_stack'], [0.05, 0.937, -0.1, 0.10400000000000001, 0.15200000000000002, 0.10400000000000001, 'be9b60', 'LAITON', 'seal'], [0.47, 0.874125, 0.1, 0.195, 0.026250000000000002, 0.195, 'be9b60', 'LAITON', 'ring']]], ['LitFoyer', 1, -3.56442141976, -2.22, [[-0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '674d39', 'BOIS', 'bevel'], [-0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '674d39', 'BOIS', 'bevel'], [0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '674d39', 'BOIS', 'bevel'], [0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '674d39', 'BOIS', 'bevel'], [0, 0.35, 0, 1.482, 0.1, 2.0500000000000003, 'b48b60', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.402, 0.18, 1.9050000000000002, 'e7d2a4', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.482, 0.52, 0.09, '674d39', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.382, 0.066, 1.47, '716255', 'ETOFFE', 'quilt'], [-0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'e7d2a4', 'ETOFFE', 'pillow'], [0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'e7d2a4', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, 3.66442141976, -1.15, [[-0.49549999999999994, 0.1, -0.215, 0.09, 0.2, 0.09, '674d39', 'BOIS', 'bevel'], [-0.49549999999999994, 0.1, 0.215, 0.09, 0.2, 0.09, '674d39', 'BOIS', 'bevel'], [0.49549999999999994, 0.1, -0.215, 0.09, 0.2, 0.09, '674d39', 'BOIS', 'bevel'], [0.49549999999999994, 0.1, 0.215, 0.09, 0.2, 0.09, '674d39', 'BOIS', 'bevel'], [0, 0.41500000000000004, 0, 1.1409999999999998, 0.43, 0.58, '674d39', 'BOIS', 'bevel'], [0, 0.665, 0, 1.1709999999999998, 0.07, 0.61, 'b48b60', 'BOIS', 'bevel'], [-0.23, 0.735, 0, 0.4, 0.07, 0.31, 'e7d2a4', 'ETOFFE', 'folded_pack'], [0.24, 0.74, 0, 0.3, 0.08, 0.3, '694d3e', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, 3.66442141976, -3.70924138071, [[-0.5700000000000001, 0.34, -0.305, 0.085, 0.68, 0.085, '674d39', 'BOIS', 'bevel'], [-0.5700000000000001, 0.34, 0.305, 0.085, 0.68, 0.085, '674d39', 'BOIS', 'bevel'], [0.5700000000000001, 0.34, -0.305, 0.085, 0.68, 0.085, '674d39', 'BOIS', 'bevel'], [0.5700000000000001, 0.34, 0.305, 0.085, 0.68, 0.085, '674d39', 'BOIS', 'bevel'], [0, 0.72, 0, 1.36, 0.08, 0.83, 'b48b60', 'BOIS', 'bevel'], [-0.35000000000000003, 0.78, 0, 0.31, 0.04, 0.3, 'e7d2a4', 'GRÈS', 'plate'], [-0.35000000000000003, 0.806, 0, 0.17, 0.06, 0.16, 'b48b60', 'PLEIN', 'bread'], [0.35000000000000003, 0.78, 0, 0.31, 0.04, 0.3, 'e7d2a4', 'GRÈS', 'plate'], [0.35000000000000003, 0.806, 0, 0.15, 0.06, 0.17, '694d3e', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '716255', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', 1.74942141976, -2.72924138071, 0.0], ['Pièces et stock', -2.19942141976, -1.38, 0.0], ['Comptoir et commande', -2.1044214197600004, -4.00924138071, 0.0], ['Couchage du foyer', -1.97842141976, -2.22, 3.634087078], ['Linge et effets personnels', 2.23392141976, -1.15, 3.634087078], ['Repas privé', 2.13942141976, -3.70924138071, 3.634087078]]
LAMPS=[[-2.55, -2.62, 2.7780870779999995, 3.332087078, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.7780870779999995, 3.332087078, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 5.8837744149999995, 6.437774414999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 5.8837744149999995, 6.437774414999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
