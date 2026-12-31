"""Catalogue 12 : trente spécialités nouvelles, formes et matériaux distincts.
Placement frontal V8, stations métier V9 et accessoires spécialisés V11 conservés.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
import artisan_v11 as v11
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
PROFILES=(
 ('wood','Atelier des petits cadres à montants arrondis','curvedframe',('62472f','c4a878','7d8c6f','b89a65','e1dbc7','aa9f86'),'lathe'),
 ('wood','Atelier des tiroirs à séparateurs','drawertray',('5d4632','c1a078','859075','b39569','dfd8c5','aa9d86'),'assembly'),
 ('wood','Atelier des supports de verrerie','glassrack',('554039','be9e7a','7e8d76','b2946a','ded6c4','a79d88'),'assembly'),
 ('metal','Atelier des petits récipients à anses','metalbasin',('49443a','b7a481','819185','b7a17c','dcded1','a09e90'),'anvil'),
 ('metal','Atelier des porte-lanternes de table','lampstand',('4b3b34','c0a184','8a8378','b79775','e0d5c8','a99d8d'),'anvil'),
 ('metal','Atelier des boutons métalliques décoratifs','metalbutton',('484346','baa99a','8a9496','b19d90','dfddda','a5a6a0'),'anvil'),
 ('ceramic','Atelier des pots à oreilles de préhension','earpot',('60503a','c8b99a','839a7c','b7ab82','e1e2d0','a9a58e'),'wheel'),
 ('ceramic','Atelier des plats carrés à angles doux','squareplate',('634c3b','c4b099','829789','b79e80','e0dccc','a9a18f'),'wheel'),
 ('ceramic','Atelier des tasses de cérémonie de jardin','gardenmug',('55483d','c6b59e','869a91','b3aa99','e1e4dc','a3a99e'),'wheel'),
 ('cloth','Atelier des étuis de coussins de voyage','sleepcover',('574351','c6b0a1','9a849c','b29ca2','e4dbe3','b0a4af'),'loom'),
 ('cloth','Atelier des bandes de col à motifs','collarcloth',('514548','c6b3a0','89968f','b5a69c','e2ded9','aea8a1'),'loom'),
 ('cloth','Atelier des pochettes à fil et ruban','ribbonpouch',('5d4344','c5aa98','9d848e','b39791','e5d8d6','b19f9e'),'loom'),
 ('paper','Atelier des coffrets de petits dessins','sketchbox',('4d4a3e','c6bc9d','839584','b2a57b','dce1d2','a4a58f'),'press'),
 ('paper','Atelier des carnets maintenus par élastiques','strapbook',('584742','c5b29f','948d93','b49d9c','e1dcd9','ada5a4'),'press'),
 ('paper','Atelier des feuillets à marques de cire','waxpages',('50443b','c2a887','858c7d','b39a70','dfd7c6','aa9c88'),'press'),
 ('garden','Atelier des pots à cactus fictifs','desertpot',('546447','c2c299','7e9b77','b1aa7f','dbe5d1','a4a88f'),'rack'),
 ('garden','Atelier des supports végétaux en bois','plantprop',('5c6144','c6b991','839a74','b6a778','dfe1cb','a9a58b'),'rack'),
 ('garden','Atelier des contenants de petits écrous de jardin','gardenparts',('46574e','b9bca6','859f93','a9b5a7','dce5db','9fa99e'),'rack'),
 ('food','Atelier des petites galettes à empreintes','stampcake',('6a4b38','d0ab81','a19062','c9a26a','e8dac2','b5a086'),'assembly'),
 ('food','Atelier des boîtes de petits fruits confits','fruitbites',('685341','d2c19a','8d9675','c8b28a','e6e1d0','ada58f'),'assembly'),
 ('food','Atelier des bols et cuillères pour sauces','saucekit',('694a35','c8ad83','8b906d','bf9d6c','e3dac6','b09e88'),'wheel'),
 ('leather','Atelier des porte-cartes à couture visible','stitchedcard',('4d3e35','c1a484','7d8e76','b0946d','ddd7c6','a69c88'),'assembly'),
 ('leather','Atelier des étuis pour outils à manche','sheathroll',('514439','bfa782','83917a','b29a6d','ded8c4','aaa087'),'assembly'),
 ('leather','Atelier des petites sacoches à ceinture','beltbag',('59443a','c5a68a','8d9482','b89d75','e3daca','ae9f8d'),'assembly'),
 ('decor','Atelier des figurines de renards en bois','woodfox',('62503a','c6b58c','859577','b6a172','e1dfcb','aaa38c'),'lathe'),
 ('decor','Atelier des médaillons lunaires abstraits','moonmedal',('5d4545','c6ad9a','988695','b69e99','e4d9d8','b1a2a3'),'wheel'),
 ('decor','Atelier des petits bouquets à fil de laine','woolbouquet',('564752','c6b0a2','9588a0','b3a0aa','e3dbe4','b1a4b3'),'rack'),
 ('home','Atelier des supports de tasses à crochet','mughook',('635543','c9b993','8b9480','b7a98b','e3dfd1','aaa291'),'lathe'),
 ('home','Atelier des corbeilles de linge plié','towelbasket',('5b4a39','c0ac88','868e79','b7a17b','e0dcd1','a49f91'),'rack'),
 ('home','Atelier des petits bancs capitonnés','padbench',('5c4836','c2aa80','7e8d75','b49768','e1d9c7','a99c87'),'assembly'),
)
CATALOGUE=tuple((name,f'v12:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='curvedframe':
  box(m,0,0,0,.29,.035,.23,a.DK)
  for x in(-.13,.13):m.courbe([(x,.034,-.09),(x+.015,.073,0),(x,.034,.09)],.019,cc,a.BOIS,8)
  for z in(-.09,.09):m.poutre((-.13,.035,z),(.13,.035,z),.031,a.CL)
 elif kind=='drawertray':
  box(m,0,0,0,.32,.045,.24,a.DK)
  for x in(-.145,0,.145):box(m,x,.044,0,.024,.075,.22,cc)
  for z in(-.104,.104):box(m,0,.044,z,.27,.075,.024,a.CL)
  box(m,0,.084,.116,.058,.027,.014,a.MAT,a.LAITON,.005)
 elif kind=='glassrack':
  box(m,0,0,0,.29,.043,.22,a.DK)
  for x in(-.10,.10):m.poutre((x,.042,-.075),(x,.19,.075),.024,cc)
  for y in(.10,.18):m.poutre((-.10,y,.075),(.10,y,.075),.025,a.CL)
 elif kind=='metalbasin':
  turned(m,[(0,.095),(.02,.13),(.065,.16),(.085,.15),(.085,.136),(.060,.126),(.025,.08)],cc,a.LAITON)
  for x in(-1,1):m.courbe([(x*.14,.072,0),(x*.19,.080,0),(x*.19,.044,0),(x*.13,.045,0)],.012,a.CL,a.LAITON,8)
 elif kind=='lampstand':
  turned(m,[(0,.104),(.025,.11),(.04,.061),(.07,.04),(.22,.028),(.25,.07),(.27,.064)],cc,a.LAITON)
  m.courbe([(-.06,.25,0),(-.08,.29,0),(0,.31,0),(.08,.29,0),(.06,.25,0)],.009,a.CL,a.LAITON,7)
 elif kind=='metalbutton':
  for j in range(3):
   x=-.09+j*.09;m.fut((x,0,0),(x,.025,0),.044,.042,cc,a.LAITON,18)
   with m.repere(x,0,0):ring(m,.024,.034,.024,.006,a.CL,a.LAITON,18)
 elif kind=='earpot':
  a.shell_vase(m,.11,.21,cc,a.GRÈS,0)
  for x in(-1,1):m.courbe([(x*.074,.16,0),(x*.13,.17,0),(x*.14,.10,0),(x*.10,.075,0)],.015,a.CL,a.GRÈS,8)
 elif kind=='squareplate':
  box(m,0,0,0,.30,.028,.25,cc,a.GRÈS,.024)
  for x in(-.14,.14):box(m,x,.027,0,.025,.033,.23,a.CL,a.GRÈS,.009)
  for z in(-.115,.115):box(m,0,.027,z,.26,.033,.025,a.CL,a.GRÈS,.009)
 elif kind=='gardenmug':
  a.shell_vase(m,.099,.18,cc,a.GRÈS,1);ring(m,.07,.092,.087,.009,a.CL,a.GRÈS,24)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.094,.109,sin(ang)*.094),(.011,.013,.011),a.MAT,a.ÉMAIL,10,6)
 elif kind=='sleepcover':
  box(m,0,0,0,.32,.076,.25,cc,a.ÉTOFFE,.024)
  m.courbe([(-.12,.077,.10),(0,.083,.11),(.12,.077,.10)],.005,a.CL,a.ÉTOFFE,6)
 elif kind=='collarcloth':
  ring(m,0,.13,.087,.043,cc,a.ÉTOFFE)
  for j in range(8):ang=j*pi/4;m.poutre((cos(ang)*.104,.043,sin(ang)*.104),(cos(ang)*.12,.045,sin(ang)*.12),.005,a.CL)
 elif kind=='ribbonpouch':
  box(m,0,0,0,.23,.070,.26,cc,a.ÉTOFFE,.023);box(m,0,.069,.055,.23,.024,.13,a.CL,a.ÉTOFFE,.01)
  m.courbe([(-.09,.094,.06),(0,.111,.06),(.09,.094,.06)],.006,a.DK,a.ÉTOFFE,6)
 elif kind=='sketchbox':
  box(m,0,0,0,.31,.043,.24,a.DK)
  for x in(-.14,.14):box(m,x,.042,0,.026,.13,.24,cc)
  for z in(-.107,.107):box(m,0,.042,z,.27,.13,.026,cc)
  for j in range(3):box(m,.006*j,.045+j*.027,0,.23,.027,.18,a.CL,a.ÉTOFFE,.004)
 elif kind=='strapbook':
  a.livre(m,.26,.30,.070,cc,i);box(m,.075,.068,0,.032,.011,.30,a.DK,a.ÉTOFFE,.004)
  for j in range(3):box(m,-.09+j*.07,.073,.08,.04,.004,.08,a.CL,a.ÉTOFFE,.002)
 elif kind=='waxpages':
  for j in range(3):box(m,.008*j,j*.014,0,.29,.014,.23,a.CL,a.ÉTOFFE,.003)
  m.fut((.065,.041,.045),(.065,.054,.045),.024,.026,cc,a.GRÈS,18)
 elif kind=='desertpot':
  a.shell_vase(m,.095,.15,cc,a.GRÈS,0);m.boule((0,.20,0),(.047,.075,.045),a.ACC,a.ÉTOFFE,18,12);m.boule((.04,.201,0),(.033,.048,.03),a.MAT,a.ÉTOFFE,14,10)
 elif kind=='plantprop':
  box(m,0,0,0,.25,.035,.19,a.DK)
  for x in(-.09,.09):m.poutre((x,.034,0),(x,.30,0),.021,a.CL)
  for y in(.13,.22,.29):m.poutre((-.09,y,0),(.09,y,0),.019,cc)
 elif kind=='gardenparts':
  box(m,0,0,0,.30,.039,.22,a.DK)
  for j in range(4):
   x=-.105+j*.07
   with m.repere(x,.038,0):ring(m,0,.031,.018,.02,cc,a.LAITON,16)
 elif kind=='stampcake':
  for j in range(3):x=-.095+j*.095;m.fut((x,0,0),(x,.036,0),.045,.044,cc,a.GRÈS,16);m.fut((x,.036,0),(x,.041,0),.015,.014,a.CL,a.GRÈS,12)
 elif kind=='fruitbites':
  box(m,0,0,0,.31,.038,.24,a.DK)
  for x in(-.14,.14):box(m,x,.037,0,.025,.07,.24,cc)
  for z in(-.106,.106):box(m,0,.037,z,.27,.07,.025,cc)
  for j in range(6):m.taille_douce((-.095+(j%3)*.095,.071,-.05+(j//3)*.10),(.061,.066,.059),(a.ACC,a.MAT,a.CL)[j%3],a.GRÈS,coupe=.012)
 elif kind=='saucekit':
  turned(m,[(0,.081),(.02,.115),(.09,.135),(.106,.13),(.106,.117),(.085,.107),(.025,.071)],cc,a.GRÈS)
  m.poutre((.035,.07,0),(.16,.10,0),.024,a.CL);m.boule((.021,.067,0),(.036,.013,.034),a.CL,a.BOIS,16,8)
 elif kind=='stitchedcard':
  box(m,0,0,0,.25,.057,.27,cc,a.ÉTOFFE,.019)
  for j in range(7):box(m,-.10+j*.032,.057,.108,.023,.004,.009,a.CL,a.ÉTOFFE,.001)
 elif kind=='sheathroll':
  box(m,0,0,0,.31,.051,.23,cc,a.ÉTOFFE,.018)
  for j in range(3):m.poutre((-.09+j*.09,.053,-.08),(-.09+j*.09,.055,.08),.018,a.CL)
  box(m,0,.069,-.055,.31,.023,.11,a.DK,a.ÉTOFFE,.01)
 elif kind=='beltbag':
  box(m,0,0,0,.23,.096,.21,cc,a.ÉTOFFE,.026);box(m,0,.095,.045,.23,.036,.13,a.DK,a.ÉTOFFE,.015);box(m,0,.13,.085,.057,.013,.034,a.CL,a.LAITON,.004)
 elif kind=='woodfox':
  m.boule((0,.065,0),(.09,.065,.052),cc,a.BOIS,22,12);m.boule((.064,.133,0),(.043,.047,.044),a.CL,a.BOIS,18,10)
  for z in(-.026,.026):m.taille_douce((.065,.184,z),(.026,.05,.024),cc,a.BOIS,coupe=.006)
  m.courbe([(-.075,.07,0),(-.14,.083,.023),(-.14,.13,.05)],.021,cc,a.BOIS,8)
 elif kind=='moonmedal':
  m.fut((0,0,0),(0,.035,0),.12,.12,cc,a.GRÈS,24)
  m.courbe([(cos(j*pi/10)*.08,.035,sin(j*pi/10)*.08)for j in range(2,18)],.012,a.CL,a.GRÈS,7)
 elif kind=='woolbouquet':
  a.shell_vase(m,.080,.13,cc,a.GRÈS,0)
  for j in range(4):ang=j*pi/2;m.poutre((0,.10,0),(cos(ang)*.05,.26,sin(ang)*.05),.007,a.ACC);m.boule((cos(ang)*.05,.26,sin(ang)*.05),(.028,.026,.022),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='mughook':
  box(m,0,0,0,.24,.046,.16,a.DK)
  for x in(-.075,.075):m.courbe([(x,.045,0),(x,.11,0),(x,.15,.045)],.017,cc,a.BOIS,8)
 elif kind=='towelbasket':
  turned(m,[(0,.10),(.025,.12),(.15,.145),(.17,.142),(.17,.128),(.15,.126),(.035,.095)],cc,a.BOIS)
  for y in(.05,.10,.15):ring(m,y,.123+y*.12,.116+y*.12,.011,a.CL,a.BOIS)
  box(m,0,.10,0,.20,.078,.18,a.CL,a.ÉTOFFE,.023)
 elif kind=='padbench':
  for x in(-.10,.10):
   for z in(-.065,.065):m.poutre((x,0,z),(x,.12,z),.025,a.DK)
  box(m,0,.118,0,.27,.04,.19,cc,a.BOIS,.016);m.boule((0,.19,0),(.12,.032,.085),a.CL,a.ÉTOFFE,20,10)
 else:return e.item(m,kind,i,mode)

def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v11,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v11,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v11,k,v)

def construire_candidat(row,role_index,seed):return _scoped(v11.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v11.run,row,role_index,seed)
