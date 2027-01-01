"""Catalogue 20: frozen V18 foundation, three actual counter furniture silhouettes.
Original goods, neutral structural palette, private nooks, focal light. No source copy.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
_previous_item=foundation.item
PROFILES=(
 ('wood','Atelier des menuisiers de petits rangements de pinceaux','brushcubicle',('5b4a37','c6b28b','937453','b8a779','ddd2c1','968671'),'fitting'),
 ('wood','Atelier des pieds de lampes à doubles anneaux','twinlampbase',('634e38','c8af85','798e78','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Atelier des tablettes de service à deux poignées','serveboard',('5b4a3b','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Atelier des petits bols à trois bagues','bandbowl',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Atelier des ferrures de petites caisses de voyage','casefittings',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Atelier des crochets courbes de rangement','hookplaque',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Atelier des petites coupes à bord relevé','risecup',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Atelier des jarres hautes à stries de tour','striatedpot',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Atelier des coupelles à liseré ondulé','wavedish',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Atelier des petits coussins à nœud de coin','cornerpad',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Atelier des rubans textiles à tresse de trois fils','triplebraid',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Atelier des housses de coussin pliées en deux','foldpadcover',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Atelier des carnets à étiquette de couverture','labelbook',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Atelier des petits porte-billets à renfort','ticketcase',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Atelier des porte-registres à deux compartiments','doubleledger',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Atelier des jardinières de tiges sèches','stemcrate',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Atelier des petits pots à semences à cordon','seedcord',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Atelier des supports de trois petits pots suspendus','potrail',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Atelier des pains de table aux trois épis','wheatloaf',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Atelier des assiettes de biscuits à coins ronds','cornercakes',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Atelier des petits bols de baies et noisettes','berrynuts',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Atelier des pochettes de voyage à fermoir textile','togglepouch',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Atelier des bandes de protection de bagage','bagpad',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Atelier des étuis de petit nécessaire de couture','sewingroll',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Atelier des figurines de petits ours en bois','woodbear',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Atelier des médaillons à motifs de pétales creux','petalmedal',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Atelier des petits mobiles de cloches de tissu','bellmobile',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Atelier des petites boîtes de brosses personnelles','brushbox',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Atelier des repose-gobelets à tablettes basses','cupstep',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Atelier des petits coffrets de chevet à tiroirs','twodrawer',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
CATALOGUE=tuple((name,f'v20:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='brushcubicle':
  box(m,0,0,0,.29,.034,.22,a.DK)
  for x in(-.13,0,.13):box(m,x,.033,0,.023,.12,.20,cc)
  for x in(-.067,.067):m.poutre((x,.035,-.08),(x,.055,.075),.012,a.CL);box(m,x,.034,-.06,.044,.032,.06,a.DK,a.BOIS,.004)
 elif kind=='twinlampbase':
  turned(m,[(0,.089),(.022,.10),(.036,.054),(.07,.025),(.22,.025),(.235,.067)],cc,a.BOIS)
  for y in(.10,.18):ring(m,y,.038,.023,.013,a.CL,a.BOIS)
 elif kind=='serveboard':
  box(m,0,0,0,.29,.036,.21,cc,a.BOIS,.018)
  for x in(-.143,.143):m.courbe([(x,.034,-.066),(x+.019*(1 if x>0 else -1),.072,0),(x,.034,.066)],.010,a.CL,a.BOIS,8)
 elif kind=='bandbowl':
  turned(m,[(0,.077),(.02,.11),(.10,.14),(.112,.142),(.112,.128),(.094,.116),(.025,.065)],cc,a.LAITON)
  for y,ro in ((.04,.119),(.067,.13),(.092,.138)):ring(m,y,ro,ro-.005,.005,a.CL,a.LAITON,26)
 elif kind=='casefittings':
  box(m,0,0,0,.28,.032,.21,a.DK,a.BOIS,.008)
  for x in(-.09,.09):
   box(m,x,.03,0,.057,.017,.14,cc,a.LAITON,.005)
   for z in(-.049,.049):m.boule((x,.048,z),(.009,.005,.009),a.CL,a.LAITON,10,6)
 elif kind=='hookplaque':
  box(m,0,0,0,.25,.033,.20,a.DK)
  for x in(-.075,.075):m.courbe([(x,.031,-.04),(x,.10,-.04),(x,.13,.025),(x,.10,.05)],.011,cc,a.LAITON,8)
 elif kind=='risecup':
  turned(m,[(0,.07),(.02,.103),(.08,.13),(.12,.133),(.12,.119),(.09,.111),(.025,.061)],cc,a.GRÈS)
  ring(m,.099,.132,.125,.006,a.CL,a.GRÈS)
 elif kind=='striatedpot':
  turned(m,[(0,.078),(.02,.10),(.08,.12),(.15,.115),(.195,.085),(.21,.083),(.21,.070),(.19,.069),(.024,.068)],cc,a.GRÈS)
  for y,ro in ((.05,.112),(.09,.119),(.13,.116),(.17,.101)):ring(m,y,ro,ro-.006,.005,a.CL,a.GRÈS)
 elif kind=='wavedish':
  turned(m,[(0,.075),(.02,.12),(.08,.14),(.09,.137),(.09,.124),(.075,.118),(.022,.066)],cc,a.GRÈS)
  m.courbe([(cos(j*pi/18)*.131,.09+sin(j*pi/3)*.008,sin(j*pi/18)*.131)for j in range(37)],.005,a.CL,a.GRÈS,7)
 elif kind=='cornerpad':
  m.boule((0,.045,0),(.14,.045,.108),cc,a.ÉTOFFE,24,12)
  m.courbe([(.10,.035,.075),(.143,.04,.113),(.16,.02,.125)],.006,a.CL,a.ÉTOFFE,7)
  m.boule((.16,.02,.125),(.014,.02,.015),a.MAT,a.ÉTOFFE,10,8)
 elif kind=='triplebraid':
  box(m,0,0,0,.30,.015,.11,a.DK,a.ÉTOFFE,.005)
  for j in range(3):m.courbe([(-.14+k*.02,.027+sin(k*pi/4+j*2*pi/3)*.007,cos(k*pi/4+j*2*pi/3)*.025)for k in range(15)],.008,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,7)
 elif kind=='foldpadcover':
  box(m,0,0,0,.30,.044,.22,cc,a.ÉTOFFE,.012);box(m,.012,.043,-.02,.27,.030,.17,a.CL,a.ÉTOFFE,.008)
  m.courbe([(-.10,.072,.054),(0,.078,.062),(.10,.072,.054)],.004,a.DK,a.ÉTOFFE,6)
 elif kind=='labelbook':
  a.livre(m,.27,.30,.065,cc,i);box(m,0,.064,.03,.13,.006,.09,a.CL,a.ÉTOFFE,.003)
  for j in range(3):box(m,0,.07,-.002+j*.028,.085,.003,.003,a.DK,a.ÉTOFFE,.001)
 elif kind=='ticketcase':
  box(m,0,0,0,.28,.038,.19,a.DK,a.ÉTOFFE,.007)
  for j in range(3):box(m,-.06+j*.045,.037+j*.011,0,.13,.011,.15,a.CL,a.ÉTOFFE,.003)
  box(m,0,.072,0,.023,.008,.19,cc,a.ÉTOFFE,.003)
 elif kind=='doubleledger':
  box(m,0,0,0,.28,.034,.20,a.DK)
  for x in(-.13,0,.13):box(m,x,.033,0,.021,.12,.19,cc)
  box(m,0,.033,-.087,.27,.10,.022,a.CL)
  for x in(-.065,.065):box(m,x,.034,-.012,.094,.12,.15,a.CL,a.ÉTOFFE,.007)
 elif kind=='stemcrate':
  box(m,0,0,0,.30,.036,.22,a.DK)
  for x in(-.135,.135):box(m,x,.035,0,.025,.085,.22,cc)
  for z in(-.10,.10):box(m,0,.035,z,.27,.085,.021,cc)
  for j in range(4):x=-.09+j*.06;m.poutre((x,.039,-.075),(x,.15,.075),.006,a.CL);m.boule((x,.15,.075),(.018,.012,.022),a.ACC,a.ÉTOFFE,10,6)
 elif kind=='seedcord':
  turned(m,[(0,.065),(.021,.098),(.082,.109),(.12,.081),(.14,.073),(.14,.061),(.114,.064),(.023,.055)],cc,a.GRÈS)
  m.courbe([(cos(j*pi/12)*.086,.12,sin(j*pi/12)*.086)for j in range(25)],.005,a.CL,a.ÉTOFFE,7)
 elif kind=='potrail':
  box(m,0,0,0,.29,.034,.18,a.DK)
  for x in(-.13,.13):m.poutre((x,.033,0),(x,.235,0),.023,cc)
  m.poutre((-.13,.235,0),(.13,.235,0),.021,a.CL)
  for x in(-.085,0,.085):
   m.poutre((x,.235,0),(x,.18,0),.004,a.DK)
   with m.repere(x,.106,0):turned(m,[(0,.03),(.05,.037),(.065,.037),(.065,.03),(.009,.023)],a.CL,a.GRÈS,14)
 elif kind=='wheatloaf':
  m.boule((0,.063,0),(.14,.063,.078),cc,a.GRÈS,24,14)
  for x in(-.055,0,.055):m.courbe([(x,.10,-.035),(x+.018,.126-.12*abs(x),0),(x,.10,.035)],.005,a.CL,a.GRÈS,7)
 elif kind=='cornercakes':
  box(m,0,0,0,.29,.032,.22,a.DK,a.BOIS,.017)
  for x in(-.078,.078):
   for z in(-.053,.053):box(m,x,.031,z,.10,.035,.078,cc,a.GRÈS,.019)
 elif kind=='berrynuts':
  turned(m,[(0,.068),(.02,.106),(.08,.129),(.096,.126),(.096,.113),(.077,.102),(.021,.058)],cc,a.GRÈS)
  for j in range(7):q=j*2*pi/7;m.boule((cos(q)*.065,.065,sin(q)*.065),(.020,.022,.021),(a.ACC,a.MAT,a.CL)[j%3],a.GRÈS,12,8)
 elif kind=='togglepouch':
  box(m,0,0,0,.24,.071,.21,cc,a.ÉTOFFE,.021);box(m,0,.069,.043,.24,.025,.13,a.DK,a.ÉTOFFE,.01)
  m.poutre((-.03,.097,.083),(.03,.097,.083),.010,a.CL)
 elif kind=='bagpad':
  for j in range(2):
   x=-.067+j*.134;box(m,x,0,0,.12,.039,.22,cc,a.ÉTOFFE,.013)
   for z in(-.07,.07):box(m,x,.039,z,.11,.004,.008,a.CL,a.ÉTOFFE,.002)
 elif kind=='sewingroll':
  box(m,0,0,0,.29,.036,.20,cc,a.ÉTOFFE,.013)
  for j in range(4):x=-.09+j*.06;m.fut((x,.036,-.02),(x,.079,-.02),.019,.019,a.CL,a.ÉTOFFE,14)
  box(m,0,.045,.065,.28,.021,.07,a.DK,a.ÉTOFFE,.007)
 elif kind=='woodbear':
  m.boule((0,.065,0),(.088,.065,.055),cc,a.BOIS,22,12)
  m.boule((.055,.128,0),(.043,.043,.039),a.CL,a.BOIS,18,10)
  for z in(-.026,.026):m.boule((.052,.168,z),(.019,.019,.016),cc,a.BOIS,12,8)
  m.boule((.095,.116,0),(.022,.018,.023),a.DK,a.BOIS,12,8)
 elif kind=='petalmedal':
  m.fut((0,0,0),(0,.028,0),.113,.113,cc,a.GRÈS,26)
  for j in range(5):
   q=j*2*pi/5
   with m.repere(cos(q)*.062,.028,sin(q)*.062):ring(m,0,.025,.016,.006,a.CL,a.GRÈS,16)
 elif kind=='bellmobile':
  box(m,0,0,0,.25,.031,.18,a.DK)
  m.poutre((0,.03,0),(0,.26,0),.014,cc)
  for x in(-.077,.077):
   m.poutre((0,.26,0),(x,.22,0),.006,a.CL);m.poutre((x,.22,0),(x,.185,0),.004,a.DK)
   with m.repere(x,.12,0):turned(m,[(0,.039),(.016,.039),(.055,.016),(.064,.012)],cc,a.ÉTOFFE,14)
 elif kind=='brushbox':
  box(m,0,0,0,.29,.038,.19,a.DK)
  for x in(-.132,.132):box(m,x,.037,0,.022,.085,.19,cc)
  for z in(-.083,.083):box(m,0,.037,z,.27,.085,.024,cc)
  for x in(-.065,.065):m.poutre((x,.051,-.06),(x,.055,.06),.016,a.CL);box(m,x,.041,-.045,.047,.03,.06,a.MAT,a.BOIS,.005)
 elif kind=='cupstep':
  box(m,0,0,0,.28,.035,.20,a.DK)
  for x in(-.10,.10):box(m,x,.034,0,.07,.07,.13,cc)
  box(m,0,.103,0,.27,.026,.13,a.CL)
  for x in(-.07,.07):
   with m.repere(x,.129,0):turned(m,[(0,.03),(.041,.045),(.049,.045),(.049,.036),(.009,.024)],a.CL,a.GRÈS,16)
 elif kind=='twodrawer':
  box(m,0,0,0,.29,.12,.21,cc,a.BOIS,.012)
  for y in(.025,.075):box(m,0,y,.108,.25,.039,.018,a.CL,a.BOIS,.007);box(m,0,y+.016,.118,.053,.013,.012,a.DK,a.LAITON,.003)
 else:return _previous_item(m,kind,i,mode)
def counter(m):
 k=a.ART_SEED;w=1.48+.08*(k%3);p=.72+.04*(k%2);h=.91;style=k%3
 a.table_support(m,w,p,h,k)
 if style==0:
  # Closed merchant cabinet, three fitted fronts and handles.
  box(m,0,.15,0,w*.76,.56,p*.76,a.DK)
  for j in range(3):
   x=(j-1)*w*.235;box(m,x,.22,p*.39,w*.215,.41,.026,a.CL);box(m,x,.39,p*.415,.062,.025,.015,a.MAT,a.LAITON,.005)
 elif style==1:
  # Open two-sided shelves, under-counter basket and visible reserve.
  box(m,0,.25,0,w*.79,.058,p*.74,a.CL)
  with m.repere(-w*.24,.308,0):item(m,'toolroll',1,k)
  with m.repere(w*.24,.308,0):item(m,a.ROLE[2],1,k)
  box(m,0,.74,p*.40,w*.78,.065,.047,a.DK)
 else:
  # Framed cashier desk with asymmetric drawer bank and side rail.
  x=-w*.22;box(m,x,.24,0,w*.42,.47,p*.72,a.DK)
  for y in(.28,.48):box(m,x,y,p*.37,w*.37,.16,.026,a.CL);box(m,x,y+.07,p*.395,.065,.023,.014,a.MAT,a.LAITON,.005)
  m.poutre((w*.08,.42,-p*.31),(w*.38,.42,-p*.31),.045,a.DK)
 with m.repere(-.33,.91,-.025):a.livre(m,.28,.37,.067,a.ACC,k)
 with m.repere(.32,.91,.02):item(m,a.ROLE[2],2,k)
 # A narrow front receipt slip, no text or protected marks.
 box(m,0,.91,.20,.14,.006,.076,a.CL,a.ÉTOFFE,.002)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(foundation,k)for k in keys);old=a.counter
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(foundation,k,v)
 a.counter=counter
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(foundation,k,v)
  a.counter=old
def construire_candidat(row,role_index,seed):return _scoped(foundation.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(foundation.run,row,role_index,seed)
