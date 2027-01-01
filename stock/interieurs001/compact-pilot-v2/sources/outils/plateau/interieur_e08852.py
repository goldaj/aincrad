"""E08852 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Gabarit de boîtes à compartiments, petite cheville; Boîtes ouvertes et cire inerte; Comptoir à cachets alignés.
"""
import math
ROW={'origin': 'E08852', 'entrance_id': '108852', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+11', 'plan_x': '2396.480000000', 'plan_z': '3185.470000000', 'game_x': '5230.479980469', 'game_y': '0.140120000', 'game_z': '2967.469970703', 'angle_rad': '-2.540501238', 'sx': '1.297777725', 'sy': '0.956479669', 'sz': '0.799137918', 'threshold_x': '5232.793948059', 'threshold_z': '2964.095562439', 'outward_x': '0.565542921', 'outward_z': '-0.824718864', 'shell_width': '21.595021348', 'shell_depth': '8.183172280', 'ground_storey_height': '3.662360651', 'upper_storey_height': '2.974651769', 'storeys': '2', 'door_width': '2.932977659', 'door_height': '2.622667251', 'door_local_x': '0.000000000', 'door_local_z': '4.091586140', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des boîtes de cachets de relais'
SEED=0
WOOD='6e5040'
FLOOR='b08e61'
FLOOR2='6e5040'
WALL='e5d1a5'
ASSETS=[['PosteMetier', 0, -4.8, -2.6297103336000003, [[-0.8799999999999999, 0.36700000000000005, -0.32, 0.085, 0.7340000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.8799999999999999, 0.36700000000000005, 0.32, 0.085, 0.7340000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.8799999999999999, 0.36700000000000005, -0.32, 0.085, 0.7340000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.8799999999999999, 0.36700000000000005, 0.32, 0.085, 0.7340000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.774, 0, 1.9799999999999998, 0.08, 0.86, 'b08e61', 'BOIS', 'bevel'], [-0.65, 0.8840000000000001, -0.13, 0.34, 0.14, 0.23, '6e5040', 'BOIS', 'bevel'], [-0.22, 0.909, 0.13, 0.16, 0.19, 0.16, 'a68e58', 'LAITON', 'seal'], [0.23, 0.8740000000000001, -0.13, 0.22, 0.12, 0.22, '705040', 'GRÈS', 'bowl'], [0.63, 0.8590000000000001, 0.13, 0.32, 0.09, 0.22, 'e5d1a5', 'PLEIN', 'ticket_stack']]], ['RayonsPieces', 0, 4.95, -1.38, [[-0.7599999999999999, 0.76, -0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [-0.7599999999999999, 0.76, 0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [0.7599999999999999, 0.76, -0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [0.7599999999999999, 0.76, 0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [0, 0.2, 0, 1.6199999999999999, 0.065, 0.48000000000000004, 'b08e61', 'BOIS', 'bevel'], [-0.5399999999999999, 0.2787, 0, 0.22440000000000002, 0.09240000000000001, 0.15180000000000002, '6e5040', 'BOIS', 'bevel'], [0.0, 0.2721, 0, 0.1452, 0.0792, 0.1452, '705040', 'GRÈS', 'bowl'], [0.5399999999999999, 0.2622, 0, 0.21120000000000003, 0.0594, 0.1452, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0, 0.69, 0, 1.6199999999999999, 0.065, 0.48000000000000004, 'b08e61', 'BOIS', 'bevel'], [-0.5399999999999999, 0.7918499999999999, 0, 0.1168, 0.1387, 0.1168, 'a68e58', 'LAITON', 'seal'], [0.0, 0.75535, 0, 0.2336, 0.0657, 0.1606, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.5399999999999999, 0.7736, 0, 0.2482, 0.10220000000000001, 0.1679, '6e5040', 'BOIS', 'bevel'], [0, 1.15, 0, 1.6199999999999999, 0.065, 0.48000000000000004, 'b08e61', 'BOIS', 'bevel'], [-0.5399999999999999, 1.2221, 0, 0.1452, 0.0792, 0.1452, '705040', 'GRÈS', 'bowl'], [0.0, 1.2287, 0, 0.22440000000000002, 0.09240000000000001, 0.15180000000000002, '6e5040', 'BOIS', 'bevel'], [0.5399999999999999, 1.2451999999999999, 0, 0.10560000000000001, 0.1254, 0.10560000000000001, 'a68e58', 'LAITON', 'seal']]], ['CommandesRoute', 0, 4.8999999999999995, -3.9097103336, [[-0.735, 0.3905, -0.22499999999999998, 0.085, 0.781, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.735, 0.3905, 0.22499999999999998, 0.085, 0.781, 0.085, '6e5040', 'BOIS', 'bevel'], [0.735, 0.3905, -0.22499999999999998, 0.085, 0.781, 0.085, '6e5040', 'BOIS', 'bevel'], [0.735, 0.3905, 0.22499999999999998, 0.085, 0.781, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.821, 0, 1.69, 0.08, 0.6699999999999999, 'b08e61', 'BOIS', 'bevel'], [-0.48, 0.8835, 0.02, 0.38, 0.045, 0.26, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.05, 0.937, -0.1, 0.128, 0.15200000000000002, 0.128, 'a68e58', 'LAITON', 'seal'], [0.47, 0.8947499999999999, 0.1, 0.24, 0.0675, 0.165, 'e5d1a5', 'PLEIN', 'ticket_stack']]], ['LitFoyer', 1, 4.7, -2.22, [[-0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [-0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0, 0.35, 0, 1.482, 0.1, 2.0500000000000003, 'b08e61', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.402, 0.18, 1.9050000000000002, 'e5d1a5', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.482, 0.52, 0.09, '6e5040', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.382, 0.066, 1.47, '75806e', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'e5d1a5', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -4.8, -1.15, [[-0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [-0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0, 0.41500000000000004, 0, 1.1199999999999999, 0.43, 0.58, '6e5040', 'BOIS', 'bevel'], [0, 0.665, 0, 1.15, 0.07, 0.61, 'b08e61', 'BOIS', 'bevel'], [-0.23, 0.735, 0, 0.4, 0.07, 0.31, 'e5d1a5', 'ETOFFE', 'folded_pack'], [0.24, 0.74, 0, 0.3, 0.08, 0.3, '75806e', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, -4.8, -3.6097103336000003, [[-0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.72, 0, 1.28, 0.08, 0.83, 'b08e61', 'BOIS', 'bevel'], [-0.35000000000000003, 0.78, 0, 0.31, 0.04, 0.3, 'e5d1a5', 'GRÈS', 'plate'], [-0.35000000000000003, 0.806, 0, 0.17, 0.06, 0.16, 'b08e61', 'PLEIN', 'bread'], [0.35000000000000003, 0.78, 0, 0.31, 0.04, 0.3, 'e5d1a5', 'GRÈS', 'plate'], [0.35000000000000003, 0.806, 0, 0.15, 0.06, 0.17, '705040', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '75806e', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', -2.965, -2.6297103336000003, 0.0], ['Pièces et stock', 3.2950000000000004, -1.38, 0.0], ['Comptoir et commande', 3.2099999999999995, -3.9097103336, 0.0], ['Couchage du foyer', 3.1140000000000003, -2.22, 3.662360651], ['Linge et effets personnels', -3.38, -1.15, 3.662360651], ['Repas privé', -3.315, -3.6097103336000003, 3.662360651]]
LAMPS=[[-2.55, -2.62, 2.8063606510000003, 3.360360651, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.8063606510000003, 3.360360651, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 5.93501242, 6.489012419999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 5.93501242, 6.489012419999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
