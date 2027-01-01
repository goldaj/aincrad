"""E15170 original depth-constrained residential bridge diagnostic, noncanonical. Source-only, no native/art pass.
Carnets des voyages de famille, cartes pliées, sceau et boîte de rangement; Travel parcels and route tokens; Table commune, couchage familial, lecture et souvenirs propres au foyer.
"""
import math
ROW={'origin': 'E15170', 'entrance_id': '115170', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+15', 'plan_x': '-1056.410000000', 'plan_z': '4174.130000000', 'game_x': '1777.589965820', 'game_y': '-1.084519982', 'game_z': '3956.129882812', 'angle_rad': '0.644899168', 'sx': '1.278333304', 'sy': '1.088390589', 'sz': '0.813793119', 'threshold_x': '1775.085335693', 'threshold_z': '3959.459681091', 'outward_x': '-0.601117861', 'outward_z': '0.799160383', 'shell_width': '21.271466177', 'shell_depth': '8.333241542', 'ground_storey_height': '4.167447564', 'upper_storey_height': '3.384894731', 'storeys': '2', 'door_width': '2.889033267', 'door_height': '2.984366994', 'door_local_x': '0.000000000', 'door_local_z': '4.166620771', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Maison des carnets de route'
SEED=1
WOOD='74503b'
FLOOR='be925f'
FLOOR2='74503b'
WALL='e3d3aa'
ASSETS=[['SalonMetier', 0, 7.232298500180001, -2.63796414301, [[-0.825, 0.3425, -0.295, 0.085, 0.685, 0.085, '74503b', 'BOIS', 'bevel'], [-0.825, 0.3425, 0.295, 0.085, 0.685, 0.085, '74503b', 'BOIS', 'bevel'], [0.825, 0.3425, -0.295, 0.085, 0.685, 0.085, '74503b', 'BOIS', 'bevel'], [0.825, 0.3425, 0.295, 0.085, 0.685, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.725, 0, 1.8699999999999999, 0.08, 0.8099999999999999, 'be925f', 'BOIS', 'bevel'], [-0.65, 0.8125, -0.13, 0.37, 0.095, 0.25, 'e3d3aa', 'PLEIN', 'ticket_stack'], [-0.22, 0.8150000000000001, 0.13, 0.29, 0.1, 0.23, '513d32', 'ETOFFE', 'folded_pack'], [0.23, 0.825, -0.13, 0.15, 0.12, 0.15, 'c7a568', 'LAITON', 'seal'], [0.63, 0.825, 0.13, 0.3, 0.12, 0.19, 'be925f', 'BOIS', 'opencrate'], [-0.45, 0.774, -0.32, 0.26, 0.018, 0.036, 'c7a568', 'BOIS', 'bevel'], [0.45, 0.774, 0.32, 0.26, 0.018, 0.036, 'c7a568', 'BOIS', 'bevel']]], ['ReserveFoyer', 0, -7.382298500180001, -1.38, [[-0.7499999999999999, 0.775, -0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [-0.7499999999999999, 0.775, 0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [0.7499999999999999, 0.775, -0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [0.7499999999999999, 0.775, 0.19, 0.075, 1.55, 0.075, '74503b', 'BOIS', 'bevel'], [0, 0.2, 0, 1.5999999999999999, 0.065, 0.48000000000000004, 'be925f', 'BOIS', 'bevel'], [-0.5333333333333333, 0.267175, 0, 0.2701, 0.06935, 0.1825, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.0, 0.2763, 0, 0.1095, 0.0876, 0.1095, 'c7a568', 'LAITON', 'seal'], [0.5333333333333333, 0.2763, 0, 0.219, 0.0876, 0.1387, 'be925f', 'BOIS', 'opencrate'], [0, 0.69, 0, 1.5999999999999999, 0.065, 0.48000000000000004, 'be925f', 'BOIS', 'bevel'], [-0.5333333333333333, 0.7555, 0, 0.1914, 0.066, 0.15180000000000002, '513d32', 'ETOFFE', 'folded_pack'], [0.0, 0.7620999999999999, 0, 0.198, 0.0792, 0.1254, 'be925f', 'BOIS', 'opencrate'], [0.5333333333333333, 0.7538499999999999, 0, 0.2442, 0.0627, 0.165, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0, 1.15, 0, 1.5999999999999999, 0.065, 0.48000000000000004, 'be925f', 'BOIS', 'bevel'], [-0.5333333333333333, 1.2263, 0, 0.1095, 0.0876, 0.1095, 'c7a568', 'LAITON', 'seal'], [0.0, 1.217175, 0, 0.2701, 0.06935, 0.1825, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.5333333333333333, 1.2189999999999999, 0, 0.21169999999999997, 0.073, 0.1679, '513d32', 'ETOFFE', 'folded_pack']]], ['RepasCommun', 0, -7.33229850018, -3.91796414301, [[-0.645, 0.335, -0.23419999999999996, 0.085, 0.67, 0.085, '74503b', 'BOIS', 'bevel'], [-0.645, 0.335, -0.014200000000000018, 0.085, 0.67, 0.085, '74503b', 'BOIS', 'bevel'], [0.645, 0.335, -0.23419999999999996, 0.085, 0.67, 0.085, '74503b', 'BOIS', 'bevel'], [0.645, 0.335, -0.014200000000000018, 0.085, 0.67, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.71, -0.12419999999999999, 1.51, 0.08, 0.43999999999999995, 'be925f', 'BOIS', 'bevel'], [-0.325, 0.77, -0.12419999999999999, 0.31, 0.04, 0.3, 'e3d3aa', 'GRÈS', 'plate'], [-0.325, 0.796, -0.12419999999999999, 0.17, 0.06, 0.16, 'be925f', 'PLEIN', 'bread'], [0.325, 0.77, -0.12419999999999999, 0.31, 0.04, 0.3, 'e3d3aa', 'GRÈS', 'plate'], [0.325, 0.796, -0.12419999999999999, 0.15, 0.06, 0.17, '513d32', 'PLEIN', 'bread'], [0, 0.8200000000000001, -0.1492, 0.16, 0.14, 0.16, '657d7c', 'GRÈS', 'bowl'], [-0.42000000000000004, 0.18, 0.15999999999999998, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [-0.42000000000000004, 0.18, 0.3, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [-0.26, 0.18, 0.15999999999999998, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [-0.26, 0.18, 0.3, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [-0.34, 0.39, 0.22999999999999998, 0.23, 0.06, 0.21, 'be925f', 'BOIS', 'bevel'], [0.26, 0.18, 0.15999999999999998, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [0.26, 0.18, 0.3, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.15999999999999998, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.3, 0.045, 0.36, 0.045, '74503b', 'BOIS', 'bevel'], [0.34, 0.39, 0.22999999999999998, 0.23, 0.06, 0.21, 'be925f', 'BOIS', 'bevel']]], ['LitFoyer', 1, -7.132298500180001, -2.22, [[-0.623, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [-0.623, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [0.623, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [0.623, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '74503b', 'BOIS', 'bevel'], [0, 0.35, 0, 1.466, 0.1, 2.0500000000000003, 'be925f', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.386, 0.18, 1.9050000000000002, 'e3d3aa', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.466, 0.52, 0.09, '74503b', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3659999999999999, 0.066, 1.47, '657d7c', 'ETOFFE', 'quilt'], [-0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'e3d3aa', 'ETOFFE', 'pillow'], [0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'e3d3aa', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, 7.232298500180001, -1.15, [[-0.49549999999999994, 0.1, -0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [-0.49549999999999994, 0.1, 0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [0.49549999999999994, 0.1, -0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [0.49549999999999994, 0.1, 0.215, 0.09, 0.2, 0.09, '74503b', 'BOIS', 'bevel'], [0, 0.4075, 0, 1.1409999999999998, 0.415, 0.58, '74503b', 'BOIS', 'bevel'], [0, 0.65, 0, 1.1709999999999998, 0.07, 0.61, 'be925f', 'BOIS', 'bevel'], [-0.23, 0.7200000000000001, 0, 0.4, 0.07, 0.31, 'e3d3aa', 'ETOFFE', 'folded_pack'], [0.24, 0.7250000000000001, 0, 0.3, 0.08, 0.3, '513d32', 'ETOFFE', 'folded_pack']]], ['BureauSouvenirs', 1, 7.232298500180001, -3.61796414301, [[-0.5700000000000001, 0.324, -0.305, 0.085, 0.648, 0.085, '74503b', 'BOIS', 'bevel'], [-0.5700000000000001, 0.324, 0.305, 0.085, 0.648, 0.085, '74503b', 'BOIS', 'bevel'], [0.5700000000000001, 0.324, -0.305, 0.085, 0.648, 0.085, '74503b', 'BOIS', 'bevel'], [0.5700000000000001, 0.324, 0.305, 0.085, 0.648, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.688, 0, 1.36, 0.08, 0.83, 'be925f', 'BOIS', 'bevel'], [-0.4, 0.776, 0, 0.12, 0.096, 0.12, 'c7a568', 'LAITON', 'seal'], [0, 0.75, 0, 0.256, 0.044000000000000004, 0.192, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.4, 0.776, 0, 0.15200000000000002, 0.096, 0.15200000000000002, '657d7c', 'GRÈS', 'bowl']]], ['LoisirEnfant', 0, 2.8929194000720004, -2.01796414301, [[-0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [-0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.72, 0, 1.3, 0.08, 0.62, 'be925f', 'BOIS', 'bevel'], [-0.35, 0.795625, 0, 0.27749999999999997, 0.07125000000000001, 0.1875, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0, 0.7975, 0, 0.21749999999999997, 0.07500000000000001, 0.17250000000000001, '513d32', 'ETOFFE', 'folded_pack'], [0.35, 0.805, 0, 0.11249999999999999, 0.09, 0.11249999999999999, 'c7a568', 'LAITON', 'seal']]], ['AtelierMaison', 0, -2.8929194000720004, -2.01796414301, [[-0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [-0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.76, 0, 1.4, 0.08, 0.57, 'be925f', 'BOIS', 'bevel'], [-0.42, 0.8273, 0, 0.23399999999999999, 0.05460000000000001, 0.1716, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0, 0.8468, 0, 0.11699999999999999, 0.0936, 0.11699999999999999, 'c7a568', 'LAITON', 'seal'], [0.42, 0.8468, 0, 0.23399999999999999, 0.0936, 0.1482, 'be925f', 'BOIS', 'opencrate']]], ['LecturePrivee', 1, 2.8929194000720004, -2.01796414301, [[-0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [-0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.69, 0, 1.23, 0.08, 0.6, 'be925f', 'BOIS', 'bevel'], [-0.33, 0.756, 0, 0.296, 0.052000000000000005, 0.192, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0.04, 0.778, 0, 0.12, 0.096, 0.12, 'c7a568', 'LAITON', 'seal'], [0.37, 0.746, 0, 0.20800000000000002, 0.032, 0.032, '74503b', 'BOIS', 'awl_handle']]], ['Souvenirs', 1, -2.8929194000720004, -2.01796414301, [[-0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [-0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '74503b', 'BOIS', 'bevel'], [0, 0.69, 0, 1.3299999999999998, 0.08, 0.5499999999999999, 'be925f', 'BOIS', 'bevel'], [-0.36, 0.766575, 0, 0.2849, 0.07315, 0.1925, 'e3d3aa', 'PLEIN', 'ticket_stack'], [0, 0.758875, 0, 0.2387, 0.057749999999999996, 0.1694, '657d7c', 'ETOFFE', 'folded_pack'], [0.36, 0.7762, 0, 0.15400000000000003, 0.0924, 0.15400000000000003, 'e3d3aa', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et foyer', 0.0, -1.72, 0.0], ['Salon et métier familial', 5.452298500180001, -2.63796414301, 0.0], ['Réserve du foyer', -5.737298500180001, -1.38, 0.0], ['Table commune', -5.732298500180001, -3.91796414301, 0.0], ['Couchage du foyer', -5.554298500180002, -2.22, 4.167447564], ['Linge et effets personnels', 5.80179850018, -1.15, 4.167447564], ['Bureau et souvenirs', 5.70729850018, -3.61796414301, 4.167447564], ['Loisir enfant', 1.3979194000720003, -2.01796414301, 0.0], ['Atelier domestique', -1.3479194000720005, -2.01796414301, 0.0], ['Lecture privée', 1.4329194000720005, -2.01796414301, 4.167447564], ['Coffre de voyage', -1.3829194000720006, -2.01796414301, 4.167447564]]
LAMPS=[[-2.55, -2.62, 3.311447564, 3.8654475639999997, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 3.311447564, 3.8654475639999997, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.850342295, 7.404342294999999, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.850342295, 7.404342294999999, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
