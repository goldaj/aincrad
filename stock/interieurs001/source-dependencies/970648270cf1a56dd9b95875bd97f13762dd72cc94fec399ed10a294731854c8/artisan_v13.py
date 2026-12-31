"""Catalogue 13, objets domestiques aux formes et postes distincts.
Le tronc frontal et les témoins métier restent ceux de V11.
"""
import artisan_v1 as a
import artisan_v5 as e
import artisan_v11 as v11
from artisan_v2 import box,turned,ring
from math import sin,cos,pi

PROFILES=(
 ('wood','Atelier des plateaux à poignées courbes','trayhandle',('5b4931','c3b080','7d9383','b9a375','e1decc','a9a18f'),'lathe'),
 ('wood','Atelier des supports de livres inclinés','bookrest',('5c4537','c6b0a1','8e9890','b3a17f','e2dcd3','a8a398'),'assembly'),
 ('wood','Atelier des cuillères à long manche','woodladle',('604d39','c9b188','7d917a','b9a37e','e2ddcd','a9a18b'),'lathe'),
 ('metal','Atelier des sonnettes de comptoir','counterbell',('45433a','b7a89c','8d968a','b4a58c','dbdbd1','9e9d8e'),'anvil'),
 ('metal','Atelier des petits porte-bougies multiples','candlefork',('4b4438','c0b087','829486','b4a97b','deded3','aaa28c'),'anvil'),
 ('metal','Atelier des patères à anneau','coatloop',('4b4746','bcb2ac','8e999b','ae9d95','dedfdb','a5a9a4'),'anvil'),
 ('ceramic','Atelier des cruchons à col étroit','narrowjug',('635040','c5b294','8a9482','b8a98f','e2dfd0','aaa398'),'wheel'),
 ('ceramic','Atelier des coupelles à trois pieds','tripodbowl',('67513c','c8b693','89957d','bda883','e1decb','a9a289'),'wheel'),
 ('ceramic','Atelier des boîtes à couvercle étoilé','starjar',('574447','c6aaa5','948492','b89c9e','e5dce1','afa2af'),'wheel'),
 ('cloth','Atelier des bourses à cordon textile','drawpurse',('55454e','c5aea5','938c9f','b3a0ae','e3dce4','b0a6b0'),'loom'),
 ('cloth','Atelier des brassards de tissu brodé','embroideredband',('594345','c8ad9d','9d8790','b69e99','e4d8d6','b09b9d'),'loom'),
 ('cloth','Atelier des coussins en galet','pebblepad',('4f484e','c5b2a8','8e9795','b2a4a4','e3dedc','a9a7a5'),'loom'),
 ('paper','Atelier des petits livres à soufflet','foldbook',('4d493a','c8be9f','819480','b6ab82','e0e0cb','a5a18e'),'press'),
 ('paper','Atelier des marques-pages à pompon','bookmark',('584a41','c5b39a','919586','b4a493','e2ddd3','a9a39a'),'press'),
 ('paper','Atelier des boîtes à correspondance roulée','scrollbox',('51463b','c3ae8b','899281','b5a078','dfd9c7','a9a28d'),'press'),
 ('garden','Atelier des coupelles à semences triées','seedtray',('566249','c2bf95','829a75','b2ac7a','dce1ca','a2a989'),'rack'),
 ('garden','Atelier des petits tuteurs en treillis','trellis',('4d5a48','bfc09c','859986','adad87','dce4d0','9fa99a'),'rack'),
 ('garden','Atelier des étiquettes à plantes sculptées','plantlabel',('4e5e4d','c1c19e','839988','aead92','dce4d5','a2aaa0'),'rack'),
 ('food','Atelier des pains torsadés','twistbread',('6a4c34','d0b181','8d926b','c4a16d','e8dcc5','b1a18a'),'assembly'),
 ('food','Atelier des petites tartelettes quadrillées','latticetart',('694a38','d1af82','a08b72','c49d7d','e9d9c6','b3a08d'),'assembly'),
 ('food','Atelier des saladiers de fruits séchés','fruitbowl',('634c3a','ccc09a','87987a','bca97f','e2e0cd','aaa389'),'wheel'),
 ('leather','Atelier des étuis à aiguilles de couture','needlecover',('51443a','c0a682','84927a','b19875','ddd8c6','a89d84'),'assembly'),
 ('leather','Atelier des pochettes à rabat double','doubleflap',('574137','c4a484','8c907b','b69a76','e2d8c8','ad9e88'),'assembly'),
 ('leather','Atelier des poignées de bagages cousues','luggagehandle',('4e4236','bfaa8a','839283','ae9e83','dedbd0','a29e89'),'assembly'),
 ('decor','Atelier des figurines de lièvres stylisés','woodhare',('5f503a','c7b58b','82977c','b6a36f','e0e0c8','a6a18b'),'lathe'),
 ('decor','Atelier des petits soleils en mosaïque','sunmosaic',('604638','c9ad8b','919775','bca172','e5dcc9','afa088'),'wheel'),
 ('decor','Atelier des suspensions de feuilles en tissu','leafhanger',('4d5946','bbc09b','849a7b','aaab8a','dce3d3','9fa999'),'rack'),
 ('home','Atelier des boîtes à tiroir pour bijoux','ringdrawer',('5b4840','c4b099','8c958e','b6a58f','e2dfd7','aca49b'),'assembly'),
 ('home','Atelier des repose-pieds en osier','wovenstool',('5c503a','c4b48a','85977f','b6a77a','e1dfce','aca48d'),'rack'),
 ('home','Atelier des porte-serviettes en bois','towelstand',('574a38','c3b084','81917b','b8a27a','e1dbc7','a7a18d'),'lathe'),
)
CATALOGUE=tuple((name,f'v13:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='trayhandle':
  box(m,0,0,0,.32,.034,.23,a.DK,a.BOIS,.010)
  for z in(-.10,.10):box(m,0,.033,z,.29,.035,.024,cc)
  for x in(-.145,.145):m.courbe([(x,.033,-.10),(x,.086,0),(x,.033,.10)],.016,cc,a.BOIS,9)
 elif kind=='bookrest':
  box(m,0,0,0,.26,.036,.23,a.DK)
  for x in(-.10,.10):m.poutre((x,.035,-.09),(x,.20,.075),.027,cc)
  for z,y in ((-.09,.05),(-.035,.10),(.04,.16),(.075,.20)):m.poutre((-.10,y,z),(.10,y,z),.023,a.CL)
 elif kind=='woodladle':
  m.boule((-.096,.029,0),(.059,.029,.045),cc,a.BOIS,18,10)
  m.poutre((-.045,.029,0),(.16,.047,0),.022,a.CL)
  m.boule((.16,.047,0),(.025,.013,.014),a.DK,a.BOIS,10,8)
 elif kind=='counterbell':
  turned(m,[(0,.095),(.015,.10),(.035,.09),(.045,.068),(.10,.055),(.12,.025),(.138,.024)],cc,a.LAITON)
  m.fut((0,.138,0),(0,.164,0),.011,.023,a.CL,a.LAITON,18)
 elif kind=='candlefork':
  turned(m,[(0,.11),(.025,.11),(.04,.055),(.14,.016)],cc,a.LAITON)
  for x in(-.085,0,.085):
   m.courbe([(0,.13,0),(x,.18,0),(x,.22,0)],.008,a.CL,a.LAITON,8) if x else m.fut((0,.14,0),(0,.22,0),.012,.012,a.CL,a.LAITON,16)
   with m.repere(x,.218,0):ring(m,0,.035,.025,.02,cc,a.LAITON)
 elif kind=='coatloop':
  box(m,0,0,0,.16,.038,.23,a.DK)
  m.fut((0,.037,0),(0,.11,0),.035,.029,cc,a.LAITON,18)
  m.courbe([(cos(j*pi/12)*.067,.12+sin(j*pi/12)*.062,0) for j in range(25)],.012,a.CL,a.LAITON,8)
 elif kind=='narrowjug':
  turned(m,[(0,.075),(.025,.106),(.095,.12),(.15,.095),(.195,.045),(.24,.043),(.255,.055),(.255,.043),(.23,.033),(.038,.06)],cc,a.GRÈS)
  m.courbe([(.045,.20,0),(.13,.21,0),(.15,.14,0),(.10,.095,0)],.012,a.CL,a.GRÈS,9)
 elif kind=='tripodbowl':
  for j in range(3):q=j*2*pi/3;m.fut((cos(q)*.064,0,sin(q)*.064),(cos(q)*.065,.044,sin(q)*.065),.018,.025,cc,a.GRÈS,14)
  turned(m,[(.039,.065),(.055,.105),(.115,.145),(.13,.146),(.13,.132),(.103,.12),(.055,.06)],cc,a.GRÈS)
 elif kind=='starjar':
  turned(m,[(0,.095),(.02,.105),(.13,.105),(.15,.099)],cc,a.GRÈS)
  turned(m,[(.15,.106),(.166,.106),(.188,.082),(.192,.02)],a.CL,a.GRÈS)
  for j in range(5):q=j*2*pi/5;m.poutre((0,.193,0),(cos(q)*.065,.181,sin(q)*.065),.008,a.MAT)
 elif kind=='drawpurse':
  m.boule((0,.077,0),(.105,.077,.087),cc,a.ÉTOFFE,22,14)
  box(m,0,.138,0,.14,.026,.10,a.CL,a.ÉTOFFE,.012)
  m.courbe([(-.07,.15,0),(-.12,.154,.03),(-.135,.13,.06)],.006,a.DK,a.ÉTOFFE,7)
 elif kind=='embroideredband':
  ring(m,0,.118,.083,.061,cc,a.ÉTOFFE,28)
  for j in range(10):q=j*pi/5;m.boule((cos(q)*.101,.062,sin(q)*.101),(.009,.005,.009),a.CL,a.ÉTOFFE,10,6)
 elif kind=='pebblepad':
  m.boule((0,.05,0),(.155,.05,.115),cc,a.ÉTOFFE,28,14)
  m.courbe([(cos(j*pi/16)*.151,.043,sin(j*pi/16)*.112)for j in range(33)],.005,a.CL,a.ÉTOFFE,6)
 elif kind=='foldbook':
  box(m,0,0,0,.30,.015,.22,a.DK)
  for j in range(5):
   x=-.12+j*.06
   m.poutre((x,.018,-.095),(x+.027,.047,.095),.019,cc)
  box(m,0,.057,0,.30,.014,.22,a.CL,a.ÉTOFFE,.005)
 elif kind=='bookmark':
  box(m,0,0,0,.25,.012,.05,cc,a.ÉTOFFE,.006)
  m.courbe([(.10,.012,0),(.14,.025,.01),(.17,.015,.03)],.005,a.CL,a.ÉTOFFE,7)
  m.boule((.17,.017,.03),(.022,.017,.02),a.MAT,a.ÉTOFFE,14,8)
 elif kind=='scrollbox':
  box(m,0,0,0,.32,.036,.24,a.DK)
  for z in(-.10,.10):box(m,0,.035,z,.32,.065,.022,cc)
  for j in range(3):x=-.10+j*.10;m.fut((x,.072,-.085),(x,.072,.085),.036,.036,a.CL,a.ÉTOFFE,18)
 elif kind=='seedtray':
  box(m,0,0,0,.32,.034,.23,a.DK)
  for x in(-.14,0,.14):box(m,x,.033,0,.019,.04,.22,cc)
  for z in(-.10,.10):box(m,0,.033,z,.30,.04,.02,cc)
  for j in range(12):x=-.11+(j%3)*.035+(.145 if j>=6 else 0);z=-.05+(j%2)*.08;m.boule((x,.041,z+(.025 if j%6>=3 else 0)),(.008,.009,.012),a.CL,a.GRÈS,10,6)
 elif kind=='trellis':
  box(m,0,0,0,.25,.034,.18,a.DK)
  for x in(-.1,0,.1):m.poutre((x,.033,0),(x,.28,0),.018,cc)
  for y in(.10,.18,.26):m.poutre((-.10,y,0),(.10,y,0),.014,a.CL)
 elif kind=='plantlabel':
  for j in range(3):x=-.10+j*.10;box(m,x,0,0,.028,.16,.025,a.DK);box(m,x,.132,0,.084,.085,.032,cc,a.BOIS,.009)
 elif kind=='twistbread':
  for ph in(0,pi):
   m.courbe([(-.13+j*.016,.045+sin(j*pi/5+ph)*.017,cos(j*pi/5+ph)*.025)for j in range(17)],.027,cc,a.GRÈS,10)
 elif kind=='latticetart':
  turned(m,[(0,.09),(.015,.11),(.052,.13),(.072,.129),(.072,.112),(.036,.105)],cc,a.GRÈS)
  m.fut((0,.036,0),(0,.062,0),.105,.106,a.MAT,a.GRÈS,24)
  for t in(-.066,0,.066):
   u=(.11*.11-t*t)**.5;m.poutre((-u,.069,t),(u,.069,t),.008,a.CL);m.poutre((t,.076,-u),(t,.076,u),.008,a.CL)
 elif kind=='fruitbowl':
  turned(m,[(0,.065),(.025,.105),(.095,.14),(.106,.13),(.106,.115),(.075,.10),(.025,.058)],cc,a.GRÈS)
  for j in range(7):q=j*2*pi/7;m.boule((cos(q)*.068,.068,sin(q)*.068),(.022,.024,.021),(a.ACC,a.MAT,a.CL)[j%3],a.GRÈS,12,8)
 elif kind=='needlecover':
  box(m,0,0,0,.25,.035,.13,cc,a.ÉTOFFE,.013)
  for z in(-.035,0,.035):m.poutre((-.08,.037,z),(.075,.037,z),.006,a.CL,a.LAITON)
  box(m,0,.047,-.044,.25,.02,.045,a.DK,a.ÉTOFFE,.006)
 elif kind=='doubleflap':
  box(m,0,0,0,.25,.075,.22,cc,a.ÉTOFFE,.021)
  for x in(-.065,.065):box(m,x,.074,.04,.117,.027,.15,a.DK,a.ÉTOFFE,.01);m.boule((x,.104,.082),(.012,.009,.012),a.CL,a.LAITON,12,8)
 elif kind=='luggagehandle':
  for x in(-.105,.105):box(m,x,0,0,.065,.032,.08,a.DK,a.ÉTOFFE,.009)
  m.courbe([(-.105,.03,0),(-.085,.10,0),(0,.125,0),(.085,.10,0),(.105,.03,0)],.018,cc,a.ÉTOFFE,12)
 elif kind=='woodhare':
  m.boule((0,.065,0),(.082,.065,.053),cc,a.BOIS,20,12)
  m.boule((.048,.13,0),(.045,.045,.04),a.CL,a.BOIS,18,10)
  for z in(-.022,.022):m.boule((.06,.202,z),(.017,.044,.014),cc,a.BOIS,14,8)
  m.boule((-.077,.055,0),(.022,.025,.024),a.CL,a.BOIS,14,8)
 elif kind=='sunmosaic':
  m.fut((0,0,0),(0,.028,0),.13,.13,cc,a.GRÈS,28)
  m.fut((0,.028,0),(0,.037,0),.055,.055,a.CL,a.GRÈS,20)
  for j in range(10):q=j*pi/5;m.poutre((cos(q)*.065,.035,sin(q)*.065),(cos(q)*.11,.035,sin(q)*.11),.010,a.MAT)
 elif kind=='leafhanger':
  box(m,0,0,0,.28,.033,.19,a.DK)
  m.poutre((0,.032,0),(0,.28,0),.014,a.CL)
  for j,x in enumerate((-.09,.09,-.055,.055)):
   y=.09+j*.043;m.poutre((0,y,0),(x,y+.035,0),.007,a.DK);m.boule((x,y+.035,0),(.033,.016,.011),cc,a.ÉTOFFE,16,8)
 elif kind=='ringdrawer':
  box(m,0,0,0,.30,.10,.22,cc,a.BOIS,.008)
  box(m,0,.022,.12,.25,.055,.095,a.DK,a.BOIS,.006)
  for j in range(3):
   with m.repere(-.08+j*.08,.077,.13):ring(m,0,.023,.016,.010,a.CL,a.LAITON,18)
 elif kind=='wovenstool':
  for x in(-.10,.10):
   for z in(-.064,.064):m.poutre((x,0,z),(x*.93,.12,z*.94),.025,a.DK)
  box(m,0,.117,0,.27,.030,.20,cc)
  for j in range(7):z=-.081+j*.027;m.poutre((-.12,.15,z),(.12,.15,z),.012,a.CL)
  for j in range(9):x=-.112+j*.028;m.poutre((x,.165,-.09),(x,.165,.09),.008,cc)
 elif kind=='towelstand':
  box(m,0,0,0,.26,.032,.16,a.DK)
  for x in(-.105,.105):m.poutre((x,.032,0),(x,.24,0),.021,cc)
  m.poutre((-.105,.24,0),(.105,.24,0),.022,a.CL)
  box(m,0,.125,0,.14,.108,.028,cc,a.ÉTOFFE,.010)
 else:return e.item(m,kind,i,mode)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v11,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v11,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v11,k,v)
def construire_candidat(row,role_index,seed):return _scoped(v11.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v11.run,row,role_index,seed)
