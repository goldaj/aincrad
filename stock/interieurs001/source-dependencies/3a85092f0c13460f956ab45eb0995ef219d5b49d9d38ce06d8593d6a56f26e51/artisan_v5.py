"""Catalogue 5 : marchandises spécialisées, mobilier de vente et indices de vie privée.
Les modules antérieurs sont immuables. Pas de donnée d'adresse ici.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v3 as c
import artisan_v4 as d
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
# profile family, title, distinct stock item, wood/neutral/accent/material/wall/floor, display
PROFILES=(
 ('spice','Thés torréfiés des veillées','teacaddy',('604638','c7af8b','837554','b3986b','e1d8c6','aa9f89'),'drawer'),
 ('spice','Poivres et baies des chemins','pepperdish',('55463d','bfb095','8e7568','ac8e68','ddd5c8','a69c8d'),'market'),
 ('spice','Herbes à suspendre','herbstring',('536044','c0bb96','748d72','b6a476','dce0cf','a2a48b'),'peg'),
 ('book','Cartons à dessins d’explorateur','folio',('4c433b','bcaa91','768a80','a98a72','d9d8cd','a49f91'),'drawer'),
 ('book','Coffrets d’archives du foyer','archivecase',('4b3b3b','bea486','8f786d','af8f79','dcd3c9','a69a8e'),'market'),
 ('book','Carnets d’herboristes','herbbook',('4d503c','c8c0a1','769579','a8a16b','dee4d4','a5a890'),'peg'),
 ('bread','Boules rustiques des petits fours','roundloaf',('6a4b36','d3b17f','8c8061','cf9b64','e8d8c2','b4a087'),'market'),
 ('bread','Fleurons briochés des fêtes','flowerbread',('704d3c','d7b681','a28255','d7a367','e8d8c4','b7a191'),'drawer'),
 ('bread','Pains plats aux romarins','flatbread',('6d5039','d3b284','7a8b61','cb9966','e6d9c4','b09f87'),'market'),
 ('fruit','Pommes séchées du passage','applechips',('6a4a39','cca17a','a17d5a','c39b6c','e5d6c1','ad9985'),'market'),
 ('fruit','Poires en conserve','pearjar',('665439','c6b28b','82926a','b9a16f','e1dccc','a8a18e'),'drawer'),
 ('fruit','Paniers d’agrumes des vergers','citrustray',('65503b','cab08c','a19161','c9a264','e6dcc5','b2a28a'),'peg'),
 ('clock','Cadrans de voyage pliants','foldclock',('4b4842','bab398','79867f','b4a581','dadcd4','a39f91'),'drawer'),
 ('clock','Horloges suspendues du foyer','wallclock',('493d38','bb9f7d','797f6f','b59666','d9d1c5','a29586'),'peg'),
 ('cloth','Capuchons des chemins','hood',('4c444e','c5b7a0','877a91','a5929c','e0d9df','ada4b0'),'peg'),
 ('cloth','Serviettes à franges','towel',('594b42','d0baa0','839289','b5aea2','e5dfd6','b1aa9e'),'drawer'),
 ('pottery','Bols verseurs de cuisine','spoutbowl',('624835','c4b099','82988b','b29372','ded9ca','a29f8b'),'market'),
 ('pottery','Soupières des foyers','tureen',('60503e','c4b69c','7c8e7b','b8a78d','e0ddd0','a6a18f'),'drawer'),
 ('pottery','Coffrets en grès pour sels','saltcellar',('614a3b','c3b294','9a8474','b89a7b','e2dacf','aca295'),'peg'),
 ('metal','Porte-bougies de voyage','metalholder',('504239','b7a685','797e6e','bd9a65','d9d4c7','9e9989'),'drawer'),
 ('metal','Moules décoratifs à gâteaux','cakemould',('445047','b4bdab','7d9488','b4b6a1','d8e1d5','9ca49a'),'market'),
 ('metal','Pichets à becs étroits','narrowjug',('51413a','c2a789','818e82','b99067','e0d8c9','a2a092'),'peg'),
 ('travel','Malles à kits de couture','travelkit',('4e3d36','bda583','7b8a74','b39368','ddd3c4','a09887'),'drawer'),
 ('travel','Trousse de toilette des voyageurs','washkit',('564646','c2b1a2','829495','a8ab9d','e1ded7','a9aba3'),'market'),
 ('garden','Pots de boutures enracinées','cutting',('556345','c7c193','819671','b3ae77','dce4d0','a4a891'),'peg'),
 ('garden','Pots à semer compartimentés','seedtray',('626145','c6b88e','849977','b4a577','dce0c9','a5a58b'),'market'),
 ('home','Bols à pelotes de laine','yarnbowl',('5b4854','cab0a2','96859e','ad98a4','e6d8e5','b2a2b3'),'drawer'),
 ('home','Tasses et brosses de toilette','washcup',('57514a','c1b6a8','8b9b93','b0b4a6','e2e5df','a4aba4'),'market'),
 ('decor','Petites plaques des maisons','signplate',('55483a','c5b08b','7c8a7b','b39768','ddd9c9','a69e8c'),'peg'),
 ('decor','Pendeloques en bois des logis','pendant',('62453c','c5a58a','9a8278','b79972','e3d4c9','ad9e8e'),'drawer'),
 ('games','Boîtes à pions compartimentées','tokenbox',('514339','bca989','7e8d7e','b09a72','ddd8ca','a49f8c'),'market'),
 ('games','Plateaux pliants de jeu','foldboard',('4e403b','c0a78b','758a88','b19b7c','ded6ca','ab9e8b'),'drawer'),
 ('fiber','Nœuds de cordelettes décoratives','knot',('5d5441','c6b99b','85947c','b7a887','e0ded1','a9a28d'),'peg'),
 ('fiber','Petits métiers à tisser portatifs','miniweave',('56454d','c8ae9a','8f8199','b29ca4','e3d7e2','b1a2b0'),'market'),
 ('wood','Planchettes à découper','board',('674932','c3a97a','77876b','b99566','e2d9c7','ad9e86'),'drawer'),
 ('wood','Porte-rouleaux pour linge','rollholder',('594333','c4a97c','7b876e','b4986e','dfd8c5','aa9c88'),'peg'),
)
CATALOGUE=tuple((name,f'v5:{fam}:{idx}',product,pal) for idx,(fam,name,product,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='teacaddy':
  turned(m,[(0,.10),(.018,.11),(.19,.11),(.19,.09),(.025,.08)],cc,a.GRÈS);m.fut((0,.19,0),(0,.22,0),.115,.11,a.DK,a.BOIS,20);m.boule((0,.23,0),(.025,.014,.025),a.CL,a.BOIS,14,8)
 elif kind=='pepperdish':
  turned(m,[(0,.09),(.02,.13),(.06,.14),(.07,.13),(.07,.11),(.023,.08)],a.CL,a.GRÈS)
  for j in range(10):
   x,z=cos(j*2*pi/10)*.075,sin(j*2*pi/10)*.075;m.boule((x,.048,z),(.015,.016,.014),cc,a.GRÈS,10,6)
 elif kind=='herbstring':
  m.poutre((-.17,.04,0),(.17,.04,0),.013,a.DK)
  for j in range(5):
   x=-.13+j*.065;m.poutre((x,.04,0),(x,.16+(j%2)*.025,0),.008,a.CL);m.boule((x,.12,0),(.028,.068,.017),cc,a.ÉTOFFE,14,8)
 elif kind=='folio':
  box(m,0,0,0,.34,.047,.29,cc,a.BOIS,.008);box(m,0,.046,0,.31,.033,.25,a.CL,a.ÉTOFFE,.005);box(m,0,.079,0,.34,.018,.29,cc,a.BOIS,.007)
  for x in(-.13,.13):box(m,x,.096,0,.033,.010,.28,a.DK,a.ÉTOFFE,.004)
 elif kind=='archivecase':
  box(m,0,0,0,.31,.19,.24,a.DK);box(m,0,.188,0,.32,.034,.25,cc,a.BOIS,.014);box(m,0,.13,.12,.07,.044,.014,a.CL,a.LAITON,.007)
  for x in(-.12,.12):box(m,x,.221,0,.018,.008,.23,a.CL,a.BOIS,.003)
 elif kind=='herbbook':
  a.livre(m,.25,.31,.055,cc,i)
  m.courbe([(-.09,.056,-.10),(0,.057,0),(.09,.056,.10)],.004,a.CL,a.ÉTOFFE,5)
  for j in range(4):m.boule((-.06+j*.04,.06,-.035+j*.022),(.028,.006,.014),a.MAT,a.ÉTOFFE,10,6)
 elif kind=='roundloaf':
  m.boule((0,.105,0),(.155,.105,.15),cc,a.GRÈS,24,14)
  for j in range(3):m.courbe([(-.085,.18,-.045+j*.043),(0,.208,-.034+j*.043),(.085,.18,-.045+j*.043)],.006,a.CL,a.GRÈS,6)
 elif kind=='flowerbread':
  for j in range(6):
   x,z=cos(j*pi/3)*.07,sin(j*pi/3)*.07;m.boule((x,.062,z),(.057,.062,.057),cc,a.GRÈS,18,10)
  m.boule((0,.085,0),(.048,.085,.048),a.CL,a.GRÈS,18,10)
 elif kind=='flatbread':
  m.fut((0,0,0),(0,.038,0),.16,.155,cc,a.GRÈS,24)
  for j in range(6):m.poutre((-.10+j*.04,.038,-.06),(-.08+j*.04,.046,.06),.007,a.ACC)
 elif kind=='applechips':
  ring(m,0,.10,.051,.014,cc,a.GRÈS,24)
  with m.repere(.10,.015,0):ring(m,0,.09,.04,.016,a.CL,a.GRÈS,24)
  with m.repere(-.08,.015,0):ring(m,0,.087,.038,.016,a.MAT,a.GRÈS,24)
 elif kind=='pearjar':
  c.product(m,'jam',i,mode)
  m.boule((0,.12,.113),(.028,.04,.009),a.ACC,a.ÉTOFFE,14,8)
 elif kind=='citrustray':
  box(m,0,0,0,.32,.042,.25,cc,a.BOIS,.02)
  for j in range(5):
   x,z=cos(j*2*pi/5)*.084,sin(j*2*pi/5)*.084;m.boule((x,.087,z),(.045,.045,.045),a.MAT,a.FRUIT if hasattr(a,'FRUIT')else a.GRÈS,16,10)
 elif kind=='foldclock':
  box(m,0,0,0,.25,.055,.20,cc,a.BOIS,.013);box(m,0,.053,-.035,.21,.23,.084,a.DK,a.BOIS,.023)
  m.fut((0,.20,.007),(0,.20,.020),.073,.073,a.CL,a.GRÈS,24)
  m.poutre((0,.20,.021),(.036,.235,.021),.008,a.DK);m.poutre((0,.20,.022),(-.043,.18,.022),.008,a.DK)
 elif kind=='wallclock':
  m.fut((0,0,0),(0,.035,0),.15,.15,cc,a.BOIS,28);m.fut((0,.034,0),(0,.041,0),.121,.121,a.CL,a.GRÈS,28)
  for j in range(12):ang=j*pi/6;m.poutre((cos(ang)*.10,.041,sin(ang)*.10),(cos(ang)*.117,.041,sin(ang)*.117),.006,a.DK)
  m.poutre((0,.043,0),(.05,.043,.033),.009,a.DK);m.poutre((0,.044,0),(-.073,.044,.017),.008,a.DK)
 elif kind=='hood':
  m.boule((0,.075,0),(.155,.075,.12),cc,a.ÉTOFFE,24,14)
  ring(m,.004,.12,.10,.016,a.CL,a.ÉTOFFE,24);m.courbe([(-.08,.08,-.09),(0,.15,-.09),(.08,.08,-.09)],.004,a.CL,a.ÉTOFFE,6)
 elif kind=='towel':
  for j in range(3):box(m,j*.009,j*.025,0,.31,.026,.29-.025*j,cc,a.ÉTOFFE,.011)
  for j in range(12):m.poutre((-.137+j*.025,.077,.105),(-.137+j*.025,.066,.148),.006,a.CL)
 elif kind=='spoutbowl':
  turned(m,[(0,.087),(.025,.12),(.085,.15),(.10,.15),(.10,.135),(.072,.126),(.025,.075)],cc,a.GRÈS);m.courbe([(.12,.093,0),(.16,.096,0),(.18,.108,0)],.017,cc,a.GRÈS,7)
 elif kind=='tureen':
  a.shell_vase(m,.15,.19,cc,a.GRÈS,0);m.fut((0,.19,0),(0,.21,0),.10,.102,a.CL,a.GRÈS,24);m.boule((0,.229,0),(.026,.019,.026),cc,a.GRÈS,16,8)
  for x in(-1,1):m.courbe([(x*.14,.12,0),(x*.18,.12,0),(x*.18,.07,0),(x*.14,.07,0)],.012,a.CL,a.GRÈS,8)
 elif kind=='saltcellar':
  box(m,0,0,0,.20,.12,.20,cc,a.GRÈS,.027);box(m,0,.119,0,.22,.034,.22,a.CL,a.GRÈS,.014);m.boule((0,.169,0),(.025,.016,.025),cc,a.GRÈS,14,8)
 elif kind=='metalholder':
  turned(m,[(0,.105),(.018,.13),(.04,.12),(.04,.048),(.12,.043),(.14,.060),(.14,.045),(.073,.03),(.035,.035)],cc,a.LAITON)
  m.courbe([(.11,.035,0),(.16,.058,0),(.15,.115,0),(.060,.12,0)],.013,cc,a.LAITON,8)
 elif kind=='cakemould':
  ring(m,0,.135,.105,.06,cc,a.FER,24)
  for j in range(12):ang=j*2*pi/12;m.poutre((cos(ang)*.13,.018,sin(ang)*.13),(cos(ang)*.13,.053,sin(ang)*.13),.010,a.CL)
 elif kind=='narrowjug':
  turned(m,[(0,.085),(.03,.11),(.14,.12),(.24,.065),(.29,.048),(.29,.036),(.24,.052),(.14,.10),(.03,.07)],cc,a.LAITON)
  m.courbe([(.06,.24,0),(.13,.236,0),(.15,.17,0),(.11,.12,0)],.012,a.CL,a.LAITON,8)
 elif kind=='travelkit':
  box(m,0,0,0,.32,.11,.24,cc,a.BOIS,.023);box(m,0,.108,0,.32,.042,.24,a.DK,a.BOIS,.016)
  for x in(-.10,.10):box(m,x,.150,0,.03,.01,.23,a.CL,a.ÉTOFFE,.004)
  box(m,0,.07,.12,.055,.044,.014,a.CL,a.LAITON,.007)
 elif kind=='washkit':
  box(m,0,0,0,.33,.041,.24,a.DK)
  with m.repere(-.08,.041,0):a.shell_vase(m,.058,.13,cc,a.GRÈS,0)
  with m.repere(.08,.041,0):box(m,0,0,0,.10,.04,.086,a.CL,a.GRÈS,.016)
 elif kind=='cutting':
  a.shell_vase(m,.09,.13,cc,a.GRÈS,0);m.poutre((0,.103,0),(0,.30,0),.009,a.ACC)
  for j in range(5):ang=j*2*pi/5; y=.17+j*.025;m.boule((cos(ang)*.028,y,sin(ang)*.028),(.033,.014,.022),a.ACC,a.ÉTOFFE,14,8)
 elif kind=='seedtray':
  box(m,0,0,0,.32,.036,.25,a.DK)
  for x in(-.10,0,.10):
   for z in(-.062,.062):
    with m.repere(x,.036,z):turned(m,[(0,.037),(.015,.045),(.062,.047),(.064,.038),(.018,.027)],cc,a.GRÈS,16)
 elif kind=='yarnbowl':
  turned(m,[(0,.092),(.024,.131),(.08,.147),(.095,.14),(.095,.127),(.072,.126),(.025,.08)],a.CL,a.GRÈS)
  m.boule((0,.113,0),(.081,.081,.081),cc,a.ÉTOFFE,24,14)
 elif kind=='washcup':
  a.shell_vase(m,.096,.16,cc,a.GRÈS,0);m.poutre((0,.106,0),(.055,.25,0),.019,a.CL)
  box(m,.055,.24,0,.052,.045,.028,a.DK,a.ÉTOFFE,.01)
 elif kind=='signplate':
  box(m,0,0,0,.31,.035,.23,cc,a.BOIS,.02)
  for j in range(4):box(m,-.12+j*.08,.035,0,.048,.009,.12,a.CL,a.BOIS,.004)
 elif kind=='pendant':
  box(m,0,0,0,.20,.026,.22,cc,a.BOIS,.026);ring(m,.026,.065,.044,.009,a.CL,a.LAITON)
  m.courbe([(-.07,.037,.075),(0,.047,.13),(.07,.037,.075)],.005,a.DK,a.ÉTOFFE,6)
 elif kind=='tokenbox':
  box(m,0,0,0,.32,.05,.25,a.DK)
  for x in(-.14,0,.14):box(m,x,.049,0,.023,.075,.23,cc)
  for z in(-.11,.11):box(m,0,.05,z,.28,.075,.024,cc)
  for x in(-.07,.07):
   for z in(-.06,.06):m.fut((x,.05,z),(x,.075,z),.033,.032,a.CL,a.BOIS,16)
 elif kind=='foldboard':
  for x in(-.08,.08):box(m,x,0,0,.155,.037,.28,cc,a.BOIS,.009)
  for j in range(4):
   for k in range(4):box(m,-.12+j*.08,.037,-.102+k*.068,.076,.006,.064,(a.ACC,a.CL)[(j+k)%2],a.BOIS,.002)
 elif kind=='knot':
  for j in range(3):m.courbe([(-.13,.025+j*.015,0),(-.07,.071+j*.009,.06),(.02,.059+j*.007,0),(.10,.03+j*.009,-.07),(.14,.025+j*.015,0)],.014,cc,a.ÉTOFFE,8)
 elif kind=='miniweave':
  for x in(-.13,.13):box(m,x,0,0,.035,.04,.23,a.DK)
  for z in(-.10,.10):box(m,0,0,z,.26,.04,.035,a.DK)
  for j in range(10):m.poutre((-.105+j*.023,.041,-.086),(-.105+j*.023,.041,.086),.006,cc)
  for j in range(6):m.poutre((-.105,.045,-.06+j*.024),(.105,.045,-.06+j*.024),.006,a.CL)
 elif kind=='board':
  box(m,0,0,0,.28,.036,.19,cc,a.BOIS,.026);box(m,.18,.004,0,.095,.028,.064,cc,a.BOIS,.016)
  m.courbe([(-.075,.037,.05),(-.02,.04,.041),(.09,.037,.05)],.003,a.DK,a.BOIS,5)
 elif kind=='rollholder':
  box(m,0,0,0,.31,.045,.17,a.DK)
  for x in(-.12,.12):m.poutre((x,.045,0),(x,.19,0),.037,a.CL)
  m.fut((-.12,.17,0),(.12,.17,0),.034,.034,cc,a.BOIS,16)
 else:return c.product(m,kind,i,mode)

def display(m):
 idx=int(a.ROLE[1].split(':')[2]);typ=PROFILES[idx][4];prod=a.ROLE[2];k=a.ART_SEED;w=1.60+.09*(k%3);p=.72+.045*(k%2)
 if typ=='drawer':
  for x in(-w*.40,w*.40):box(m,x,0,0,.12,.14,p*.83,a.DK)
  box(m,0,.13,0,w,.59,p*.90,a.DK)
  for j in range(2):
   for x in(-w*.25,w*.25):box(m,x,.18+j*.245,p*.45,w*.44,.205,.035,a.CL);box(m,x,.27+j*.245,p*.47,.075,.035,.014,a.ACC,a.LAITON,.005)
  box(m,0,.72,0,w,.09,p,a.CL)
  for j in range(4):
   with m.repere((j-1.5)*w*.23,.81,0):item(m,prod,j,k)
 elif typ=='market':
  a.table_support(m,w,p,.80,k+2)
  for x in(-w*.34,0,w*.34):
   box(m,x,.80,0,w*.30,.055,p*.83,a.DK)
   for z in(-p*.35,p*.35):box(m,x,.852,z,w*.28,.075,.035,a.CL)
   with m.repere(x,.855,0):item(m,prod,int((x+w)*4),k)
 else:
  # Standing rear structure with shallow shelf and hanging hooks; no invisible suspension assumptions.
  for x in(-w*.46,w*.46):box(m,x,0,0,.10,1.63,p*.40,a.DK)
  box(m,0,.08,-p*.15,w,1.54,.07,a.DK)
  for y in(.16,.91):
   box(m,0,y,0,w,.085,p*.80,a.CL)
   for j in range(3):
    with m.repere((j-1)*w*.28,y+.085,0):item(m,prod,j+int(y*4),k)
  for j in range(5):
   x=(j-2)*w*.16;m.courbe([(x,1.45,-p*.10),(x,1.36,-p*.05),(x+.025,1.35,0)],.01,a.CL,a.LAITON,6)

def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];h=.92;v=idx%3
 a.table_support(m,1.72+.075*(k%4),.84+.04*(k%2),h,k)
 if fam in ('spice','fruit'):
  box(m,-.38,h,0,.61,.038,.49,a.DK)
  for j in range(3):
   with m.repere(-.38,h+.038,-.16+j*.16):item(m,prod,j,k)
 elif fam=='book':
  box(m,-.37,h,0,.61,.044,.49,a.DK)
  for j in range(3):box(m,-.37,h+.044+j*.012,0,.50,.012,.39,a.CL,a.ÉTOFFE,.002)
  with m.repere(-.37,h+.080,0):item(m,prod,3,k)
 elif fam=='bread':
  box(m,-.37,h,0,.61,.038,.52,a.DK)
  for j in range(3):
   with m.repere(-.37,h+.038,-.16+j*.16):item(m,prod,j,k)
 elif fam=='clock':
  box(m,-.37,h,0,.57,.047,.49,a.DK)
  with m.repere(-.37,h+.047,0):item(m,prod,4,k)
  for j in range(3):
   with m.repere(-.58+j*.21,h+.047,.20):ring(m,0,.055,.043,.013,a.CL,a.LAITON,18)
 elif fam in ('cloth','fiber'):
  for x in(-.61,.03):m.poutre((x,h,-.27),(x,1.70,-.27),.075,a.DK)
  m.poutre((-.61,1.70,-.27),(.03,1.70,-.27),.075,a.CL)
  for j in range(10):box(m,-.55+j*.061,1.13,-.27,.058,.51,.027,(a.ACC,a.MAT,a.CL)[(j+v)%3],a.ÉTOFFE,.005)
 elif fam=='pottery':
  m.fut((-.37,h,0),(-.37,h+.12,0),.28,.28,a.DK,a.BOIS,24)
  with m.repere(-.37,h+.12,0):item(m,prod,4,k)
  for j in range(3):box(m,-.58+j*.19,h,.23,.14,.025,.095,(a.ACC,a.MAT,a.CL)[j],a.GRÈS,.008)
 elif fam=='metal':
  box(m,-.37,h,0,.44,.14,.36,a.DK);box(m,-.37,h+.14,0,.51,.08,.28,a.MAT,a.FER,.022)
  with m.repere(-.37,h+.22,0):item(m,prod,4,k)
  m.poutre((-.59,h+.025,.25),(-.13,h+.09,.22),.038,a.CL)
 elif fam in ('travel','home','garden','games','decor','wood'):
  box(m,-.37,h,0,.60,.044,.48,a.DK)
  with m.repere(-.37,h+.044,0):item(m,prod,4,k)
  if fam=='garden':
   for j in range(3):
    with m.repere(-.59+j*.19,h+.044,.18):a.shell_vase(m,.039,.088,a.MAT,a.GRÈS,j)
  elif fam=='decor':
   for x in(-.59,-.13):m.poutre((x,h+.044,-.19),(x,1.66,-.19),.062,a.DK)
   m.poutre((-.59,1.66,-.19),(-.13,1.66,-.19),.062,a.CL)
  elif fam=='wood':m.poutre((-.60,h+.047,.20),(-.15,h+.075,.20),.034,a.CL)
  elif fam=='games':
   for j in range(3):box(m,-.54+j*.17,h+.045,.18,.095,.035,.087,a.CL)
  else:box(m,-.37,h+.044,.18,.35,.035,.087,a.CL)
 else:raise ValueError(fam)
 with m.repere(.43,h,0):item(m,prod,3,k)

def meal(m):
 # Four domestic use compositions with unique small props; no business stock on the private table.
 k=a.ART_SEED;w=1.26+.05*(k%4);p=.76;a.table_support(m,w,p,.77,k+2)
 typ=k%4
 with m.repere(-.35,.769,.08):a.shell_vase(m,.095,.16,a.CL,a.GRÈS,typ)
 with m.repere(.26,.769,-.06):
  if typ==0:c.product(m,'cookie',2,k)
  elif typ==1:item(m,'roundloaf',2,k)
  elif typ==2:c.product(m,'jam',2,k)
  else:item(m,'pepperdish',2,k)
 with m.repere(.02,.769,-.23):
  if typ in(0,2):a.livre(m,.24,.28,.054,a.ACC,k)
  else:item(m,'towel',1,k)

def chest(m):
 k=a.ART_SEED;w=1.11+.045*(k%4)
 for x in(-w*.43,w*.43):box(m,x,0,0,.13,.12,.54,a.DK)
 box(m,0,.119,0,w,.53,.56,a.DK,a.BOIS,.027);box(m,0,.648,0,w*1.03,.095,.58,a.CL,a.BOIS,.025)
 for x in(-w*.29,w*.29):box(m,x,.51,.28,.09,.19,.035,a.ACC,a.LAITON,.008)
 with m.repere(-.28,.742,-.03):item(m,('towel','herbbook','pendant','travelkit')[k%4],1,k)
 with m.repere(.27,.742,0):
  if k%2:a.livre(m,.24,.25,.055,a.MAT,k)
  else:item(m,'washcup',2,k)

def _scoped(fn,*args):
 keys=('CATALOGUE','ouvrage','heroes','stock','repas_prive','coffre_prive');prev=tuple(getattr(a,k)for k in keys)
 for k,v in zip(keys,(CATALOGUE,item,hero,display,meal,chest)):setattr(a,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(a,k,v)

def construire_candidat(row,role_index,seed):return _scoped(a.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(a.run,row,role_index,seed)
