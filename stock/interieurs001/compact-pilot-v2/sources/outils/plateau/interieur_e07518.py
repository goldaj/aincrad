"""E07518 original compact artisan pilot, noncanonical. Source-only, no native/art pass.
Métier étroit à rubans, baguette de tension, teintes; Écheveaux et bandes roulées; Présentoir à codes de teinte.
"""
import math
ROW={'origin': 'E07518', 'entrance_id': '107518', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+10', 'plan_x': '-601.910000000', 'plan_z': '2952.120000000', 'game_x': '2232.090087891', 'game_y': '0.429999977', 'game_z': '2734.120117188', 'angle_rad': '0.412421299', 'sx': '1.428333302', 'sy': '0.935605764', 'sz': '0.819827580', 'threshold_x': '2230.407602234', 'threshold_z': '2737.965685120', 'outward_x': '-0.400828781', 'outward_z': '0.916152983', 'shell_width': '23.767466151', 'shell_depth': '8.395034415', 'ground_storey_height': '3.582434472', 'upper_storey_height': '2.909733927', 'storeys': '2', 'door_width': '3.228033263', 'door_height': '2.565431006', 'door_local_x': '0.000000000', 'door_local_z': '4.197517207', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Atelier des bandeaux de repérage'
SEED=0
WOOD='72543d'
FLOOR='cfab75'
FLOOR2='72543d'
WALL='e0d1ad'
ASSETS=[['PosteMetier', 0, -4.8, -2.641362751025, [[-0.9250000000000002, 0.36100000000000004, -0.32, 0.085, 0.7220000000000001, 0.085, '72543d', 'BOIS', 'bevel'], [-0.9250000000000002, 0.36100000000000004, 0.32, 0.085, 0.7220000000000001, 0.085, '72543d', 'BOIS', 'bevel'], [0.9250000000000002, 0.36100000000000004, -0.32, 0.085, 0.7220000000000001, 0.085, '72543d', 'BOIS', 'bevel'], [0.9250000000000002, 0.36100000000000004, 0.32, 0.085, 0.7220000000000001, 0.085, '72543d', 'BOIS', 'bevel'], [0, 0.762, 0, 2.0700000000000003, 0.08, 0.86, 'cfab75', 'BOIS', 'bevel'], [-0.65, 0.907, -0.13, 0.18, 0.21, 0.18, '72543d', 'BOIS', 'spool'], [-0.22, 0.8520000000000001, 0.13, 0.31, 0.1, 0.28, '536d74', 'ETOFFE', 'folded_pack'], [0.23, 0.8220000000000001, -0.13, 0.21, 0.04, 0.21, '754d42', 'ETOFFE', 'ring'], [0.63, 0.8420000000000001, 0.13, 0.34, 0.08, 0.15, 'cfab75', 'BOIS', 'bevel']]], ['RayonsPieces', 0, 4.95, -1.38, [[-0.715, 0.77, -0.21499999999999997, 0.075, 1.54, 0.075, '72543d', 'BOIS', 'bevel'], [-0.715, 0.77, 0.21499999999999997, 0.075, 1.54, 0.075, '72543d', 'BOIS', 'bevel'], [0.715, 0.77, -0.21499999999999997, 0.075, 1.54, 0.075, '72543d', 'BOIS', 'bevel'], [0.715, 0.77, 0.21499999999999997, 0.075, 1.54, 0.075, '72543d', 'BOIS', 'bevel'], [0, 0.2, 0, 1.53, 0.065, 0.5299999999999999, 'cfab75', 'BOIS', 'bevel'], [-0.51, 0.3018, 0, 0.1188, 0.1386, 0.1188, '72543d', 'BOIS', 'spool'], [0.0, 0.2457, 0, 0.1386, 0.026400000000000003, 0.1386, '754d42', 'ETOFFE', 'ring'], [0.51, 0.2589, 0, 0.22440000000000002, 0.05280000000000001, 0.099, 'cfab75', 'BOIS', 'bevel'], [0, 0.69, 0, 1.53, 0.065, 0.5299999999999999, 'cfab75', 'BOIS', 'bevel'], [-0.51, 0.7589999999999999, 0, 0.2263, 0.073, 0.20440000000000003, '536d74', 'ETOFFE', 'folded_pack'], [0.0, 0.7516999999999999, 0, 0.2482, 0.0584, 0.1095, 'cfab75', 'BOIS', 'bevel'], [0.51, 0.7991499999999999, 0, 0.1314, 0.1533, 0.1314, '72543d', 'BOIS', 'spool'], [0, 1.15, 0, 1.53, 0.065, 0.5299999999999999, 'cfab75', 'BOIS', 'bevel'], [-0.51, 1.1957, 0, 0.1386, 0.026400000000000003, 0.1386, '754d42', 'ETOFFE', 'ring'], [0.0, 1.2517999999999998, 0, 0.1188, 0.1386, 0.1188, '72543d', 'BOIS', 'spool'], [0.51, 1.2154999999999998, 0, 0.2046, 0.066, 0.18480000000000002, '536d74', 'ETOFFE', 'folded_pack']]], ['CommandesRoute', 0, 4.8999999999999995, -3.9213627510249998, [[-0.665, 0.3865, -0.21499999999999997, 0.085, 0.773, 0.085, '72543d', 'BOIS', 'bevel'], [-0.665, 0.3865, 0.21499999999999997, 0.085, 0.773, 0.085, '72543d', 'BOIS', 'bevel'], [0.665, 0.3865, -0.21499999999999997, 0.085, 0.773, 0.085, '72543d', 'BOIS', 'bevel'], [0.665, 0.3865, 0.21499999999999997, 0.085, 0.773, 0.085, '72543d', 'BOIS', 'bevel'], [0, 0.813, 0, 1.55, 0.08, 0.6499999999999999, 'cfab75', 'BOIS', 'bevel'], [-0.48, 0.8755, 0.02, 0.38, 0.045, 0.26, 'e0d1ad', 'PLEIN', 'ticket_stack'], [0.05, 0.893, -0.1, 0.248, 0.08000000000000002, 0.22400000000000003, '536d74', 'ETOFFE', 'folded_pack'], [0.47, 0.883, 0.1, 0.255, 0.06, 0.11249999999999999, 'cfab75', 'BOIS', 'bevel']]], ['LitFoyer', 1, 4.7, -2.22, [[-0.623, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '72543d', 'BOIS', 'bevel'], [-0.623, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '72543d', 'BOIS', 'bevel'], [0.623, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '72543d', 'BOIS', 'bevel'], [0.623, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '72543d', 'BOIS', 'bevel'], [0, 0.35, 0, 1.466, 0.1, 2.0500000000000003, 'cfab75', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.386, 0.18, 1.9050000000000002, 'e0d1ad', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.466, 0.52, 0.09, '72543d', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3659999999999999, 0.066, 1.47, '536d74', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'e0d1ad', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -4.8, -1.15, [[-0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '72543d', 'BOIS', 'bevel'], [-0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '72543d', 'BOIS', 'bevel'], [0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '72543d', 'BOIS', 'bevel'], [0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '72543d', 'BOIS', 'bevel'], [0, 0.4075, 0, 1.1199999999999999, 0.415, 0.58, '72543d', 'BOIS', 'bevel'], [0, 0.65, 0, 1.15, 0.07, 0.61, 'cfab75', 'BOIS', 'bevel'], [-0.23, 0.7200000000000001, 0, 0.4, 0.07, 0.31, 'e0d1ad', 'ETOFFE', 'folded_pack'], [0.24, 0.7250000000000001, 0, 0.3, 0.08, 0.3, '536d74', 'ETOFFE', 'folded_pack']]], ['RepasPrive', 1, -4.8, -3.621362751025, [[-0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '72543d', 'BOIS', 'bevel'], [-0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '72543d', 'BOIS', 'bevel'], [0.53, 0.34, -0.305, 0.085, 0.68, 0.085, '72543d', 'BOIS', 'bevel'], [0.53, 0.34, 0.305, 0.085, 0.68, 0.085, '72543d', 'BOIS', 'bevel'], [0, 0.72, 0, 1.28, 0.08, 0.83, 'cfab75', 'BOIS', 'bevel'], [-0.31500000000000006, 0.78, 0, 0.31, 0.04, 0.3, 'e0d1ad', 'GRÈS', 'plate'], [-0.31500000000000006, 0.806, 0, 0.17, 0.06, 0.16, 'cfab75', 'PLEIN', 'bread'], [0.31500000000000006, 0.78, 0, 0.31, 0.04, 0.3, 'e0d1ad', 'GRÈS', 'plate'], [0.31500000000000006, 0.806, 0, 0.15, 0.06, 0.17, '754d42', 'PLEIN', 'bread'], [0, 0.8300000000000001, -0.24, 0.16, 0.14, 0.16, '536d74', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et métier', 0.0, -1.72, 0.0], ['Poste de fabrication', -2.92, -2.641362751025, 0.0], ['Pièces et stock', 3.3400000000000003, -1.38, 0.0], ['Comptoir et commande', 3.2799999999999994, -3.9213627510249998, 0.0], ['Couchage du foyer', 3.1220000000000003, -2.22, 3.582434472], ['Linge et effets personnels', -3.38, -1.15, 3.582434472], ['Repas privé', -3.315, -3.621362751025, 3.582434472]]
LAMPS=[[-2.55, -2.62, 2.726434472, 3.280434472, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.726434472, 3.280434472, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 5.790168399000001, 6.344168399, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 5.790168399000001, 6.344168399, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
