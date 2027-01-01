"""E16266 original depth-constrained residential pooled-axis diagnostic, noncanonical. Source-only, no native/art pass.
Maquette de toit, outils à poignée de bois, carreaux et cahier d’assemblage; Stock d’assemblages et échantillons de bois; Table commune, couchage crédible, lectures privées et effets de voyage; foyer distinct du métier familial.
"""
import math
ROW={'origin': 'E16266', 'entrance_id': '116266', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+16', 'plan_x': '-1508.450000000', 'plan_z': '4363.490000000', 'game_x': '1325.550048828', 'game_y': '-1.319999933', 'game_z': '4145.490234375', 'angle_rad': '-2.590417710', 'sx': '1.416111138', 'sy': '1.057804465', 'sz': '0.800000021', 'threshold_x': '1327.695077209', 'threshold_z': '4142.000811768', 'outward_x': '0.523688536', 'outward_z': '-0.851909806', 'shell_width': '23.564089331', 'shell_depth': '8.192000217', 'ground_storey_height': '4.050333298', 'upper_storey_height': '3.289771887', 'storeys': '2', 'door_width': '3.200411171', 'door_height': '2.900499844', 'door_local_x': '0.000000000', 'door_local_z': '4.096000109', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
NAME='Logis du menuisier de quartier'
SEED=1
WOOD='785d43'
FLOOR='b99a72'
FLOOR2='785d43'
WALL='ecdbbf'
ASSETS=[['SalonMetier', 0, 8.011790372540002, -2.630195870135, [[-0.875, 0.34, -0.325, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [-0.875, 0.34, 0.325, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0.875, 0.34, -0.325, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0.875, 0.34, 0.325, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.72, 0, 1.97, 0.08, 0.87, 'b99a72', 'BOIS', 'bevel'], [-0.65, 0.855, -0.13, 0.37, 0.19, 0.21, 'b99a72', 'BOIS', 'roofmodel'], [-0.22, 0.7825, 0.13, 0.3, 0.045, 0.045, '785d43', 'BOIS', 'awl_handle'], [0.23, 0.7925, -0.13, 0.32, 0.065, 0.24, '613c30', 'BOIS', 'tileboard'], [0.63, 0.79, 0.13, 0.28, 0.06, 0.22, 'ecdbbf', 'PLEIN', 'ticket_stack'], [-0.45, 0.769, -0.32, 0.26, 0.018, 0.036, 'a98c53', 'BOIS', 'bevel'], [0.45, 0.769, 0.32, 0.26, 0.018, 0.036, 'a98c53', 'BOIS', 'bevel']]], ['ReserveFoyer', 0, -8.161790372540002, -1.38, [[-0.7449999999999999, 0.775, -0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [-0.7449999999999999, 0.775, 0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [0.7449999999999999, 0.775, -0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [0.7449999999999999, 0.775, 0.185, 0.075, 1.55, 0.075, '785d43', 'BOIS', 'bevel'], [0, 0.2, 0, 1.5899999999999999, 0.065, 0.47000000000000003, 'b99a72', 'BOIS', 'bevel'], [-0.5299999999999999, 0.30185, 0, 0.2701, 0.1387, 0.1533, 'b99a72', 'BOIS', 'roofmodel'], [0.0, 0.25622500000000004, 0, 0.2336, 0.04745, 0.1752, '613c30', 'BOIS', 'tileboard'], [0.5299999999999999, 0.2544, 0, 0.20440000000000003, 0.0438, 0.1606, 'ecdbbf', 'PLEIN', 'ticket_stack'], [0, 0.69, 0, 1.5899999999999999, 0.065, 0.47000000000000003, 'b99a72', 'BOIS', 'bevel'], [-0.5299999999999999, 0.73735, 0, 0.198, 0.0297, 0.0297, '785d43', 'BOIS', 'awl_handle'], [0.0, 0.7423, 0, 0.18480000000000002, 0.0396, 0.1452, 'ecdbbf', 'PLEIN', 'ticket_stack'], [0.5299999999999999, 0.7851999999999999, 0, 0.2442, 0.1254, 0.1386, 'b99a72', 'BOIS', 'roofmodel'], [0, 1.15, 0, 1.5899999999999999, 0.065, 0.47000000000000003, 'b99a72', 'BOIS', 'bevel'], [-0.5299999999999999, 1.2062249999999999, 0, 0.2336, 0.04745, 0.1752, '613c30', 'BOIS', 'tileboard'], [0.0, 1.25185, 0, 0.2701, 0.1387, 0.1533, 'b99a72', 'BOIS', 'roofmodel'], [0.5299999999999999, 1.1989249999999998, 0, 0.219, 0.03285, 0.03285, '785d43', 'BOIS', 'awl_handle']]], ['RepasCommun', 0, -8.111790372540002, -3.910195870135, [[-0.725, 0.335, -0.20019999999999993, 0.085, 0.67, 0.085, '785d43', 'BOIS', 'bevel'], [-0.725, 0.335, -0.030200000000000032, 0.085, 0.67, 0.085, '785d43', 'BOIS', 'bevel'], [0.725, 0.335, -0.20019999999999993, 0.085, 0.67, 0.085, '785d43', 'BOIS', 'bevel'], [0.725, 0.335, -0.030200000000000032, 0.085, 0.67, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.71, -0.11519999999999998, 1.67, 0.08, 0.3899999999999999, 'b99a72', 'BOIS', 'bevel'], [-0.3, 0.77, -0.11519999999999998, 0.31, 0.04, 0.3, 'ecdbbf', 'GRÈS', 'plate'], [-0.3, 0.796, -0.11519999999999998, 0.17, 0.06, 0.16, 'b99a72', 'PLEIN', 'bread'], [0.3, 0.77, -0.11519999999999998, 0.31, 0.04, 0.3, 'ecdbbf', 'GRÈS', 'plate'], [0.3, 0.796, -0.11519999999999998, 0.15, 0.06, 0.17, '613c30', 'PLEIN', 'bread'], [0, 0.8200000000000001, -0.1402, 0.16, 0.14, 0.16, '7a6854', 'GRÈS', 'bowl'], [-0.42000000000000004, 0.18, 0.13499999999999995, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [-0.42000000000000004, 0.18, 0.27499999999999997, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [-0.26, 0.18, 0.13499999999999995, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [-0.26, 0.18, 0.27499999999999997, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [-0.34, 0.39, 0.20499999999999996, 0.23, 0.06, 0.21, 'b99a72', 'BOIS', 'bevel'], [0.26, 0.18, 0.13499999999999995, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [0.26, 0.18, 0.27499999999999997, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.13499999999999995, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [0.42000000000000004, 0.18, 0.27499999999999997, 0.045, 0.36, 0.045, '785d43', 'BOIS', 'bevel'], [0.34, 0.39, 0.20499999999999996, 0.23, 0.06, 0.21, 'b99a72', 'BOIS', 'bevel']]], ['LitFoyer', 1, -7.911790372540002, -2.22, [[-0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [-0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [0.615, 0.16, -0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [0.615, 0.16, 0.8950000000000001, 0.11, 0.32, 0.11, '785d43', 'BOIS', 'bevel'], [0, 0.35, 0, 1.45, 0.1, 2.0500000000000003, 'b99a72', 'BOIS', 'bevel'], [0, 0.49, 0.0225, 1.3699999999999999, 0.18, 1.9050000000000002, 'ecdbbf', 'ETOFFE', 'bevel'], [0, 0.64, -0.9800000000000001, 1.45, 0.52, 0.09, '785d43', 'BOIS', 'bevel'], [0, 0.613, 0.21, 1.3499999999999999, 0.066, 1.47, '7a6854', 'ETOFFE', 'quilt'], [-0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'ecdbbf', 'ETOFFE', 'pillow'], [0.31, 0.64, -0.75, 0.57, 0.12, 0.32, 'ecdbbf', 'ETOFFE', 'pillow']]], ['MalleVoyage', 1, 8.011790372540002, -1.15, [[-0.5165, 0.1, -0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [-0.5165, 0.1, 0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [0.5165, 0.1, -0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [0.5165, 0.1, 0.215, 0.09, 0.2, 0.09, '785d43', 'BOIS', 'bevel'], [0, 0.4, 0, 1.1829999999999998, 0.39999999999999997, 0.58, '785d43', 'BOIS', 'bevel'], [0, 0.635, 0, 1.2129999999999999, 0.07, 0.61, 'b99a72', 'BOIS', 'bevel'], [-0.23, 0.705, 0, 0.4, 0.07, 0.31, 'ecdbbf', 'ETOFFE', 'folded_pack'], [0.24, 0.71, 0, 0.3, 0.08, 0.3, '613c30', 'ETOFFE', 'folded_pack']]], ['BureauSouvenirs', 1, 8.011790372540002, -3.610195870135, [[-0.5700000000000001, 0.32, -0.305, 0.085, 0.64, 0.085, '785d43', 'BOIS', 'bevel'], [-0.5700000000000001, 0.32, 0.305, 0.085, 0.64, 0.085, '785d43', 'BOIS', 'bevel'], [0.5700000000000001, 0.32, -0.305, 0.085, 0.64, 0.085, '785d43', 'BOIS', 'bevel'], [0.5700000000000001, 0.32, 0.305, 0.085, 0.64, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.6799999999999999, 0, 1.36, 0.08, 0.83, 'b99a72', 'BOIS', 'bevel'], [-0.4, 0.796, 0, 0.296, 0.15200000000000002, 0.168, 'b99a72', 'BOIS', 'roofmodel'], [0, 0.742, 0, 0.256, 0.044000000000000004, 0.192, 'ecdbbf', 'PLEIN', 'ticket_stack'], [0.4, 0.768, 0, 0.15200000000000002, 0.096, 0.15200000000000002, '7a6854', 'GRÈS', 'bowl']]], ['LoisirEnfant', 0, 3.2047161490160008, -2.010195870135, [[-0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [-0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0.54, 0.34, -0.2, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0.54, 0.34, 0.2, 0.085, 0.68, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.72, 0, 1.3, 0.08, 0.62, 'b99a72', 'BOIS', 'bevel'], [-0.35, 0.83125, 0, 0.27749999999999997, 0.14250000000000002, 0.1575, 'b99a72', 'BOIS', 'roofmodel'], [0, 0.776875, 0, 0.22499999999999998, 0.03375, 0.03375, '785d43', 'BOIS', 'awl_handle'], [0.35, 0.784375, 0, 0.24, 0.04875, 0.18, '613c30', 'BOIS', 'tileboard']]], ['AtelierMaison', 0, -3.2047161490160008, -2.010195870135, [[-0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [-0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, -0.175, 0.085, 0.7200000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [0.59, 0.36000000000000004, 0.175, 0.085, 0.7200000000000001, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.76, 0, 1.4, 0.08, 0.57, 'b99a72', 'BOIS', 'bevel'], [-0.42, 0.8273, 0, 0.23399999999999999, 0.05460000000000001, 0.1716, 'ecdbbf', 'PLEIN', 'ticket_stack'], [0, 0.82535, 0, 0.24960000000000002, 0.0507, 0.1872, '613c30', 'BOIS', 'tileboard'], [0.42, 0.8234, 0, 0.21840000000000004, 0.0468, 0.1716, 'ecdbbf', 'PLEIN', 'ticket_stack']]], ['LecturePrivee', 1, 3.2047161490160008, -2.010195870135, [[-0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [-0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [0.505, 0.325, -0.19, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [0.505, 0.325, 0.19, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.69, 0, 1.23, 0.08, 0.6, 'b99a72', 'BOIS', 'bevel'], [-0.33, 0.756, 0, 0.296, 0.052000000000000005, 0.192, 'ecdbbf', 'PLEIN', 'ticket_stack'], [0.04, 0.778, 0, 0.12, 0.096, 0.12, 'a98c53', 'LAITON', 'seal'], [0.37, 0.746, 0, 0.20800000000000002, 0.032, 0.032, '785d43', 'BOIS', 'awl_handle']]], ['Souvenirs', 1, -3.2047161490160008, -2.010195870135, [[-0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [-0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, -0.16499999999999998, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [0.5549999999999999, 0.325, 0.16499999999999998, 0.085, 0.65, 0.085, '785d43', 'BOIS', 'bevel'], [0, 0.69, 0, 1.3299999999999998, 0.08, 0.5499999999999999, 'b99a72', 'BOIS', 'bevel'], [-0.36, 0.80315, 0, 0.2849, 0.1463, 0.1617, 'b99a72', 'BOIS', 'roofmodel'], [0, 0.758875, 0, 0.2387, 0.057749999999999996, 0.1694, '7a6854', 'ETOFFE', 'folded_pack'], [0.36, 0.7762, 0, 0.15400000000000003, 0.0924, 0.15400000000000003, 'ecdbbf', 'GRÈS', 'bowl']]]]
STATIONS=[['Entrée et foyer', 0.0, -1.72, 0.0], ['Salon et métier familial', 6.181790372540002, -2.630195870135, 0.0], ['Réserve du foyer', -6.521790372540003, -1.38, 0.0], ['Table commune', -6.431790372540002, -3.910195870135, 0.0], ['Couchage du foyer', -6.341790372540002, -2.22, 4.050333298], ['Linge et effets personnels', 6.560290372540003, -1.15, 4.050333298], ['Bureau et souvenirs', 6.486790372540002, -3.610195870135, 4.050333298], ['Loisir enfant', 1.7097161490160007, -2.010195870135, 0.0], ['Atelier domestique', -1.6597161490160008, -2.010195870135, 0.0], ['Lecture privée', 1.7447161490160008, -2.010195870135, 4.050333298], ['Coffre de voyage', -1.694716149016001, -2.010195870135, 4.050333298]]
LAMPS=[[-2.55, -2.62, 3.194333298, 3.748333298, 0.44, 'ffca81', 2.24, 5.45, 1.151], [2.55, -2.05, 3.194333298, 3.748333298, 0.44, 'ffd39b', 2.02, 5.15, 0.823], [-3.0, -2.05, 6.638105185000001, 7.192105185, 0.42, 'f6cf9e', 1.8, 4.85, 0.713], [3.0, -2.05, 6.638105185000001, 7.192105185, 0.42, 'ffd49a', 1.73, 4.65, 0.661]]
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
