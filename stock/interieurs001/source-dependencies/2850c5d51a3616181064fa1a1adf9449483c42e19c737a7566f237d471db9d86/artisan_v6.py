"""Catalogue 6 : ateliers spécialisés et mobiliers de travail à profils variés.
Réemploie le placement exact, pas les modèles d'une autre maison. Inventions non canoniques.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
# family, name, product, palette, display. Four Rue Drap, two Cadran, one Fruit.
PROFILES=(
 ('cloth','Couvertures à galons des haltes','blanket',('4b3b51','c8af9e','867b9d','ac8ba0','e1d7e2','b1a3b2'),'rack'),
 ('cloth','Écharpes de laine des campagnes','scarf',('5e4d44','ccb99f','92937a','bd9d90','e5ded2','b1a69b'),'counter'),
 ('cloth','Tentures des chambres hautes','hanging',('51413d','c4ad93','a0846b','b38876','e3d6c6','ad9e8d'),'shelf'),
 ('cloth','Draps à ourlets cousus','sheet',('4e5149','c3c0ae','829b93','b0b8ae','e0e5de','a3ada4'),'rack'),
 ('clock','Cadrans de pierre des jardins','stoneclock',('545a4d','bec5a8','8e9982','b1b8a0','e0e3d6','a4a98b'),'shelf'),
 ('clock','Horlogettes de chevet','clockstand',('50403c','b9a082','7b8985','b29b77','dcd4c9','a69c8d'),'counter'),
 ('fruit','Fruits en brochettes séchées','fruitstick',('644936','ccaa7f','a08b61','c9a264','e8d9bf','b39f87'),'counter'),
 ('ceramic','Petits pots d’eau bénis de cérémonie fictive','ritualcup',('624d3d','c4ba9e','859b91','b6a58d','e0ded1','a49f91'),'shelf'),
 ('ceramic','Mugs émaillés à soucoupes','mugset',('564b3d','c2b49b','7e9388','b1a38b','dfdfd1','a6a396'),'rack'),
 ('metal','Gonds décoratifs et arceaux domestiques','hinge',('434842','b8af98','818f84','b8a17e','d9ded3','9fa296'),'shelf'),
 ('metal','Porte-clefs et anneaux de trousseau','keyring',('4b4139','c0a789','819087','b7a37a','dfdacf','a59f91'),'counter'),
 ('garden','Vases pour boutures d’eau','budvase',('536044','c0bf9c','779771','b1a787','dce5d2','a4a88f'),'rack'),
 ('garden','Petits outils pour rempoter','trowel',('5b5944','c5b88f','829b76','a9a078','dce0cf','a6a68c'),'shelf'),
 ('fishing','Flotteurs de pêche en bois','float',('4e4540','c2b18c','7e8d8c','b59d75','dedacf','a59f90'),'counter'),
 ('fishing','Rouleaux de fils de pêche','fishspool',('4a514f','b8bab0','7b9394','a5b2ab','dbe3df','9ea8a6'),'rack'),
 ('wood','Supports de livre en bois ajouré','bookstand',('694a34','c5a77e','818c70','b59769','e2d9c6','ae9d87'),'shelf'),
 ('wood','Étuis à cuillères pour le voyage','spooncase',('594537','c4a982','7a8a74','b29c71','dfd9c6','aa9f88'),'counter'),
 ('food','Pots de miel des ruchers','honeyjar',('665138','c9b181','8d8c65','cfa35d','e5dec7','b09e85'),'shelf'),
 ('food','Bouillies de voyage en bols','porridge',('62533c','c9b48c','879674','bca97f','e2ddcc','aa9f8c'),'counter'),
 ('paper','Écritoires et blocs d’encre','writingpad',('4e4340','bfb19a','828c84','a9957b','dedbd0','a69f94'),'rack'),
 ('paper','Pochettes de correspondance','lettercase',('55423e','c5aa91','9e887f','ad957c','e1d7c8','ad9f8d'),'shelf'),
 ('leather','Étuis de lunette en cuir','spectaclecase',('493d38','be9f80','7a857a','ac8d65','d9d3c5','a09886'),'counter'),
 ('leather','Boîtes à boucles de ceinture','beltbox',('524132','bba47c','7c8d72','af9768','ddd6c3','a59a85'),'shelf'),
 ('home','Patères et crochets de salle','wallpeg',('59483c','c1aa89','828d83','b29a76','dfd9ca','aa9f8f'),'rack'),
 ('home','Boîtes à savon empilables','soapbox',('5b5148','c5b9ab','909f96','b2b3a5','e5e5dc','abaea3'),'counter'),
 ('decor','Petits bougeoirs à motifs floraux','flowercandle',('634c3b','cbb291','9d927d','c5a879','e5dccd','ad9e8c'),'shelf'),
 ('decor','Miroirs de poche décoratifs','mirrorcase',('514444','c0ad9b','8e8d99','b3a49b','e3dce0','aca6ab'),'rack'),
 ('games','Boîtes à puzzles de formes','shapebox',('574637','c1aa83','809478','b39c6e','dfd9c6','aa9f88'),'counter'),
 ('games','Cartes de jeu illustrées abstraites','carddeck',('574347','c3b0a1','90889e','b39c9f','e1d9e1','b0a4b0'),'shelf'),
 ('fiber','Cordons de laine nattée','wovenrope',('604e3e','c6b294','8a9379','bba78b','e0ddcf','a9a18f'),'rack'),
)
CATALOGUE=tuple((name,f'v6:{fam}:{idx}',product,pal) for idx,(fam,name,product,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='blanket':
  box(m,0,0,0,.33,.079,.29,cc,a.ÉTOFFE,.025)
  for x in(-.11,.11):box(m,x,.078,0,.026,.004,.26,a.CL,a.ÉTOFFE,.001)
  for j in range(7):m.poutre((-.12+j*.04,.076,.124),(-.12+j*.04,.048,.155),.005,a.CL)
 elif kind=='scarf':
  pts=[(-.15,.020,-.10),(-.09,.046,.09),(0,.045,-.06),(.08,.046,.09),(.15,.021,-.08)];m.courbe(pts,.030,cc,a.ÉTOFFE,8)
  for x in(-.15,.15):m.poutre((x,.025,-.09),(x,.016,-.15),.011,a.CL)
 elif kind=='hanging':
  for j in range(5):box(m,0,j*.023,0,.29+.006*j,.023,.28,cc,a.ÉTOFFE,.008)
  for x in(-.07,.07):box(m,x,.115,0,.025,.005,.27,a.CL,a.ÉTOFFE,.002)
 elif kind=='sheet':
  for j in range(4):box(m,j*.005,j*.022,0,.34,.022,.28,a.CL,a.ÉTOFFE,.007)
  for j in range(10):m.poutre((-.14+j*.031,.089,.115),(-.14+j*.031,.089,.133),.003,cc)
 elif kind=='stoneclock':
  m.fut((0,0,0),(0,.05,0),.15,.15,cc,a.GRÈS,24)
  m.taille_douce((0,.086,0),(.04,.073,.16),a.CL,a.GRÈS,coupe=.012)
  for j in range(10):ang=j*2*pi/10;m.poutre((cos(ang)*.11,.051,sin(ang)*.11),(cos(ang)*.137,.051,sin(ang)*.137),.005,a.DK)
 elif kind=='clockstand':
  box(m,0,0,0,.20,.045,.15,a.DK);m.fut((0,.14,-.045),(0,.14,.045),.112,.112,cc,a.BOIS,28)
  m.fut((0,.14,.044),(0,.14,.053),.092,.092,a.CL,a.GRÈS,24)
  m.poutre((0,.14,.055),(.045,.182,.055),.008,a.DK);m.poutre((0,.14,.056),(-.066,.118,.056),.007,a.DK)
 elif kind=='fruitstick':
  box(m,0,0,0,.32,.034,.22,a.DK)
  for z in(-.065,.065):
   m.poutre((-.13,.037,z),(.14,.037,z),.008,a.CL)
   for j in range(4):m.boule((-.10+j*.062,.059,z),(.027,.025,.025),(a.ACC,a.MAT,a.CL)[j%3],a.GRÈS,14,8)
 elif kind=='ritualcup':
  turned(m,[(0,.06),(.025,.065),(.050,.027),(.10,.027),(.13,.11),(.16,.12),(.16,.105),(.115,.09),(.08,.03)],cc,a.GRÈS)
  ring(m,.157,.121,.109,.008,a.CL,a.GRÈS)
 elif kind=='mugset':
  turned(m,[(0,.09),(.015,.13),(.035,.14),(.04,.13),(.025,.105)],a.CL,a.GRÈS)
  with m.repere(0,.026,0):a.shell_vase(m,.081,.15,cc,a.ÉMAIL,1)
 elif kind=='hinge':
  for x in(-.08,.08):box(m,x,0,0,.14,.024,.18,cc,a.LAITON,.007)
  m.fut((0,.023,-.09),(0,.023,.09),.017,.017,a.DK,a.FER,14)
  for x in(-.11,.11):m.fut((x,.024,0),(x,.030,0),.015,.014,a.CL,a.LAITON,12)
 elif kind=='keyring':
  ring(m,0,.095,.075,.016,cc,a.LAITON)
  for ang in(-.5,.4):
   with m.repere(.09*cos(ang),.015,.09*sin(ang),ang):ring(m,0,.035,.02,.012,a.CL,a.LAITON,16);box(m,0,.006,.064,.014,.013,.082,a.CL,a.LAITON,.003)
 elif kind=='budvase':
  a.shell_vase(m,.073,.24,cc,a.GRÈS,1);m.poutre((0,.12,0),(0,.34,0),.008,a.ACC)
  for j in range(3):ang=j*2*pi/3;m.boule((cos(ang)*.028,.29+j*.025,sin(ang)*.028),(.033,.014,.02),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='trowel':
  m.taille_douce((0,.025,-.08),(.092,.04,.14),cc,a.FER,coupe=.016);m.poutre((0,.025,-.015),(0,.04,.14),.029,a.CL)
 elif kind=='float':
  m.boule((0,.061,0),(.041,.061,.041),cc,a.BOIS,20,12);m.fut((0,.116,0),(0,.18,0),.007,.005,a.CL,a.BOIS,12)
  ring(m,.075,.039,.034,.012,a.CL,a.ÉTOFFE,20)
 elif kind=='fishspool':
  m.fut((0,0,0),(0,.03,0),.085,.085,a.DK,a.BOIS,20);m.fut((0,.03,0),(0,.12,0),.060,.060,cc,a.ÉTOFFE,24);m.fut((0,.118,0),(0,.15,0),.085,.085,a.CL,a.BOIS,20)
 elif kind=='bookstand':
  box(m,0,0,0,.27,.04,.22,a.DK)
  for x in(-.10,.10):m.poutre((x,.039,-.085),(x,.20,.07),.038,cc)
  m.poutre((-.10,.20,.07),(.10,.20,.07),.034,a.CL)
 elif kind=='spooncase':
  box(m,0,0,0,.31,.05,.17,cc,a.BOIS,.014)
  for z in(-.073,.073):box(m,0,.049,z,.31,.07,.022,a.CL)
  with m.repere(0,.049,0,pi/2):b.item(m,'spoon',i,mode)
 elif kind=='honeyjar':
  a.shell_vase(m,.105,.18,cc,a.GRÈS,0);m.fut((0,.18,0),(0,.206,0),.071,.071,a.CL,a.BOIS,20)
  for j in range(3):box(m,-.047+j*.047,.09,.102,.016,.06,.008,a.CL,a.ÉTOFFE,.002)
 elif kind=='porridge':
  turned(m,[(0,.08),(.018,.11),(.07,.135),(.085,.13),(.085,.117),(.065,.11),(.021,.071)],a.CL,a.GRÈS)
  m.boule((0,.055,0),(.10,.025,.10),cc,a.GRÈS,20,10);m.poutre((.04,.076,0),(.17,.089,0),.019,a.DK)
 elif kind=='writingpad':
  box(m,0,0,0,.33,.025,.26,a.DK);box(m,0,.024,0,.29,.020,.22,a.CL,a.ÉTOFFE,.004)
  for j in range(6):box(m,-.03,.044,-.085+j*.033,.19,.002,.003,a.DK,a.ÉTOFFE,.001)
  m.poutre((.12,.044,-.09),(.13,.05,.08),.006,cc)
 elif kind=='lettercase':
  box(m,0,0,0,.28,.10,.22,cc,a.BOIS,.022);box(m,0,.098,0,.28,.034,.22,a.CL,a.ÉTOFFE,.010)
  m.courbe([(-.10,.131,.075),(0,.132,-.04),(.10,.131,.075)],.003,a.DK,a.ÉTOFFE,5)
 elif kind=='spectaclecase':
  box(m,0,0,0,.24,.085,.12,cc,a.ÉTOFFE,.029);box(m,0,.083,0,.24,.022,.12,a.DK,a.ÉTOFFE,.010);box(m,0,.103,0,.065,.012,.08,a.CL,a.LAITON,.005)
 elif kind=='beltbox':
  box(m,0,0,0,.30,.043,.23,a.DK)
  for x in(-.14,.14):box(m,x,.042,0,.025,.074,.23,cc)
  for z in(-.103,.103):box(m,0,.042,z,.27,.074,.022,cc)
  with m.repere(0,.043,0):b.item(m,'buckle',i,mode)
 elif kind=='wallpeg':
  box(m,0,0,0,.31,.036,.096,cc,a.BOIS,.012)
  for x in(-.10,0,.10):m.courbe([(x,.034,0),(x,.078,0),(x,.115,.038)],.016,a.CL,a.BOIS,7)
 elif kind=='soapbox':
  box(m,0,0,0,.24,.09,.18,cc,a.BOIS,.018);box(m,0,.088,0,.25,.033,.19,a.CL,a.BOIS,.012);box(m,0,.12,0,.10,.01,.025,a.DK,a.BOIS,.003)
 elif kind=='flowercandle':
  ring(m,0,.122,.043,.025,cc,a.GRÈS)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.09,.028,sin(ang)*.09),(.041,.017,.029),cc,a.GRÈS,14,8)
  m.fut((0,0,0),(0,.12,0),.039,.036,a.CL,a.ÉTOFFE,18)
 elif kind=='mirrorcase':
  box(m,0,0,0,.23,.043,.19,a.DK,a.BOIS,.022);m.fut((0,.042,0),(0,.057,0),.082,.082,cc,a.LAITON,24);ring(m,.055,.086,.073,.006,a.CL,a.LAITON)
 elif kind=='shapebox':
  box(m,0,0,0,.30,.05,.25,a.DK)
  for x in(-.10,.10):box(m,x,.049,0,.075,.072,.10,cc,a.BOIS,.015)
  m.fut((0,.05,0),(0,.13,0),.042,.042,a.CL,a.BOIS,18)
 elif kind=='carddeck':
  for j in range(5):box(m,j*.005,j*.007,0,.18,.007,.28,a.CL,a.ÉTOFFE,.003)
  ring(m,.035,.048,.031,.004,cc,a.GRÈS,18)
 elif kind=='wovenrope':
  for j in range(3):m.courbe([(-.16+u*.32/12,.029+.008*sin(u*pi/4+j*2*pi/3),.014*cos(u*pi/4+j*2*pi/3))for u in range(13)],.016,cc,a.ÉTOFFE,8)
 else:return e.item(m,kind,i,mode)

def display(m):
 idx=int(a.ROLE[1].split(':')[2]);typ=PROFILES[idx][4];prod=a.ROLE[2];k=a.ART_SEED;w=1.65+.08*(k%3);p=.72+.04*(k%2)
 if typ=='counter':
  a.table_support(m,w,p,.88,k)
  box(m,0,.88,-p*.37,w,.095,.11,a.DK)
  for j in range(4):
   with m.repere((j-1.5)*w*.23,.88,0):item(m,prod,j,k)
 elif typ=='shelf':
  for x in(-w*.45,w*.45):box(m,x,0,0,.13,1.58,p*.80,a.DK)
  for y in(.19,.83,1.48):box(m,0,y,0,w,.085,p,a.CL)
  for j in range(3):
   for y in(.275,.915):
    with m.repere((j-1)*w*.28,y,0):item(m,prod,j+int(y*4),k)
 else:
  for x in(-w*.44,w*.44):box(m,x,0,0,.12,.12,p*.75,a.DK);m.poutre((x,.11,0),(x,1.63,-p*.13),.08,a.DK)
  for y in(.22,.96):box(m,0,y,-p*.06,w,.085,p*.64,a.CL)
  m.poutre((-w*.44,1.60,-p*.13),(w*.44,1.60,-p*.13),.085,a.CL)
  for j in range(3):
   with m.repere((j-1)*w*.28,.305,-p*.06):item(m,prod,j,k)
   with m.repere((j-1)*w*.28,1.045,-p*.06):item(m,prod,j+3,k)

def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];h=.92;v=idx%3
 a.table_support(m,1.72+.075*(k%4),.84+.04*(k%2),h,k)
 if fam=='cloth' or fam=='fiber':
  for x in(-.62,.02):m.poutre((x,h,-.27),(x,1.70,-.27),.075,a.DK)
  m.poutre((-.62,1.70,-.27),(.02,1.70,-.27),.075,a.CL)
  for j in range(10):box(m,-.55+j*.061,1.13,-.27,.058,.51,.027,(a.ACC,a.MAT,a.CL)[(j+v)%3],a.ÉTOFFE,.005)
 elif fam=='clock':
  box(m,-.37,h,0,.57,.047,.49,a.DK)
  with m.repere(-.37,h+.047,0):item(m,prod,4,k)
  for j in range(3):
   with m.repere(-.58+j*.21,h+.047,.20):ring(m,0,.055,.043,.013,a.CL,a.LAITON,18)
 elif fam in ('fruit','food'):
  box(m,-.37,h,0,.61,.038,.52,a.DK)
  for j in range(3):
   with m.repere(-.37,h+.038,-.16+j*.16):item(m,prod,j,k)
 elif fam=='ceramic':
  m.fut((-.37,h,0),(-.37,h+.12,0),.28,.28,a.DK,a.BOIS,24)
  with m.repere(-.37,h+.12,0):item(m,prod,4,k)
 elif fam=='metal':
  box(m,-.37,h,0,.44,.14,.36,a.DK);box(m,-.37,h+.14,0,.51,.08,.28,a.MAT,a.FER,.022)
  with m.repere(-.37,h+.22,0):item(m,prod,4,k)
  m.poutre((-.59,h+.025,.25),(-.13,h+.09,.22),.038,a.CL)
 elif fam in ('garden','fishing','wood','paper','leather','home','decor','games'):
  box(m,-.37,h,0,.60,.044,.48,a.DK)
  with m.repere(-.37,h+.044,0):item(m,prod,4,k)
  if fam=='garden':
   for j in range(3):
    with m.repere(-.59+j*.19,h+.044,.18):a.shell_vase(m,.039,.088,a.MAT,a.GRÈS,j)
  elif fam=='fishing':
   for j in range(3):
    x=-.59+j*.19;m.poutre((x,h+.044,.17),(x,h+.18,.17),.025,a.CL)
  elif fam=='decor':
   for x in(-.59,-.13):m.poutre((x,h+.044,-.19),(x,1.66,-.19),.062,a.DK)
   m.poutre((-.59,1.66,-.19),(-.13,1.66,-.19),.062,a.CL)
  elif fam in ('wood','paper'):m.poutre((-.60,h+.047,.20),(-.15,h+.075,.20),.034,a.CL)
  elif fam=='games':
   for j in range(3):box(m,-.54+j*.17,h+.045,.18,.095,.035,.087,a.CL)
  else:box(m,-.37,h+.044,.18,.35,.035,.087,a.CL)
 else:raise ValueError(fam)
 with m.repere(.43,h,0):item(m,prod,3,k)

def _scoped(fn,*args):
 keys=('CATALOGUE','ouvrage','heroes','stock','repas_prive','coffre_prive');prev=tuple(getattr(a,k)for k in keys)
 for k,v in zip(keys,(CATALOGUE,item,hero,display,e.meal,e.chest)):setattr(a,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(a,k,v)

def construire_candidat(row,role_index,seed):return _scoped(a.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(a.run,row,role_index,seed)
