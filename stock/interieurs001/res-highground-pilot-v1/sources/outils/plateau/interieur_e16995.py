"""E16995 original high-ground residential pilot, noncanonical. Source-only, no native/art pass.
petit gabarit circulaire et brins; étagères de paniers en tailles; couche, effets et repas.
"""
import math
ROW={'origin': 'E16995', 'entrance_id': '116995', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+16', 'plan_x': '1694.960000000', 'plan_z': '4483.090000000', 'game_x': '4528.959960938', 'game_y': '-1.469999909', 'game_z': '4265.089843750', 'angle_rad': '3.030066108', 'sx': '0.862222203', 'sy': '1.107502699', 'sz': '0.934482748', 'threshold_x': '4528.427461929', 'threshold_z': '4260.335016785', 'outward_x': '-0.111295492', 'outward_z': '-0.993787358', 'shell_width': '14.347377456', 'shell_depth': '9.569103336', 'ground_storey_height': '4.240627834', 'upper_storey_height': '3.444333394', 'storeys': '2', 'door_width': '1.948622178', 'door_height': '3.036772400', 'door_local_x': '0.000000000', 'door_local_z': '4.784551668', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Logis des tresseurs de paniers'
SEED=0
WOOD='8d6143'
FLOOR='d0ad73'
FLOOR2='8d6143'
WALL='dfcd9f'
ASSETS=[['SalonMetier', 0, -4.87810833504, -2.70593654168, [[-0.9450000000000002, 0.34500000000000003, -0.315, 0.085, 0.6900000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.9450000000000002, 0.34500000000000003, 0.315, 0.085, 0.6900000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0.9450000000000002, 0.34500000000000003, -0.315, 0.085, 0.6900000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0.9450000000000002, 0.34500000000000003, 0.315, 0.085, 0.6900000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.73, 0, 2.1100000000000003, 0.08, 0.85, 'd0ad73', 'BOIS', 'bevel'], [-0.65, 0.79, -0.13, 0.28, 0.04, 0.28, '6d4837', 'ETOFFE', 'ring'], [-0.22, 0.8300000000000001, 0.13, 0.21, 0.12, 0.21, 'b88f55', 'GRÈS', 'bowl'], [0.23, 0.8400000000000001, -0.13, 0.34, 0.14, 0.23, 'd0ad73', 'BOIS', 'opencrate'], [0.63, 0.8250000000000001, 0.13, 0.16, 0.11, 0.16, '8d6143', 'BOIS', 'spool'], [-0.45, 0.779, -0.32, 0.26, 0.018, 0.036, 'b88f55', 'BOIS', 'bevel'], [0.45, 0.779, 0.32, 0.26, 0.018, 0.036, 'b88f55', 'BOIS', 'bevel']]], ['ReserveFoyer', 0, 5.028108335040001, -1.38, [[-0.725, 0.76, -0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [-0.725, 0.76, 0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0.725, 0.76, -0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0.725, 0.76, 0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0, 0.2, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 0.2457, 0, 0.18480000000000002, 0.026400000000000003, 0.18480000000000002, '6d4837', 'ETOFFE', 'ring'], [0.0, 0.2787, 0, 0.22440000000000002, 0.09240000000000001, 0.15180000000000002, 'd0ad73', 'BOIS', 'opencrate'], [0.5166666666666667, 0.26880000000000004, 0, 0.10560000000000001, 0.0726, 0.10560000000000001, '8d6143', 'BOIS', 'spool'], [0, 0.69, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 0.7662999999999999, 0, 0.1533, 0.0876, 0.1533, 'b88f55', 'GRÈS', 'bowl'], [0.0, 0.7626499999999999, 0, 0.1168, 0.0803, 0.1168, '8d6143', 'BOIS', 'spool'], [0.5166666666666667, 0.7370999999999999, 0, 0.20440000000000003, 0.0292, 0.20440000000000003, '6d4837', 'ETOFFE', 'ring'], [0, 1.15, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 1.2287, 0, 0.22440000000000002, 0.09240000000000001, 0.15180000000000002, 'd0ad73', 'BOIS', 'opencrate'], [0.0, 1.1957, 0, 0.18480000000000002, 0.026400000000000003, 0.18480000000000002, '6d4837', 'ETOFFE', 'ring'], [0.5166666666666667, 1.2221, 0, 0.1386, 0.0792, 0.1386, 'b88f55', 'GRÈS', 'bowl']]], ['RepasCommun', 0, 4.97810833504, -3.9859365416799997, [[-0.73, 0.335, -0.22059999999999996, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.73, 0.335, -0.02060000000000002, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [0.73, 0.335, -0.22059999999999996, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [0.73, 0.335, -0.02060000000000002, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.71, -0.12059999999999998, 1.68, 0.08, 0.41999999999999993, 'd0ad73', 'BOIS', 'bevel'], [-0.35, 0.77, -0.12059999999999998, 0.31, 0.04, 0.3, 'dfcd9f', 'GRÈS', 'plate'], [-0.35, 0.796, -0.12059999999999998, 0.17, 0.06, 0.16, 'd0ad73', 'PLEIN', 'bread'], [0.35, 0.77, -0.12059999999999998, 0.31, 0.04, 0.3, 'dfcd9f', 'GRÈS', 'plate'], [0.35, 0.796, -0.12059999999999998, 0.15, 0.06, 0.17, '6d4837', 'PLEIN', 'bread'], [0, 0.8200000000000001, -0.14559999999999998, 0.16, 0.14, 0.16, '74845e', 'GRÈS', 'bowl'], [-0.42000000000000004, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.42000000000000004, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.26, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.26, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.34, 0.39, 0.21999999999999997, 0.23, 0.06, 0.21, 'd0ad73', 'BOIS', 'bevel'], [0.26, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.26, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.34, 0.39, 0.21999999999999997, 0.23, 0.06, 0.21, 'd0ad73', 'BOIS', 'bevel']]], ['LitFoyer', 1, 4.778108335040001, -2.22, [[-0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [-0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0, 0.35, 0, 1.482, 0.1, 2.0500000000000003, 'd0ad73', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.402, 0.18, 1.9050000000000002, 'dfcd9f', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.482, 0.52, 0.09, '8d6143', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.382, 0.066, 1.47, '74845e', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'dfcd9f', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -4.87810833504, -1.15, [[-0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [-0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0, 0.41500000000000004, 0, 1.1199999999999999, 0.43, 0.58, '8d6143', 'BOIS', 'bevel'], [0, 0.665, 0, 1.15, 0.07, 0.61, 'd0ad73', 'BOIS', 'bevel'], [-0.23, 0.735, 0, 0.4, 0.07, 0.31, 'dfcd9f', 'ETOFFE', 'folded_pack'], [0.24, 0.74, 0, 0.3, 0.08, 0.3, '74845e', 'ETOFFE', 'folded_pack']]], ['BureauSouvenirs', 1, -4.87810833504, -3.68593654168, [[-0.53, 0.328, -0.305, 0.085, 0.656, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.53, 0.328, 0.305, 0.085, 0.656, 0.085, '8d6143', 'BOIS', 'bevel'], [0.53, 0.328, -0.305, 0.085, 0.656, 0.085, '8d6143', 'BOIS', 'bevel'], [0.53, 0.328, 0.305, 0.085, 0.656, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.696, 0, 1.28, 0.08, 0.83, 'd0ad73', 'BOIS', 'bevel'], [-0.4, 0.784, 0, 0.168, 0.096, 0.168, 'b88f55', 'GRÈS', 'bowl'], [0, 0.758, 0, 0.256, 0.044000000000000004, 0.192, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.4, 0.784, 0, 0.15200000000000002, 0.096, 0.15200000000000002, '74845e', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et foyer', 0.0, -1.72, 0.0], ['Salon et métier familial', -2.9781083350400004, -2.70593654168, 0.0], ['Réserve du foyer', 3.4081083350400005, -1.38, 0.0], ['Table commune', 3.29310833504, -3.9859365416799997, 0.0], ['Couchage du foyer', 3.192108335040001, -2.22, 4.240627834], ['Linge et effets personnels', -3.4581083350400004, -1.15, 4.240627834], ['Bureau et souvenirs', -3.3931083350400004, -3.68593654168, 4.240627834]]
LAMPS=[[-2.55, -2.62, 3.384627834, 3.9386278339999996, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 3.384627834, 3.9386278339999996, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.982961228, 7.536961227999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.982961228, 7.536961227999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
def draw(m,q):
 import maillage
 from profils import tour,cercle
 x,y,z,w,h,d,c,mat,kind,*args=q;M=getattr(maillage,'ÉTOFFE' if mat=='ETOFFE' else mat)
 if kind=='ring':
  ep=h/2;radius=min(w,d)/2-ep
  if radius<=ep:raise ValueError('ring too small')
  cercle(m,(x,y,z),radius,ep,c,M,32,frontal=False,pans=8);return
 if kind=='archmodel':
  yy=y-h/2;z0=z-d/2;z1=z+d/2;R=w/2;r=R*.68;sy=yy+h*.34
  outer=[(-R,yy),(-R,sy)]+[(R*math.cos(math.pi-i*math.pi/16),sy+h*.66*math.sin(math.pi-i*math.pi/16)) for i in range(1,17)]+[(R,yy)]
  inner=[(-r,yy),(-r,sy)]+[(r*math.cos(math.pi-i*math.pi/16),sy+h*.47*math.sin(math.pi-i*math.pi/16)) for i in range(1,17)]+[(r,yy)]
  f=lambda p,zz:(x+p[0],p[1],zz)
  for i in range(len(outer)-1):
   a,b=outer[i:i+2];u,v=inner[i:i+2]
   m.face([f(a,z1),f(u,z1),f(v,z1),f(b,z1)],c,M)
   m.face([f(b,z0),f(v,z0),f(u,z0),f(a,z0)],c,M)
   m.face([f(a,z0),f(a,z1),f(b,z1),f(b,z0)],c,M)
   m.face([f(u,z1),f(u,z0),f(v,z0),f(v,z1)],'d2bd99',M)
  for i in (0,-1):
   a,u=outer[i],inner[i];m.face([f(a,z0),f(u,z0),f(u,z1),f(a,z1)] if i==0 else [f(a,z1),f(u,z1),f(u,z0),f(a,z0)],c,M)
  return
 if kind=='tileboard':
  base=h*.30;yb=y-h/2
  m.taille_douce((x,yb+base/2,z),(w,base,d),c,M,k=0,coupe=min(.004,base*.18));tw=w*.89/5;td=d*.86/3
  for i in range(5):
   for j in range(3):
    th=h-base;col=[c,'bd996e','778d88','e2c99e'][(i+j*2)%4]
    m.taille_douce((x+(i-2)*tw,yb+base+th/2,z+(j-1)*td),(tw*.90,th,td*.87),col,M,k=0,coupe=min(.004,th*.17,tw*.09,td*.09))
  return
 if kind=='pipe':
  r=min(w,d)/2;profile=[(-h/2,r),(h/2,r),(h/2,r*.76),(-h/2,r*.76),(-h/2,r)]
  tour(m,(x,y,z),profile,c,M,24,boucher=False);return
 if kind=='windowmodel':
  base=h*.16;yy=y-h/2;H=h-base;bw=w*.11;bh=H*.12;dep=d*.35; glass=dep*.52
  m.taille_douce((x,yy+base/2,z),(w,base,d),c,M,k=0,coupe=min(.005,base*.2));bottom=yy+base
  for dx in (-(w-bw)/2,(w-bw)/2):m.bloc((x+dx,bottom+H/2,z),(bw,H,dep),c,M)
  for dy in (bh/2,H-bh/2):m.bloc((x,bottom+dy,z),(w-2*bw,bh,dep),c,M)
  ih=H-2*bh;iw=w-2*bw;bar=bw*.62
  m.bloc((x,bottom+bh+ih/2,z),(bar,ih,dep),c,M)
  for sign,col in ((-1,'adba9e'),(1,'bca07a')):m.bloc((x+sign*(iw+bar)/4,bottom+bh+ih/2,z),((iw-bar)/2,ih,glass),col,maillage.GRÈS)
  return
 if kind=='roofmodel':
  yy=y-h/2;legs=h*.28;legw=w*.105;legz=d*.12
  for dx in (-(w-legw)/2,(w-legw)/2):
   for dz in (-(d-legz)/2,(d-legz)/2):m.bloc((x+dx,yy+legs/2,z+dz),(legw,legs,legz),c,M)
  # Closed triangular prism roof, base underside resting on four corner posts.
  yz=yy+legs;A=(x-w/2,yz);B=(x+w/2,yz);C=(x,yy+h)
  f=lambda p,zz:(p[0],p[1],zz)
  for zt,rev in ((z-d/2,True),(z+d/2,False)):
   pts=[f(A,zt),f(B,zt),f(C,zt)];m.face(pts[::-1] if rev else pts,c,M)
  for a,b in ((A,B),(B,C),(C,A)):m.face([f(a,z-d/2),f(b,z-d/2),f(b,z+d/2),f(a,z+d/2)],c,M)
  return
 if kind=='opencrate':
  yb=y-h/2;bt=h*.22;th=min(w,d,h)*.15;side=h-bt
  m.bloc((x,yb+bt/2,z),(w,bt,d),c,M)
  for sign in (-1,1):
   m.bloc((x+sign*(w-th)/2,yb+bt+side/2,z),(th,side,d),c,M)
   m.bloc((x,yb+bt+side/2,z+sign*(d-th)/2),(w-2*th,side,th),c,M)
  return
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
