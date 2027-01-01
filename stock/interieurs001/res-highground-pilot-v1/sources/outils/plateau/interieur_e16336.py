"""E16336 original high-ground residential pilot, noncanonical. Source-only, no native/art pass.
table de plateau miniature, pions et étui; rayons à jeux distincts; couchage, lecture et deux portions.
"""
import math
ROW={'origin': 'E16336', 'entrance_id': '116336', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+16', 'plan_x': '1645.490000000', 'plan_z': '4375.240000000', 'game_x': '4479.490234375', 'game_y': '-1.338959932', 'game_z': '4157.240234375', 'angle_rad': '-0.086742866', 'sx': '0.816111118', 'sy': '1.118995786', 'sz': '1.124999995', 'threshold_x': '4479.989246941', 'threshold_z': '4162.978577881', 'outward_x': '0.086634127', 'outward_z': '0.996240196', 'shell_width': '13.580089007', 'shell_depth': '11.519999953', 'ground_storey_height': '4.284634863', 'upper_storey_height': '3.480076894', 'storeys': '2', 'door_width': '1.844411127', 'door_height': '3.068286444', 'door_local_x': '0.000000000', 'door_local_z': '5.759999977', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Foyer des vendeurs de jeux'
SEED=0
WOOD='6e5040'
FLOOR='b08e61'
FLOOR2='6e5040'
WALL='e5d1a5'
ASSETS=[['SalonMetier', 0, -4.617230262380001, -2.813235855615, [[-0.9250000000000002, 0.34500000000000003, -0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.9250000000000002, 0.34500000000000003, 0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.9250000000000002, 0.34500000000000003, -0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.9250000000000002, 0.34500000000000003, 0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.73, 0, 2.0700000000000003, 0.08, 0.86, 'b08e61', 'BOIS', 'bevel'], [-0.65, 0.805, -0.13, 0.37, 0.07, 0.24, '75806e', 'BOIS', 'tileboard'], [-0.22, 0.81, 0.13, 0.27, 0.08, 0.19, 'b08e61', 'BOIS', 'opencrate'], [0.23, 0.8150000000000001, -0.13, 0.12, 0.09, 0.12, 'a68e58', 'BOIS', 'spool'], [0.63, 0.795, 0.13, 0.32, 0.05, 0.19, 'e5d1a5', 'PLEIN', 'ticket_stack'], [-0.45, 0.779, -0.32, 0.26, 0.018, 0.036, 'a68e58', 'BOIS', 'bevel'], [0.45, 0.779, 0.32, 0.26, 0.018, 0.036, 'a68e58', 'BOIS', 'bevel']]], ['ReserveFoyer', 0, 4.767230262380001, -1.38, [[-0.715, 0.77, -0.21499999999999997, 0.075, 1.54, 0.075, '6e5040', 'BOIS', 'bevel'], [-0.715, 0.77, 0.21499999999999997, 0.075, 1.54, 0.075, '6e5040', 'BOIS', 'bevel'], [0.715, 0.77, -0.21499999999999997, 0.075, 1.54, 0.075, '6e5040', 'BOIS', 'bevel'], [0.715, 0.77, 0.21499999999999997, 0.075, 1.54, 0.075, '6e5040', 'BOIS', 'bevel'], [0, 0.2, 0, 1.53, 0.065, 0.5299999999999999, 'b08e61', 'BOIS', 'bevel'], [-0.51, 0.2556, 0, 0.2442, 0.046200000000000005, 0.1584, '75806e', 'BOIS', 'tileboard'], [0.0, 0.2622, 0, 0.0792, 0.0594, 0.0792, 'a68e58', 'BOIS', 'spool'], [0.51, 0.249, 0, 0.21120000000000003, 0.033, 0.1254, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0, 0.69, 0, 1.53, 0.065, 0.5299999999999999, 'b08e61', 'BOIS', 'bevel'], [-0.51, 0.7516999999999999, 0, 0.1971, 0.0584, 0.1387, 'b08e61', 'BOIS', 'opencrate'], [0.0, 0.7407499999999999, 0, 0.2336, 0.0365, 0.1387, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.51, 0.7480499999999999, 0, 0.2701, 0.051100000000000007, 0.1752, '75806e', 'BOIS', 'tileboard'], [0, 1.15, 0, 1.53, 0.065, 0.5299999999999999, 'b08e61', 'BOIS', 'bevel'], [-0.51, 1.2122, 0, 0.0792, 0.0594, 0.0792, 'a68e58', 'BOIS', 'spool'], [0.0, 1.2055999999999998, 0, 0.2442, 0.046200000000000005, 0.1584, '75806e', 'BOIS', 'tileboard'], [0.51, 1.2088999999999999, 0, 0.17820000000000003, 0.05280000000000001, 0.1254, 'b08e61', 'BOIS', 'opencrate']]], ['RepasCommun', 0, 4.71723026238, -4.093235855615, [[-0.665, 0.335, -0.20699999999999993, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.665, 0.335, -0.027000000000000024, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [0.665, 0.335, -0.20699999999999993, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [0.665, 0.335, -0.027000000000000024, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.71, -0.11699999999999998, 1.55, 0.08, 0.3999999999999999, 'b08e61', 'BOIS', 'bevel'], [-0.35, 0.77, -0.11699999999999998, 0.31, 0.04, 0.3, 'e5d1a5', 'GRÈS', 'plate'], [-0.35, 0.796, -0.11699999999999998, 0.17, 0.06, 0.16, 'b08e61', 'PLEIN', 'bread'], [0.35, 0.77, -0.11699999999999998, 0.31, 0.04, 0.3, 'e5d1a5', 'GRÈS', 'plate'], [0.35, 0.796, -0.11699999999999998, 0.15, 0.06, 0.17, '705040', 'PLEIN', 'bread'], [0, 0.8200000000000001, -0.142, 0.16, 0.14, 0.16, '75806e', 'GRÈS', 'bowl'], [-0.42000000000000004, 0.18, 0.13999999999999996, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.42000000000000004, 0.18, 0.27999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.26, 0.18, 0.13999999999999996, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.26, 0.18, 0.27999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.34, 0.39, 0.20999999999999996, 0.23, 0.06, 0.21, 'b08e61', 'BOIS', 'bevel'], [0.26, 0.18, 0.13999999999999996, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.26, 0.18, 0.27999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.13999999999999996, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.27999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.34, 0.39, 0.20999999999999996, 0.23, 0.06, 0.21, 'b08e61', 'BOIS', 'bevel']]], ['LitFoyer', 1, 4.517230262380001, -2.22, [[-0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [-0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0, 0.35, 0, 1.482, 0.1, 2.0500000000000003, 'b08e61', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.402, 0.18, 1.9050000000000002, 'e5d1a5', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.482, 0.52, 0.09, '6e5040', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.382, 0.066, 1.47, '75806e', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'e5d1a5', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -4.617230262380001, -1.15, [[-0.506, 0.1, -0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [-0.506, 0.1, 0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0.506, 0.1, -0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0.506, 0.1, 0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0, 0.41500000000000004, 0, 1.162, 0.43, 0.58, '6e5040', 'BOIS', 'bevel'], [0, 0.665, 0, 1.192, 0.07, 0.61, 'b08e61', 'BOIS', 'bevel'], [-0.23, 0.735, 0, 0.4, 0.07, 0.31, 'e5d1a5', 'ETOFFE', 'folded_pack'], [0.24, 0.74, 0, 0.3, 0.08, 0.3, '75806e', 'ETOFFE', 'folded_pack']]], ['BureauSouvenirs', 1, -4.617230262380001, -3.793235855615, [[-0.53, 0.328, -0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.53, 0.328, 0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [0.53, 0.328, -0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [0.53, 0.328, 0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.696, 0, 1.28, 0.08, 0.83, 'b08e61', 'BOIS', 'bevel'], [-0.4, 0.756, 0, 0.256, 0.04000000000000001, 0.15200000000000002, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0, 0.758, 0, 0.256, 0.044000000000000004, 0.192, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.4, 0.784, 0, 0.15200000000000002, 0.096, 0.15200000000000002, '75806e', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et foyer', 0.0, -1.72, 0.0], ['Salon et métier familial', -2.7372302623800007, -2.813235855615, 0.0], ['Réserve du foyer', 3.157230262380001, -1.38, 0.0], ['Table commune', 3.09723026238, -4.093235855615, 0.0], ['Couchage du foyer', 2.931230262380001, -2.22, 4.284634863], ['Linge et effets personnels', -3.1762302623800007, -1.15, 4.284634863], ['Bureau et souvenirs', -3.1322302623800007, -3.793235855615, 4.284634863]]
LAMPS=[[-2.55, -2.62, 3.428634863, 3.982634863, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 3.428634863, 3.982634863, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 7.062711757000001, 7.616711757, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 7.062711757000001, 7.616711757, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
