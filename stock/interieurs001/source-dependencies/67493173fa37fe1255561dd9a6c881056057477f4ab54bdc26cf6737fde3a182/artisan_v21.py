"""Catalogue 21: process-aware products, three manufacturing stages per role.
Frozen V18 foundation; units visibly unfinished, assembled and finished.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
_previous_item=foundation.item
PROFILES=(
 ('wood','Maison-atelier du réparateur de tabourets de cuisine','wipstool',('5b4a37','c6b28b','937453','b8a779','ddd2c1','968671'),'fitting'),
 ('wood','Maison-atelier de montage de cadres de lecture','wipframe',('634e38','c8af85','798e78','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Maison-atelier du menuisier de petites caisses de rangement','wipchest',('5b4a3b','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Maison-atelier de remise en état des petites coupes','wipcup',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Maison-atelier de montage de lanternes de table','wiplantern',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Maison-atelier de polissage des poignées de meubles','wiphandles',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Maison-atelier de tournage des petits pots à lait','wipmilkpot',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Maison-atelier de façonnage des bols de service','wipservingbowl',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Maison-atelier de décoration des jarres domestiques','wippaintjar',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Maison-atelier de reprise du linge de voyage','wiptravelcloth',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Maison-atelier de tissage de petites étoffes','wiploomcloth',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Maison-atelier de fabrication de petites poches textiles','wipclothbag',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Maison-atelier de reliure des livrets de voyage','wiptravelbook',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Maison-atelier de montage des petits écritoires','wipwritingtray',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Maison-atelier de pliage de cartes de correspondance','wipfoldcard',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Maison-atelier de mise en pot des jeunes pousses','wipplant',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Maison-atelier de tri et séchage des herbes','wipherbs',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Maison-atelier de montage des petites jardinières','wipplanter',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Maison-atelier de préparation des pains de route','wipbread',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Maison-atelier de préparation des douceurs aux baies','wipberrysweet',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Maison-atelier de garniture des petits plats cuits','wipmeal',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Maison-atelier de réparation des courroies de bagage','wipbagstrap',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Maison-atelier de fabrication des étuis de voyage','wipcase',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Maison-atelier de restauration de petites sacoches','wipeasypouch',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Maison-atelier de sculpture de petits oiseaux de bois','wipbird',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Maison-atelier des mosaïstes de rosaces domestiques','wipmosaic',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Maison-atelier de confection de petits mobiles textiles','wipmobile',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Maison-atelier de fabrication de nécessaires de toilette','wipbrushkit',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Maison-atelier de remise en état des boîtes de couture','wipsewbox',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Maison-atelier des petits plateaux de repas domestiques','wiptray',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
CATALOGUE=tuple((name,f'v21:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 phase=i%3;cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];raw=a.CL if phase==0 else cc
 if kind=='wipstool':
  for x in(-.095,.095):
   for z in(-.065,.065):m.poutre((x,0,z),(x,.105,z),.025,a.DK)
  box(m,0,.104,0,.26,.038,.18,raw)
  if phase>0:box(m,0,.142,0,.25,.014,.17,cc,a.BOIS,.008)
  if phase==2:m.boule((0,.177,0),(.108,.025,.073),a.CL,a.ÉTOFFE,20,10)
 elif kind=='wipframe':
  box(m,0,0,0,.31,.033,.22,a.DK)
  for x in(-.13,.13):box(m,x,.032,0,.028,.05,.22,raw)
  if phase>0:
   for z in(-.096,.096):box(m,0,.032,z,.26,.05,.026,cc)
  if phase==2:box(m,0,.033,0,.24,.02,.17,a.CL,a.ÉTOFFE,.005)
 elif kind=='wipchest':
  box(m,0,0,0,.29,.036,.21,a.DK)
  for x in(-.132,.132):box(m,x,.035,0,.025,.10,.21,raw)
  if phase>0:
   for z in(-.093,.093):box(m,0,.035,z,.27,.10,.025,cc)
  if phase==2:box(m,0,.134,0,.30,.026,.22,a.CL,a.BOIS,.008)
 elif kind=='wipcup':
  turned(m,[(0,.06),(.02,.08),(.09,.10),(.11,.10),(.11,.088),(.088,.08),(.022,.052)],raw,a.LAITON)
  if phase>0:m.courbe([(.09,.09,0),(.14,.095,0),(.13,.05,0),(.09,.043,0)],.010,cc,a.LAITON,8)
  if phase==2:ring(m,.078,.099,.094,.005,a.CL,a.LAITON)
 elif kind=='wiplantern':
  turned(m,[(0,.068),(.02,.078),(.03,.055)],raw,a.LAITON)
  for j in range(4):q=j*pi/2;m.poutre((cos(q)*.052,.029,sin(q)*.052),(cos(q)*.052,.17,sin(q)*.052),.009,cc)
  if phase>0:turned(m,[(.17,.071),(.19,.070),(.208,.030),(.213,.015)],cc,a.LAITON)
  if phase==2:m.fut((0,.03,0),(0,.164,0),.044,.044,a.CL,a.ÉMAIL,16)
 elif kind=='wiphandles':
  box(m,0,0,0,.28,.035,.20,a.DK)
  for x in(-.075,.075):
   box(m,x,.034,0,.055,.017,.10,raw,a.LAITON,.005)
   if phase>0:m.courbe([(x-.026,.05,0),(x,.09,.025),(x+.026,.05,0)],.009,cc,a.LAITON,8)
   if phase==2:m.boule((x,.093,.025),(.011,.005,.011),a.CL,a.LAITON,10,6)
 elif kind=='wipmilkpot':
  turned(m,[(0,.071),(.02,.093),(.095,.111),(.145,.076),(.19,.05),(.20,.052),(.20,.04),(.175,.039),(.022,.06)],raw,a.GRÈS)
  if phase>0:m.courbe([(.055,.175,0),(.13,.177,0),(.13,.095,0),(.102,.075,0)],.010,cc,a.GRÈS,8)
  if phase==2:ring(m,.075,.109,.103,.006,a.CL,a.ÉMAIL)
 elif kind=='wipservingbowl':
  turned(m,[(0,.073),(.023,.107),(.084,.137),(.10,.140),(.10,.126),(.083,.12),(.025,.065)],raw,a.GRÈS)
  if phase>0:ring(m,.066,.132,.125,.006,cc,a.GRÈS)
  if phase==2:
   for j in range(8):q=j*pi/4;m.boule((cos(q)*.135,.098,sin(q)*.135),(.007,.005,.007),a.CL,a.ÉMAIL,10,6)
 elif kind=='wippaintjar':
  turned(m,[(0,.081),(.022,.10),(.12,.11),(.16,.095),(.175,.09),(.175,.077),(.15,.077),(.025,.069)],raw,a.GRÈS)
  if phase>0:ring(m,.082,.109,.103,.008,cc,a.ÉMAIL)
  if phase==2:
   for j in range(6):q=j*pi/3;m.boule((cos(q)*.107,.12,sin(q)*.107),(.008,.015,.008),a.CL,a.ÉMAIL,10,6)
 elif kind=='wiptravelcloth':
  box(m,0,0,0,.30,.032,.22,raw,a.ÉTOFFE,.010)
  if phase>0:box(m,.035,.032,.03,.13,.017,.14,cc,a.ÉTOFFE,.005)
  if phase==2:
   for j in range(5):box(m,-.015+j*.022,.05,.092,.012,.003,.006,a.CL,a.ÉTOFFE,.001)
 elif kind=='wiploomcloth':
  box(m,0,0,0,.29,.026,.18,raw,a.ÉTOFFE,.009)
  for j in range(4+phase*2):x=-.12+j*.026;m.poutre((x,.028,-.08),(x,.028,.08),.004,cc)
  if phase==2:
   for z in(-.05,.05):m.poutre((-.12,.032,z),(.12,.032,z),.004,a.CL)
 elif kind=='wipclothbag':
  box(m,0,0,0,.26,.038+phase*.015,.20,raw,a.ÉTOFFE,.013)
  top=.038+phase*.015
  if phase>0:box(m,0,top-.002,.035,.24,.022,.13,cc,a.ÉTOFFE,.008)
  if phase==2:m.courbe([(-.09,top+.018,.08),(0,top+.022,.08),(.09,top+.018,.08)],.005,a.CL,a.ÉTOFFE,7)
 elif kind=='wiptravelbook':
  for j in range(3+phase):box(m,0,j*.013,0,.24,.013,.19,raw,a.ÉTOFFE,.003)
  top=(3+phase)*.013
  if phase>0:box(m,0,top,0,.26,.012,.21,cc,a.ÉTOFFE,.006)
  if phase==2:box(m,-.072,top+.012,0,.027,.005,.21,a.CL,a.ÉTOFFE,.002)
 elif kind=='wipwritingtray':
  box(m,0,0,0,.29,.035,.21,a.DK)
  for x in(-.13,.13):box(m,x,.034,0,.024,.065,.21,raw)
  if phase>0:box(m,0,.034,-.09,.27,.065,.024,cc)
  if phase==2:box(m,-.04,.04,0,.15,.025,.14,a.CL,a.ÉTOFFE,.004)
 elif kind=='wipfoldcard':
  box(m,0,0,0,.28,.016,.21,raw,a.ÉTOFFE,.004)
  if phase>0:box(m,.012,.016,0,.26,.015,.19,cc,a.ÉTOFFE,.004)
  if phase==2:m.fut((0,.031,0),(0,.043,0),.025,.025,a.CL,a.GRÈS,18)
 elif kind=='wipplant':
  turned(m,[(0,.064),(.023,.09),(.11,.103),(.12,.10),(.12,.087),(.10,.083),(.024,.056)],raw,a.GRÈS)
  if phase>0:m.poutre((0,.092,0),(0,.17+phase*.03,0),.006,cc)
  if phase==2:
   for x in(-.034,.034):m.boule((x,.193,0),(.029,.013,.023),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='wipherbs':
  box(m,0,0,0,.28,.033,.20,a.DK)
  for j in range(3+phase):x=-.10+j*.05;m.poutre((x,.034,-.07),(x,.11,.06),.006,raw)
  if phase>0:
   for j in range(3+phase):x=-.10+j*.05;m.boule((x,.11,.06),(.016,.01,.021),cc,a.ÉTOFFE,10,6)
  if phase==2:box(m,0,.072,0,.22,.006,.02,a.CL,a.ÉTOFFE,.002)
 elif kind=='wipplanter':
  box(m,0,0,0,.29,.035,.21,a.DK)
  for x in(-.13,.13):box(m,x,.034,0,.025,.12,.21,raw)
  for z in(-.09,.09):box(m,0,.034,z,.27,.12,.025,cc)
  if phase>0:box(m,0,.035,0,.24,.045,.15,a.MAT,a.GRÈS,.008)
  if phase==2:
   for x in(-.06,.06):m.poutre((x,.08,0),(x,.19,0),.006,a.CL);m.boule((x,.19,0),(.022,.012,.017),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='wipbread':
  h=.044+phase*.01
  m.boule((0,h,0),(.14,h,.074),raw,a.GRÈS,24,14)
  surf=lambda x,z:h*(1+max(0,1-(x/.14)**2-(z/.074)**2)**.5)
  if phase>0:m.courbe([(x,surf(x,0)-.002,0)for x in(-.10,-.05,0,.05,.10)],.004,cc,a.GRÈS,7)
  if phase==2:
   for x in(-.055,0,.055):m.poutre((x,surf(x,0)-.002,0),(x+.018,surf(x+.018,.03)-.002,.03),.003,a.CL,a.GRÈS)
 elif kind=='wipberrysweet':
  turned(m,[(0,.077),(.015,.10),(.055,.12),(.067,.118),(.067,.106),(.052,.098),(.019,.065)],raw,a.GRÈS)
  if phase>0:m.fut((0,.034,0),(0,.053,0),.092,.096,cc,a.GRÈS,22)
  if phase==2:
   for j in range(3):q=j*2*pi/3;m.boule((cos(q)*.047,.063,sin(q)*.047),(.02,.01,.019),a.MAT,a.GRÈS,12,8)
 elif kind=='wipmeal':
  turned(m,[(0,.074),(.02,.104),(.064,.132),(.08,.130),(.08,.117),(.062,.103),(.021,.065)],raw,a.GRÈS)
  if phase>0:
   for j in range(3):q=j*2*pi/3;box(m,cos(q)*.046,.06,sin(q)*.046,.052,.025,.043,cc,a.GRÈS,.008)
  if phase==2:m.poutre((.04,.086,.02),(.15,.10,.02),.009,a.CL)
 elif kind=='wipbagstrap':
  box(m,0,0,0,.30,.025,.10,raw,a.ÉTOFFE,.009)
  if phase>0:
   for j in range(6):box(m,-.108+j*.039,.025,.035,.022,.003,.007,cc,a.ÉTOFFE,.002)
  if phase==2:box(m,.11,.024,0,.05,.015,.09,a.CL,a.LAITON,.005)
 elif kind=='wipcase':
  box(m,0,0,0,.28,.043,.19,raw,a.ÉTOFFE,.012)
  if phase>0:box(m,0,.042,.044,.27,.023,.12,cc,a.ÉTOFFE,.007)
  if phase==2:m.boule((0,.067,.088),(.012,.006,.012),a.CL,a.LAITON,12,8)
 elif kind=='wipeasypouch':
  m.boule((0,.05+phase*.009,0),(.103,.05+phase*.009,.08),raw,a.ÉTOFFE,20,12)
  top=2*(.05+phase*.009)-.01
  if phase>0:box(m,0,top,0,.15,.025,.11,cc,a.ÉTOFFE,.008)
  if phase==2:m.courbe([(-.06,top+.025,.02),(0,top+.034,.04),(.06,top+.025,.02)],.005,a.CL,a.ÉTOFFE,7)
 elif kind=='wipbird':
  m.boule((0,.056,0),(.107,.056,.049),raw,a.BOIS,20,12)
  if phase>0:m.boule((.072,.115,0),(.037,.038,.034),cc,a.BOIS,16,10)
  if phase==2:m.taille_douce((.112,.111,0),(.038,.019,.027),a.CL,a.BOIS,coupe=.007)
 elif kind=='wipmosaic':
  m.fut((0,0,0),(0,.027,0),.115,.115,raw,a.GRÈS,26)
  for j in range(2+phase*2):q=j*pi/3;m.boule((cos(q)*.06,.032,sin(q)*.06),(.025,.009,.023),cc,a.GRÈS,12,8)
  if phase==2:m.boule((0,.039,0),(.022,.009,.022),a.CL,a.GRÈS,12,8)
 elif kind=='wipmobile':
  box(m,0,0,0,.26,.032,.18,a.DK)
  m.poutre((0,.031,0),(0,.253,0),.013,raw)
  if phase>0:
   for x in(-.085,.085):m.poutre((0,.253,0),(x,.217,0),.006,cc)
  if phase==2:
   for x in(-.085,.085):m.poutre((x,.217,0),(x,.14,0),.004,a.DK);m.boule((x,.14,0),(.028,.017,.023),a.CL,a.ÉTOFFE,14,8)
 elif kind=='wipbrushkit':
  box(m,0,0,0,.27,.034,.19,a.DK)
  for x in(-.075,.075):m.poutre((x,.033,-.06),(x,.04,.07),.016,raw)
  if phase>0:
   for x in(-.075,.075):box(m,x,.034,-.045,.056,.025,.064,cc,a.BOIS,.005)
  if phase==2:
   for x in(-.075,.075):
    for j in range(3):m.poutre((x-.017+j*.017,.058,-.05),(x-.017+j*.017,.083,-.05),.004,a.CL)
 elif kind=='wipsewbox':
  box(m,0,0,0,.29,.036,.22,a.DK)
  for x in(-.13,.13):box(m,x,.035,0,.025,.10,.22,raw)
  if phase>0:
   for z in(-.095,.095):box(m,0,.035,z,.27,.10,.025,cc)
  if phase==2:
   for x in(-.06,.06):m.fut((x,.036,0),(x,.10,0),.025,.025,a.CL,a.ÉTOFFE,16)
 elif kind=='wiptray':
  box(m,0,0,0,.29,.034,.21,a.DK)
  if phase>0:
   for z in(-.095,.095):box(m,0,.033,z,.27,.045,.022,cc)
  if phase==2:
   for x in(-.136,.136):m.courbe([(x,.034,-.07),(x,.095,0),(x,.034,.07)],.012,a.CL,a.BOIS,8)
 else:return _previous_item(m,kind,i,mode)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(foundation,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(foundation,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(foundation,k,v)
def construire_candidat(row,role_index,seed):return _scoped(foundation.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(foundation.run,row,role_index,seed)
