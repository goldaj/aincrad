"""Catalogue 8 : occupation lisible, vues frontales et détails de métier.
Génération originale en deux passes : trajet exact puis accessoires devant murs
hors marge du trajet. Les vues latérales sont explicites, pas un rendu natif.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
import artisan_v6 as f
import artisan_v7 as g
from math import sin,cos,pi,hypot,ceil
from random import Random
from artisan_v2 import box,turned,ring
# all ordinary Cite: distinct new specialties, stock silhouette, palettes. 
PROFILES=(
 ('wood','Atelier des tabourets de cuisine','stoolmini',('62472f','c4a878','7d8c6f','b89a65','e1dbc7','aa9f86')),
 ('wood','Atelier des essences de bois','woodsample',('5b4330','c19b6d','8c8a6e','b29361','ddd3bc','a99a82')),
 ('wood','Atelier des coffrets ajourés','latticebox',('554039','be9e7a','7e8d76','b2946a','ded6c4','a79d88')),
 ('metal','Atelier des poignées de casseroles','panhandle',('49443a','b7a481','819185','b7a17c','dcded1','a09e90')),
 ('metal','Atelier des petits heurtoirs','knocker',('4b3b34','c0a184','8a8378','b79775','e0d5c8','a99d8d')),
 ('metal','Atelier des boîtes à breloques','charmcase',('484346','baa99a','8a9496','b19d90','dfddda','a5a6a0')),
 ('ceramic','Atelier des assiettes à feuillage','leafplate',('60503a','c8b99a','839a7c','b7ab82','e1e2d0','a9a58e')),
 ('ceramic','Atelier des pichets nervurés','ribjug',('634c3b','c4b099','829789','b79e80','e0dccc','a9a18f')),
 ('ceramic','Atelier des bols à motifs géométriques','patternbowl',('55483d','c6b59e','869a91','b3aa99','e1e4dc','a3a99e')),
 ('cloth','Atelier des franges nouées','fringebundle',('574351','c6b0a1','9a849c','b29ca2','e4dbe3','b0a4af')),
 ('cloth','Atelier des bandes tissées','wovenband',('514548','c6b3a0','89968f','b5a69c','e2ded9','aea8a1')),
 ('cloth','Atelier des housses de carnet','bookpouch',('5d4344','c5aa98','9d848e','b39791','e5d8d6','b19f9e')),
 ('paper','Atelier des pages pliées','foldpage',('4d4a3e','c6bc9d','839584','b2a57b','dce1d2','a4a58f')),
 ('paper','Atelier des dossiers à ruban','tiedfolio',('584742','c5b29f','948d93','b49d9c','e1dcd9','ada5a4')),
 ('paper','Atelier des marque-pages gravés','bookmark',('50443b','c2a887','858c7d','b39a70','dfd7c6','aa9c88')),
 ('garden','Atelier des pots suspendus','hangpot',('546447','c2c299','7e9b77','b1aa7f','dbe5d1','a4a88f')),
 ('garden','Atelier des jardinières de fenêtre','windowbox',('5c6144','c6b991','839a74','b6a778','dfe1cb','a9a58b')),
 ('garden','Atelier des arrosoirs miniatures','tinwater',('46574e','b9bca6','859f93','a9b5a7','dce5db','9fa99e')),
 ('food','Atelier des bols de fruits confits','candiedcup',('6a4b38','d0ab81','a19062','c9a26a','e8dac2','b5a086')),
 ('food','Atelier des galettes de riz fictives','ricecake',('685341','d2c19a','8d9675','c8b28a','e6e1d0','ada58f')),
 ('food','Atelier des petits moules de cuisine','tinyroll',('694a35','c8ad83','8b906d','bf9d6c','e3dac6','b09e88')),
 ('leather','Atelier des étuis à gourdes','bottlecase',('4d3e35','c1a484','7d8e76','b0946d','ddd7c6','a69c88')),
 ('leather','Atelier des trousses à outils cousues','toolroll',('514439','bfa782','83917a','b29a6d','ded8c4','aaa087')),
 ('leather','Atelier des lacets de voyage','lacedpouch',('59443a','c5a68a','8d9482','b89d75','e3daca','ae9f8d')),
 ('decor','Atelier des ornements en bois courbé','spiraldecor',('62503a','c6b58c','859577','b6a172','e1dfcb','aaa38c')),
 ('decor','Atelier des petits masques abstraits','abstractmask',('5d4545','c6ad9a','988695','b69e99','e4d9d8','b1a2a3')),
 ('decor','Atelier des étoiles en tissu','starcloth',('564752','c6b0a2','9588a0','b3a0aa','e3dbe4','b1a4b3')),
 ('home','Atelier des paniers à torchons','clothbasket',('635543','c9b993','8b9480','b7a98b','e3dfd1','aaa291')),
 ('home','Atelier des lampes à huile de lecture','desk_oil',('5b4a39','c0ac88','868e79','b7a17b','e0dcd1','a49f91')),
 ('home','Atelier des porte-serviettes','towelladder',('5c4836','c2aa80','7e8d75','b49768','e1d9c7','a99c87')),
)
CATALOGUE=tuple((name,f'v8:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='stoolmini':
  for x in(-.075,.075):
   for z in(-.066,.066):m.poutre((x,0,z),(x*.88,.15,z*.88),.028,a.DK)
  box(m,0,.148,0,.20,.045,.18,cc,a.BOIS,.017)
 elif kind=='woodsample':
  for j in range(3):box(m,-.087+j*.087,0,0,.08,.037,.27,(a.DK,a.MAT,a.CL)[j],a.BOIS,.008)
  for j in range(3):m.courbe([(-.10+j*.087,.039,-.1),(-.08+j*.087,.041,0),(-.10+j*.087,.039,.1)],.002,a.ACC,a.BOIS,5)
 elif kind=='latticebox':
  box(m,0,0,0,.30,.043,.23,a.DK)
  for x in(-.138,.138):box(m,x,.043,0,.025,.13,.23,cc)
  for z in(-.104,.104):
   for j in range(5):box(m,-.11+j*.055,.043,z,.024,.13,.022,cc)
  box(m,0,.171,0,.30,.027,.23,a.CL,a.BOIS,.008)
 elif kind=='panhandle':
  for x in(-.08,.08):box(m,x,0,0,.045,.036,.24,cc,a.BOIS,.012);box(m,x,.036,-.104,.057,.024,.06,a.CL,a.LAITON,.007)
 elif kind=='knocker':
  box(m,0,0,0,.19,.038,.24,a.DK,a.BOIS,.021);ring(m,.036,.081,.060,.018,cc,a.LAITON,18);box(m,0,.054,.10,.045,.026,.067,a.CL,a.LAITON,.008)
 elif kind=='charmcase':
  box(m,0,0,0,.29,.04,.22,a.DK)
  for j in range(3):
   with m.repere(-.09+j*.09,.04,0):ring(m,0,.039,.023,.022,(a.ACC,a.MAT,a.CL)[j],a.LAITON,18)
 elif kind=='leafplate':
  turned(m,[(0,.095),(.02,.12),(.04,.16),(.055,.16),(.055,.143),(.026,.11),(.02,.08)],a.CL,a.GRÈS)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.10,.046,sin(ang)*.10),(.024,.008,.015),cc,a.ÉMAIL,12,8)
 elif kind=='ribjug':
  a.shell_vase(m,.11,.23+.012*t,cc,a.GRÈS,1)
  for j in range(8):ang=j*pi/4;m.courbe([(cos(ang)*.068,.022,sin(ang)*.068),(cos(ang)*.107,.11,sin(ang)*.107),(cos(ang)*.075,.18,sin(ang)*.075)],.005,a.CL,a.GRÈS,6)
 elif kind=='patternbowl':
  turned(m,[(0,.079),(.018,.11),(.075,.145),(.095,.142),(.095,.127),(.065,.118),(.022,.069)],cc,a.GRÈS)
  ring(m,.093,.142,.133,.008,a.CL,a.GRÈS,24)
 elif kind=='fringebundle':
  box(m,0,0,0,.31,.072,.26,cc,a.ÉTOFFE,.019)
  for j in range(11):x=-.135+j*.027;m.courbe([(x,.067,.11),(x+.008,.048,.14),(x,.028,.17)],.005,a.CL,a.ÉTOFFE,6)
 elif kind=='wovenband':
  for j in range(3):box(m,0,j*.029,0,.29,.03,.13,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,.012)
  for j in range(6):box(m,-.12+j*.048,.087,0,.024,.005,.12,a.CL,a.ÉTOFFE,.002)
 elif kind=='bookpouch':
  box(m,0,0,0,.25,.07,.29,cc,a.ÉTOFFE,.021);box(m,0,.068,.07,.24,.023,.12,a.CL,a.ÉTOFFE,.009)
  m.courbe([(-.08,.092,.075),(0,.105,.075),(.08,.092,.075)],.004,a.DK,a.ÉTOFFE,6)
 elif kind=='foldpage':
  box(m,0,0,0,.29,.015,.25,a.CL,a.ÉTOFFE,.003)
  for j in range(3):box(m,-.05+j*.05,.015+j*.009,0,.17,.009,.22,cc,a.ÉTOFFE,.002)
  for j in range(5):box(m,-.06,.044,-.08+j*.038,.17,.002,.003,a.DK,a.ÉTOFFE,.0007)
 elif kind=='tiedfolio':
  for j in range(5):box(m,.004*j,j*.014,0,.29,.014,.24,a.CL,a.ÉTOFFE,.003)
  box(m,0,.069,0,.045,.01,.24,cc,a.ÉTOFFE,.003);m.courbe([(-.09,.080,0),(0,.107,0),(.09,.080,0)],.006,cc,a.ÉTOFFE,6)
 elif kind=='bookmark':
  for j in range(3):box(m,-.072+j*.072,0,0,.055,.025,.27,(a.ACC,a.MAT,a.CL)[j],a.BOIS,.008);m.fut((-.072+j*.072,.025,.10),(-.072+j*.072,.03,.10),.010,.009,a.DK,a.BOIS,12)
 elif kind=='hangpot':
  a.shell_vase(m,.105,.13,cc,a.GRÈS,0)
  for j in range(3):ang=j*2*pi/3;m.courbe([(cos(ang)*.094,.12,sin(ang)*.094),(cos(ang)*.11,.20,sin(ang)*.11),(0,.29,0)],.006,a.CL,a.ÉTOFFE,6)
 elif kind=='windowbox':
  box(m,0,0,0,.32,.045,.22,a.DK)
  for x in(-.145,.145):box(m,x,.044,0,.025,.13,.22,cc)
  for z in(-.095,.095):box(m,0,.044,z,.27,.13,.025,cc)
  box(m,0,.06,0,.27,.08,.16,a.DK,a.GRÈS,.008)
  for j in range(4):x=-.10+j*.067;m.poutre((x,.14,0),(x,.24+(j%2)*.02,0),.007,a.ACC);m.boule((x,.23,0),(.028,.018,.02),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='tinwater':
  a.shell_vase(m,.095,.16,cc,a.LAITON,1);m.courbe([(.09,.075,0),(.15,.13,0),(.2,.15,0)],.018,a.CL,a.LAITON,7);ring(m,.14,.034,.025,.012,a.CL,a.LAITON,18)
 elif kind=='candiedcup':
  turned(m,[(0,.085),(.02,.11),(.07,.135),(.085,.13),(.085,.117),(.065,.11),(.02,.07)],a.CL,a.GRÈS)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.075,.064,sin(ang)*.075),(.029,.025,.027),cc,a.GRÈS,14,8)
 elif kind=='ricecake':
  for j in range(3):m.fut((0,j*.038,0),(0,(j+1)*.038,0),.128-j*.012,.127-j*.012,cc,a.GRÈS,24)
  for j in range(5):m.boule((cos(j*2*pi/5)*.064,.115,sin(j*2*pi/5)*.064),(.014,.007,.012),a.CL,a.GRÈS,10,6)
 elif kind=='tinyroll':
  for j in range(3):x=-.096+j*.096;m.boule((x,.058,0),(.044,.058,.081),cc,a.GRÈS,18,10)
 elif kind=='bottlecase':
  turned(m,[(0,.086),(.035,.118),(.17,.117),(.19,.084),(.22,.072)],cc,a.ÉTOFFE)
  m.courbe([(-.11,.15,0),(-.14,.24,0),(0,.29,0),(.14,.24,0),(.11,.15,0)],.009,a.CL,a.ÉTOFFE,8)
 elif kind=='toolroll':
  box(m,0,0,0,.31,.038,.24,cc,a.ÉTOFFE,.016)
  for j in range(4):m.poutre((-.10+j*.066,.048,-.07),(-.10+j*.066,.05,.07),.016,a.CL)
  box(m,0,.067,.05,.30,.02,.08,a.DK,a.ÉTOFFE,.008)
 elif kind=='lacedpouch':
  turned(m,[(0,.078),(.032,.114),(.13,.11),(.17,.064),(.19,.077)],cc,a.ÉTOFFE)
  for j in range(8):ang=j*pi/4;m.courbe([(cos(ang)*.067,.17,sin(ang)*.067),(cos(ang+.25)*.073,.185,sin(ang+.25)*.073)],.005,a.CL,a.ÉTOFFE,6)
 elif kind=='spiraldecor':
  box(m,0,0,0,.25,.04,.18,a.DK)
  m.courbe([(cos(j*pi/8)*(.025+j*.004),.045,sin(j*pi/8)*(.025+j*.004))for j in range(25)],.012,cc,a.BOIS,8)
 elif kind=='abstractmask':
  m.boule((0,.062,0),(.12,.062,.15),cc,a.BOIS,24,12)
  for x in(-.044,.044):m.boule((x,.116,-.04),(.028,.008,.017),a.DK,a.BOIS,14,8)
  m.courbe([(-.054,.119,.047),(0,.125,.065),(.054,.119,.047)],.006,a.CL,a.BOIS,6)
 elif kind=='starcloth':
  for j in range(5):ang=j*2*pi/5;m.poutre((0,.025,0),(cos(ang)*.13,.029,sin(ang)*.13),.042,cc)
  m.boule((0,.031,0),(.046,.025,.046),a.CL,a.ÉTOFFE,16,10)
 elif kind=='clothbasket':
  turned(m,[(0,.10),(.025,.12),(.15,.145),(.18,.142),(.18,.13),(.15,.129),(.03,.095)],cc,a.BOIS)
  for y in(.05,.10,.15):ring(m,y,.123+y*.12,.116+y*.12,.009,a.CL,a.BOIS)
  box(m,0,.115,0,.20,.079,.18,a.CL,a.ÉTOFFE,.022)
 elif kind=='desk_oil':
  turned(m,[(0,.096),(.02,.13),(.055,.14),(.07,.12),(.07,.105),(.04,.09)],cc,a.GRÈS)
  m.courbe([(.065,.056,0),(.105,.066,0),(.137,.063,0)],.007,a.DK,a.ÉTOFFE,6)
  m.boule((.135,.076,0),(.012,.017,.012),a.CL,a.GRÈS,10,8)
 elif kind=='towelladder':
  for x in(-.11,.11):box(m,x,0,0,.035,.045,.20,a.DK);m.poutre((x,.044,0),(x,.31,-.02),.026,cc)
  for y in(.12,.21,.30):m.poutre((-.11,y,-.02),(.11,y,-.02),.022,a.CL)
 else:return e.item(m,kind,i,mode)

def work_tools(m,fam,xx,yy,zz):
 """Role-specific working surfaces, tools shown in use; all bases on measured plane."""
 with m.repere(xx,yy,zz):
  if fam=='wood':
   box(m,-.12,0,0,.22,.036,.15,a.DK);m.poutre((-.16,.037,-.05),(.12,.047,.03),.025,a.CL);box(m,.13,.037,.03,.08,.036,.075,a.MAT,a.BOIS,.007)
  elif fam=='metal':
   box(m,-.11,0,0,.18,.045,.15,a.DK,a.FER,.008);m.poutre((-.16,.045,-.06),(.12,.065,.05),.023,a.CL);box(m,.11,.032,.05,.085,.065,.065,a.MAT,a.FER,.008)
  elif fam=='ceramic':
   for x in(-.12,.10):box(m,x,0,0,.14,.02,.12,(a.ACC if x<0 else a.MAT),a.GRÈS,.006)
   m.poutre((-.13,.023,.085),(.13,.025,.076),.014,a.DK)
  elif fam=='cloth':
   for j in range(3):m.fut((-.10+j*.10,0,0),(-.10+j*.10,.075,0),.032,.032,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,16)
   m.poutre((-.14,.008,.075),(.14,.008,.075),.012,a.DK)
  elif fam=='paper':
   box(m,0,0,0,.27,.028,.17,a.CL,a.ÉTOFFE,.004)
   for j in range(4):box(m,0,.028,-.06+j*.04,.18,.002,.003,a.DK,a.ÉTOFFE,.001)
   m.poutre((-.12,.031,-.07),(.13,.033,.08),.008,a.DK)
  elif fam=='garden':
   box(m,0,0,0,.26,.025,.16,a.DK);m.poutre((-.15,.025,.03),(.12,.04,.03),.022,a.CL);box(m,.11,.025,-.03,.08,.017,.075,a.MAT,a.FER,.007)
  elif fam=='food':
   box(m,0,0,0,.26,.028,.17,a.DK);m.fut((-.13,.057,.02),(.13,.057,.02),.029,.029,a.CL,a.BOIS,18)
  elif fam=='leather':
   box(m,0,0,0,.25,.038,.16,a.MAT,a.ÉTOFFE,.012)
   for j in range(5):m.poutre((-.10+j*.05,.038,-.05),(-.10+j*.05,.047,-.03),.005,a.CL)
   m.poutre((-.13,.043,.07),(.13,.052,.07),.014,a.DK)
  else:
   box(m,0,0,0,.25,.027,.16,a.DK);m.poutre((-.12,.03,-.05),(.12,.04,.04),.019,a.CL)
   for j in range(3):box(m,-.08+j*.08,.028,-.055,.052,.022,.046,(a.ACC,a.MAT,a.CL)[j],a.BOIS,.006)

def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];h=.96
 w=2.05+.075*(k%3);p=1.05+.04*(k%2);a.table_support(m,w,p,h,k)
 # Lower front rail and apron joints, physically connected to legs and top.
 box(m,0,h-.19,p*.39,w*.80,.065,.065,a.DK)
 for x in(-w*.39,w*.39):box(m,x,h-.18,p*.40,.12,.08,.045,a.CL)
 # Work sample, finishing table and separate small tool area; front z positive.
 box(m,-.46,h,-.16,.65,.045,.55,a.DK)
 with m.repere(-.46,h+.045,-.16):item(m,prod,4,k)
 work_tools(m,fam,-.47,h,.30)
 with m.repere(.47,h,.12):item(m,prod,2,k)
 # A low back board has sample cards and actual tool fixtures, not a featureless wall.
 for x in(-.84,.84):m.poutre((x,h,-p*.39),(x,1.66,-p*.39),.08,a.DK)
 box(m,0,1.36,-p*.39,1.70,.30,.07,a.DK)
 for j in range(3):
  x=-.53+j*.53;box(m,x,1.415,-p*.35,.27,.18,.026,(a.ACC,a.MAT,a.CL)[j],a.BOIS,.012)
  m.poutre((x-.10,1.45,-p*.33),(x+.10,1.56,-p*.33),.014,a.CL)
 # Two underside supports and a shallow supply drawer, not ground clutter.
 box(m,.54,.30,0,.68,.36,.48,a.DK)
 box(m,.54,.385,.24,.59,.19,.027,a.CL);box(m,.54,.47,.262,.11,.024,.018,a.ACC,a.LAITON,.004)

def stock(m):
 idx=int(a.ROLE[1].split(':')[2]);prod=a.ROLE[2];k=a.ART_SEED;w=1.75+.08*(k%3);dep=.76+.035*(k%2)
 # Open front, modest rear rails, asymmetric level stock quantities and WIP tags.
 for x in(-w*.46,w*.46):box(m,x,0,0,.11,1.62,dep*.85,a.DK)
 for y in(.13,.83,1.52):box(m,0,y,0,w,.085,dep,a.CL)
 for y in(.28,.99):box(m,0,y,-dep*.42,w*.91,.06,.045,a.DK)
 for j in range(3):
  with m.repere((j-1)*w*.28,.215,0):item(m,prod,j,k)
 for j in range(4):
  with m.repere((j-1.5)*w*.215,.915,0):item(m,prod,j+3,k)
 # Small labels and trim recessed on front shelf edge, not floating.
 for x in(-w*.30,0,w*.30):box(m,x,.865,dep*.505,.095,.037,.017,a.ACC,a.BOIS,.006)
 box(m,0,1.605,0,w,.038,dep,a.DK)

def wall_detail(m):
 """Freestanding shallow sample cabinet: trim, back board, attached role tools, samples."""
 fam=a.ROLE[1].split(':')[1];k=a.ART_SEED;w=1.18+.07*(k%3)
 for x in(-w*.44,w*.44):box(m,x,0,0,.11,.12,.48,a.DK);m.poutre((x,.11,-.16),(x,1.55,-.16),.075,a.DK)
 box(m,0,.12,-.07,w,.075,.46,a.CL);box(m,0,.84,-.07,w,.075,.46,a.CL)
 box(m,0,.91,-.20,w,.65,.06,a.DK)
 for j in range(3):
  x=(j-1)*w*.29;box(m,x,1.12,-.16,.21,.24,.026,(a.ACC,a.MAT,a.CL)[j],a.BOIS,.01)
  m.poutre((x-.068,1.18,-.142),(x+.068,1.29,-.142),.014,a.CL)
 work_tools(m,fam,0,.915,0)
 with m.repere(0,.195,0):item(m,a.ROLE[2],3,k)

def private_detail(m):
 """Private sitting/reading or dressing clue, no business products."""
 k=a.ART_SEED;w=.88+.07*(k%3)
 for x in(-w*.39,w*.39):
  for z in(-.19,.19):m.poutre((x,0,z),(x,.39,z),.075,a.DK)
 box(m,0,.385,0,w,.085,.52,a.DK,a.BOIS,.026)
 m.boule((0,.51,0),(w*.43,.040,.23),a.ACC,a.ÉTOFFE,24,14)
 for x in(-w*.39,w*.39):m.poutre((x,.40,-.21),(x,.92,-.21),.075,a.DK)
 box(m,0,.81,-.21,w,.12,.08,a.CL,a.BOIS,.018)
 # Small attached side shelf with personal cup/lamp or folded note, supported by stool structure.
 box(m,w*.38,.465,.06,.24,.04,.20,a.CL,a.BOIS,.014)
 with m.repere(w*.38,.505,.06):e.item(m,('towel','herbbook','pendant','desk_oil')[k%4] if k%4!=3 else 'washcup',1,k)

def front_place(d,nom,fn,lev,preferred,rotation,protected,required=True):
 """Exact AABB placement; camera only in frontal/diagonal half-space, not behind furniture."""
 y=a.LEVELS[lev];tag='Serie'+nom;key=tag+'_0';d.serie(nom,(0.,0.,0.),0.,fn)
 vertices=d.lots[tag].sommets;xyz=[(u,yb,-zb) for u,zb,yb in vertices]
 if not xyz:raise ValueError('lot vide '+nom)
 px,pz=preferred;grid=[(px,pz)]+[(a.XL+.55+(a.XR-a.XL-1.10)*(i+.5)/15,a.ZL+.55+(a.ZR-a.ZL-1.10)*(j+.5)/12)for i in range(15)for j in range(12)]
 grid.sort(key=lambda t:(hypot(t[0]-px,t[1]-pz),t[0],t[1]));options=[]
 for theta in (rotation,rotation+pi,rotation+pi/2,rotation-pi/2):
  c,s=cos(theta),sin(theta);v=[(c*u-s*w,vv,s*u+c*w)for u,vv,w in xyz]
  lo=[min(t[i]for t in v)for i in range(3)];hi=[max(t[i]for t in v)for i in range(3)]
  if abs(lo[1])>.04:raise ValueError('appui hors gabarit '+nom+str(lo))
  wx=hi[0]-lo[0]+.036;dz=hi[2]-lo[2]+.036;height=hi[1]-min(0.,lo[1]);cx0=(hi[0]+lo[0])/2;cz0=(hi[2]+lo[2])/2
  for x,z in grid:
   cx,cz=x+cx0,z+cz0
   if not a.emprise_libre(d,cx,cz,y,wx,dz,height,.12,protected):continue
   if lev==0 and z>a.ZR-3.1 and abs(cx)<wx/2+.63:continue
   pts=[]
   # 0° front, ≤60° side-front. Positive projection on local +Z always.
   for j,delta in enumerate((0.,pi/4,-pi/4,pi/3,-pi/3)):
    ang=theta+pi/2+delta;ux,vz=cos(ang),sin(ang)
    for off in (.90,1.12,1.38,1.66):
     sx=cx+ux*(wx/2+off);sz=cz+vz*(dz/2+off)
     gap=hypot(max(abs(sx-cx)-wx/2,0),max(abs(sz-cz)-dz/2,0))
     if gap>=.54 and a.libre_station(d,sx,sz,y):pts.append((sx,sz,j));break
   if pts:
    sx,sz,j=pts[0];score=hypot(x-px,z-pz)+.06*j;options.append((score,theta,x,z,cx,cz,wx,dz,height,lo,hi,sx,sz));break
  if options and options[-1][0]<.35:break
 if not options:
  d.plan['series'].pop(key);d.lots.pop(tag)
  if required:raise ValueError('aucune pose frontale '+nom+str(lev))
  return None
 _,theta,x,z,cx,cz,wx,dz,height,lo,hi,sx,sz=min(options,key=lambda o:o[0]);d.plan['series'][key][0]=[x,y,z,theta]
 mini=min(lo[1],0.);d.bloc((cx,y+(hi[1]+mini)/2,cz),(wx,hi[1]-mini,dz))
 if not a.libre_station(d,sx,sz,y):raise ValueError('station déplacée '+nom)
 protected.append((sx,sz,y))
 # Protect the new view ray before any later furniture, not just its eye.
 ray_n=max(1,ceil(hypot(cx-sx,cz-sz)/.16))
 protected.extend((sx+(cx-sx)*i/ray_n,sz+(cz-sz)*i/ray_n,y) for i in range(1,ray_n))
 tgt=(cx,y+min(1.33,max(.72,hi[1]*.70)),cz)
 print('POSE FRONT',nom,lev,round(cos(theta)*(sz-cz)-sin(theta)*(sx-cx),3),flush=True)
 return (sx,sz,y,tgt,cx,cz)

def enrich_plan(d):
 placed=a._V8_PLAN(d)
 # Existing route frozen; protect all waypoints AND interpolated points per horizontal segment, radius .52.
 protected=[(x,z,y)for _,x,z,y in d.plan['stations']]
 for p,q in zip(d.plan['parcours'],d.plan['parcours'][1:]):
  if abs(p[2]-q[2])>.01:continue
  n=max(1,ceil(hypot(q[0]-p[0],q[1]-p[1])/.10))
  protected.extend((p[0]+(q[0]-p[0])*i/n,p[1]+(q[1]-p[1])*i/n,p[2])for i in range(n+1))
 # Preserve all pre-existing view eyes to avoid an accessory blocking the camera's capsule.
 for v in d.plan['vues'].values():
  n=max(1,ceil(hypot(v[3]-v[0],v[5]-v[2])/.16));protected.extend((v[0]+(v[3]-v[0])*i/n,v[2]+(v[5]-v[2])*i/n,v[1]-1.67) for i in range(n+1))
 for lev,y in enumerate(a.LEVELS):
  last=lev==len(a.LEVELS)-1;fn=private_detail if last else wall_detail;name=('CoinFoyer' if last else 'EchantillonsMur')+str(lev)
  # First prefer side wall away from entrance; allow safe alternate positions.
  xx=(a.XL+1.25)if (a.ART_SEED+lev)%2 else (a.XR-1.25)
  pose=front_place(d,name,fn,lev,(xx,a.ZR-4.9),(-pi/2 if xx<0 else pi/2),protected,False)
  if pose:
   sx,sz,yy,target,cx,cz=pose;d.vue('detail_'+str(lev),(sx,yy+1.67,sz),target,58,int(yy>0));placed.append((lev,cx,cz,name))
 # Side witnesses for principal two assets: extra eyes if exact floor and clear capsule; visibility advisory only.
 for name,key in (('SeriePosteMetier_0','metier'),('SeriePiecesEtal_0','stock')):
  x,y,z,theta=d.plan['series'][name][0];target=d.plan['vues'][key][3:6]
  for delta in (pi/4,-pi/4,pi/3,-pi/3):
   ang=theta+pi/2+delta
   for r in (1.7,2.0,2.3):
    xx,zz=x+cos(ang)*r,z+sin(ang)*r
    if not a.libre_station(d,xx,zz,y):continue
    clear=True
    for mx,mz,mw,md,my,mh in d.plan['murs']:
     if my+mh<min(y+1.67,target[1]) or my>max(y+1.67,target[1]):continue
     if abs(target[0]-mx)<=mw/2+.001 and abs(target[2]-mz)<=md/2+.001:continue
     if a.T.coupe_rectangle_ouvert((xx,zz),(target[0],target[2]),mx-mw/2,mx+mw/2,mz-md/2,mz+md/2):clear=False;break
    if clear:d.vue(key+'_lateral',(xx,y+1.67,zz),tuple(target),58,0);break
   else:continue
   break
 return placed

def _scoped(fn,*args):
 keys=('CATALOGUE','ouvrage','heroes','stock','repas_prive','coffre_prive','placement_mesure','planifier');prev=tuple(getattr(a,k)for k in keys);a._V8_PLAN=a.planifier
 for k,v in zip(keys,(CATALOGUE,item,hero,stock,e.meal,e.chest,front_place,enrich_plan)):setattr(a,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(a,k,v)
  del a._V8_PLAN

def construire_candidat(row,role_index,seed):return _scoped(a.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(a.run,row,role_index,seed)
