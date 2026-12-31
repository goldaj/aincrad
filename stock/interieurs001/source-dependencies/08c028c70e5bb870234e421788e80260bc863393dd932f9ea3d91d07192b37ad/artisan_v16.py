"""Catalogue 16: structure bois/pierre neutre, accents réservés aux produits.
Nouveaux étals en gradins, crémaillères et consoles (pas une recoloration).
"""
import artisan_v1 as a
import artisan_v5 as e
import artisan_v9 as v9
import artisan_v15 as v15
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
# Three natural palettes per material family, distinct accents; shell wood separately pinned.
PROFILES=(
 ('wood','Atelier des réparateurs de petits escabeaux','stepstool',('5d4934','c5b087','8d6951','b8a577','d7ccba','8d806d'),'fitting'),
 ('wood','Atelier des tourneurs de bobines à gorge','groovespool',('634c35','c8af83','6f8878','b9a170','e1d6c6','9c8b73'),'lathe'),
 ('wood','Atelier des menuisiers de casiers inclinables','tiltbin',('594838','c4b095','a08268','b4a488','ddd4c6','978778'),'sorting'),
 ('metal','Atelier des réparateurs de brocs domestiques','pitcherstrap',('484039','b9a994','937549','b6a48b','dcd4c8','898279'),'anvil'),
 ('metal','Atelier des polisseurs de disques à poignée','handleddisc',('494239','bfab91','748787','b6a385','dfd7c9','958a7a'),'anvil'),
 ('metal','Atelier des artisans de petites grilles de foyer','hearthgrate',('4c4640','c0ada0','a57356','b3a293','ded7cd','8d857b'),'fitting'),
 ('ceramic','Atelier des restaurateurs de pots à anneau','restorerjar',('61513f','c8b69b','778a65','bba98b','e1d9cb','998775'),'wheel'),
 ('ceramic','Atelier des fabricants de tasses à pied carré','squarecup',('5b4b42','c6b49b','946e64','b7a88f','e3dacd','9b8976'),'wheel'),
 ('ceramic','Atelier des émaux à motifs de feuilles','leafglaze',('63503d','c4b091','739384','b8a685','e2d9c9','958673'),'drying'),
 ('cloth','Atelier des repriseurs de petits coussins de selle','seatpatch',('58444b','c6aea4','796c91','b4a0aa','e4d8cf','9a8679'),'fitting'),
 ('cloth','Atelier des franges nouées de voyage','tasselstrip',('5a4446','c8afa0','a46e62','b89e9c','e4d8cd','998575'),'loom'),
 ('cloth','Atelier des linges de bain roulés','rolledlinen',('50504c','c5b8ab','708b92','b2a7a5','e4dece','9a8b7b'),'drying'),
 ('paper','Atelier des relieurs de livrets à passant','loopfolio',('53473b','c5b69a','9a775e','b4a78a','e1d9c9','938474'),'fitting'),
 ('paper','Atelier des dessinateurs de billets pliables','foldticket',('584739','c6ad88','6e8782','b8a17d','e3d8c6','998471'),'press'),
 ('paper','Atelier des classeurs de notes de marché','notestack',('54453b','c7af91','9b8a62','b5a17e','e2d7c8','a08c75'),'sorting'),
 ('garden','Atelier des bacs de pousses aromatiques','sproutbox',('526148','c3c39b','688957','b1af83','dce0ce','92856f'),'rack'),
 ('garden','Atelier des petits jardins de galets','pebbleplanter',('516047','c2bf99','738985','aead88','dce0ce','938574'),'drying'),
 ('garden','Atelier des jardiniers de graines en sachets','seedbags',('4d5b48','bfc09e','9a8864','abae91','dde1cf','958571'),'sorting'),
 ('food','Atelier des préparateurs de pains en couronne','breadwreath',('694a35','d1af7e','b48757','c79f6e','eadac6','a08b71'),'drying'),
 ('food','Atelier des préparateurs de bouchées en caissettes','bitecases',('6a4b36','d0b181','9b7963','c7a372','eadbc8','a18a75'),'sorting'),
 ('food','Atelier des crémiers de petits pots à coulis','coulispot',('634a38','ccb78f','9c625c','bca782','e1d9c6','a08a72'),'wheel'),
 ('leather','Atelier des cordonniers de petites semelles de repos','solepair',('514238','c0a682','946e56','b39b78','e0d7c5','958372'),'fitting'),
 ('leather','Atelier des répareurs de boucles de sacoche','bagloops',('554338','c4a785','7a8a82','b39f7a','e3d7c5','9a8573'),'assembly'),
 ('leather','Atelier des garnitures de poignée de coffre','gripwrap',('514439','c1aa89','a87955','b19f81','e0d8c7','938474'),'fitting'),
 ('decor','Atelier des sculpteurs de petits escargots','woodsnail',('61523b','c8b68d','8c7d5d','b9a67b','e3ddc8','9b886f'),'lathe'),
 ('decor','Atelier des mosaïstes de rosaces à six feuilles','rosetteleaf',('61443c','c7ab8e','926b6b','bba17b','e4d8cb','998575'),'wheel'),
 ('decor','Atelier des suspensions de petites lanternes factices','lightcharm',('4d574b','bfc1a6','718b85','a9ad98','dce1d2','968679'),'drying'),
 ('home','Atelier des supports de brosses de toilette','brushrack',('594b3d','c4b291','8f7863','b6a589','e1dac9','9a8975'),'lathe'),
 ('home','Atelier des casiers pour linge de bain','laundrybin',('584b3a','c0b087','758c89','b4a179','e0d9c8','938573'),'sorting'),
 ('home','Atelier des petits plateaux de chevet à tiroir','bedtray',('5b4a38','c6b084','a37a5a','b9a37b','e1d8c5','988371'),'assembly'),
)
CATALOGUE=tuple((name,f'v16:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='stepstool':
  for x in(-.11,.11):
   for z in(-.07,.07):m.poutre((x,0,z),(x*.78,.16,z*.8),.025,a.DK)
  box(m,0,.15,0,.26,.04,.18,cc,a.BOIS,.009);box(m,0,.07,.07,.20,.028,.095,a.CL,a.BOIS,.006)
 elif kind=='groovespool':
  turned(m,[(0,.095),(.026,.10),(.036,.054),(.15,.054),(.165,.10),(.19,.10),(.19,.077)],cc,a.BOIS)
  for y in(.058,.093,.13):ring(m,y,.059,.054,.009,a.CL,a.BOIS)
 elif kind=='tiltbin':
  box(m,0,0,0,.30,.034,.22,a.DK)
  for x in(-.137,.137):m.poutre((x,.035,-.09),(x,.15,.07),.026,cc)
  for z,y in ((-.09,.06),(0,.105),(.07,.14)):m.poutre((-.137,y,z),(.137,y,z),.033,a.CL)
 elif kind=='pitcherstrap':
  turned(m,[(0,.08),(.022,.11),(.10,.12),(.16,.095),(.21,.045),(.23,.05),(.23,.039),(.20,.03),(.029,.069)],cc,a.LAITON)
  ring(m,.065,.114,.107,.017,a.CL,a.LAITON);m.courbe([(.055,.20,0),(.14,.20,0),(.13,.12,0)],.010,a.DK,a.LAITON,8)
 elif kind=='handleddisc':
  m.fut((0,0,0),(0,.034,0),.108,.109,cc,a.LAITON,30)
  m.poutre((.10,.022,0),(.173,.025,0),.022,a.CL,a.LAITON)
  ring(m,.035,.092,.084,.005,a.DK,a.LAITON)
 elif kind=='hearthgrate':
  for x in(-.11,.11):
   for z in(-.075,.075):m.poutre((x,0,z),(x,.06,z),.020,a.DK)
  for z in(-.075,.075):m.poutre((-.12,.06,z),(.12,.06,z),.021,cc,a.FER)
  for j in range(5):x=-.10+j*.05;m.poutre((x,.075,-.075),(x,.075,.075),.012,a.CL,a.FER)
 elif kind=='restorerjar':
  a.shell_vase(m,.11,.21,cc,a.GRÈS,0)
  ring(m,.05,.117,.11,.014,a.CL,a.GRÈS,24)
 elif kind=='squarecup':
  box(m,0,0,0,.13,.025,.13,a.DK,a.GRÈS,.010)
  with m.repere(0,.024,0):turned(m,[(0,.065),(.06,.080),(.14,.10),(.15,.10),(.15,.088),(.13,.082),(.025,.056)],cc,a.GRÈS)
 elif kind=='leafglaze':
  turned(m,[(0,.07),(.02,.11),(.095,.14),(.11,.14),(.11,.125),(.085,.116),(.024,.060)],cc,a.GRÈS)
  for j in range(5):q=j*2*pi/5;m.boule((cos(q)*.11,.098,sin(q)*.11),(.013,.006,.02),a.CL,a.ÉMAIL,12,8)
 elif kind=='seatpatch':
  m.boule((0,.042,0),(.15,.042,.11),cc,a.ÉTOFFE,24,12)
  box(m,.04,.077,.025,.08,.008,.075,a.CL,a.ÉTOFFE,.007)
  for j in range(4):box(m,.014+j*.017,.085,.057,.010,.003,.006,a.DK,a.ÉTOFFE,.001)
 elif kind=='tasselstrip':
  box(m,0,0,0,.30,.027,.12,cc,a.ÉTOFFE,.008)
  for j in range(7):x=-.12+j*.04;m.poutre((x,.016,.06),(x,.012,.12),.005,a.CL);m.boule((x,.014,.12),(.009,.009,.016),a.MAT,a.ÉTOFFE,10,6)
 elif kind=='rolledlinen':
  for j in range(3):x=-.088+j*.088;m.fut((x,.041,-.10),(x,.041,.10),.041,.041,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,20)
  box(m,0,.080,0,.27,.005,.028,a.DK,a.ÉTOFFE,.002)
 elif kind=='loopfolio':
  a.livre(m,.27,.30,.061,cc,i);m.courbe([(.085,.060,-.12),(.12,.095,0),(.085,.060,.12)],.007,a.CL,a.ÉTOFFE,8)
 elif kind=='foldticket':
  box(m,0,0,0,.25,.015,.19,a.CL,a.ÉTOFFE,.004)
  m.poutre((-.11,.016,-.075),(.11,.017,.075),.005,cc)
  for j in range(3):box(m,-.07+j*.07,.016,-.04,.037,.003,.015,a.DK,a.ÉTOFFE,.001)
 elif kind=='notestack':
  box(m,0,0,0,.30,.035,.22,a.DK)
  for j in range(4):box(m,-.035+j*.023,.034+j*.015,0,.24,.015,.17,a.CL,a.ÉTOFFE,.003)
  box(m,0,.094,-.04,.022,.005,.18,cc,a.ÉTOFFE,.002)
 elif kind=='sproutbox':
  box(m,0,0,0,.29,.05,.22,a.DK)
  for j in range(6):x=-.092+(j%3)*.092;z=-.05+(j//3)*.10;m.poutre((x,.049,z),(x,.135,z),.006,a.CL);m.boule((x,.135,z),(.025,.018,.02),cc,a.ÉTOFFE,12,8)
 elif kind=='pebbleplanter':
  turned(m,[(0,.09),(.025,.12),(.08,.14),(.09,.138),(.09,.124),(.075,.118),(.028,.082)],cc,a.GRÈS)
  for j in range(5):q=j*2*pi/5;m.boule((cos(q)*.064,.060,sin(q)*.064),(.026,.02,.025),(a.ACC,a.MAT,a.CL)[j%3],a.GRÈS,14,8)
 elif kind=='seedbags':
  box(m,0,0,0,.31,.033,.23,a.DK)
  for j in range(3):
   x=-.092+j*.092;m.boule((x,.077,0),(.043,.043,.058),cc,a.ÉTOFFE,18,10);box(m,x,.115,0,.06,.025,.07,a.CL,a.ÉTOFFE,.008)
 elif kind=='breadwreath':
  for j in range(8):q=j*pi/4;m.boule((cos(q)*.083,.035,sin(q)*.083),(.048,.035,.047),cc,a.GRÈS,14,8)
 elif kind=='bitecases':
  for j in range(3):
   x=-.092+j*.092;box(m,x,0,0,.081,.017,.082,a.CL,a.ÉTOFFE,.005);m.boule((x,.041,0),(.033,.023,.032),cc,a.GRÈS,14,8)
 elif kind=='coulispot':
  turned(m,[(0,.055),(.018,.083),(.07,.092),(.10,.082),(.10,.069),(.075,.066),(.022,.049)],cc,a.GRÈS)
  m.fut((0,.044,0),(0,.08,0),.061,.067,a.CL,a.GRÈS,20);m.boule((.02,.08,.02),(.022,.006,.022),a.ACC,a.GRÈS,12,6)
 elif kind=='solepair':
  for x in(-.07,.07):
   m.boule((x,.017,0),(.055,.017,.123),cc,a.ÉTOFFE,22,10)
   box(m,x,.033,-.035,.10,.009,.12,a.DK,a.ÉTOFFE,.005)
 elif kind=='bagloops':
  for x in(-.075,.075):
   box(m,x,0,0,.10,.021,.18,cc,a.ÉTOFFE,.006)
   with m.repere(x,.020,.035):ring(m,0,.036,.027,.010,a.CL,a.LAITON,20)
 elif kind=='gripwrap':
  box(m,0,0,0,.30,.025,.14,a.DK)
  m.fut((-.09,.055,0),(.09,.055,0),.035,.035,cc,a.ÉTOFFE,22)
  for j in range(5):x=-.08+j*.04;m.courbe([(x,.055+cos(k*pi/9)*.036,sin(k*pi/9)*.036)for k in range(19)],.003,a.CL,a.ÉTOFFE,6)
 elif kind=='woodsnail':
  m.boule((0,.027,0),(.125,.027,.045),cc,a.BOIS,20,10)
  m.boule((-.025,.083,0),(.064,.061,.05),a.CL,a.BOIS,20,12)
  m.courbe([(cos(j*pi/12)*(.009+j*.001),.083+sin(j*pi/12)*(.009+j*.001),.049)for j in range(35)],.004,a.DK,a.BOIS,7)
  for z in(-.021,.021):m.poutre((.09,.038,z),(.10,.075,z),.005,cc)
 elif kind=='rosetteleaf':
  m.fut((0,0,0),(0,.028,0),.115,.115,cc,a.GRÈS,24)
  for j in range(6):q=j*pi/3;m.poutre((cos(q)*.028,.034,sin(q)*.028),(cos(q)*.086,.034,sin(q)*.086),.022,a.CL,a.GRÈS)
  m.boule((0,.035,0),(.021,.01,.021),a.MAT,a.GRÈS,12,8)
 elif kind=='lightcharm':
  box(m,0,0,0,.27,.032,.18,a.DK);m.poutre((0,.032,0),(0,.26,0),.013,cc)
  for x in(-.083,.083):
   m.poutre((0,.26,0),(x,.22,0),.006,a.CL);box(m,x,.13,0,.065,.083,.061,cc,a.BOIS,.009);m.fut((x,.213,0),(x,.225,0),.046,.026,a.CL,a.BOIS,12)
 elif kind=='brushrack':
  box(m,0,0,0,.29,.033,.18,a.DK)
  for j in range(3):x=-.092+j*.092;m.poutre((x,.033,-.06),(x,.045,.073),.017,cc);box(m,x,.029,-.045,.055,.029,.065,a.CL,a.BOIS,.007)
 elif kind=='laundrybin':
  box(m,0,0,0,.30,.032,.20,a.DK)
  for x in(-.137,.137):box(m,x,.031,0,.025,.12,.20,cc)
  box(m,0,.031,-.084,.28,.10,.025,a.CL)
  for j in range(3):box(m,-.06+j*.055,.032+j*.026,0,.17,.026,.13,a.CL,a.ÉTOFFE,.009)
 elif kind=='bedtray':
  box(m,0,0,0,.28,.083,.21,cc,a.BOIS,.008)
  box(m,0,.025,.112,.23,.043,.08,a.DK,a.BOIS,.006)
  box(m,0,.044,.154,.055,.017,.015,a.CL,a.LAITON,.005)
  for z in(-.098,.098):box(m,0,.083,z,.26,.027,.018,a.CL)
 else:return e.item(m,kind,i,mode)
def wood_tone():
 # Realistic neutral natural woods; not role accent or saturation.
 return ('79593f','80654e','68503d','91765b','765844')[a.ART_SEED%5]
def stock(m):
 k=a.ART_SEED;prod=a.ROLE[2];w=1.72+.06*(k%3);p=.78+.02*(k%2);mode=k%3
 for x in(-w*.43,w*.43):
  for z in(-p*.36,p*.36):m.poutre((x,0,z),(x,.18,z),.09,a.DK)
 if mode==0:
  # Lower open console with three drawer fronts, unequal sample quantities.
  box(m,0,.18,0,w,.46,p*.84,a.DK)
  for j in range(3):
   x=(j-1)*w*.29;box(m,x,.24,p*.43,w*.26,.31,.028,a.CL);box(m,x,.37,p*.45,.072,.020,.015,a.MAT,a.LAITON,.005)
  box(m,0,.64,0,w,.075,p,a.CL)
  for j in range(4):
   with m.repere((j-1.5)*w*.22,.715,.06):item(m,prod,j,k)
  for x in(-w*.44,w*.44):m.poutre((x,.715,-p*.39),(x,1.32,-p*.39),.057,a.DK)
  box(m,0,1.22,-p*.35,w,.065,p*.30,a.CL)
  for j in range(3):
   with m.repere((j-1)*w*.28,1.285,-p*.35):item(m,prod,j+4,k)
 elif mode==1:
  # Tall stepped display with opening below each sample group.
  for x in(-w*.45,w*.45):m.poutre((x,.13,-p*.34),(x,1.62,-p*.34),.075,a.DK)
  for y,z,dep,n in ((.18,.03,p,3),(.77,-.03,p*.86,4),(1.34,-p*.28,p*.42,2)):
   box(m,0,y,z,w,.075,dep,a.CL)
   for x in(-w*.45,w*.45):m.poutre((x,y-.08,z+dep*.39),(x,y+.01,-p*.34),.039,a.DK)
   for j in range(n):
    with m.repere((j-(n-1)/2)*w*.21,y+.075,z):item(m,prod,j+int(y*4),k)
 else:
  # Open two-level island display, strong visual access from front and side.
  for x in(-w*.43,w*.43):m.poutre((x,.13,0),(x,.95,0),.095,a.DK)
  box(m,0,.20,0,w,.07,p,a.CL);box(m,0,.90,0,w,.075,p,a.CL)
  for j in range(3):
   with m.repere((j-1)*w*.29,.27,0):item(m,prod,j,k)
  for j in range(4):
   with m.repere((j-1.5)*w*.22,.975,.06):item(m,prod,j+3,k)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v15,k)for k in keys);old_stock=v9.stock;old_cfg=a.T.configurer_coque;old_coque=a.coque_batch
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v15,k,v)
 v9.stock=stock
 def neutral_cfg(s,seed,colors,bois,layout='axes'):return old_cfg(s,seed,colors,wood_tone(),layout)
 def neutral_coque(d,colors,bois,floor,upper,**kw):return old_coque(d,colors,wood_tone(),floor,upper,**kw)
 a.T.configurer_coque=neutral_cfg;a.coque_batch=neutral_coque
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v15,k,v)
  v9.stock=old_stock;a.T.configurer_coque=old_cfg;a.coque_batch=old_coque
def construire_candidat(row,role_index,seed):return _scoped(v15.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v15.run,row,role_index,seed)
