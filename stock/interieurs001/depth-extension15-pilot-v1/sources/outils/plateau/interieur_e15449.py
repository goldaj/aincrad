"""E15449 original depth-constrained residential pooled-axis diagnostic, noncanonical. Source-only, no native/art pass.
Carnets botaniques, caisse à graines, plat de semis et outil de repiquage; Paniers de plantes et sachets de graines; Table commune, couchage crédible, lectures privées et effets de voyage; foyer distinct du métier familial.
"""
import math
ROW={'origin': 'E15449', 'entrance_id': '115449', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+15', 'plan_x': '849.230000000', 'plan_z': '4219.190000000', 'game_x': '3683.229980469', 'game_y': '-1.139999986', 'game_z': '4001.189941406', 'angle_rad': '2.860420120', 'sx': '1.147222226', 'sy': '0.981875122', 'sz': '0.816379323', 'threshold_x': '3682.070142593', 'threshold_z': '3997.174219360', 'outward_x': '-0.277482328', 'outward_z': '-0.960730741', 'shell_width': '19.089777835', 'shell_depth': '8.359724265', 'ground_storey_height': '3.759599841', 'upper_storey_height': '3.053631628', 'storeys': '2', 'door_width': '2.592722230', 'door_height': '2.692301583', 'door_local_x': '0.000000000', 'door_local_z': '4.179862133', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Foyer des herbiers familiaux'
SEED=0
WOOD='8d6143'
FLOOR='d0ad73'
FLOOR2='8d6143'
WALL='dfcd9f'
ASSETS=[['SalonMetier', 0, -6.4905244639, -2.639420692775, [[-0.9450000000000002, 0.34, -0.315, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.9450000000000002, 0.34, 0.315, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0.9450000000000002, 0.34, -0.315, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0.9450000000000002, 0.34, 0.315, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.72, 0, 2.1100000000000003, 0.08, 0.85, 'd0ad73', 'BOIS', 'bevel'], [-0.65, 0.8, -0.13, 0.36, 0.08, 0.23, 'dfcd9f', 'PLEIN', 'ticket_stack'], [-0.22, 0.8300000000000001, 0.13, 0.32, 0.14, 0.21, 'd0ad73', 'BOIS', 'opencrate'], [0.23, 0.78, -0.13, 0.28, 0.04, 0.28, '74845e', 'GRÈS', 'plate'], [0.63, 0.785, 0.13, 0.27, 0.05, 0.05, '8d6143', 'BOIS', 'awl_handle'], [-0.45, 0.769, -0.32, 0.26, 0.018, 0.036, 'b88f55', 'BOIS', 'bevel'], [0.45, 0.769, 0.32, 0.26, 0.018, 0.036, 'b88f55', 'BOIS', 'bevel']]], ['ReserveFoyer', 0, 6.6405244639, -1.38, [[-0.725, 0.76, -0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [-0.725, 0.76, 0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0.725, 0.76, -0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0.725, 0.76, 0.2, 0.075, 1.52, 0.075, '8d6143', 'BOIS', 'bevel'], [0, 0.2, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 0.2589, 0, 0.2376, 0.05280000000000001, 0.15180000000000002, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.0, 0.2457, 0, 0.18480000000000002, 0.026400000000000003, 0.18480000000000002, '74845e', 'GRÈS', 'plate'], [0.5166666666666667, 0.249, 0, 0.17820000000000003, 0.033, 0.033, '8d6143', 'BOIS', 'awl_handle'], [0, 0.69, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 0.7736, 0, 0.2336, 0.10220000000000001, 0.1533, 'd0ad73', 'BOIS', 'opencrate'], [0.0, 0.7407499999999999, 0, 0.1971, 0.0365, 0.0365, '8d6143', 'BOIS', 'awl_handle'], [0.5166666666666667, 0.7516999999999999, 0, 0.2628, 0.0584, 0.1679, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0, 1.15, 0, 1.55, 0.065, 0.5, 'd0ad73', 'BOIS', 'bevel'], [-0.5166666666666667, 1.1957, 0, 0.18480000000000002, 0.026400000000000003, 0.18480000000000002, '74845e', 'GRÈS', 'plate'], [0.0, 1.2088999999999999, 0, 0.2376, 0.05280000000000001, 0.15180000000000002, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.5166666666666667, 1.2287, 0, 0.21120000000000003, 0.09240000000000001, 0.1386, 'd0ad73', 'BOIS', 'opencrate']]], ['RepasCommun', 0, 6.5905244639, -3.9194206927749997, [[-0.73, 0.335, -0.22059999999999996, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.73, 0.335, -0.02060000000000002, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [0.73, 0.335, -0.22059999999999996, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [0.73, 0.335, -0.02060000000000002, 0.085, 0.67, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.71, -0.12059999999999998, 1.68, 0.08, 0.41999999999999993, 'd0ad73', 'BOIS', 'bevel'], [-0.3, 0.77, -0.12059999999999998, 0.31, 0.04, 0.3, 'dfcd9f', 'GRÈS', 'plate'], [-0.3, 0.796, -0.12059999999999998, 0.17, 0.06, 0.16, 'd0ad73', 'PLEIN', 'bread'], [0.3, 0.77, -0.12059999999999998, 0.31, 0.04, 0.3, 'dfcd9f', 'GRÈS', 'plate'], [0.3, 0.796, -0.12059999999999998, 0.15, 0.06, 0.17, '6d4837', 'PLEIN', 'bread'], [0, 0.8200000000000001, -0.14559999999999998, 0.16, 0.14, 0.16, '74845e', 'GRÈS', 'bowl'], [-0.42000000000000004, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.42000000000000004, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.26, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.26, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [-0.34, 0.39, 0.21999999999999997, 0.23, 0.06, 0.21, 'd0ad73', 'BOIS', 'bevel'], [0.26, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.26, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.29, 0.045, 0.36, 0.045, '8d6143', 'BOIS', 'bevel'], [0.34, 0.39, 0.21999999999999997, 0.23, 0.06, 0.21, 'd0ad73', 'BOIS', 'bevel']]], ['LitFoyer', 1, 6.3905244639, -2.22, [[-0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [-0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '8d6143', 'BOIS', 'bevel'], [0, 0.35, 0, 1.45, 0.1, 2.0500000000000003, 'd0ad73', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.3699999999999999, 0.18, 1.9050000000000002, 'dfcd9f', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.45, 0.52, 0.09, '8d6143', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3499999999999999, 0.066, 1.47, '74845e', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'dfcd9f', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -6.4905244639, -1.15, [[-0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [-0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '8d6143', 'BOIS', 'bevel'], [0, 0.4, 0, 1.1199999999999999, 0.39999999999999997, 0.58, '8d6143', 'BOIS', 'bevel'], [0, 0.635, 0, 1.15, 0.07, 0.61, 'd0ad73', 'BOIS', 'bevel'], [-0.23, 0.705, 0, 0.4, 0.07, 0.31, 'dfcd9f', 'ETOFFE', 'folded_pack'], [0.24, 0.71, 0, 0.3, 0.08, 0.3, '74845e', 'ETOFFE', 'folded_pack']]], ['BureauSouvenirs', 1, -6.4905244639, -3.619420692775, [[-0.53, 0.32, -0.305, 0.085, 0.64, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.53, 0.32, 0.305, 0.085, 0.64, 0.085, '8d6143', 'BOIS', 'bevel'], [0.53, 0.32, -0.305, 0.085, 0.64, 0.085, '8d6143', 'BOIS', 'bevel'], [0.53, 0.32, 0.305, 0.085, 0.64, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.6799999999999999, 0, 1.28, 0.08, 0.83, 'd0ad73', 'BOIS', 'bevel'], [-0.4, 0.776, 0, 0.256, 0.11200000000000002, 0.168, 'd0ad73', 'BOIS', 'opencrate'], [0, 0.742, 0, 0.256, 0.044000000000000004, 0.192, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.4, 0.768, 0, 0.15200000000000002, 0.096, 0.15200000000000002, '74845e', 'GRÈS', 'bowl']]], ['LoisirEnfant', 0, -2.59620978556, -2.019420692775, [[-0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.72, 0, 1.3, 0.08, 0.62, 'd0ad73', 'BOIS', 'bevel'], [-0.35, 0.79, 0, 0.27, 0.06, 0.17250000000000001, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0, 0.8125, 0, 0.24, 0.10500000000000001, 0.1575, 'd0ad73', 'BOIS', 'opencrate'], [0.35, 0.775, 0, 0.21000000000000002, 0.03, 0.21000000000000002, '74845e', 'GRÈS', 'plate']]], ['AtelierMaison', 0, 2.59620978556, -2.019420692775, [[-0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.76, 0, 1.4, 0.08, 0.57, 'd0ad73', 'BOIS', 'bevel'], [-0.42, 0.8273, 0, 0.23399999999999999, 0.05460000000000001, 0.1716, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0, 0.8156, 0, 0.21840000000000004, 0.031200000000000002, 0.21840000000000004, '74845e', 'GRÈS', 'plate'], [0.42, 0.8195, 0, 0.2106, 0.03900000000000001, 0.03900000000000001, '8d6143', 'BOIS', 'awl_handle']]], ['LecturePrivee', 1, -2.59620978556, -2.019420692775, [[-0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.69, 0, 1.23, 0.08, 0.6, 'd0ad73', 'BOIS', 'bevel'], [-0.33, 0.756, 0, 0.296, 0.052000000000000005, 0.192, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0.04, 0.778, 0, 0.12, 0.096, 0.12, 'b88f55', 'LAITON', 'seal'], [0.37, 0.746, 0, 0.20800000000000002, 0.032, 0.032, '8d6143', 'BOIS', 'awl_handle']]], ['Souvenirs', 1, 2.59620978556, -2.019420692775, [[-0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [-0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '8d6143', 'BOIS', 'bevel'], [0, 0.69, 0, 1.3299999999999998, 0.08, 0.5499999999999999, 'd0ad73', 'BOIS', 'bevel'], [-0.36, 0.7608, 0, 0.2772, 0.0616, 0.1771, 'dfcd9f', 'PLEIN', 'ticket_stack'], [0, 0.758875, 0, 0.2387, 0.057749999999999996, 0.1694, '74845e', 'ETOFFE', 'folded_pack'], [0.36, 0.7762, 0, 0.15400000000000003, 0.0924, 0.15400000000000003, 'dfcd9f', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et foyer', 0.0, -1.72, 0.0], ['Salon et métier familial', -4.5905244639, -2.639420692775, 0.0], ['Réserve du foyer', 5.0205244639, -1.38, 0.0], ['Table commune', 4.905524463899999, -3.9194206927749997, 0.0], ['Couchage du foyer', 4.8205244639, -2.22, 3.759599841], ['Linge et effets personnels', -5.0705244639, -1.15, 3.759599841], ['Bureau et souvenirs', -5.0055244639000005, -3.619420692775, 3.759599841], ['Loisir enfant', -1.10120978556, -2.019420692775, 0.0], ['Atelier domestique', 1.0512097855600002, -2.019420692775, 0.0], ['Lecture privée', -1.1362097855600002, -2.019420692775, 3.759599841], ['Coffre de voyage', 1.0862097855600004, -2.019420692775, 3.759599841]]
LAMPS=[[-2.55, -2.62, 2.903599841, 3.457599841, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.903599841, 3.457599841, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.111231469, 6.665231468999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.111231469, 6.665231468999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
