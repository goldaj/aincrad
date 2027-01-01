"""Catalogue 19: frozen V18 art foundation; three original footboard joinery variants.
Neutral architecture, distinct métier, occupant and focal lighting preserved.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
_previous_item=foundation.item
PROFILES=(
 ('wood','Atelier des fabricants de casiers à petites portes','cubiclepanel',('5b4a37','c6b28b','937453','b8a779','ddd2c1','968671'),'fitting'),
 ('wood','Atelier des petits supports de tasse à trois pieds','tripodrest',('634e38','c8af85','798e78','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Atelier des réparateurs de plateaux à rebord courbe','bowtray',('5b4a3b','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Atelier des artisans de petites boîtes à rivets','rivetcase',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Atelier des réparateurs de porte-lampes à crochet','bentstand',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Atelier des fabricants de ronds de table gravés','ringcoaster',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Atelier des soucoupes à pied torsadé','twistdish',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Atelier des petites jarres à décor de chevrons','chevronjar',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Atelier des coupelles à double bec','twinspout',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Atelier des étuis de voyage à bord perlés','beadcase',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Atelier des bandes de col à trois plis','pleatstrip',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Atelier des linges de table enroulés en anneau','napkinloop',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Atelier des carnets à charnière de fil','hingebook',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Atelier des petits sachets de correspondance','letterpouch',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Atelier des supports de registre à double volet','regstand',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Atelier des pots à trois pousses grimpantes','climbpot',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Atelier des corbeilles de bulbes compartimentés','bulbbasket',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Atelier des supports de petites fleurs en cercle','flowercircle',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Atelier des petits pains tressés courts','shortbraid',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Atelier des tartelettes garnies de trois baies','berrytarts',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Atelier des bols de crème à décor de feuille','leafcream',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Atelier des petits bourses à cordon et nœud','knottedpurse',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Atelier des pièces de cuir pour poignées cousues','sewnhandle',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Atelier des housses de carnet à rabat rond','roundfold',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Atelier des petites figurines de moutons en bois','woodsheep',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Atelier des médaillons à motifs de spirale double','doublemedal',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Atelier des petits mobiles de lune et étoiles','starmoon',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Atelier des supports de peignes à deux niveaux','combstep',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Atelier des petits coffrets de linge à couvercle','lidlinen',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Atelier des plateaux de chevet à poignée haute','hightray',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
CATALOGUE=tuple((name,f'v19:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='cubiclepanel':
  box(m,0,0,0,.29,.034,.22,a.DK)
  box(m,0,.033,0,.28,.13,.20,cc)
  for x in(-.065,.065):box(m,x,.052,.11,.12,.09,.019,a.CL);box(m,x,.091,.121,.023,.013,.012,a.DK,a.LAITON,.003)
 elif kind=='tripodrest':
  for j in range(3):q=j*2*pi/3;m.fut((cos(q)*.07,0,sin(q)*.07),(cos(q)*.06,.08,sin(q)*.06),.019,.024,cc,a.BOIS,14)
  with m.repere(0,.079,0):ring(m,0,.115,.077,.028,a.CL,a.BOIS,24)
 elif kind=='bowtray':
  box(m,0,0,0,.30,.034,.22,a.DK)
  for z in(-.096,.096):m.courbe([(-.13,.034,z),(0,.065,z),(.13,.034,z)],.013,cc,a.BOIS,8)
  for x in(-.13,.13):box(m,x,.033,0,.022,.035,.20,a.CL)
 elif kind=='rivetcase':
  box(m,0,0,0,.25,.10,.19,cc,a.LAITON,.011)
  box(m,0,.099,0,.25,.018,.19,a.CL,a.LAITON,.007)
  for x in(-.10,.10):
   for z in(-.07,.07):m.boule((x,.118,z),(.008,.005,.008),a.DK,a.LAITON,10,6)
 elif kind=='bentstand':
  turned(m,[(0,.08),(.022,.09),(.036,.045),(.10,.024),(.20,.022)],cc,a.LAITON)
  m.courbe([(0,.199,0),(.04,.25,0),(.10,.235,0),(.10,.19,0)],.008,a.CL,a.LAITON,9)
 elif kind=='ringcoaster':
  m.fut((0,0,0),(0,.025,0),.113,.113,cc,a.LAITON,30)
  ring(m,.025,.10,.092,.005,a.CL,a.LAITON,30);ring(m,.026,.057,.051,.005,a.DK,a.LAITON,24)
 elif kind=='twistdish':
  turned(m,[(0,.064),(.025,.075),(.055,.035),(.082,.045),(.108,.113),(.125,.13),(.125,.116),(.11,.103),(.083,.041)],cc,a.GRÈS)
  for j in range(5):q=j*2*pi/5;m.poutre((cos(q)*.065,.03,sin(q)*.065),(cos(q+.35)*.040,.075,sin(q+.35)*.04),.006,a.CL,a.GRÈS)
 elif kind=='chevronjar':
  turned(m,[(0,.076),(.023,.11),(.10,.117),(.16,.095),(.18,.09),(.18,.077),(.15,.077),(.025,.065)],cc,a.GRÈS)
  for j in range(8):q=j*pi/4;m.poutre((cos(q)*.117,.085,sin(q)*.117),(cos(q+.20)*.117,.12,sin(q+.20)*.117),.006,a.CL)
 elif kind=='twinspout':
  turned(m,[(0,.075),(.02,.11),(.075,.13),(.093,.127),(.093,.114),(.073,.104),(.022,.063)],cc,a.GRÈS)
  for x in(-1,1):m.courbe([(x*.115,.083,0),(x*.154,.096,0),(x*.17,.083,0)],.009,a.CL,a.GRÈS,8)
 elif kind=='beadcase':
  box(m,0,0,0,.28,.063,.20,cc,a.ÉTOFFE,.021)
  for j in range(8):x=-.115+j*.033;m.boule((x,.063,.081),(.007,.006,.007),a.CL,a.ÉTOFFE,10,6)
 elif kind=='pleatstrip':
  box(m,0,0,0,.30,.024,.12,cc,a.ÉTOFFE,.008)
  for x in(-.095,0,.095):m.courbe([(x,.025,-.05),(x,.055,0),(x,.025,.05)],.015,a.CL,a.ÉTOFFE,8)
 elif kind=='napkinloop':
  ring(m,0,.10,.065,.044,cc,a.ÉTOFFE,26)
  m.fut((0,.027,-.105),(0,.027,.105),.025,.025,a.CL,a.ÉTOFFE,20)
 elif kind=='hingebook':
  a.livre(m,.27,.30,.061,cc,i)
  for z in(-.09,-.03,.03,.09):m.courbe([(-.13,.015,z),(-.143,.031,z),(-.13,.05,z)],.004,a.CL,a.ÉTOFFE,7)
 elif kind=='letterpouch':
  box(m,0,0,0,.29,.048,.22,cc,a.ÉTOFFE,.018)
  box(m,0,.047,.045,.27,.023,.13,a.CL,a.ÉTOFFE,.008)
  m.fut((0,.068,.07),(0,.08,.07),.022,.022,a.DK,a.GRÈS,16)
 elif kind=='regstand':
  box(m,0,0,0,.23,.034,.20,a.DK)
  for x in(-.09,.09):m.poutre((x,.033,-.07),(x,.19,.065),.022,cc)
  box(m,0,.065,.075,.22,.11,.021,a.CL)
  for x in(-.055,.055):box(m,x,.09,.087,.09,.065,.011,cc,a.ÉTOFFE,.005)
 elif kind=='climbpot':
  a.shell_vase(m,.095,.13,cc,a.GRÈS,0)
  for j in range(3):q=j*2*pi/3;m.poutre((cos(q)*.04,.10,sin(q)*.04),(cos(q)*.065,.24,sin(q)*.065),.006,a.CL);m.boule((cos(q)*.065,.22,sin(q)*.065),(.024,.014,.025),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='bulbbasket':
  turned(m,[(0,.085),(.024,.12),(.12,.14),(.135,.138),(.135,.124),(.12,.117),(.029,.074)],cc,a.BOIS)
  for j in range(3):q=j*2*pi/3;m.boule((cos(q)*.06,.073,sin(q)*.06),(.029,.033,.031),a.CL,a.GRÈS,16,10)
 elif kind=='flowercircle':
  ring(m,0,.13,.087,.032,cc,a.BOIS,26)
  for j in range(5):q=j*2*pi/5;m.poutre((cos(q)*.108,.031,sin(q)*.108),(cos(q)*.108,.105,sin(q)*.108),.006,a.CL);m.boule((cos(q)*.108,.106,sin(q)*.108),(.019,.015,.022),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='shortbraid':
  for phi in(0,pi):m.courbe([(-.11+j*.014,.043+sin(j*pi/5+phi)*.014,cos(j*pi/5+phi)*.024)for j in range(17)],.029,cc,a.GRÈS,10)
 elif kind=='berrytarts':
  turned(m,[(0,.078),(.018,.11),(.062,.12),(.075,.117),(.075,.105),(.061,.099),(.019,.067)],cc,a.GRÈS)
  m.fut((0,.039,0),(0,.058,0),.093,.096,a.CL,a.GRÈS,22)
  for j in range(3):q=j*2*pi/3;m.boule((cos(q)*.046,.075,sin(q)*.046),(.021,.017,.021),a.MAT,a.GRÈS,14,8)
 elif kind=='leafcream':
  turned(m,[(0,.055),(.018,.084),(.07,.093),(.10,.091),(.10,.079),(.075,.067),(.021,.048)],cc,a.GRÈS)
  m.fut((0,.046,0),(0,.08,0),.062,.07,a.CL,a.GRÈS,22)
  m.boule((.012,.084,.013),(.032,.009,.018),a.ACC,a.GRÈS,14,8)
 elif kind=='knottedpurse':
  m.boule((0,.071,0),(.102,.071,.083),cc,a.ÉTOFFE,22,12)
  box(m,0,.129,0,.14,.026,.10,a.CL,a.ÉTOFFE,.009)
  m.courbe([(-.06,.154,0),(0,.17,.025),(.06,.152,0)],.006,a.DK,a.ÉTOFFE,8)
 elif kind=='sewnhandle':
  for x in(-.105,.105):box(m,x,0,0,.056,.031,.072,a.DK,a.ÉTOFFE,.008)
  m.courbe([(-.105,.03,0),(-.08,.09,0),(0,.125,0),(.08,.09,0),(.105,.03,0)],.018,cc,a.ÉTOFFE,10)
  for x in(-.06,0,.06):m.boule((x,.116,0),(.007,.006,.007),a.CL,a.ÉTOFFE,10,6)
 elif kind=='roundfold':
  box(m,0,0,0,.27,.051,.22,cc,a.ÉTOFFE,.013)
  m.boule((0,.051,.05),(.12,.019,.082),a.CL,a.ÉTOFFE,20,10)
  m.boule((0,.073,.093),(.013,.005,.013),a.DK,a.LAITON,12,8)
 elif kind=='woodsheep':
  m.boule((0,.067,0),(.104,.063,.057),cc,a.BOIS,22,12)
  m.boule((.092,.095,0),(.039,.032,.034),a.CL,a.BOIS,16,10)
  for x in(-.06,.055):
   for z in(-.034,.034):m.poutre((x,0,z),(x,.055,z),.018,a.CL)
 elif kind=='doublemedal':
  m.fut((0,0,0),(0,.029,0),.115,.115,cc,a.GRÈS,26)
  for ph in(0,pi):m.courbe([(cos(j*pi/12+ph)*(.009+j*.002),.033,sin(j*pi/12+ph)*(.009+j*.002))for j in range(37)],.005,a.CL,a.GRÈS,7)
 elif kind=='starmoon':
  box(m,0,0,0,.27,.032,.18,a.DK);m.poutre((0,.031,0),(0,.267,0),.013,cc)
  m.poutre((0,.267,0),(.09,.24,0),.006,a.CL);m.courbe([(.09+cos(j*pi/10)*.029,.18+sin(j*pi/10)*.029,0)for j in range(2,18)],.009,cc,a.ÉTOFFE,7)
  m.poutre((0,.267,0),(-.09,.23,0),.006,a.CL)
  for j in range(5):q=j*2*pi/5;m.poutre((-.09,.15,0),(-.09+cos(q)*.025,.15+sin(q)*.025,0),.008,cc,a.ÉTOFFE)
 elif kind=='combstep':
  box(m,0,0,0,.27,.034,.18,a.DK)
  for x in(-.08,.08):
   box(m,x,.033,0,.09,.035,.17,cc)
   for j in range(5):z=-.067+j*.033;m.poutre((x-.033,.069,z),(x+.033,.09,z),.005,a.CL)
 elif kind=='lidlinen':
  box(m,0,0,0,.29,.073,.21,cc,a.BOIS,.01)
  box(m,0,.072,0,.30,.026,.22,a.CL,a.BOIS,.009)
  m.courbe([(-.055,.097,0),(0,.128,0),(.055,.097,0)],.008,a.DK,a.LAITON,8)
 elif kind=='hightray':
  box(m,0,0,0,.29,.034,.22,a.DK)
  for x in(-.133,.133):box(m,x,.033,0,.024,.06,.22,cc)
  for z in(-.095,.095):box(m,0,.033,z,.26,.06,.022,a.CL)
  m.courbe([(-.13,.092,0),(-.10,.17,0),(.10,.17,0),(.13,.092,0)],.013,cc,a.BOIS,9)
 else:return _previous_item(m,kind,i,mode)
def bed(m):
 # Keep proven frame, mattress, draped textile and pillows intact.
 base=a._V19_BED;m0=len(m.sommets);base(m)
 k=a.ART_SEED;w=1.17+.08*(k%4);p=1.92+.04*(k%3);z=-p*.505;style=k%3
 # Folded foot-end rail engages original frame, outside mattress and quilt footprint.
 for x in(-w*.43,w*.43):box(m,x,.34,z,.095,.43,.075,a.DK,a.BOIS,.012)
 if style==0:
  box(m,0,.69,z,w*.94,.08,.06,a.CL,a.BOIS,.009)
  for x in(-w*.26,0,w*.26):box(m,x,.40,z,.045,.29,.052,a.DK,a.BOIS,.005)
 elif style==1:
  box(m,0,.41,z,w*.85,.27,.055,a.CL,a.BOIS,.016)
  box(m,0,.66,z,w*.95,.085,.064,a.DK,a.BOIS,.009)
  box(m,0,.47,z-.027,w*.71,.15,.014,a.MAT,a.BOIS,.008)
 else:
  box(m,0,.40,z,w*.88,.055,.06,a.DK,a.BOIS,.008)
  box(m,0,.70,z,w*.94,.055,.064,a.CL,a.BOIS,.008)
  m.poutre((-w*.33,.445,z),(w*.33,.70,z),.036,a.DK);m.poutre((w*.33,.445,z),(-w*.33,.70,z),.036,a.CL)
 assert len(m.sommets)>m0
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(foundation,k)for k in keys);old=a.lit_prive
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(foundation,k,v)
 a._V19_BED=old;a.lit_prive=bed
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(foundation,k,v)
  a.lit_prive=old;del a._V19_BED
def construire_candidat(row,role_index,seed):return _scoped(foundation.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(foundation.run,row,role_index,seed)
