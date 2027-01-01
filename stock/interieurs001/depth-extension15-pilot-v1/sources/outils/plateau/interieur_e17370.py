"""E17370 original depth-constrained residential pooled-axis diagnostic, noncanonical. Source-only, no native/art pass.
Jeux de table à grille, anneaux, pièces et carnet de score; Réserve de jeux et boîte familiale; Table commune, couchage crédible, lectures privées et effets de voyage; foyer distinct du métier familial.
"""
import math
ROW={'origin': 'E17370', 'entrance_id': '117370', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+16', 'plan_x': '1580.870000000', 'plan_z': '4544.260000000', 'game_x': '4414.870117188', 'game_y': '-1.545040011', 'game_z': '4326.259765625', 'angle_rad': '0.472460609', 'sx': '1.320555588', 'sy': '0.980817318', 'sz': '0.815517228', 'threshold_x': '4412.969959412', 'threshold_z': '4329.977798462', 'outward_x': '-0.455078713', 'outward_z': '0.890451214', 'shell_width': '21.974044984', 'shell_depth': '8.350896419', 'ground_storey_height': '3.755549510', 'upper_storey_height': '3.050341859', 'storeys': '2', 'door_width': '2.984455629', 'door_height': '2.689401086', 'door_local_x': '0.000000000', 'door_local_z': '4.175448209', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Foyer des jeux de table'
SEED=0
WOOD='6e5040'
FLOOR='b08e61'
FLOOR2='6e5040'
WALL='e5d1a5'
ASSETS=[['SalonMetier', 0, -7.47117529456, -2.638935161245, [[-0.8799999999999999, 0.34500000000000003, -0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.8799999999999999, 0.34500000000000003, 0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.8799999999999999, 0.34500000000000003, -0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.8799999999999999, 0.34500000000000003, 0.32, 0.085, 0.6900000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.73, 0, 1.9799999999999998, 0.08, 0.86, 'b08e61', 'BOIS', 'bevel'], [-0.65, 0.8075, -0.13, 0.39, 0.075, 0.28, 'b08e61', 'BOIS', 'tileboard'], [-0.22, 0.7925, 0.13, 0.22, 0.045, 0.22, 'a68e58', 'LAITON', 'ring'], [0.23, 0.8200000000000001, -0.13, 0.15, 0.1, 0.15, '705040', 'BOIS', 'seal'], [0.63, 0.8, 0.13, 0.33, 0.06, 0.22, 'e5d1a5', 'PLEIN', 'ticket_stack'], [-0.45, 0.779, -0.32, 0.26, 0.018, 0.036, 'a68e58', 'BOIS', 'bevel'], [0.45, 0.779, 0.32, 0.26, 0.018, 0.036, 'a68e58', 'BOIS', 'bevel']]], ['ReserveFoyer', 0, 7.62117529456, -1.38, [[-0.7599999999999999, 0.76, -0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [-0.7599999999999999, 0.76, 0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [0.7599999999999999, 0.76, -0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [0.7599999999999999, 0.76, 0.19, 0.075, 1.52, 0.075, '6e5040', 'BOIS', 'bevel'], [0, 0.2, 0, 1.6199999999999999, 0.065, 0.48000000000000004, 'b08e61', 'BOIS', 'bevel'], [-0.5399999999999999, 0.25725000000000003, 0, 0.2574, 0.0495, 0.18480000000000002, 'b08e61', 'BOIS', 'tileboard'], [0.0, 0.2655, 0, 0.099, 0.066, 0.099, '705040', 'BOIS', 'seal'], [0.5399999999999999, 0.2523, 0, 0.21780000000000002, 0.0396, 0.1452, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0, 0.69, 0, 1.6199999999999999, 0.065, 0.48000000000000004, 'b08e61', 'BOIS', 'bevel'], [-0.5399999999999999, 0.7389249999999999, 0, 0.1606, 0.03285, 0.1606, 'a68e58', 'LAITON', 'ring'], [0.0, 0.7444, 0, 0.2409, 0.0438, 0.1606, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.5399999999999999, 0.749875, 0, 0.2847, 0.05475, 0.20440000000000003, 'b08e61', 'BOIS', 'tileboard'], [0, 1.15, 0, 1.6199999999999999, 0.065, 0.48000000000000004, 'b08e61', 'BOIS', 'bevel'], [-0.5399999999999999, 1.2154999999999998, 0, 0.099, 0.066, 0.099, '705040', 'BOIS', 'seal'], [0.0, 1.20725, 0, 0.2574, 0.0495, 0.18480000000000002, 'b08e61', 'BOIS', 'tileboard'], [0.5399999999999999, 1.19735, 0, 0.1452, 0.0297, 0.1452, 'a68e58', 'LAITON', 'ring']]], ['RepasCommun', 0, 7.57117529456, -3.918935161245, [[-0.735, 0.335, -0.22059999999999996, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.735, 0.335, -0.02060000000000002, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [0.735, 0.335, -0.22059999999999996, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [0.735, 0.335, -0.02060000000000002, 0.085, 0.67, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.71, -0.12059999999999998, 1.69, 0.08, 0.41999999999999993, 'b08e61', 'BOIS', 'bevel'], [-0.35, 0.77, -0.12059999999999998, 0.31, 0.04, 0.3, 'e5d1a5', 'GRÈS', 'plate'], [-0.35, 0.796, -0.12059999999999998, 0.17, 0.06, 0.16, 'b08e61', 'PLEIN', 'bread'], [0.35, 0.77, -0.12059999999999998, 0.31, 0.04, 0.3, 'e5d1a5', 'GRÈS', 'plate'], [0.35, 0.796, -0.12059999999999998, 0.15, 0.06, 0.17, '705040', 'PLEIN', 'bread'], [0, 0.8200000000000001, -0.14559999999999998, 0.16, 0.14, 0.16, '75806e', 'GRÈS', 'bowl'], [-0.42000000000000004, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.42000000000000004, 0.18, 0.29, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.26, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.26, 0.18, 0.29, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [-0.34, 0.39, 0.21999999999999997, 0.23, 0.06, 0.21, 'b08e61', 'BOIS', 'bevel'], [0.26, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.26, 0.18, 0.29, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.14999999999999997, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.29, 0.045, 0.36, 0.045, '6e5040', 'BOIS', 'bevel'], [0.34, 0.39, 0.21999999999999997, 0.23, 0.06, 0.21, 'b08e61', 'BOIS', 'bevel']]], ['LitFoyer', 1, 7.37117529456, -2.22, [[-0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [-0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0.631, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0.631, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '6e5040', 'BOIS', 'bevel'], [0, 0.35, 0, 1.482, 0.1, 2.0500000000000003, 'b08e61', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.402, 0.18, 1.9050000000000002, 'e5d1a5', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.482, 0.52, 0.09, '6e5040', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.382, 0.066, 1.47, '75806e', 'ETOFFE', 'quilt'], [0, 0.64, -0.75, 0.96, 0.12, 0.32, 'e5d1a5', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, -7.47117529456, -1.15, [[-0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [-0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0.485, 0.1, -0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0.485, 0.1, 0.215, 0.09, 0.2, 0.09, '6e5040', 'BOIS', 'bevel'], [0, 0.41500000000000004, 0, 1.1199999999999999, 0.43, 0.58, '6e5040', 'BOIS', 'bevel'], [0, 0.665, 0, 1.15, 0.07, 0.61, 'b08e61', 'BOIS', 'bevel'], [-0.23, 0.735, 0, 0.4, 0.07, 0.31, 'e5d1a5', 'ETOFFE', 'folded_pack'], [0.24, 0.74, 0, 0.3, 0.08, 0.3, '75806e', 'ETOFFE', 'folded_pack']]], ['BureauSouvenirs', 1, -7.47117529456, -3.618935161245, [[-0.53, 0.328, -0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.53, 0.328, 0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [0.53, 0.328, -0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [0.53, 0.328, 0.305, 0.085, 0.656, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.696, 0, 1.28, 0.08, 0.83, 'b08e61', 'BOIS', 'bevel'], [-0.4, 0.754, 0, 0.17600000000000002, 0.036, 0.17600000000000002, 'a68e58', 'LAITON', 'ring'], [0, 0.758, 0, 0.256, 0.044000000000000004, 0.192, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.4, 0.784, 0, 0.15200000000000002, 0.096, 0.15200000000000002, '75806e', 'GRÈS', 'bowl']]], ['LoisirEnfant', 0, -2.9884701178240003, -2.018935161245, [[-0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.72, 0, 1.3, 0.08, 0.62, 'b08e61', 'BOIS', 'bevel'], [-0.35, 0.788125, 0, 0.2925, 0.056249999999999994, 0.21000000000000002, 'b08e61', 'BOIS', 'tileboard'], [0, 0.776875, 0, 0.165, 0.03375, 0.165, 'a68e58', 'LAITON', 'ring'], [0.35, 0.7975, 0, 0.11249999999999999, 0.07500000000000001, 0.11249999999999999, '705040', 'BOIS', 'seal']]], ['AtelierMaison', 0, 2.9884701178240003, -2.018935161245, [[-0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.76, 0, 1.4, 0.08, 0.57, 'b08e61', 'BOIS', 'bevel'], [-0.42, 0.8273, 0, 0.23399999999999999, 0.05460000000000001, 0.1716, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0, 0.8390000000000001, 0, 0.11699999999999999, 0.07800000000000001, 0.11699999999999999, '705040', 'BOIS', 'seal'], [0.42, 0.8234, 0, 0.2574, 0.0468, 0.1716, 'e5d1a5', 'PLEIN', 'ticket_stack']]], ['LecturePrivee', 1, -2.9884701178240003, -2.018935161245, [[-0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.69, 0, 1.23, 0.08, 0.6, 'b08e61', 'BOIS', 'bevel'], [-0.33, 0.756, 0, 0.296, 0.052000000000000005, 0.192, 'e5d1a5', 'PLEIN', 'ticket_stack'], [0.04, 0.778, 0, 0.12, 0.096, 0.12, 'a68e58', 'LAITON', 'seal'], [0.37, 0.746, 0, 0.20800000000000002, 0.032, 0.032, '6e5040', 'BOIS', 'awl_handle']]], ['Souvenirs', 1, 2.9884701178240003, -2.018935161245, [[-0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [-0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '6e5040', 'BOIS', 'bevel'], [0, 0.69, 0, 1.3299999999999998, 0.08, 0.5499999999999999, 'b08e61', 'BOIS', 'bevel'], [-0.36, 0.758875, 0, 0.3003, 0.057749999999999996, 0.2156, 'b08e61', 'BOIS', 'tileboard'], [0, 0.758875, 0, 0.2387, 0.057749999999999996, 0.1694, '75806e', 'ETOFFE', 'folded_pack'], [0.36, 0.7762, 0, 0.15400000000000003, 0.0924, 0.15400000000000003, 'e5d1a5', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et foyer', 0.0, -1.72, 0.0], ['Salon et métier familial', -5.63617529456, -2.638935161245, 0.0], ['Réserve du foyer', 5.966175294560001, -1.38, 0.0], ['Table commune', 5.88117529456, -3.918935161245, 0.0], ['Couchage du foyer', 5.78517529456, -2.22, 3.75554951], ['Linge et effets personnels', -6.05117529456, -1.15, 3.75554951], ['Bureau et souvenirs', -5.986175294560001, -3.618935161245, 3.75554951], ['Loisir enfant', -1.4934701178240002, -2.018935161245, 0.0], ['Atelier domestique', 1.4434701178240004, -2.018935161245, 0.0], ['Lecture privée', -1.5284701178240003, -2.018935161245, 3.75554951], ['Coffre de voyage', 1.4784701178240005, -2.018935161245, 3.75554951]]
LAMPS=[[-2.55, -2.62, 2.89954951, 3.4535495099999998, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 2.89954951, 3.4535495099999998, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.103891368999999, 6.657891368999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.103891368999999, 6.657891368999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
