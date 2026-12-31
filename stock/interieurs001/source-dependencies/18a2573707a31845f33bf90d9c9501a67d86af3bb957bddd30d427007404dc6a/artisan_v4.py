"""Catalogue 4 : nouvelles spécialités et quatre familles de présentoirs.
Modules v1–v3 restent épinglés; aucun ID ni données de réservation ici.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v3 as c
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
# family, descriptive name, product, color palette, display fixture (shelf/tiers/cubbies/tray).
PROFILES=(
 ('spice','Infusions de menthe du matin','mint',('4b5943','b7c49c','6d9679','b3bb8e','dce5d2','9ca58b'),'tray'),
 ('spice','Sachets d’épices de cuisine','spicebag',('6a4839','d2b88e','aa754f','bf8b5a','e9d8bd','b7a28a'),'cubbies'),
 ('spice','Pots de graines aromatiques','seedjar',('594836','c6b28a','819068','c3ac79','e0dcc9','a59f88'),'shelf'),
 ('book','Cartes d’invitation les soirs de fête','invitation',('5c434d','c9b0a1','9e8595','b89aaf','e6d9db','b5a3aa'),'tray'),
 ('book','Albums de croquis du voyage','sketch',('514238','bfa17e','758e80','9b896c','dfdacf','a69e8c'),'tiers'),
 ('book','Porte-plumes et encriers','inkwell',('464244','beb299','727b85','a78f73','dad7d6','9f9e99'),'cubbies'),
 ('bread','Fougasses du quartier','focaccia',('6e4c34','d6b787','879167','d1a26d','e8dabb','b6a384'),'tray'),
 ('bread','Petits pains aux graines','seedbread',('6a4d39','d1ac78','998e64','cb915f','e5d7c0','ad9e88'),'tiers'),
 ('bread','Tartes salées des halles','tart',('735341','dcbf91','9e7d63','daa878','ecdac9','b7a493'),'shelf'),
 ('fruit','Sirops des vergers','syrup',('644639','cda77c','a67c63','b38a5a','e9d6c0','b3a087'),'cubbies'),
 ('fruit','Noix et noisettes du marché','nuts',('66543c','c9b891','7e8d68','b3a178','dedbcb','a9a58f'),'tray'),
 ('clock','Cadrans et balanciers décoratifs','pendulum',('453c3c','bd9d79','7b817a','b99766','d8d1c7','9c9488'),'tiers'),
 ('clock','Minuteurs de cuisson à sable','timer',('454740','b6b08c','7c8e7c','c0b38b','dce0d4','9ca599'),'cubbies'),
 ('cloth','Linge de voyage cousu','napkin',('5a453c','cdb69d','8c8f76','b58f86','e6dcd0','b2a399'),'shelf'),
 ('cloth','Tissus à carreaux des chambres','checkcloth',('4b3b50','cbb0a0','877a99','ad8a9b','e1d6e0','b1a2b1'),'tiers'),
 ('pottery','Tasses à deux anses des haltes','twinmug',('634c3b','c4b095','76927f','a58768','e1d8c8','a49c88'),'shelf'),
 ('pottery','Écuelles sur pied du foyer','footbowl',('554a3b','beb49a','879988','bda58b','d9ded0','a1a494'),'tiers'),
 ('pottery','Pots couverts pour les confitures','liddedpot',('634b39','bda684','91765f','ba9066','e0d4c0','a99a85'),'cubbies'),
 ('metal','Entonnoirs de cuisine','funnel',('424942','b3b6a0','7c8b7b','b8a575','d8ded3','9da398'),'shelf'),
 ('metal','Plateaux gravés de service','metaltray',('4f3d37','bbad8a','906a55','bb8e5e','ded2c3','a69887'),'tiers'),
 ('metal','Petites boîtes à cendres','ashbox',('45423d','a8a598','7c8d8a','a9a088','d3d9d4','969e99'),'cubbies'),
 ('garden','Treillis pour plantes grimpantes','trellis',('4b5840','bfbd98','72917a','b3a76a','dce2cf','a2a58d'),'tiers'),
 ('home','Bols et gamelles des voyageurs','travelbowl',('594539','c4ab90','7f9284','b49d75','e1dbcd','a9a18f'),'shelf'),
 ('home','Petits porte-savons de bois','soaprack',('63503c','d0b694','879a86','baae91','e5ded2','b4a799'),'tray'),
 ('home','Bouteilles de toilette','washbottle',('574b48','bfb3a8','879e9c','a7b6ac','e1e3df','a0a9a6'),'cubbies'),
 ('travel','Housses pour cartes en cuir','mapcase',('483b32','bb9e7b','7b8b73','a38860','d8d2c4','a49b88'),'tiers'),
 ('travel','Sacs roulés de couchage','bedroll',('4c4940','beae91','6a8576','a8a58d','d9ded2','a1a38f'),'shelf'),
 ('decor','Cadres de broderie à exposer','needleart',('614642','c6ad9e','a18999','b69e89','e2d7d4','b1a19b'),'tiers'),
 ('decor','Couronnes de feuilles séchées','wreath',('5b573f','c8c0a1','8b9173','ab985e','e0e0cd','aba98e'),'shelf'),
 ('games','Boîtes à casse-têtes en bois','puzzlebox',('554338','bfaa85','7d8c82','b59467','dfd7c5','a69f8c'),'cubbies'),
 ('fiber','Pelotes et fils de laine','yarnball',('594753','cab6a0','8f809d','b19ba5','e4dbe3','b2a6b1'),'tray'),
 ('fiber','Aiguilles et navettes de tissage','shuttle',('4e4738','bdb087','7a8c70','a6a16c','dcdcc7','a5a08a'),'tiers'),
 ('garden','Boîtes de petites graines','seedcomp',('536148','c6bf99','7d9476','aba178','dbe3cf','a0a891'),'cubbies'),
 ('home','Louche et spatules de bois','spatula',('674932','c9ac7e','7b8d73','b99469','e3dac6','b29e88'),'tray'),
 ('decor','Petits mobiles de bois','mobile',('62483b','c6ab86','8b8981','b1966a','e0d8c9','ad9f8c'),'shelf'),
 ('travel','Sangles des sacs de marche','strap',('4b3e31','b89e79','75836b','a48561','d7d4c3','a39b85'),'cubbies'),
 ('pottery','Bougeoirs de terre cuite','clayholder',('684936','d0ab88','9b795f','c18b68','e6d6c3','b29b85'),'tray'),
 ('metal','Passoires et petits filtres de cuisine','strainer',('3f4b47','b0b4a1','769188','a7b3a5','d6dfd8','96a49b'),'tiers'),
)
CATALOGUE=tuple((name,f'v4:{fam}:{idx}',product,pal) for idx,(fam,name,product,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(i+mode)%5
 if kind=='mint':
  b.turned(m,[(0,.095),(.02,.12),(.08,.14),(.09,.13),(.057,.12),(.02,.08)],a.CL,a.GRÈS)
  for j in range(7):
   x,z=cos(j*2*pi/7)*.07,sin(j*2*pi/7)*.07;m.boule((x,.065,z),(.028,.014,.017),cc,a.ÉTOFFE,12,8)
 elif kind=='spicebag':
  b.turned(m,[(0,.08),(.04,.115),(.17,.11),(.19,.064),(.215,.082)],cc,a.ÉTOFFE,18)
  ring(m,.180,.069,.061,.013,a.DK,a.ÉTOFFE,20)
 elif kind=='seedjar':
  c.product(m,'jam',i,mode)
  for j in range(5):box(m,-.06+j*.03,.08,.114,.012,.07,.009,a.ACC,a.ÉTOFFE,.002)
 elif kind=='invitation':
  box(m,0,0,0,.32,.022,.23,a.CL,a.ÉTOFFE,.006)
  for j in range(5):box(m,0,.021,-.077+j*.036,.23,.002,.003,a.DK,a.ÉTOFFE,.0007)
  m.courbe([(-.12,.025,-.09),(-.10,.025,.085),(.12,.025,.085),(.12,.025,-.09)],.003,cc,a.ÉTOFFE,5)
 elif kind=='sketch':
  a.livre(m,.34,.25,.07,cc,i)
  for j in range(4):m.poutre((-.12+j*.077,.071,-.06),(-.06+j*.077,.072,.07),.006,a.CL)
 elif kind=='inkwell':
  box(m,0,0,0,.145,.12,.145,cc,a.GRÈS,.027);ring(m,.12,.052,.025,.025,a.DK,a.GRÈS,18)
  m.poutre((0,.13,0),(.09,.29,0),.007,a.CL)
 elif kind=='focaccia':
  box(m,0,0,0,.34,.065,.24,cc,a.GRÈS,.028)
  for j in range(7):m.boule((-.12+j*.04,.064,.03*sin(j)),(.016,.01,.014),a.ACC,a.GRÈS,10,6)
 elif kind=='seedbread':
  m.boule((0,.085,0),(.18,.085,.12),cc,a.GRÈS,24,12);rng=Random(mode+i*13)
  for j in range(15):
   x,z=rng.uniform(-.10,.10),rng.uniform(-.06,.06);y=.085+.085*(max(0,1-(x/.18)**2-(z/.12)**2)**.5);m.boule((x,y,z),(.008,.003,.012),a.CL,a.GRÈS,8,6)
 elif kind=='tart':
  turned(m,[(0,.12),(.022,.14),(.06,.16),(.07,.15),(.07,.137),(.04,.12),(.022,.09)],cc,a.GRÈS)
  for j in range(7):m.boule((cos(j*2*pi/7)*.08,.063,sin(j*2*pi/7)*.08),(.027,.027,.02),a.MAT,a.GRÈS,12,8)
 elif kind=='syrup':
  a.shell_vase(m,.095,.26+.014*t,cc,a.GRÈS,1);m.fut((0,.26+.014*t,0),(0,.283+.014*t,0),.053,.05,a.DK,a.BOIS,18)
 elif kind=='nuts':
  turned(m,[(0,.094),(.015,.13),(.055,.15),(.068,.14),(.068,.126),(.025,.10)],a.CL,a.GRÈS)
  for j in range(9):m.boule((cos(j*pi/4)*.078,.062,sin(j*pi/4)*.078),(.025,.027,.022),cc,a.BOIS,14,8)
 elif kind=='pendulum':
  box(m,0,0,0,.24,.055,.16,a.DK);box(m,0,.054,0,.20,.37,.11,cc,a.BOIS,.028);m.fut((0,.34,.054),(0,.34,.069),.071,.071,a.CL,a.GRÈS,24)
  m.poutre((0,.27,.059),(0,.14,.071),.009,a.CL);m.fut((0,.14,.065),(0,.14,.078),.035,.035,a.MAT,a.LAITON,18)
 elif kind=='timer':
  b.item(m,'hourglass',i,mode);box(m,0,.294,0,.11,.015,.11,a.CL,a.BOIS,.005)
 elif kind=='napkin':
  for j in range(3):box(m,j*.012,j*.026,0,.30,.027,.30-.03*j,cc,a.ÉTOFFE,.012)
  for j in range(5):box(m,-.09+j*.043,.079,.09,.032,.004,.012,a.CL,a.ÉTOFFE,.002)
 elif kind=='checkcloth':
  box(m,0,0,0,.30,.066,.29,cc,a.ÉTOFFE,.021)
  for j in range(6):
   for k in range(6):
    if (j+k)%2==0:box(m,-.12+j*.048,.065,-.115+k*.046,.044,.004,.042,a.CL,a.ÉTOFFE,.001)
 elif kind=='twinmug':
  a.shell_vase(m,.092,.17+.012*t,cc,a.ÉMAIL,0)
  for sign in (-1,1):m.courbe([(sign*.068,.15,0),(sign*.126,.14,0),(sign*.132,.09,0),(sign*.083,.055,0)],.013,cc,a.ÉMAIL,8)
 elif kind=='footbowl':
  turned(m,[(0,.074),(.02,.074),(.04,.03),(.084,.035),(.11,.12),(.16,.15),(.16,.137),(.115,.11),(.091,.027)],cc,a.GRÈS)
 elif kind=='liddedpot':
  a.shell_vase(m,.115,.20,cc,a.GRÈS,0);m.fut((0,.20,0),(0,.22,0),.071,.067,a.CL,a.GRÈS,20);m.boule((0,.235,0),(.031,.015,.031),cc,a.GRÈS,14,8)
 elif kind=='funnel':
  turned(m,[(0,.025),(.105,.025),(.19,.13),(.21,.14),(.21,.128),(.185,.116),(.11,.018),(0,.018)],cc,a.LAITON)
 elif kind=='metaltray':
  turned(m,[(0,.12),(.01,.17),(.035,.18),(.05,.17),(.05,.157),(.025,.154),(.012,.115)],cc,a.LAITON,28)
  for x in(-.12,.12):m.courbe([(x,.039,-.05),(x,.055,0),(x,.039,.05)],.006,a.CL,a.LAITON,6)
 elif kind=='ashbox':
  box(m,0,0,0,.23,.14,.19,cc,a.FER,.022);box(m,0,.137,0,.25,.034,.21,a.DK,a.FER,.014);box(m,0,.168,0,.09,.025,.044,a.CL,a.LAITON,.007)
 elif kind=='trellis':
  box(m,0,0,0,.30,.059,.19,a.DK)
  for x in(-.11,.11):m.poutre((x,.058,0),(x,.37,0),.024,a.CL)
  for y in(.12,.20,.28,.36):m.poutre((-.11,y,0),(.11,y,0),.021,cc)
 elif kind=='travelbowl':
  c.product(m,'plate',i,mode);m.courbe([(-.16,.045,0),(-.19,.06,0),(-.16,.07,0)],.011,a.CL,a.BOIS,7)
 elif kind=='soaprack':
  box(m,0,0,0,.28,.035,.16,a.DK)
  for j in range(5):box(m,-.10+j*.05,.035,0,.035,.022,.15,cc,a.BOIS,.008)
  box(m,0,.056,0,.13,.047,.09,a.CL,a.GRÈS,.018)
 elif kind=='washbottle':
  a.shell_vase(m,.10,.245,cc,a.GRÈS,1);m.fut((0,.245,0),(0,.272,0),.040,.038,a.CL,a.BOIS,18)
  ring(m,.18,.072,.066,.009,a.DK,a.LAITON)
 elif kind=='mapcase':
  m.fut((-.18,.073,0),(.18,.073,0),.073,.073,cc,a.ÉTOFFE,24)
  for x in(-.13,.13):
   with m.repere(x,.073,0,pi/2):ring(m,-.01,.076,.068,.020,a.DK,a.ÉTOFFE)
 elif kind=='bedroll':
  rr=.086+.007*t;m.fut((-.16,rr,0),(.16,rr,0),rr,rr,cc,a.ÉTOFFE,24)
  for x in(-.10,.10):
   with m.repere(x,rr,0,pi/2):ring(m,-.01,rr+.002,rr-.005,.020,a.CL,a.ÉTOFFE)
 elif kind=='needleart':
  box(m,0,0,0,.29,.025,.25,a.CL,a.ÉTOFFE,.012);ring(m,.024,.13,.117,.020,cc,a.BOIS)
  for j in range(7):m.poutre((-.08+j*.026,.045,-.06),(-.05+j*.026,.046,.06),.005,a.ACC)
 elif kind=='wreath':
  ring(m,0,.14,.095,.04,cc,a.BOIS)
  for j in range(12):x,z=cos(j*pi/6)*.12,sin(j*pi/6)*.12;m.boule((x,.05,z),(.035,.02,.025),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='puzzlebox':
  box(m,0,0,0,.25,.18,.24,cc,a.BOIS,.022)
  for j in range(4):box(m,-.09+j*.06,.179,0,.055,.022,.21,(a.ACC,a.MAT,a.CL)[j%3],a.BOIS,.006)
 elif kind=='yarnball':
  r=.092+.009*t;m.boule((0,r,0),(r,r,r),cc,a.ÉTOFFE,24,14)
  for j in range(5):m.courbe([(cos(ang*pi/12)*r,r+.006+sin(ang*pi/12)*r, (j-2)*.015)for ang in range(25)],.003,a.CL,a.ÉTOFFE,6)
 elif kind=='shuttle':
  box(m,0,0,0,.33,.041,.067,cc,a.BOIS,.02);m.fut((-.08,.041,0),(.08,.041,0),.021,.021,a.CL,a.ÉTOFFE,16)
 elif kind=='seedcomp':
  box(m,0,0,0,.31,.043,.23,a.DK)
  for j in range(3):box(m,-.10+j*.10,.043,0,.093,.069,.20,cc,a.BOIS,.007)
  for j in range(3):m.boule((-.10+j*.10,.114,0),(.023,.017,.024),a.CL,a.GRÈS,12,8)
 elif kind=='spatula':
  box(m,0,0,-.08,.087,.028,.105,cc,a.BOIS,.013);m.poutre((0,.015,-.03),(0,.028,.15),.026,cc)
 elif kind=='mobile':
  box(m,0,0,0,.26,.045,.18,a.DK);m.poutre((0,.045,0),(0,.31,0),.024,a.CL);m.poutre((-.14,.30,0),(.14,.30,0),.019,cc)
  for x in(-.10,.10):m.poutre((x,.30,0),(x,.20,0),.005,a.DK);m.boule((x,.18,0),(.045,.03,.021),cc,a.BOIS,12,8)
 elif kind=='clayholder':
  turned(m,[(0,.11),(.02,.13),(.035,.12),(.04,.047),(.14,.047),(.16,.06),(.16,.044),(.07,.03),(.035,.03)],cc,a.GRÈS)
  m.courbe([(.055,.105,0),(.10,.12,0),(.12,.07,0),(.066,.04,0)],.014,cc,a.GRÈS,8)
 elif kind=='strainer':
  ring(m,.075,.15,.135,.020,cc,a.LAITON)
  ring(m,0,.074,.061,.018,a.CL,a.LAITON)
  for j in range(16):
   t=j*pi/8;m.poutre((cos(t)*.075,.009,sin(t)*.075),(cos(t)*.14,.081,sin(t)*.14),.012,cc,a.LAITON)
  for j in range(5):m.poutre((-.053+j*.026,.009,-.038),(-.053+j*.026,.009,.038),.011,cc,a.LAITON)
  m.poutre((.14,.084,0),(.24,.09,0),.026,a.DK)
 elif kind=='strap':
  ring(m,0,.117,.096,.038,cc,a.ÉTOFFE);box(m,0,.037,.113,.057,.032,.032,a.CL,a.LAITON,.006)
 else:return c.product(m,kind,i,mode)

def display(m):
 """Four fixture typologies, local products supported on explicit horizontal bands."""
 idx=int(a.ROLE[1].split(':')[2]);typ=PROFILES[idx][4];prod=a.ROLE[2];k=a.ART_SEED;w=1.65+.08*(k%3);p=.72+.04*(k%2)
 if typ=='shelf':return a._V4_OLD_STOCK(m)
 if typ=='tray':
  a.table_support(m,w,p,.88,k)
  for z in(-p*.44,p*.44):box(m,0,.88,z,w,.065,.045,a.DK)
  for x in(-w*.48,w*.48):box(m,x,.88,0,.045,.065,p*.88,a.DK)
  for j in range(4):
   with m.repere((j-1.5)*w*.23,.88,0):item(m,prod,j,k)
 elif typ=='tiers':
  a.table_support(m,w,p,.84,k)
  for x in(-w*.46,w*.46):box(m,x,.84,-p*.18,.095,.49,p*.45,a.DK)
  box(m,0,1.30,-p*.18,w,.085,p*.45,a.CL)
  for j in range(3):
   with m.repere((j-1)*w*.28,.84,p*.24):item(m,prod,j,k)
   with m.repere((j-1)*w*.28,1.385,-p*.18):item(m,prod,j+3,k)
 else:
  box(m,0,0,0,w,.10,p,a.DK)
  for x in(-w*.48,0,w*.48):box(m,x,.10,0,.085,1.38,p*.80,a.DK)
  for h in(.10,.71,1.40):box(m,0,h,0,w,.075,p,a.CL)
  for j,x in enumerate((-w*.24,w*.24)):
   for y in(.175,.785):
    with m.repere(x,y,0):item(m,prod,j+int(y*4),k)

def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];h=.92;v=idx%3
 a.table_support(m,1.76+.06*(k%4),.84+.045*(k%2),h,k)
 if fam in ('spice','fruit'):
  box(m,-.35,h,0,.58,.055,.51,a.DK)
  for j in range(3):
   with m.repere(-.53+j*.18,h+.055,-.13):item(m,prod,j,k)
  if fam=='spice':
   for x in(-.61,-.08):m.poutre((x,h+.055,.20),(x,1.50,.20),.063,a.DK)
   m.poutre((-.61,1.50,.20),(-.08,1.50,.20),.063,a.CL)
 elif fam=='book':
  box(m,-.37,h,0,.60,.05,.50,a.DK)
  for j in range(4):box(m,-.37,h+.05+j*.012,0,.52,.012,.43,a.CL,a.ÉTOFFE,.002)
  if v==2: m.poutre((-.54,h+.10,.19),(-.15,h+.12,.06),.026,a.DK)
  else:
   with m.repere(-.37,h+.10,0):item(m,prod,2,k)
 elif fam=='bread':
  box(m,-.36,h,0,.63,.048,.52,a.DK)
  for j in range(3):
   with m.repere(-.36,h+.048,-.16+j*.16):item(m,prod,j,k)
 elif fam=='clock':
  box(m,-.36,h,0,.52,.055,.48,a.DK)
  with m.repere(-.36,h+.055,0):item(m,prod,3,k)
  for j in range(4):
   with m.repere(-.59+j*.16,h+.055,.19):ring(m,0,.055,.045,.012,a.CL,a.LAITON,18)
 elif fam in ('cloth','fiber'):
  for x in(-.62,.02):m.poutre((x,h,-.26),(x,1.69,-.26),.075,a.DK)
  m.poutre((-.62,1.69,-.26),(.02,1.69,-.26),.075,a.CL)
  for j in range(9):box(m,-.56+j*.069,1.13,-.26,.066,.49,.032,(a.ACC,a.MAT,a.CL)[(j+v)%3],a.ÉTOFFE,.007)
 elif fam=='pottery':
  m.fut((-.37,h,0),(-.37,h+.13,0),.28,.28,a.DK,a.BOIS,24)
  with m.repere(-.37,h+.13,0):item(m,prod,4,k)
 elif fam=='metal':
  box(m,-.37,h,0,.43,.13,.34,a.DK);box(m,-.37,h+.13,0,.50,.078,.28,a.MAT,a.FER,.018)
  with m.repere(-.37,h+.208,0):item(m,prod,3,k)
  m.poutre((-.58,h+.03,.28),(-.14,h+.10,.24),.036,a.CL)
 elif fam in ('garden','home','travel','games','decor'):
  box(m,-.37,h,0,.59,.049,.46,a.DK)
  with m.repere(-.37,h+.049,0):item(m,prod,4,k)
  if fam=='garden':
   for j in range(3):
    with m.repere(-.59+j*.20,h+.049,.18):a.shell_vase(m,.045,.092,a.MAT,a.GRÈS,j)
  elif fam=='travel':m.courbe([(-.62,h+.05,.19),(-.37,h+.09,.19),(-.14,h+.05,.19)],.017,a.CL,a.ÉTOFFE,7)
  elif fam=='decor':
   for x in(-.60,-.12):m.poutre((x,h+.049,-.19),(x,1.67,-.19),.059,a.DK)
   m.poutre((-.60,1.67,-.19),(-.12,1.67,-.19),.059,a.CL)
  else:box(m,-.36,h+.05,.18,.35,.035,.082,a.CL)
 else:raise ValueError(fam)
 with m.repere(.43,h,0):item(m,prod,3,k)

def _scoped(fn,*args):
 prev=(a.CATALOGUE,a.ouvrage,a.heroes,a.stock);a._V4_OLD_STOCK=a.stock;a.CATALOGUE=CATALOGUE;a.ouvrage=item;a.heroes=hero;a.stock=display
 try:return fn(*args)
 finally:a.CATALOGUE,a.ouvrage,a.heroes,a.stock=prev;del a._V4_OLD_STOCK

def construire_candidat(row,role_index,seed):return _scoped(a.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(a.run,row,role_index,seed)
