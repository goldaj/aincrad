"""Catalogue 15: réparateurs, préparateurs et objets du quotidien.
Postes V14 hérités par composition, produits géométriques propres.
"""
import artisan_v1 as a
import artisan_v5 as e
import artisan_v14 as v14
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
PROFILES=(
 ('wood','Atelier des supports de bouteilles à croisillons','crossbottle',('5d4934','c5b087','7e947d','b8a577','e3ddcb','a9a18b'),'fitting'),
 ('wood','Atelier des planchettes de découpe ovales','ovalboard',('634c35','c8af83','81937a','b9a170','e3daca','aa9f89'),'lathe'),
 ('wood','Atelier des patères à trois chevilles','pegboard',('594838','c4b095','859386','b4a488','e2decf','a79f91'),'assembly'),
 ('metal','Atelier des coquetiers à pied tourné','eggcup',('484039','b9a994','89978d','b6a48b','deddd2','a49f91'),'anvil'),
 ('metal','Atelier des petits bols à bord riveté','rivetbowl',('494239','bfab91','899484','b6a385','dfdacf','a69c8d'),'anvil'),
 ('metal','Atelier des poignées courbes de coffret','boxhandle',('4c4640','c0ada0','8b9694','b3a293','e0ded9','a69f99'),'fitting'),
 ('ceramic','Atelier des tirelires en forme de poire','pearbank',('61513f','c8b69b','889680','bba98b','e1decb','a9a38d'),'wheel'),
 ('ceramic','Atelier des petits pots à couvercle nervuré','ribjar',('5b4b42','c6b49b','8e9886','b7a88f','e3dfd1','aba498'),'wheel'),
 ('ceramic','Atelier des carafes à large base','widecarafe',('63503d','c4b091','83967e','b8a685','e2ddcc','a9a28d'),'drying'),
 ('cloth','Atelier des mitaines de voyage pliées','foldmittens',('58444b','c6aea4','968b9b','b4a0aa','e4dbe3','b0a3ab'),'fitting'),
 ('cloth','Atelier des bandes de couverture à franges','fringeband',('5a4446','c8afa0','9c8991','b89e9c','e4dad9','b09e9e'),'loom'),
 ('cloth','Atelier des petites nappes à angle brodé','cornerlinen',('50504c','c5b8ab','8e9897','b2a7a5','e4e0dc','a9a8a4'),'drying'),
 ('paper','Atelier des panneaux de menus dessinés','menustand',('53473b','c5b69a','879382','b4a78a','e1dece','a8a197'),'fitting'),
 ('paper','Atelier des carnets à poches de feuillets','pocketjournal',('584739','c6ad88','91917b','b8a17d','e3dbca','ab9e8a'),'press'),
 ('paper','Atelier des cartes à enveloppe de tissu','fabricletter',('54453b','c7af91','87937f','b5a17e','e2dccb','a8a18e'),'sorting'),
 ('garden','Atelier des coupes à mousses et cailloux','mossbowl',('526148','c3c39b','849a79','b1af83','dce3cd','a3aa8e'),'rack'),
 ('garden','Atelier des jardinières à bords rainurés','rippleplanter',('516047','c2bf99','859980','aead88','dce2d2','a2a99a'),'drying'),
 ('garden','Atelier des caisses de plantes séchées','herbcrate',('4d5b48','bfc09e','809985','abae91','dde3d4','a1a99a'),'sorting'),
 ('food','Atelier des anneaux de pain aux graines','seedroll',('694a35','d1af7e','928f68','c79f6e','eadbc1','b4a088'),'drying'),
 ('food','Atelier des petits paniers de galettes','cakebasket',('6a4b36','d0b181','a18e69','c7a372','eadcc5','b49f89'),'sorting'),
 ('food','Atelier des petits pots à crème et fruit','creamjar',('634a38','ccb78f','8c9877','bca782','e1decb','aa9e89'),'wheel'),
 ('leather','Atelier des étuis de voyage pour lunettes','spectaclecase',('514238','c0a682','84927a','b39b78','e0d9c8','a79e86'),'fitting'),
 ('leather','Atelier des dragonnes de bagage enroulées','wriststrap',('554338','c4a785','8c927d','b39f7a','e3dac7','ad9e88'),'assembly'),
 ('leather','Atelier des couvertures de tablette à coins','cornercase',('514439','c1aa89','849381','b19f81','e0dbcb','a79e89'),'fitting'),
 ('decor','Atelier des figurines de tortues en bois','woodturtle',('61523b','c8b68d','839673','b9a67b','e3dfc9','a9a28d'),'lathe'),
 ('decor','Atelier des médaillons de petites fleurs','flowermedal',('61443c','c7ab8e','948b7d','bba17b','e4dbcd','aea18d'),'wheel'),
 ('decor','Atelier des petites décorations de pluie','raindrops',('4d574b','bfc1a6','849a90','a9ad98','dce4da','a1a9a2'),'drying'),
 ('home','Atelier des porte-serviettes à deux anneaux','towelrings',('594b3d','c4b291','859584','b6a589','e1ddcd','a8a297'),'lathe'),
 ('home','Atelier des boîtes de couture à doubles cases','sewingcase',('584b3a','c0b087','84917d','b4a179','e0ddca','a6a18b'),'sorting'),
 ('home','Atelier des paniers à poignées cousues','sewnbasket',('5b4a38','c6b084','82937b','b9a37b','e1dcc7','a9a18c'),'assembly'),
)
CATALOGUE=tuple((name,f'v15:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='crossbottle':
  box(m,0,0,0,.32,.034,.23,a.DK)
  for z in(-.07,.07):
   m.poutre((-.12,.036,z),(.11,.18,z),.03,cc);m.poutre((.12,.036,z),(-.11,.18,z),.03,a.CL)
 elif kind=='ovalboard':
  m.boule((-.03,.021,0),(.125,.021,.085),cc,a.BOIS,26,10)
  m.poutre((.08,.021,0),(.162,.021,0),.028,a.CL)
  m.courbe([(-.10,.038,-.045),(0,.041,-.055),(.06,.039,0)],.004,a.DK,a.BOIS,6)
 elif kind=='pegboard':
  box(m,0,0,0,.31,.033,.16,a.DK)
  for x in(-.10,0,.10):
   m.fut((x,.032,0),(x,.105,0),.016,.02,cc,a.BOIS,14)
   m.boule((x,.111,0),(.025,.013,.025),a.CL,a.BOIS,14,8)
 elif kind=='eggcup':
  turned(m,[(0,.06),(.02,.07),(.043,.029),(.075,.035),(.11,.064),(.124,.065),(.124,.055),(.11,.050),(.079,.020)],cc,a.LAITON)
 elif kind=='rivetbowl':
  turned(m,[(0,.076),(.022,.11),(.10,.14),(.112,.142),(.112,.128),(.094,.116),(.025,.065)],cc,a.LAITON)
  for j in range(10):q=j*pi/5;m.boule((cos(q)*.136,.093,sin(q)*.136),(.006,.006,.006),a.CL,a.LAITON,10,6)
 elif kind=='boxhandle':
  for x in(-.10,.10):box(m,x,0,0,.064,.03,.075,a.DK,a.LAITON,.007)
  m.courbe([(-.10,.029,0),(-.08,.095,0),(0,.11,0),(.08,.095,0),(.10,.029,0)],.010,cc,a.LAITON,10)
 elif kind=='pearbank':
  turned(m,[(0,.058),(.03,.094),(.075,.117),(.13,.105),(.18,.063),(.205,.030),(.212,.023)],cc,a.GRÈS)
  m.poutre((0,.207,0),(.012,.245,0),.011,a.CL)
  box(m,0,.213,0,.045,.005,.009,a.DK,a.GRÈS,.002)
 elif kind=='ribjar':
  turned(m,[(0,.083),(.021,.11),(.12,.11),(.15,.102)],cc,a.GRÈS)
  turned(m,[(.15,.115),(.17,.115),(.19,.084),(.203,.02)],a.CL,a.GRÈS)
  for j in range(8):q=j*pi/4;m.poutre((0,.204,0),(cos(q)*.079,.189,sin(q)*.079),.006,cc)
 elif kind=='widecarafe':
  turned(m,[(0,.114),(.028,.12),(.09,.11),(.14,.07),(.21,.045),(.24,.055),(.24,.044),(.21,.034),(.035,.10)],cc,a.GRÈS)
  ring(m,.065,.114,.109,.009,a.CL,a.GRÈS,26)
 elif kind=='foldmittens':
  for x in(-.068,.068):
   m.boule((x,.035,0),(.052,.035,.086),cc,a.ÉTOFFE,20,12)
   m.boule((x-.040,.029,.035),(.022,.029,.037),cc,a.ÉTOFFE,14,8)
   box(m,x,.014,-.068,.08,.04,.05,a.CL,a.ÉTOFFE,.009)
 elif kind=='fringeband':
  box(m,0,0,0,.31,.031,.18,cc,a.ÉTOFFE,.012)
  for x in(-.10,0,.10):box(m,x,.031,0,.009,.005,.18,a.CL,a.ÉTOFFE,.002)
  for j in range(9):x=-.12+j*.03;m.poutre((x,.015,.09),(x,.01,.134),.004,a.CL)
 elif kind=='cornerlinen':
  box(m,0,0,0,.31,.033,.24,cc,a.ÉTOFFE,.015)
  for x in(-1,1):
   for z in(-1,1):m.poutre((x*.082,.033,z*.095),(x*.12,.036,z*.055),.006,a.CL)
 elif kind=='menustand':
  box(m,0,0,0,.22,.035,.18,a.DK)
  for x in(-.083,.083):m.poutre((x,.035,-.065),(x,.25,.04),.024,cc)
  box(m,0,.08,.056,.19,.16,.031,cc)
  for j in range(4):box(m,0,.112+j*.033,.073,.12,.005,.003,a.CL,a.ÉTOFFE,.001)
 elif kind=='pocketjournal':
  a.livre(m,.27,.31,.067,cc,i);box(m,0,.066,.055,.21,.019,.15,a.DK,a.ÉTOFFE,.006)
  for j in range(3):box(m,-.07+j*.06,.084,.085,.045,.005,.078,a.CL,a.ÉTOFFE,.001)
 elif kind=='fabricletter':
  box(m,0,0,0,.28,.033,.21,a.CL,a.ÉTOFFE,.007)
  for x in(-.075,.075):m.poutre((x,.034,-.09),(-x,.035,.09),.005,cc)
  m.fut((0,.038,0),(0,.05,0),.024,.025,a.DK,a.GRÈS,16)
 elif kind=='mossbowl':
  turned(m,[(0,.08),(.03,.12),(.11,.14),(.12,.135),(.12,.123),(.094,.11),(.032,.068)],cc,a.GRÈS)
  for j in range(5):q=j*2*pi/5;m.boule((cos(q)*.065,.079,sin(q)*.065),(.03,.035,.03),a.MAT,a.GRÈS,14,8)
  m.boule((0,.105,0),(.044,.045,.041),a.CL,a.GRÈS,16,10)
 elif kind=='rippleplanter':
  turned(m,[(0,.08),(.022,.11),(.06,.123),(.08,.113),(.10,.128),(.12,.118),(.14,.134),(.15,.132),(.15,.118),(.12,.11),(.035,.074)],cc,a.GRÈS)
 elif kind=='herbcrate':
  box(m,0,0,0,.31,.038,.23,a.DK)
  for x in(-.14,.14):box(m,x,.037,0,.025,.089,.23,cc)
  for z in(-.102,.102):box(m,0,.037,z,.27,.089,.025,cc)
  for j in range(5):x=-.10+j*.05;m.poutre((x,.052,-.07),(x,.12,.075),.008,a.CL);m.boule((x,.12,.075),(.018,.014,.025),a.MAT,a.ÉTOFFE,10,6)
 elif kind=='seedroll':
  ring(m,0,.112,.053,.045,cc,a.GRÈS,28)
  for j in range(12):q=j*pi/6;m.boule((cos(q)*.087,.047,sin(q)*.087),(.007,.005,.010),a.CL,a.GRÈS,10,6)
 elif kind=='cakebasket':
  turned(m,[(0,.095),(.02,.12),(.10,.14),(.11,.139),(.11,.126),(.095,.12),(.028,.09)],cc,a.BOIS)
  for j in range(3):x=-.062+j*.062;m.fut((x,.045,0),(x,.085,0),.032,.034,a.CL,a.GRÈS,18)
  m.courbe([(-.12,.10,0),(0,.19,0),(.12,.10,0)],.011,a.DK,a.BOIS,8)
 elif kind=='creamjar':
  turned(m,[(0,.063),(.02,.084),(.084,.093),(.10,.092),(.10,.079),(.08,.071),(.024,.052)],cc,a.GRÈS)
  m.fut((0,.057,0),(0,.083,0),.067,.07,a.CL,a.GRÈS,22)
  m.boule((.02,.087,0),(.025,.014,.023),a.MAT,a.GRÈS,14,8)
 elif kind=='spectaclecase':
  box(m,0,0,0,.29,.069,.14,cc,a.ÉTOFFE,.027)
  box(m,0,.067,0,.26,.022,.13,a.DK,a.ÉTOFFE,.013)
  m.courbe([(-.11,.087,.045),(0,.094,.06),(.11,.087,.045)],.004,a.CL,a.ÉTOFFE,7)
 elif kind=='wriststrap':
  m.courbe([(cos(j*pi/12)*(.045+j*.001),.016,sin(j*pi/12)*(.045+j*.001))for j in range(40)],.014,cc,a.ÉTOFFE,8)
  box(m,-.105,0,0,.052,.025,.038,a.CL,a.ÉTOFFE,.007)
 elif kind=='cornercase':
  box(m,0,0,0,.29,.048,.22,cc,a.ÉTOFFE,.014)
  for x in(-.105,.105):
   for z in(-.075,.075):box(m,x,.048,z,.055,.012,.055,a.DK,a.ÉTOFFE,.006)
 elif kind=='woodturtle':
  m.boule((0,.052,0),(.096,.052,.068),cc,a.BOIS,24,12)
  m.boule((.102,.038,0),(.036,.029,.028),a.CL,a.BOIS,16,10)
  for x in(-.055,.055):
   for z in(-.06,.06):m.boule((x,.021,z),(.025,.02,.026),a.CL,a.BOIS,12,8)
  m.courbe([(-.085,.024,0),(-.126,.018,0)],.010,cc,a.BOIS,7)
 elif kind=='flowermedal':
  m.fut((0,0,0),(0,.029,0),.113,.113,cc,a.GRÈS,24)
  for j in range(5):q=j*2*pi/5;m.boule((cos(q)*.056,.036,sin(q)*.056),(.036,.010,.030),a.CL,a.GRÈS,14,8)
  m.boule((0,.043,0),(.025,.012,.025),a.MAT,a.GRÈS,12,8)
 elif kind=='raindrops':
  box(m,0,0,0,.27,.034,.19,a.DK)
  m.poutre((0,.034,0),(0,.27,0),.017,cc)
  m.poutre((-.11,.27,0),(.11,.27,0),.013,a.CL)
  for j,x in enumerate((-.09,0,.09)):
   y=.07+j*.032;m.poutre((x,.27,0),(x,y+.055,0),.004,a.DK)
   m.boule((x,y+.035,0),(.023,.035,.021),cc,a.ÉMAIL,16,10)
 elif kind=='towelrings':
  box(m,0,0,0,.26,.034,.17,a.DK)
  for x in(-.09,.09):
   m.poutre((x,.033,0),(x,.19,0),.020,cc)
   m.courbe([(x+cos(j*pi/12)*.045,.15+sin(j*pi/12)*.045,0)for j in range(25)],.009,a.CL,a.BOIS,7)
 elif kind=='sewingcase':
  box(m,0,0,0,.31,.038,.23,a.DK)
  for x in(-.14,0,.14):box(m,x,.037,0,.024,.075,.22,cc)
  for z in(-.10,.10):box(m,0,.037,z,.28,.075,.022,cc)
  for j in range(2):x=-.09+j*.18;m.fut((x,.037,0),(x,.095,0),.027,.027,a.CL,a.ÉTOFFE,16)
 elif kind=='sewnbasket':
  turned(m,[(0,.087),(.025,.11),(.13,.135),(.15,.133),(.15,.12),(.13,.117),(.032,.076)],cc,a.BOIS)
  for x in(-1,1):m.courbe([(x*.115,.13,-.04),(x*.15,.18,0),(x*.115,.13,.04)],.012,a.CL,a.ÉTOFFE,8)
  for y in(.055,.105):ring(m,y,.115+y*.12,.110+y*.12,.008,a.CL,a.BOIS)
 else:return e.item(m,kind,i,mode)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v14,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v14,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v14,k,v)
def construire_candidat(row,role_index,seed):return _scoped(v14.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v14.run,row,role_index,seed)
