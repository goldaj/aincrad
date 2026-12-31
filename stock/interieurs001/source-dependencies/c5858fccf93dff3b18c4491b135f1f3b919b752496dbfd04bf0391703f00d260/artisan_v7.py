"""Catalogue 7 : objets métiers générés par profils composables et nouvelles stations d'étal.
Les silhouettes et assemblages diffèrent explicitement; le générateur métrique est réutilisable.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
import artisan_v6 as f
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
# family, role, product, palette, display. No addresses.
PROFILES=(
 ('cloth','Foulards noués des pèlerins','knottedcloth',('574351','c5b0a0','9b829a','b29b9c','e3d8e1','b1a3b0'),'bench'),
 ('cloth','Linge de bain des voyageurs','bathcloth',('4b514a','c8c0af','829e93','b4bdb5','e4e6df','aab0a6'),'cabinet'),
 ('cloth','Pochettes brodées pour souvenirs','embroideredcase',('5e4345','c8ac96','9f7e91','ba9690','e5d7d6','b29e9f'),'steps'),
 ('cloth','Housses de coussins à rayures','stripedcover',('514651','cbb7a4','8d859e','b09da9','e5dce5','b5a8b5'),'bench'),
 ('clock','Cadrans orientables de voyage','angleddial',('4c5347','bfc0a4','7c8e7c','b6a77a','dce1d4','a2a48f'),'cabinet'),
 ('clock','Horloges à cadre polygonal','octclock',('413e3b','bca381','7f8277','b39b74','d9d4c9','a0998b'),'steps'),
 ('fruit','Petites boîtes de fruits séchés','fruitbox',('665036','c9b081','9b8a66','c19b66','e5ddc5','b1a087'),'cabinet'),
 ('fruit','Poires et pommes sur plateaux','fruitpair',('62533b','c8ac81','92976c','c5a36d','e3ddc7','ac9f86'),'bench'),
 ('spice','Feuilles de laurier des cuisines','laurel',('526043','bfbf96','769578','b4af78','dce3cf','a3a88d'),'steps'),
 ('book','Cartons colorés pour couvertures','coverset',('4f4040','c5ad94','8f858d','b58d81','ddd8d1','a99fa0'),'cabinet'),
 ('bread','Galettes aux graines grillées','graincake',('6e4f37','d7b88b','8e8f65','cfa169','e7dcc6','b4a38b'),'bench'),
 ('pottery','Bols à poignées de soupe','soupbowl',('624a3c','c6b59e','80968b','b4a68e','e0ded1','a8a398'),'steps'),
 ('metal','Porte-couvercles de cuisine','lidstand',('45433b','b5a589','7c8d82','b5a17d','d9dbd1','a09e91'),'cabinet'),
 ('garden','Coupes de pousses d’herbes','sproutcup',('536647','c0c39b','78a076','acb481','dbe5d2','a1a88e'),'bench'),
 ('garden','Boîtes à boutures de table','cutcase',('586248','c7be9a','819a78','b1ae83','dce4d1','a3a88f'),'steps'),
 ('wood','Tampons décoratifs en bois','woodstamp',('594537','c3a97b','828a70','b49b69','ddd8c5','a99c87'),'cabinet'),
 ('wood','Grenouillères et crochets de coffres','latchwood',('514135','baa17c','7a8a73','ad9468','d9d4c4','a29a86'),'steps'),
 ('travel','Boîtes de onguents de voyage','salvebox',('544447','bca99b','87949a','acaaa1','dedcd6','a6a8a3'),'cabinet'),
 ('travel','Trousses à cordons des marcheurs','drawbag',('4e4037','bba485','778b77','ad946d','dbd6c7','a39c89'),'bench'),
 ('fiber','Fuseaux de laine tressée','spindletwist',('5a4955','c8b3a5','9988a0','b3a0aa','e3d9e3','b4a6b0'),'steps'),
 ('fiber','Bobines de trois couleurs','tricolorspool',('544b43','c4b197','84958a','b5a789','e0dfd1','a8a38e'),'cabinet'),
 ('home','Rangements de chaussons du foyer','slipperpair',('59443b','c6ac93','8b9380','b59d89','e3dbcf','ae9f93'),'bench'),
 ('home','Boîtes à petits bijoux personnels','trinketbox',('5c434d','c4aa9d','9b8498','b19aa7','e2d7e0','aea0ac'),'cabinet'),
 ('paper','Carnets à plans de jardin','gardenplan',('4e533f','c4bfa2','82977d','aea77a','dce1d1','a2a58e'),'steps'),
 ('paper','Feuillets pliés et rubans','ribbonpaper',('564646','c6b2a1','9e8a96','b3a0a4','e2d9dc','b0a3ab'),'bench'),
 ('decor','Petits motifs de façades en bois','housesign',('624936','c4aa81','818a74','b29568','e1d8c6','aa9d87'),'cabinet'),
 ('decor','Pots de fleurs miniatures de chevet','tinyflower',('5c4c3f','c6b098','829b7e','bda58c','e1decf','a79f90'),'steps'),
 ('games','Boîtes à trois formes emboîtées','nestgame',('554135','bea580','7e8d75','b09a6d','ded8c4','a79d88'),'bench'),
 ('games','Disques de jeu à motifs gravés','gametoken',('4f4140','bca68d','7e8d89','b29c7d','ded8cf','a99d90'),'cabinet'),
 ('food','Cuillères de dégustation des cuisines','tastespoon',('654a35','c8ad82','819071','b99a69','e2dac6','ad9e88'),'steps'),
 ('food','Plats de petits fromages','cheesetray',('65563d','d0c094','86996f','c4b37b','e4e1ca','aea58b'),'bench'),
 ('fishing','Leurres décoratifs sans hameçon','woodfish',('4b514e','b7b49b','7e9892','a5b1a5','dce3dc','a0a9a0'),'steps'),
 ('fishing','Casiers à flotteurs','floatcase',('4c4a3e','beb38f','819884','aeab7b','dce0cf','a3a58e'),'cabinet'),
 ('leather','Meubles de petites sangles cousues','sewnstrap',('4d3e35','c0a183','7c8b74','ae926a','ddd6c5','a69b87'),'bench'),
 ('leather','Couvre-carnets en cuir souple','leathercover',('574338','c0a785','7e8e77','b0926f','e0d7c6','a99b89'),'steps'),
 ('metal','Rondelles et fixations domestiques','washerkit',('47463e','b6ab8c','7e9285','b4a07c','d9ddd0','a29f91'),'cabinet'),
)
CATALOGUE=tuple((name,f'v7:{fam}:{idx}',product,pal) for idx,(fam,name,product,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='knottedcloth':
  box(m,0,0,0,.29,.047,.24,cc,a.ÉTOFFE,.021);m.courbe([(-.13,.052,-.08),(0,.105,0),(.13,.053,.08)],.019,a.CL,a.ÉTOFFE,8)
  m.boule((0,.091,0),(.035,.035,.035),cc,a.ÉTOFFE,16,10)
 elif kind=='bathcloth':
  box(m,0,0,0,.33,.083,.25,cc,a.ÉTOFFE,.024)
  for j in range(10):m.poutre((-.135+j*.03,.077,.10),(-.135+j*.03,.052,.143),.007,a.CL)
 elif kind=='embroideredcase':
  box(m,0,0,0,.24,.065,.25,cc,a.ÉTOFFE,.024)
  for j in range(6):m.poutre((-.085+j*.034,.065,-.076),(-.06+j*.034,.066,.076),.005,a.CL)
 elif kind=='stripedcover':
  box(m,0,0,0,.31,.069,.28,cc,a.ÉTOFFE,.022)
  for x in(-.09,0,.09):box(m,x,.068,0,.032,.005,.235,a.CL,a.ÉTOFFE,.001)
 elif kind=='angleddial':
  box(m,0,0,0,.25,.045,.18,cc,a.BOIS,.016)
  for x in(-.10,.10):m.poutre((x,.045,-.06),(x,.23,.06),.035,a.DK)
  m.fut((0,.14,.012),(0,.14,.03),.105,.105,a.CL,a.GRÈS,24)
  m.poutre((0,.14,.031),(.043,.185,.031),.008,a.DK)
 elif kind=='octclock':
  box(m,0,0,0,.20,.045,.15,a.DK);m.fut((0,.14,-.045),(0,.14,.045),.112,.112,cc,a.BOIS,8);m.fut((0,.14,.044),(0,.14,.052),.088,.088,a.CL,a.GRÈS,8)
  m.poutre((0,.14,.055),(.045,.182,.055),.007,a.DK);m.poutre((0,.14,.056),(-.067,.12,.056),.007,a.DK)
 elif kind=='fruitbox':
  box(m,0,0,0,.32,.045,.24,a.DK)
  for x in(-.145,.145):box(m,x,.044,0,.025,.075,.24,a.CL)
  for z in(-.107,.107):box(m,0,.044,z,.27,.075,.025,a.CL)
  for j in range(5):m.boule((-.10+j*.05,.073,.02*sin(j)),(.028,.028,.024),cc,a.GRÈS,12,8)
 elif kind=='fruitpair':
  box(m,0,0,0,.31,.04,.22,a.DK,a.BOIS,.024)
  for x in(-.078,.078):m.boule((x,.09,0),(.059,.05,.058),cc,a.FRUIT if hasattr(a,'FRUIT')else a.GRÈS,16,10);m.poutre((x,.137,0),(x,.16,0),.007,a.DK)
 elif kind=='laurel':
  for j in range(3):
   x=(j-1)*.075;m.poutre((x,0,-.17),(x,.038,.16),.007,a.DK)
   for k in range(5):m.boule((x+.017*((k%2)*2-1),.027,-.13+k*.06),(.034,.009,.025),cc,a.ÉTOFFE,12,8)
 elif kind=='coverset':
  for j in range(3):box(m,.009*j,j*.027,0,.31,.027,.29,(a.ACC,a.MAT,a.CL)[j],a.BOIS,.008)
  for j in range(4):box(m,-.1+j*.065,.080,0,.022,.005,.22,a.CL,a.ÉTOFFE,.002)
 elif kind=='graincake':
  m.fut((0,0,0),(0,.055,0),.145,.142,cc,a.GRÈS,24);rng=Random(i+mode*19)
  for j in range(12):m.boule((rng.uniform(-.086,.086),.055,rng.uniform(-.086,.086)),(.01,.004,.012),a.CL,a.GRÈS,8,6)
 elif kind=='soupbowl':
  turned(m,[(0,.085),(.022,.11),(.10,.145),(.12,.14),(.12,.127),(.092,.12),(.025,.075)],cc,a.GRÈS)
  for x in(-1,1):m.courbe([(x*.14,.10,0),(x*.18,.105,0),(x*.18,.057,0),(x*.13,.06,0)],.014,a.CL,a.GRÈS,8)
 elif kind=='lidstand':
  box(m,0,0,0,.28,.041,.19,a.DK)
  for j in range(3):x=-.09+j*.09;m.poutre((x,.040,-.07),(x,.16,.03),.021,cc)
  m.poutre((-.10,.15,.03),(.10,.15,.03),.028,a.CL)
 elif kind=='sproutcup':
  a.shell_vase(m,.095,.15,cc,a.GRÈS,0)
  for j in range(4):ang=j*pi/2;m.poutre((0,.10,0),(cos(ang)*.04,.23,sin(ang)*.04),.007,a.ACC);m.boule((cos(ang)*.04,.23,sin(ang)*.04),(.028,.015,.022),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='cutcase':
  box(m,0,0,0,.32,.05,.24,a.DK)
  for x in(-.10,0,.10):
   m.poutre((x,.049,0),(x,.23,0),.007,a.ACC);m.boule((x+.022,.20,0),(.030,.016,.02),cc,a.ÉTOFFE,12,8)
 elif kind=='woodstamp':
  box(m,0,0,0,.16,.045,.16,a.DK,a.BOIS,.019);m.fut((0,.043,0),(0,.16,0),.026,.055,cc,a.BOIS,18)
  m.boule((0,.16,0),(.055,.025,.055),a.CL,a.BOIS,18,8)
 elif kind=='latchwood':
  box(m,0,0,0,.27,.036,.10,cc,a.BOIS,.011)
  for x in(-.10,.10):box(m,x,.035,0,.043,.045,.08,a.CL)
  m.poutre((-.10,.081,0),(.10,.081,0),.023,a.DK)
 elif kind=='salvebox':
  box(m,0,0,0,.28,.04,.20,a.DK)
  for x in(-.07,.07):
   with m.repere(x,.04,0):turned(m,[(0,.053),(.01,.060),(.10,.060),(.10,.048),(.02,.04)],cc,a.GRÈS,18);m.fut((x,.14,0),(x,.151,0),.064,.060,a.CL,a.BOIS,18)
 elif kind=='drawbag':
  turned(m,[(0,.076),(.035,.12),(.15,.115),(.19,.064),(.215,.087)],cc,a.ÉTOFFE);ring(m,.186,.071,.061,.014,a.CL,a.ÉTOFFE)
  m.courbe([(.055,.20,0),(.11,.18,0),(.12,.125,0)],.007,a.DK,a.ÉTOFFE,6)
 elif kind=='spindletwist':
  m.fut((0,0,0),(0,.025,0),.058,.058,a.DK,a.BOIS,18);m.fut((0,.025,0),(0,.22,0),.016,.009,a.CL,a.BOIS,14)
  turned(m,[(.03,.024),(.065,.074),(.15,.069),(.18,.022)],cc,a.ÉTOFFE)
  m.courbe([(cos(j*pi/8)*.071,.08+j*.005,sin(j*pi/8)*.071)for j in range(17)],.004,a.CL,a.ÉTOFFE,6)
 elif kind=='tricolorspool':
  m.fut((0,0,0),(0,.025,0),.08,.08,a.DK,a.BOIS,20)
  for j in range(3):m.fut((0,.025+j*.045,0),(0,.070+j*.045,0),.058,.058,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,24)
  m.fut((0,.16,0),(0,.187,0),.08,.08,a.CL,a.BOIS,20)
 elif kind=='slipperpair':
  for x in(-.078,.078):
   box(m,x,0,0,.12,.035,.24,a.DK,a.BOIS,.018);m.boule((x,.07,-.04),(.063,.036,.094),cc,a.ÉTOFFE,20,10)
 elif kind=='trinketbox':
  box(m,0,0,0,.23,.12,.19,cc,a.BOIS,.019);box(m,0,.118,0,.24,.042,.20,a.DK,a.BOIS,.014);ring(m,.16,.053,.037,.006,a.CL,a.LAITON)
 elif kind=='gardenplan':
  a.livre(m,.28,.30,.055,cc,i)
  for j in range(4):box(m,-.09+j*.055,.055,0,.039,.005,.22,(a.ACC,a.MAT)[j%2],a.ÉTOFFE,.002)
 elif kind=='ribbonpaper':
  for j in range(5):box(m,j*.005,j*.008,0,.29,.008,.23,a.CL,a.ÉTOFFE,.002)
  box(m,0,.04,0,.037,.008,.23,cc,a.ÉTOFFE,.002);m.courbe([(-.07,.047,0),(0,.073,0),(.07,.047,0)],.006,cc,a.ÉTOFFE,6)
 elif kind=='housesign':
  box(m,0,0,0,.30,.038,.22,cc,a.BOIS,.024)
  m.poutre((-.09,.038,-.03),(0,.050,.09),.024,a.CL);m.poutre((0,.050,.09),(.09,.038,-.03),.024,a.CL)
  box(m,0,.038,-.065,.08,.019,.065,a.CL)
 elif kind=='tinyflower':
  a.shell_vase(m,.075,.13,cc,a.GRÈS,0)
  for j in range(3):x=(j-1)*.035;m.poutre((0,.10,0),(x,.24+(j%2)*.025,0),.007,a.ACC);m.boule((x,.24+(j%2)*.025,0),(.029,.020,.025),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='nestgame':
  box(m,0,0,0,.31,.038,.25,a.DK)
  for j in range(3):
   with m.repere(-.09+j*.09,.038,0):ring(m,0,.04,.025,.032,(a.ACC,a.MAT,a.CL)[j],a.BOIS,12)
 elif kind=='gametoken':
  for j in range(3):
   x=(j-1)*.10;m.fut((x,0,0),(x,.026,0),.046,.044,cc,a.BOIS,18);m.fut((x,.026,0),(x,.030,0),.018,.016,a.CL,a.BOIS,12)
 elif kind=='tastespoon':
  for x in(-.06,.06):
   with m.repere(x,0,0):b.item(m,'spoon',i,mode)
 elif kind=='cheesetray':
  box(m,0,0,0,.32,.039,.25,a.DK,a.BOIS,.025)
  for j in range(3):x=-.09+j*.09;m.fut((x,.039,0),(x,.10,0),.049,.045,(a.ACC,a.MAT,a.CL)[j],a.GRÈS,18)
 elif kind=='woodfish':
  m.boule((0,.05,0),(.12,.05,.04),cc,a.BOIS,20,12);m.taille_douce((-.13,.05,0),(.07,.045,.08),a.CL,a.BOIS,coupe=.012);m.boule((.079,.062,.032),(.009,.009,.007),a.DK,a.BOIS,10,6)
 elif kind=='floatcase':
  box(m,0,0,0,.32,.044,.21,a.DK)
  for x in(-.09,.09):
   with m.repere(x,.044,0):f.item(m,'float',i,mode)
 elif kind=='sewnstrap':
  ring(m,0,.121,.100,.032,cc,a.ÉTOFFE)
  for j in range(10):ang=j*2*pi/10;m.poutre((cos(ang)*.111,.032,sin(ang)*.111),(cos(ang)*.111,.035,sin(ang)*.111),.005,a.CL)
  box(m,0,.032,.12,.055,.022,.03,a.CL,a.LAITON,.005)
 elif kind=='leathercover':
  a.livre(m,.27,.30,.075,cc,i);box(m,0,.075,0,.03,.008,.29,a.CL,a.ÉTOFFE,.002)
  for j in range(6):box(m,-.11+j*.044,.076,.12,.025,.003,.009,a.CL,a.ÉTOFFE,.001)
 elif kind=='washerkit':
  box(m,0,0,0,.31,.035,.23,a.DK)
  for j in range(3):
   with m.repere(-.09+j*.09,.035,0):ring(m,0,.039,.023,.014,cc,a.LAITON,18)
 else:return e.item(m,kind,i,mode)

def display(m):
 idx=int(a.ROLE[1].split(':')[2]);typ=PROFILES[idx][4];prod=a.ROLE[2];k=a.ART_SEED;w=1.65+.08*(k%3);p=.72+.04*(k%2)
 if typ=='bench':
  a.table_support(m,w,p,.82,k)
  for x in(-w*.26,w*.26):box(m,x,.82,0,w*.43,.055,p*.75,a.DK)
  for j in range(4):
   with m.repere((j-1.5)*w*.22,.875,0):item(m,prod,j,k)
 elif typ=='cabinet':
  for x in(-w*.44,w*.44):box(m,x,0,0,.12,.13,p*.80,a.DK)
  box(m,0,.12,0,w,.56,p*.80,a.DK)
  for x in(-w*.25,w*.25):box(m,x,.18,p*.40,w*.44,.40,.03,a.CL);box(m,x,.39,p*.42,.056,.028,.018,a.ACC,a.LAITON,.006)
  box(m,0,.68,0,w,.075,p,a.CL)
  for j in range(4):
   with m.repere((j-1.5)*w*.22,.755,0):item(m,prod,j,k)
 else:
  # Low counter and rear step, with true support heights; no floating display elements.
  a.table_support(m,w,p,.81,k)
  for x in(-w*.42,w*.42):box(m,x,.81,-p*.16,.10,.41,p*.45,a.DK)
  box(m,0,1.22,-p*.16,w,.075,p*.45,a.CL)
  for j in range(3):
   with m.repere((j-1)*w*.27,.81,p*.20):item(m,prod,j,k)
   with m.repere((j-1)*w*.27,1.295,-p*.16):item(m,prod,j+3,k)

def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];h=.92;v=idx%3
 a.table_support(m,1.72+.075*(k%4),.84+.04*(k%2),h,k)
 if fam in ('cloth','fiber'):
  for x in(-.62,.02):m.poutre((x,h,-.27),(x,1.72,-.27),.075,a.DK)
  m.poutre((-.62,1.72,-.27),(.02,1.72,-.27),.075,a.CL)
  for j in range(10):box(m,-.55+j*.061,1.13,-.27,.058,.53,.027,(a.ACC,a.MAT,a.CL)[(j+v)%3],a.ÉTOFFE,.005)
 elif fam=='clock':
  box(m,-.37,h,0,.57,.047,.49,a.DK)
  with m.repere(-.37,h+.047,0):item(m,prod,4,k)
  for j in range(3):
   with m.repere(-.58+j*.21,h+.047,.20):ring(m,0,.055,.043,.013,a.CL,a.LAITON,18)
 elif fam in ('fruit','food','bread','spice'):
  box(m,-.37,h,0,.61,.038,.52,a.DK)
  for j in range(3):
   with m.repere(-.37,h+.038,-.16+j*.16):item(m,prod,j,k)
 elif fam=='pottery':
  m.fut((-.37,h,0),(-.37,h+.12,0),.28,.28,a.DK,a.BOIS,24)
  with m.repere(-.37,h+.12,0):item(m,prod,4,k)
 elif fam=='metal':
  box(m,-.37,h,0,.44,.14,.36,a.DK);box(m,-.37,h+.14,0,.51,.08,.28,a.MAT,a.FER,.022)
  with m.repere(-.37,h+.22,0):item(m,prod,4,k)
  m.poutre((-.59,h+.025,.25),(-.13,h+.09,.22),.038,a.CL)
 else:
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
  elif fam in ('wood','paper','book'):m.poutre((-.60,h+.047,.20),(-.15,h+.075,.20),.034,a.CL)
  elif fam=='games':
   for j in range(3):box(m,-.54+j*.17,h+.045,.18,.095,.035,.087,a.CL)
  else:box(m,-.37,h+.044,.18,.35,.035,.087,a.CL)
 with m.repere(.43,h,0):item(m,prod,3,k)

def _scoped(fn,*args):
 keys=('CATALOGUE','ouvrage','heroes','stock','repas_prive','coffre_prive');prev=tuple(getattr(a,k)for k in keys)
 for k,v in zip(keys,(CATALOGUE,item,hero,display,e.meal,e.chest)):setattr(a,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(a,k,v)

def construire_candidat(row,role_index,seed):return _scoped(a.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(a.run,row,role_index,seed)
