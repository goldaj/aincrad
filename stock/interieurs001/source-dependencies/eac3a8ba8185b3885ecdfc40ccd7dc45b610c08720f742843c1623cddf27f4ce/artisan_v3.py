"""Catalogue complémentaire 3 : postes & produits originaux, sans données d'adresse.
Réutilisation des primitives et du placement versionnés, pas de copie des modèles.
"""
import artisan_v1 as a
import artisan_v2 as b
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
# 15 commerces lisibles par leur devanture extérieure et 15 métiers libres.
PROFILES=(
 ('spice','Thés des collines',0,'tea',('564838','c3b292','698572','b9a789','dcd9c8','a49685')),
 ('spice','Sels parfumés du marché',1,'salt',('5d4940','ceb895','8b7b69','c7b49c','e1dbd0','af9f8c')),
 ('book','Cartons et couvertures illustrées',0,'album',('4b3b40','c1a17f','8c5c58','aa806c','e1d4c7','a9998b')),
 ('book','Carnets de route reliés',1,'notebook',('4a4537','b7a676','647c68','b3a17b','dad6c7','a5a08c')),
 ('bread','Pains tressés du levant',0,'braid',('6b4a31','d5b17c','ad7b44','d8a563','e8d8bc','b5a084')),
 ('bread','Petits biscuits aux herbes',1,'cookie',('6f5340','d9b78c','7d8c68','dda76b','eadcc3','b7a492')),
 ('fruit','Compotes et vergers',0,'jam',('594537','c7a77b','987059','bf915f','e3d6c1','ad9985')),
 ('clock','Horloges de table du quartier',0,'clockcase',('3e4444','b4a581','647985','b4996f','d3dbd8','929b96')),
 ('cloth','Tabliers brodés des foyers',0,'apron',('524738','c5b29a','698a78','b98774','ded9ca','a6a18e')),
 ('pottery','Coupes émaillées du jardin',0,'goblet',('594836','c6b4a0','698a81','8ca9a2','dcdacb','a19d93')),
 ('pottery','Plats et assiettes de fête',1,'plate',('634c3d','d0baa0','9a7862','a9b5a0','e1d9ca','afa18e')),
 ('pottery','Vases à col tressé',2,'vase2',('574437','bda58e','72855e','aa815c','e0d6c3','a59b85')),
 ('metal','Poêlons de voyage',0,'skillet',('433d37','b39a74','8f6446','b68b65','d4c8b7','928e80')),
 ('metal','Aiguières de cuivre',1,'metaljug',('4a3935','ba9872','698078','bf8b56','d8cfbc','9e9989')),
 ('metal','Boîtes à thé étamées',2,'tinbox',('3f4947','b0ad9b','758a82','a8aaa4','d8dfd8','949d95')),
 ('instrument','Flûtes des promeneurs',0,'flute',('594635','c6a579','749080','ab9064','dfd9c6','a89a87')),
 ('instrument','Tambourins de fête',1,'drum',('5f4035','c5a888','ac7b65','b38a6c','e2d5cb','ac9a91')),
 ('garden','Semis et jardinières',0,'seedbox',('586243','c5b690','73936d','b3a16f','d9e1d0','9da58b')),
 ('garden','Arrosoirs et outils du jardin',1,'watering',('4c574f','b7b08d','6a857d','90a49c','d7dfd9','9ca49a')),
 ('travel','Gourdes des marcheurs',0,'canteen',('4e3d38','c3a382','748a74','a88e65','d9d4c8','a29989')),
 ('travel','Boîtes de premiers soins',1,'carebox',('5c434d','c1ac9c','927782','b58a78','e3d6d7','ae9ba6')),
 ('stone','Mosaïques des seuils',0,'mosaic',('52554b','b8ba9e','748b8b','a9a591','d9ded5','9f9e91')),
 ('stone','Pierres gravées des maisons',1,'marker',('57544a','bdb7a1','8b947b','a5a28d','dbdcd2','a2a094')),
 ('domestic','Boîtes à couture',0,'sewbox',('62433f','c8ac92','9d7887','ad8a6e','e4d7d1','ac9c94')),
 ('domestic','Corbeilles à linge',1,'laundry',('64553f','ccb78f','7f9179','bba97f','dedbcb','a9a38e')),
 ('games','Dés et plateaux du foyer',0,'dice',('4d3e42','bca78a','668180','a28b64','d9d1c9','a4988b')),
 ('games','Pions de stratégie',1,'pawn',('553f32','bda27e','7b7869','c29363','ddd4c3','a69a87')),
 ('decor','Guirlandes de papier',0,'garland',('654748','debf9f','937d94','ca978f','e9dbd8','b7a5a7')),
 ('decor','Bouquets séchés des logis',1,'dried',('5d543b','c6b893','7b9276','ba9167','dfdcca','aba18b')),
 ('home','Balais et brosses du foyer',0,'scrub',('4e4033','bda780','6f856e','b6a37b','d8d3c4','a5a08c')),
)
CATALOGUE=tuple((name,f'v3:{fam}:{variant}',product,pal) for fam,name,variant,product,pal in PROFILES)

def product(m,kind,i=0,mode=0):
 c=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(i+mode)%5
 if kind in ('tea','salt'):
  # Ceramic storage jar with open cup. Contents have a different silhouette.
  turned(m,[(0,.11),(.018,.13),(.15,.14),(.19,.12),(.19,.10),(.16,.095),(.035,.075)],c,a.GRÈS)
  rng=Random(i+mode*19)
  for j in range(12):
   x,z=rng.uniform(-.045,.045),rng.uniform(-.045,.045)
   if kind=='tea':m.boule((x,.156+rng.uniform(0,.01),z),(.025,.013,.012),a.DK,a.ÉTOFFE,10,6)
   else:m.taille_douce((x,.16,z),(.028,.025,.022),a.CL,a.GRÈS,coupe=.008)
 elif kind=='album':
  a.livre(m,.34,.31,.095,c,i)
  for j in range(3):box(m,-.1+j*.1,.094,0,.065,.012,.16,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,.007)
 elif kind=='notebook':
  a.livre(m,.23,.33,.083,c,i); m.courbe([(-.10,.084,.09),(0,.085,.09),(.11,.083,.09)],.004,a.CL,a.ÉTOFFE,6)
  box(m,.09,.082,-.04,.04,.027,.12,a.DK,a.BOIS,.008)
 elif kind=='braid':
  for j in range(3):
   pts=[(-.18+u*.36/14,.036+.012*sin(u*pi/5+j*2*pi/3),.038*cos(u*pi/5+j*2*pi/3))for u in range(15)];m.courbe(pts,.034,c,a.GRÈS,10)
 elif kind=='cookie':
  for j in range(3):
   with m.repere((j-1)*.095,0,0):m.fut((0,0,0),(0,.027+.004*(j%2),0),.052,.049,c,a.GRÈS,16);m.boule((0,.027,0),(.012,.008,.01),a.DK,a.GRÈS,10,6)
 elif kind=='jam':
  turned(m,[(0,.10),(.03,.12),(.15,.12),(.20,.095),(.20,.08),(.175,.08),(.03,.08)],c,a.GRÈS);m.fut((0,.199,0),(0,.22,0),.105,.10,a.CL,a.BOIS,20)
  for j in range(6):box(m,-.075+j*.03,.08,.105,.021,.065,.018,a.CL,a.ÉTOFFE,.002)
 elif kind=='clockcase':
  box(m,0,0,0,.27,.055,.17,a.DK);box(m,0,.053,0,.23,.31,.135,c,a.BOIS,.026)
  m.fut((0,.244,.065),(0,.244,.08),.084,.084,a.CL,a.GRÈS,28)
  for j in range(12):
   xx,yy=cos(j*pi/6)*.064,sin(j*pi/6)*.064+.244;m.poutre((xx,yy,.080),(xx*.91,.244+(yy-.244)*.91,.083),.005,a.DK)
  m.poutre((0,.244,.084),(.035,.278,.084),.009,a.DK);m.poutre((0,.244,.085),(-.045,.214,.085),.007,a.DK)
 elif kind=='apron':
  box(m,0,0,0,.28,.036,.34,c,a.ÉTOFFE,.012);box(m,0,.035,-.05,.17,.032,.17,a.CL,a.ÉTOFFE,.008)
  m.courbe([(-.1,.035,.15),(-.12,.042,.20),(0,.043,.19),(.12,.041,.20),(.10,.036,.15)],.007,a.MAT,a.ÉTOFFE,6)
 elif kind=='goblet':
  turned(m,[(0,.075),(.025,.075),(.038,.03),(.13,.027),(.16,.07),(.22,.10),(.25,.095),(.25,.082),(.21,.08),(.17,.057),(.146,.025)],c,a.ÉMAIL)
 elif kind=='plate':
  turned(m,[(0,.095),(.016,.11),(.032,.16),(.052,.17),(.058,.16),(.045,.15),(.021,.09)],c,a.GRÈS,28)
  ring(m,.055,.164,.155,.006,a.CL,a.GRÈS,28)
 elif kind=='vase2':
  a.shell_vase(m,.138,.26+.014*t,c,a.GRÈS,0)
  m.courbe([(cos(j*pi/8)*.080,.23+.006*sin(j*pi/4),sin(j*pi/8)*.080)for j in range(17)],.008,a.CL,a.ÉTOFFE,6)
 elif kind=='skillet':
  turned(m,[(0,.10),(.02,.13),(.045,.152),(.07,.145),(.07,.135),(.048,.125),(.02,.101)],c,a.FER);m.poutre((.13,.052,0),(.23,.075,0),.035,a.DK)
 elif kind=='metaljug':
  a.shell_vase(m,.12,.25+.012*t,c,a.LAITON,1);m.courbe([(.05,.24,0),(.12,.247,0),(.18,.28,0)],.020,c,a.LAITON,8)
 elif kind=='tinbox':
  turned(m,[(0,.12),(.02,.13),(.19,.13),(.19,.12),(.02,.11)],c,a.LAITON);m.fut((0,.19,0),(0,.21,0),.135,.13,a.CL,a.LAITON,24)
  for x in (-.05,.05):box(m,x,.208,0,.02,.018,.15,a.DK,a.FER,.005)
 elif kind=='flute':
  m.fut((-.19,.021,0),(.19,.021,0),.021,.020,c,a.BOIS,20)
  for j in range(6):m.fut((-.11+j*.044,.039,0),(-.11+j*.044,.041,0),.008,.008,a.DK,a.BOIS,10)
 elif kind=='drum':
  ring(m,0,.14,.12,.085,c,a.BOIS);m.fut((0,.081,0),(0,.091,0),.14,.136,a.CL,a.ÉTOFFE,28)
  for j in range(6):
   x,z=cos(j*pi/3)*.14,sin(j*pi/3)*.14;m.fut((x,.03,z),(x,.055,z),.023,.022,a.MAT,a.LAITON,14)
 elif kind=='seedbox':
  box(m,0,0,0,.34,.046,.26,c,a.BOIS);box(m,0,.044,0,.30,.043,.22,a.DK,a.GRÈS)
  for xx in (-.10,0,.10):
   for zz in (-.06,.06):m.poutre((xx,.086,zz),(xx,.19+(.01*t),zz),.007,a.ACC);m.boule((xx+.014,.16,zz),(.033,.014,.017),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='watering':
  a.shell_vase(m,.105,.19,c,a.LAITON,1);m.courbe([(.095,.09,0),(.16,.119,0),(.22,.18,0)],.023,c,a.LAITON,8);m.boule((.22,.18,0),(.038,.029,.035),a.CL,a.LAITON,14,8)
 elif kind=='canteen':
  m.boule((0,.11,0),(.13,.11,.08),c,a.ÉTOFFE,22,12);m.fut((0,.20,0),(0,.245,0),.035,.030,a.DK,a.BOIS,14)
  m.courbe([(-.11,.12,0),(-.17,.23,0),(0,.28,0),(.17,.23,0),(.11,.12,0)],.009,a.CL,a.ÉTOFFE,8)
 elif kind=='carebox':
  box(m,0,0,0,.31,.16,.22,a.DK);box(m,0,.159,0,.32,.045,.23,c,a.BOIS,.016);box(m,0,.203,0,.12,.01,.025,a.CL,a.BOIS);box(m,0,.203,0,.025,.01,.12,a.CL,a.BOIS)
 elif kind=='mosaic':
  box(m,0,0,0,.32,.028,.27,a.DK,a.GRÈS)
  for j in range(5):
   for k in range(4):box(m,-.116+j*.058,.028,-.088+k*.059,.054,.014,.055,(a.ACC,a.MAT,a.CL)[(j+k+i)%3],a.GRÈS,.006)
 elif kind=='marker':
  box(m,0,0,0,.24,.25,.115,c,a.GRÈS,.029)
  m.courbe([(-.062,.055,.058),(0,.18,.058),(.062,.055,.058)],.005,a.CL,a.GRÈS,6)
 elif kind=='sewbox':
  box(m,0,0,0,.32,.10,.26,a.DK)
  for x in (-.14,.14):box(m,x,.097,0,.025,.07,.26,c)
  for z in (-.117,.117):box(m,0,.097,z,.28,.07,.025,c)
  for j in range(3):m.fut((-.085+j*.085,.10,0),(-.085+j*.085,.17,0),.031,.031,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,14)
 elif kind=='laundry':
  turned(m,[(0,.105),(.03,.12),(.20,.145),(.21,.141),(.21,.131),(.19,.13),(.04,.10)],c,a.BOIS)
  for y in (.05,.10,.16):ring(m,y,.124+y*.1,.12+y*.1,.012,a.CL,a.BOIS)
  box(m,0,.145,0,.21,.08,.20,a.CL,a.ÉTOFFE,.025)
 elif kind=='dice':
  for j in range(3):m.taille_douce(((j-1)*.09,.043,0),(.085,.085,.085),c,a.BOIS,coupe=.013)
  for j in range(3):m.fut(((j-1)*.09,.085,0),((j-1)*.09,.087,0),.012,.011,a.DK,a.BOIS,12)
 elif kind=='pawn':
  for j in range(3):
   with m.repere((j-1)*.10,0,0):turned(m,[(0,.045),(.015,.048),(.036,.024),(.087,.018),(.104,.04),(.13,.028),(.145,.012)],c,a.BOIS,18)
 elif kind=='garland':
  for j in range(4):
   x=(j-1.5)*.064;m.taille_douce((x,.044,0),(.05,.085,.115),(a.ACC,a.MAT,a.CL)[j%3],a.ÉTOFFE,coupe=.01)
  m.courbe([(-.13,.086,0),(0,.089,-.018),(.13,.086,0)],.005,a.DK,a.ÉTOFFE,6)
 elif kind=='dried':
  a.shell_vase(m,.082,.14,c,a.GRÈS,0)
  for j in range(5):
   x=(j-2)*.027;m.poutre((0,.09,0),(x,.31+.025*(j%2),0),.008,a.DK);m.boule((x,.31+.025*(j%2),0),(.024,.035,.022),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='scrub':
  box(m,0,.075,0,.27,.038,.12,c,a.BOIS,.015)
  for x in range(7):
   for z in range(3):m.fut(((x-3)*.034,0,(z-1)*.035),((x-3)*.034,.079,(z-1)*.035),.009,.012,a.CL,a.ÉTOFFE,8)
  m.courbe([(-.10,.112,0),(0,.157,0),(.10,.112,0)],.02,a.DK,a.BOIS,8)
 else:return b.item(m,kind,i,mode)

def hero(m):
 fam,var=a.ROLE[1].split(':')[1:];v=int(var);k=a.ART_SEED;prod=a.ROLE[2];h=.91
 # Common functional work surface; family-specific equipment is authored explicitly.
 if fam=='instrument' and v==1:
  for x in(-.57,.57):box(m,x,0,0,.12,.13,.69,a.DK);m.poutre((x,.12,0),(x,1.08,0),.095,a.DK)
  m.poutre((-.57,1.05,0),(.57,1.05,0),.10,a.CL)
  with m.repere(0,1.05,0):product(m,prod,2,k)
  box(m,.80,0,0,.34,.46,.39,a.DK)
  return
 a.table_support(m,1.72+.08*(k%3),.85+.055*(k%2),h,k)
 if fam=='spice':
  for j in range(4):
   with m.repere(-.65+j*.25,h,-.14):product(m,prod,j,k)
  box(m,-.30,h,.22,.59,.045,.21,a.DK);m.poutre((-.48,h+.05,.22),(-.06,h+.05,.22),.04,a.CL)
 elif fam=='book':
  box(m,-.34,h,0,.62,.053,.52,a.DK)
  for j in range(5):box(m,-.34,h+.054+j*.012,0,.52,.011,.41,a.CL,a.ÉTOFFE,.002)
  if v:box(m,-.34,h+.114,.18,.48,.02,.04,a.MAT)
  else:
   for j in range(3):box(m,-.57+j*.22,h+.12,0,.1,.02,.32,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,.005)
 elif fam=='bread':
  box(m,-.35,h,0,.65,.044,.51,a.DK)
  for j in range(3):
   with m.repere(-.35,h+.045,-.16+j*.16):product(m,prod,j,k)
 elif fam=='fruit':
  box(m,-.38,h,0,.59,.053,.49,a.DK)
  for x in(-.60,-.15):box(m,x,h+.052,0,.033,.13,.49,a.CL)
  for j in range(3):
   with m.repere(-.38,h+.053,-.15+j*.15):a.shell_vase(m,.055,.105,a.ACC,a.GRÈS,j)
 elif fam=='clock':
  box(m,-.36,h,0,.57,.055,.47,a.DK)
  with m.repere(-.36,h+.055,0):product(m,prod,3,k)
  for j in range(4):
   with m.repere(-.58+j*.15,h+.055,.20):ring(m,0,.057,.044,.012,a.CL,a.LAITON,16)
 elif fam=='cloth':
  for x in (-.58,.58):m.poutre((x,h,-.27),(x,1.77,-.27),.075,a.DK)
  m.poutre((-.58,1.77,-.27),(.58,1.77,-.27),.08,a.CL)
  box(m,0,1.13,-.27,.64,.59,.026,a.MAT,a.ÉTOFFE,.009)
  for j in range(5):box(m,-.22+j*.11,1.17,-.247,.05,.27,.009,a.ACC,a.ÉTOFFE,.003)
 elif fam=='pottery':
  m.fut((-.36,h,0),(-.36,h+.14,0),.30,.30,a.DK,a.BOIS,24)
  with m.repere(-.36,h+.14,0):product(m,prod,4,k)
  if v==1:
   for x in(-.64,-.10):m.poutre((x,h,-.27),(x,1.52,-.27),.06,a.DK)
   m.poutre((-.64,1.52,-.27),(-.10,1.52,-.27),.06,a.CL)
 elif fam=='metal':
  box(m,-.39,h,0,.39,.11,.37,a.DK);box(m,-.39,h+.11,0,.49,.075,.29,a.MAT,a.FER,.022)
  with m.repere(-.39,h+.185,0):product(m,prod,1,k)
  m.poutre((-.55,h+.024,.29),(-.12,h+.08,.25),.037,a.CL)
 elif fam=='instrument':
  box(m,-.38,h,0,.59,.055,.44,a.DK)
  for j in range(3):
   with m.repere(-.38,h+.055,-.13+j*.13):product(m,prod,j,k)
 elif fam=='garden':
  box(m,-.37,h,0,.63,.039,.49,a.DK)
  with m.repere(-.37,h+.039,0):product(m,prod,4,k)
  if v: m.courbe([(-.61,h+.04,.16),(-.41,h+.15,.16),(-.13,h+.04,.16)],.016,a.CL,a.FER,7)
 elif fam=='travel':
  box(m,-.36,h,0,.58,.055,.49,a.DK)
  with m.repere(-.36,h+.055,0):product(m,prod,3,k)
  if v==0:m.courbe([(-.65,h+.055,-.12),(-.35,h+.078,-.15),(-.12,h+.055,-.12)],.009,a.CL,a.ÉTOFFE,6)
  else:
   for j in range(3):
    with m.repere(-.59+j*.16,h+.055,.20):a.shell_vase(m,.043,.09,a.CL,a.GRÈS,j)
 elif fam=='stone':
  box(m,-.35,h,0,.59,.055,.46,a.DK)
  with m.repere(-.35,h+.055,0):product(m,prod,4,k)
  m.poutre((-.57,h+.064,.24),(-.17,h+.085,.18),.022,a.CL)
 elif fam=='domestic':
  box(m,-.36,h,0,.60,.045,.48,a.DK)
  with m.repere(-.37,h+.045,0):product(m,prod,4,k)
  for j in range(3):box(m,-.55+j*.19,h+.045,.18,.14,.035,.09,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,.01)
 elif fam=='games':
  box(m,-.38,h,0,.54,.035,.49,a.DK)
  for j in range(4):
   for q in range(4):box(m,-.57+j*.126,h+.034,-.18+q*.12,.122,.009,.116,(a.CL,a.ACC)[(j+q)%2],a.BOIS,.002)
  with m.repere(-.38,h+.044,0):product(m,prod,2,k)
 elif fam=='decor':
  for x in(-.59,.59):m.poutre((x,h,-.28),(x,1.76,-.28),.073,a.DK)
  m.poutre((-.59,1.76,-.28),(.59,1.76,-.28),.075,a.CL)
  if v==0:
   m.courbe([(-.57,1.74,-.28),(0,1.52,-.28),(.57,1.74,-.28)],.008,a.DK,a.ÉTOFFE,7)
   for j in range(7):box(m,-.48+j*.16,1.40+.045*abs(j-3),-.28,.095,.16,.023,(a.ACC,a.MAT,a.CL)[j%3],a.ÉTOFFE,.007)
  else:
   for j in range(4):m.poutre((-.45+j*.30,1.74,-.28),(-.45+j*.30,1.39,-.28),.012,a.DK);m.boule((-.45+j*.30,1.37,-.28),(.058,.08,.044),a.MAT,a.ÉTOFFE,12,8)
 elif fam=='home':
  box(m,-.36,h,0,.58,.06,.47,a.DK)
  with m.repere(-.36,h+.06,0):product(m,prod,3,k)
  m.poutre((-.58,h+.07,.20),(-.12,h+.17,.20),.034,a.CL)
 else:raise ValueError(fam)
 with m.repere(.42,h,0):product(m,prod,3,k)

def _scoped(fn,*args):
 prev=(a.CATALOGUE,a.ouvrage,a.heroes);a.CATALOGUE=CATALOGUE;a.ouvrage=product;a.heroes=hero
 try:return fn(*args)
 finally:a.CATALOGUE,a.ouvrage,a.heroes=prev

def construire_candidat(row,role_index,seed):return _scoped(a.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(a.run,row,role_index,seed)
