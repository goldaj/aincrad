"""Catalogue 10 : métiers spécialisés, produits nouveaux et stations V9 enrichies.
La chaîne V8–V9 assure vues devant l'ouvrage et accessoires hors trajet. Aucun ID.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
import artisan_v9 as v9
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
PROFILES=(
 ('wood','Atelier des moulures de coffres','moulding',('62472f','c4a878','7d8c6f','b89a65','e1dbc7','aa9f86'),'lathe'),
 ('wood','Atelier des pièces de chaise tournées','chairleg',('5d4632','c1a078','859075','b39569','dfd8c5','aa9d86'),'lathe'),
 ('wood','Atelier des porte-livres sculptés','carvedrest',('554039','be9e7a','7e8d76','b2946a','ded6c4','a79d88'),'assembly'),
 ('metal','Atelier des supports de chaudrons','potstand',('49443a','b7a481','819185','b7a17c','dcded1','a09e90'),'anvil'),
 ('metal','Atelier des fermoirs de coffrets','casketlock',('4b3b34','c0a184','8a8378','b79775','e0d5c8','a99d8d'),'anvil'),
 ('metal','Atelier des coupes à pied de métal','metalchalice',('484346','baa99a','8a9496','b19d90','dfddda','a5a6a0'),'anvil'),
 ('ceramic','Atelier des pots à couvercle nervuré','ribpot',('60503a','c8b99a','839a7c','b7ab82','e1e2d0','a9a58e'),'wheel'),
 ('ceramic','Atelier des plats de couleur bicolore','partplate',('634c3b','c4b099','829789','b79e80','e0dccc','a9a18f'),'wheel'),
 ('ceramic','Atelier des bols en forme de pétales','petalbow',('55483d','c6b59e','869a91','b3aa99','e1e4dc','a3a99e'),'wheel'),
 ('cloth','Atelier des coussins brodés à motifs','embroideredpad',('574351','c6b0a1','9a849c','b29ca2','e4dbe3','b0a4af'),'loom'),
 ('cloth','Atelier des bandes de ceinture colorées','bandset',('514548','c6b3a0','89968f','b5a69c','e2ded9','aea8a1'),'loom'),
 ('cloth','Atelier des napperons sur table','doily',('5d4344','c5aa98','9d848e','b39791','e5d8d6','b19f9e'),'loom'),
 ('paper','Atelier des dossiers de reçus pliés','receiptcase',('4d4a3e','c6bc9d','839584','b2a57b','dce1d2','a4a58f'),'press'),
 ('paper','Atelier des feuillets de lettres ornementés','letterpage',('584742','c5b29f','948d93','b49d9c','e1dcd9','ada5a4'),'press'),
 ('paper','Atelier des blocs de cartes vierges','blankdeck',('50443b','c2a887','858c7d','b39a70','dfd7c6','aa9c88'),'press'),
 ('garden','Atelier des mini-treillis en pots','trellispot',('546447','c2c299','7e9b77','b1aa7f','dbe5d1','a4a88f'),'rack'),
 ('garden','Atelier des grandes semences en coffret','seedcase',('5c6144','c6b991','839a74','b6a778','dfe1cb','a9a58b'),'rack'),
 ('garden','Atelier des arrosoirs à poignée','handlewater',('46574e','b9bca6','859f93','a9b5a7','dce5db','9fa99e'),'rack'),
 ('food','Atelier des boîtes à fruits sucrés','sweetcase',('6a4b38','d0ab81','a19062','c9a26a','e8dac2','b5a086'),'assembly'),
 ('food','Atelier des croustilles de pain','breadchips',('685341','d2c19a','8d9675','c8b28a','e6e1d0','ada58f'),'assembly'),
 ('food','Atelier des ustensiles de dégustation','tastingboard',('694a35','c8ad83','8b906d','bf9d6c','e3dac6','b09e88'),'lathe'),
 ('leather','Atelier des protège-mains de cuisine','ovenmitt',('4d3e35','c1a484','7d8e76','b0946d','ddd7c6','a69c88'),'assembly'),
 ('leather','Atelier des pochettes à pièces de monnaie','coinpouch',('514439','bfa782','83917a','b29a6d','ded8c4','aaa087'),'assembly'),
 ('leather','Atelier des pochettes à cartes à rabat','flapcase',('59443a','c5a68a','8d9482','b89d75','e3daca','ae9f8d'),'assembly'),
 ('decor','Atelier des décorations de portes en forme de feuille','leafframe',('62503a','c6b58c','859577','b6a172','e1dfcb','aaa38c'),'lathe'),
 ('decor','Atelier des petits mobiles à étoiles','starmobile',('5d4545','c6ad9a','988695','b69e99','e4d9d8','b1a2a3'),'rack'),
 ('decor','Atelier des médaillons de tissu','fabricmedal',('564752','c6b0a2','9588a0','b3a0aa','e3dbe4','b1a4b3'),'loom'),
 ('home','Atelier des repose-gobelets en bois','cuprest',('635543','c9b993','8b9480','b7a98b','e3dfd1','aaa291'),'lathe'),
 ('home','Atelier des paniers à linge miniature','laundrymini',('5b4a39','c0ac88','868e79','b7a17b','e0dcd1','a49f91'),'rack'),
 ('home','Atelier des chevalets à recettes','recipeeasel',('5c4836','c2aa80','7e8d75','b49768','e1d9c7','a99c87'),'assembly'),
)
CATALOGUE=tuple((name,f'v10:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='moulding':
  for j in range(3):box(m,-.09+j*.09,0,0,.065,.037,.27,cc,a.BOIS,.009);m.poutre((-.09+j*.09,.039,-.115),(-.09+j*.09,.039,.115),.012,a.CL)
 elif kind=='chairleg':
  turned(m,[(0,.035),(.025,.045),(.10,.033),(.17,.032),(.21,.055),(.27,.042),(.30,.038)],cc,a.BOIS,20)
 elif kind=='carvedrest':
  box(m,0,0,0,.29,.038,.23,a.DK)
  for x in(-.11,.11):m.poutre((x,.037,-.085),(x,.20,.075),.035,cc)
  for z in(-.04,.015,.07):m.poutre((-.11,.085+(z+.04)*.8,z),(.11,.085+(z+.04)*.8,z),.025,a.CL)
 elif kind=='potstand':
  ring(m,.13,.115,.095,.023,cc,a.FER)
  for j in range(3):ang=j*2*pi/3;m.poutre((cos(ang)*.11,0,sin(ang)*.11),(cos(ang)*.103,.14,sin(ang)*.103),.029,a.DK)
 elif kind=='casketlock':
  box(m,0,0,0,.18,.042,.14,cc,a.LAITON,.013);ring(m,.041,.045,.02,.018,a.CL,a.LAITON);m.fut((0,.042,-.065),(0,.061,-.065),.020,.018,a.DK,a.FER,12)
 elif kind=='metalchalice':
  turned(m,[(0,.068),(.018,.075),(.038,.027),(.11,.027),(.14,.075),(.20,.096),(.23,.092),(.23,.080),(.19,.079),(.15,.061),(.12,.024)],cc,a.LAITON)
  ring(m,.225,.093,.083,.008,a.CL,a.LAITON)
 elif kind=='ribpot':
  a.shell_vase(m,.117,.20,cc,a.GRÈS,0);m.fut((0,.20,0),(0,.223,0),.074,.070,a.CL,a.GRÈS,24)
  for j in range(8):ang=j*pi/4;m.poutre((cos(ang)*.025,.223,sin(ang)*.025),(cos(ang)*.066,.223,sin(ang)*.066),.006,cc)
 elif kind=='partplate':
  turned(m,[(0,.095),(.02,.12),(.04,.16),(.055,.16),(.055,.143),(.026,.11),(.02,.08)],cc,a.GRÈS)
  ring(m,.054,.157,.142,.006,a.CL,a.ÉMAIL,28)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.10,.038,sin(ang)*.10),(.020,.007,.016),a.MAT,a.ÉMAIL,12,8)
 elif kind=='petalbow':
  turned(m,[(0,.079),(.018,.11),(.075,.145),(.095,.142),(.095,.127),(.065,.118),(.022,.069)],cc,a.GRÈS)
  for j in range(8):ang=j*pi/4;m.boule((cos(ang)*.14,.094,sin(ang)*.14),(.023,.011,.021),a.CL,a.GRÈS,12,8)
 elif kind=='embroideredpad':
  m.boule((0,.065,0),(.16,.065,.13),cc,a.ÉTOFFE,24,14)
  for j in range(6):ang=j*pi/3;m.courbe([(cos(ang)*.03,.129,sin(ang)*.03),(cos(ang)*.073,.115,sin(ang)*.073)],.003,a.CL,a.ÉTOFFE,6)
 elif kind=='bandset':
  for j in range(3):box(m,0,j*.025,0,.31,.025,.11,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,.009)
  for k in range(6):box(m,-.12+k*.048,.075,0,.018,.004,.106,a.CL,a.ÉTOFFE,.001)
 elif kind=='doily':
  m.fut((0,0,0),(0,.018,0),.115,.115,cc,a.ÉTOFFE,28)
  for j in range(12):ang=j*pi/6;m.boule((cos(ang)*.11,.015,sin(ang)*.11),(.031,.011,.024),a.CL,a.ÉTOFFE,12,8)
 elif kind=='receiptcase':
  box(m,0,0,0,.27,.055,.23,cc,a.BOIS,.014);box(m,0,.054,0,.23,.033,.20,a.CL,a.ÉTOFFE,.005);box(m,0,.086,.055,.27,.025,.11,a.DK,a.ÉTOFFE,.008)
 elif kind=='letterpage':
  box(m,0,0,0,.30,.028,.25,a.CL,a.ÉTOFFE,.005)
  for j in range(5):box(m,-.015,.028,-.08+j*.04,.23,.002,.003,a.DK,a.ÉTOFFE,.0007)
  ring(m,.028,.026,.014,.005,cc,a.GRÈS,18)
 elif kind=='blankdeck':
  for j in range(7):box(m,.003*j,j*.008,0,.20,.008,.28,a.CL,a.ÉTOFFE,.003)
  box(m,0,.056,0,.039,.01,.28,cc,a.ÉTOFFE,.002)
 elif kind=='trellispot':
  a.shell_vase(m,.095,.15,cc,a.GRÈS,0)
  for x in(-.06,.06):m.poutre((x,.12,0),(x,.34,0),.015,a.DK)
  for y in(.20,.27,.34):m.poutre((-.06,y,0),(.06,y,0),.012,a.CL)
 elif kind=='seedcase':
  box(m,0,0,0,.30,.045,.22,a.DK)
  for x in(-.10,.10):box(m,x,.044,0,.025,.085,.21,cc)
  for z in(-.095,.095):box(m,0,.044,z,.20,.085,.025,cc)
  for j in range(4):m.boule((-.075+j*.05,.068,0),(.025,.023,.021),a.CL,a.GRÈS,12,8)
 elif kind=='handlewater':
  a.shell_vase(m,.105,.17,cc,a.LAITON,1)
  m.courbe([(.09,.07,0),(.16,.13,0),(.22,.15,0)],.020,a.CL,a.LAITON,8)
  m.courbe([(-.06,.15,0),(-.16,.16,0),(-.16,.07,0),(-.08,.055,0)],.015,cc,a.LAITON,8)
 elif kind=='sweetcase':
  box(m,0,0,0,.31,.038,.24,a.DK)
  for x in(-.145,.145):box(m,x,.037,0,.025,.066,.24,cc)
  for z in(-.108,.108):box(m,0,.037,z,.27,.066,.025,cc)
  for j in range(5):m.boule((-.10+j*.05,.059,.02*sin(j)),(.026,.021,.024),a.MAT,a.GRÈS,14,8)
 elif kind=='breadchips':
  for j in range(4):box(m,-.10+j*.067,0,0,.061,.025,.20,cc,a.GRÈS,.010)
  for j in range(4):m.boule((-.10+j*.067,.026,.035),(.013,.005,.009),a.CL,a.GRÈS,10,6)
 elif kind=='tastingboard':
  box(m,0,0,0,.33,.039,.23,cc,a.BOIS,.023)
  for x in(-.08,.08):
   with m.repere(x,.039,0):b.item(m,'spoon',i,mode)
 elif kind=='ovenmitt':
  box(m,0,0,0,.13,.065,.24,cc,a.ÉTOFFE,.027);m.boule((.075,.034,.045),(.048,.033,.06),cc,a.ÉTOFFE,16,10)
  for j in range(4):m.poutre((-.046+j*.03,.066,-.08),(-.046+j*.03,.067,.08),.004,a.CL)
 elif kind=='coinpouch':
  turned(m,[(0,.07),(.025,.10),(.13,.095),(.16,.054),(.18,.068)],cc,a.ÉTOFFE);ring(m,.154,.059,.051,.011,a.CL,a.ÉTOFFE)
  m.courbe([(.055,.16,0),(.09,.135,0),(.095,.095,0)],.006,a.DK,a.ÉTOFFE,7)
 elif kind=='flapcase':
  box(m,0,0,0,.26,.061,.29,cc,a.ÉTOFFE,.017);box(m,0,.06,.045,.26,.029,.15,a.DK,a.ÉTOFFE,.012);box(m,0,.089,.105,.06,.015,.035,a.CL,a.LAITON,.005)
 elif kind=='leafframe':
  m.fut((0,0,0),(0,.032,0),.13,.13,cc,a.BOIS,24)
  m.courbe([(-.09,.033,-.07),(0,.041,0),(.09,.033,.07)],.006,a.CL,a.BOIS,6)
  for j in range(3):m.courbe([(-.05+j*.05,.035,-.08+j*.06),(0+j*.02,.04,-.03+j*.06)],.004,a.CL,a.BOIS,5)
 elif kind=='starmobile':
  box(m,0,0,0,.23,.038,.16,a.DK);m.poutre((0,.037,0),(0,.30,0),.024,a.CL);m.poutre((-.12,.29,0),(.12,.29,0),.018,cc)
  for x in(-.09,.09):m.poutre((x,.29,0),(x,.19,0),.005,a.DK);m.taille_douce((x,.17,0),(.054,.045,.032),cc,a.BOIS,coupe=.012)
 elif kind=='fabricmedal':
  m.fut((0,0,0),(0,.038,0),.095,.095,cc,a.ÉTOFFE,24);ring(m,.037,.083,.072,.005,a.CL,a.ÉTOFFE,24)
  for j in range(5):ang=j*2*pi/5;m.poutre((cos(ang)*.027,.041,sin(ang)*.027),(cos(ang)*.056,.041,sin(ang)*.056),.005,a.MAT)
 elif kind=='cuprest':
  m.fut((0,0,0),(0,.035,0),.13,.13,cc,a.BOIS,28);ring(m,.035,.115,.105,.008,a.CL,a.BOIS,28)
  for j in range(4):ang=j*pi/2;m.poutre((cos(ang)*.07,.035,sin(ang)*.07),(cos(ang)*.099,.035,sin(ang)*.099),.005,a.DK)
 elif kind=='laundrymini':
  turned(m,[(0,.10),(.025,.12),(.14,.145),(.16,.142),(.16,.129),(.14,.127),(.03,.095)],cc,a.BOIS)
  for y in(.05,.10,.14):ring(m,y,.123+y*.12,.116+y*.12,.011,a.CL,a.BOIS)
  box(m,0,.10,0,.20,.07,.18,a.CL,a.ÉTOFFE,.022)
 elif kind=='recipeeasel':
  box(m,0,0,0,.26,.035,.21,a.DK)
  for x in(-.09,.09):m.poutre((x,.035,-.07),(x,.19,.055),.033,cc)
  box(m,0,.09,.03,.22,.11,.025,a.CL,a.ÉTOFFE,.006)
  for j in range(4):box(m,0,.115+j*.018,.047,.16,.003,.003,a.DK,a.ÉTOFFE,.001)
 else:return e.item(m,kind,i,mode)

def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v9,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v9,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v9,k,v)

def construire_candidat(row,role_index,seed):return _scoped(v9.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v9.run,row,role_index,seed)
