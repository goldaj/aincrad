"""E06372 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Gabarit de coupe arrondi, plieuse de cartes, coins de cuir; Casiers de feuilles et pochettes; Râtelier à commandes de cartes.
"""
import math
ROW={'origin': 'E06372', 'entrance_id': '106372', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+09', 'plan_x': '1154.740000000', 'plan_z': '2756.990000000', 'game_x': '3988.739990234', 'game_y': '0.669999957', 'game_z': '2538.989990234', 'angle_rad': '3.003886177', 'sx': '0.655000018', 'sy': '0.960419178', 'sz': '1.225000002', 'threshold_x': '3987.879022369', 'threshold_z': '2532.777364502', 'outward_x': '-0.137271666', 'outward_z': '-0.990533437', 'shell_width': '10.899200305', 'shell_depth': '12.544000025', 'ground_storey_height': '3.677445033', 'upper_storey_height': '2.986903644', 'storeys': '2', 'door_width': '1.480300041', 'door_height': '2.633469386', 'door_local_x': '0.000000000', 'door_local_z': '6.272000012', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des pochettes de cartes de sentier'
SEED=1
WOOD='74503b'
FLOOR='be925f'
FLOOR2='74503b'
WALL='e3d3aa'
ASSETS=[['PosteMetier', 0, 3.6500000822, -2.869555859575, [[-0.825, 0.36100000000000004, -0.295, 0.085, 0.7220000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [-0.825, 0.36100000000000004, 0.295, 0.085, 0.7220000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [0.825, 0.36100000000000004, -0.295, 0.085, 0.7220000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [0.825, 0.36100000000000004, 0.295, 0.085, 0.7220000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.762, 0, 1.8699999999999999, 0.08, 0.8099999999999999, 'be925f', 'BOIS', 'bevel'], [-0.65, 0.8520000000000001, -0.13, 0.39, 0.1, 0.26, '513d32', 'ETOFFE', 'folded_pack'], [-0.22, 0.8370000000000001, 0.13, 0.3, 0.07, 0.27, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.23, 0.867, -0.13, 0.38, 0.13, 0.24, 'be925f', 'BOIS', 'bevel'], [0.63, 0.8270000000000001, 0.13, 0.28, 0.05, 0.05, '74503b', 'BOIS', 'awl_handle']]], ['RayonsPieces', 0, -3.8000000822, -1.38, [[-0.7499999999999999, 0.775, -0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [-0.7499999999999999, 0.775, 0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [0.7499999999999999, 0.775, -0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [0.7499999999999999, 0.775, 0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [0, 0.2, 0, 1.5999999999999999, 0.065, 0.48000000000000004, 'be925f', 'BOIS', 'bevel'], [-0.5333333333333333, 0.269, 0, 0.2847, 0.073, 0.1898, '513d32', 'ETOFFE', 'folded_pack'], [0.0, 0.27995000000000003, 0, 0.2774, 0.0949, 0.1752, 'be925f', 'BOIS', 'bevel'], [0.5333333333333333, 0.25075000000000003, 0, 0.20440000000000003, 0.0365, 0.0365, '74503b', 'BOIS', 'awl_handle'], [0, 0.69, 0, 1.5999999999999999, 0.065, 0.48000000000000004, 'be925f', 'BOIS', 'bevel'], [-0.5333333333333333, 0.7455999999999999, 0, 0.198, 0.046200000000000005, 0.17820000000000003, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.0, 0.7389999999999999, 0, 0.18480000000000002, 0.033, 0.033, '74503b', 'BOIS', 'awl_handle'], [0.5333333333333333, 0.7555, 0, 0.2574, 0.066, 0.1716, '513d32', 'ETOFFE', 'folded_pack'], [0, 1.15, 0, 1.5999999999999999, 0.065, 0.48000000000000004, 'be925f', 'BOIS', 'bevel'], [-0.5333333333333333, 1.2299499999999999, 0, 0.2774, 0.0949, 0.1752, 'be925f', 'BOIS', 'bevel'], [0.0, 1.2189999999999999, 0, 0.2847, 0.073, 0.1898, '513d32', 'ETOFFE', 'folded_pack'], [0.5333333333333333, 1.2080499999999998, 0, 0.219, 0.051100000000000007, 0.1971, 'e3d3aa', 'PLEIN', 'ticket_stack']]], ['CommandesRoute', 0, -3.7500000822, -4.149555859575, [[-0.645, 0.3865, -0.235, 0.085, 0.773, 0.085, '74503b', 'BOIS', 'bevel'], [-0.645, 0.3865, 0.235, 0.085, 0.773, 0.085, '74503b', 'BOIS', 'bevel'], [0.645, 0.3865, -0.235, 0.085, 0.773, 0.085, '74503b', 'BOIS', 'bevel'], [0.645, 0.3865, 0.235, 0.085, 0.773, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.813, 0, 1.51, 0.08, 0.69, 'be925f', 'BOIS', 'bevel'], [-0.48, 0.8755, 0.02, 0.38, 0.045, 0.26, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.05, 0.905, -0.1, 0.30400000000000005, 0.10400000000000001, 0.192, 'be925f', 'BOIS', 'bevel'], [0.47, 0.8905, 0.1, 0.2925, 0.07500000000000001, 0.195, '513d32', 'ETOFFE', 'folded_pack']]], ['LitFoyer', 1, -3.5500000822, -2.22, [[-0.623, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [-0.623, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [0.623, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [0.623, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [0, 0.35, 0, 1.466, 0.1, 2.0500000000000003, 'be925f', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.386, 0.18, 1.9050000000000002, 'e3d3aa', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.466, 0.52, 0.09, '74503b', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3659999999999999, 0.066, 1.47, '657d7c', 'ETOFFE', 'quilt'], [-0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'e3d3aa', 'ETOFFE', 'pillow'], [0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'e3d3aa', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, 3.6500000822, -1.15, [[-0.49549999999999994, 0.1, -0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [-0.49549999999999994, 0.1, 0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [0.49549999999999994, 0.1, -0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [0.49549999999999994, 0.1, 0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [0, 0.4075, 0, 1.1409999999999998, 0.415, 0.58, '74503b', 'BOIS', 'bevel'], [0, 0.65, 0, 1.1709999999999998, 0.07, 0.61, 'be925f', 'BOIS', 'bevel'], [-0.23, 0.7200000000000001, 0, 0.4, 0.07, 0.31, 'e3d3aa', 'ETOFFE', 'folded_pack'], [0.24, 0.7250000000000001, 0, 0.3, 0.08, 0.3, '513d32', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, 3.6500000822, -3.849555859575, [[-0.5700000000000001, 0.34, -0.305, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [-0.5700000000000001, 0.34, 0.305, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [0.5700000000000001, 0.34, -0.305, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [0.5700000000000001, 0.34, 0.305, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.72, 0, 1.36, 0.08, 0.83, 'be925f', 'BOIS', 'bevel'], [-0.31500000000000006, 0.78, 0, 0.31, 0.04, 0.3, 'e3d3aa', 'GRÈS', 'plate'], [-0.31500000000000006, 0.806, 0, 0.17, 0.06, 0.16, 'be925f', 'PLEIN', 'bread'], [0.31500000000000006, 0.78, 0, 0.31, 0.04, 0.3, 'e3d3aa', 'GRÈS', 'plate'], [0.31500000000000006, 0.806, 0, 0.15, 0.06, 0.17, '513d32', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '657d7c', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', 1.8700000822000002, -2.869555859575, 0.0], ['Pièces et stock', -2.1550000822, -1.38, 0.0], ['Comptoir et commande', -2.1500000822, -4.149555859575, 0.0], ['Couchage du foyer', -1.9720000822000001, -2.22, 3.677445033], ['Linge et effets personnels', 2.2195000822, -1.15, 3.677445033], ['Repas privé', 2.1250000822, -3.849555859575, 3.677445033]]
LAMPS=[[-2.55, -2.62, 2.821445033, 3.375445033, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.821445033, 3.375445033, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 5.962348677, 6.516348676999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 5.962348677, 6.516348676999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
