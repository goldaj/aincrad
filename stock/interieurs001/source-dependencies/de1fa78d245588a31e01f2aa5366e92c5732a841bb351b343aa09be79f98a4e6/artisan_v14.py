"""Catalogue 14: artisanat de petite série, trois nouvelles formes de banc.
Les postes de séchage, montage et tri diffèrent par structure et usage.
"""
import artisan_v1 as a
import artisan_v5 as e
import artisan_v8 as v8
import artisan_v9 as v9
import artisan_v11 as v11
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
PROFILES=(
 ('wood','Atelier des ronds de table à deux niveaux','tierstand',('604b35','c8af85','84967d','b9a573','e4ddcb','ab9e8d'),'lathe'),
 ('wood','Atelier des petits cadres de miroir à socle','mirrorfoot',('544537','c7b397','879389','b3a78a','e0ded1','a9a197'),'fitting'),
 ('wood','Atelier des supports de cartes de visite','cardrack',('584a38','c1af88','86917c','b3a27a','e1ddc8','a8a18e'),'sorting'),
 ('metal','Atelier des petites coupes à manche','handlecup',('484039','b8a78d','8b9682','b5a381','dedbc9','a69c89'),'anvil'),
 ('metal','Atelier des plaquettes de porte gravées','doorplaque',('4b4542','baaea1','8d9792','b1a397','deded6','a49f97'),'fitting'),
 ('metal','Atelier des crochets pour paniers suspendus','basketloop',('4a453d','c1b09a','87988a','b7a792','dfdfd1','a5a18e'),'anvil'),
 ('ceramic','Atelier des petites cruchettes à bec large','broadspout',('64503e','c9b397','88957f','baa78e','e3ddcf','a9a38e'),'wheel'),
 ('ceramic','Atelier des saucières à pied ovale','ovalboat',('675341','c9ba99','8a9685','bba98a','e4dfd1','aba58f'),'drying'),
 ('ceramic','Atelier des terrines à double oreille','terrine',('5d4940','c6b197','929483','b7a78e','e3dfd1','aba398'),'wheel'),
 ('cloth','Atelier des bandes de ceinture tissées','wovenbelt',('574447','c4b1a3','958c92','b8a0a4','e4ddde','b0a2a8'),'loom'),
 ('cloth','Atelier des petites capuches pliées','foldhood',('53504f','c4b4aa','899697','b0a5a3','e2dedb','a6a6a4'),'fitting'),
 ('cloth','Atelier des coussins brodés à bord roulé','rollcushion',('5e4647','c6ac9c','9a878b','b69d98','e5dad7','b09e9f'),'loom'),
 ('paper','Atelier des registres à coins renforcés','cornerledger',('4f493b','c6b99b','859381','b3a982','dfdfce','a5a18d'),'press'),
 ('paper','Atelier des feuillets à marques de ruban','ribbonleaf',('54483c','c7b497','8e947f','b6a57d','e1ddca','aaa18c'),'drying'),
 ('paper','Atelier des rouleaux dans leurs gaines','scrolltube',('514638','c2ad87','849079','b5a076','ddd9c6','a69e87'),'sorting'),
 ('garden','Atelier des cloches de protection végétale','plantbell',('536148','c1c298','849b7b','b2b184','dce3cc','a4a98e'),'rack'),
 ('garden','Atelier des supports de bouquets secs','dryflowers',('54604a','c4c0a0','869a80','b0ad89','dfe3d1','a4ac99'),'drying'),
 ('garden','Atelier des godets à semis compartimentés','seedcells',('4d5a48','c1bf9c','819785','acab8f','dfe3d3','a0a89c'),'sorting'),
 ('food','Atelier des biscuits à spirale de sucre','spiralcookie',('694b36','d0ae7d','a18e70','c79e70','e9d8bd','b39f86'),'drying'),
 ('food','Atelier des miches à croûte quadrillée','gridloaf',('6a4c37','d1af81','938f69','c7a271','eadcc3','b29e88'),'assembly'),
 ('food','Atelier des coupes à compote','compotecup',('624935','c8b787','88997b','baa67c','e2deca','aaa089'),'sorting'),
 ('leather','Atelier des bourses à boucle latérale','loopwallet',('504239','c1a684','87917d','b39c78','e0d9c8','a79e86'),'fitting'),
 ('leather','Atelier des petites bandes de réparation de botte','patchstrap',('574338','c4a785','8c927d','b39e7a','e3dac7','ad9e88'),'assembly'),
 ('leather','Atelier des couvre-carnets à passants','bookcover',('514438','c1aa89','849381','b19f81','e0dbcb','a79e89'),'fitting'),
 ('decor','Atelier des figurines de hérissons en bois','woodhedgehog',('62523c','c7b58d','839672','b9a679','e4dfc9','a9a28d'),'lathe'),
 ('decor','Atelier des petits rosetons en terre cuite','clayrose',('604439','c9aa8b','948a79','bba177','e5daca','afa189'),'wheel'),
 ('decor','Atelier des petites chaînettes de feuilles','leafchain',('4d5846','bcbf9b','849879','a9ac8a','dce2d2','a1a896'),'drying'),
 ('home','Atelier des porte-verres à trois branches','glassstand',('594b3d','c4b294','859584','b6a58a','e1ddcd','a8a298'),'lathe'),
 ('home','Atelier des corbeilles de réparation domestique','mendingbasket',('584b39','c0b087','84917d','b4a178','e0ddca','a6a18b'),'sorting'),
 ('home','Atelier des range-livres avec façade basse','lowbookbox',('5b4b37','c6af82','82937a','b9a37a','e1dcc7','a9a08c'),'assembly'),
)
CATALOGUE=tuple((name,f'v14:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='tierstand':
  turned(m,[(0,.095),(.025,.11),(.035,.045),(.10,.027),(.13,.14),(.155,.14),(.18,.032),(.24,.027),(.255,.10),(.275,.10)],cc,a.BOIS)
 elif kind=='mirrorfoot':
  box(m,0,0,0,.24,.035,.15,a.DK)
  m.poutre((0,.034,0),(0,.22,0),.035,cc)
  with m.repere(0,.22,0):
   m.courbe([(cos(j*pi/12)*.10,sin(j*pi/12)*.12,0)for j in range(25)],.016,cc,a.BOIS,9)
   m.fut((0,0,-.013),(0,0,.013),.083,.083,a.CL,a.ÉMAIL,26)
 elif kind=='cardrack':
  box(m,0,0,0,.29,.036,.20,a.DK)
  for z,y in ((-.055,.12),(.025,.085),(.075,.052)):box(m,0,.035,z,.26,y,.022,cc)
  for j in range(3):box(m,-.083+j*.083,.037,-.025,.067,.145,.012,a.CL,a.ÉTOFFE,.002)
 elif kind=='handlecup':
  turned(m,[(0,.065),(.021,.086),(.08,.11),(.09,.109),(.09,.095),(.077,.086),(.025,.058)],cc,a.LAITON)
  m.poutre((.10,.066,0),(.18,.075,0),.021,a.CL,a.LAITON)
 elif kind=='doorplaque':
  box(m,0,0,0,.29,.035,.19,cc,a.LAITON,.012)
  for x in(-.10,.10):m.fut((x,.035,0),(x,.044,0),.015,.014,a.CL,a.LAITON,12)
  m.courbe([(-.06,.037,-.04),(0,.051,.035),(.06,.037,-.04)],.008,a.DK,a.LAITON,7)
 elif kind=='basketloop':
  for x in(-.065,.065):
   m.courbe([(x+cos(j*pi/10)*.050,.075+sin(j*pi/10)*.067,0)for j in range(-5,15)],.010,cc,a.LAITON,9)
 elif kind=='broadspout':
  a.shell_vase(m,.11,.17,cc,a.GRÈS,1)
  m.courbe([(-.09,.135,0),(-.13,.14,0),(-.164,.166,0)],.017,a.CL,a.GRÈS,10)
 elif kind=='ovalboat':
  box(m,0,0,0,.15,.035,.09,a.DK,a.GRÈS,.019)
  m.boule((0,.072,0),(.15,.040,.076),cc,a.GRÈS,26,12)
  m.courbe([(-.13,.084,0),(-.167,.11,0),(-.168,.075,0)],.012,a.CL,a.GRÈS,8)
 elif kind=='terrine':
  turned(m,[(0,.08),(.025,.12),(.09,.14),(.12,.135),(.12,.120),(.09,.111),(.025,.07)],cc,a.GRÈS)
  for x in(-1,1):m.courbe([(x*.123,.085,0),(x*.18,.092,0),(x*.16,.05,0),(x*.126,.055,0)],.011,a.CL,a.GRÈS,8)
 elif kind=='wovenbelt':
  box(m,0,0,0,.32,.022,.11,cc,a.ÉTOFFE,.008)
  for j in range(8):x=-.135+j*.038;m.poutre((x,.024,-.045),(x+.018,.025,.045),.005,a.CL)
  box(m,.136,.021,0,.035,.018,.11,a.DK,a.ÉTOFFE,.005)
 elif kind=='foldhood':
  box(m,0,0,0,.24,.067,.23,cc,a.ÉTOFFE,.026)
  m.courbe([(-.10,.069,.08),(0,.10,.10),(.10,.069,.08)],.012,a.CL,a.ÉTOFFE,9)
  for x in(-.08,.08):m.courbe([(x,.07,.07),(x,.033,.14),(x+.025,.02,.15)],.005,a.DK,a.ÉTOFFE,7)
 elif kind=='rollcushion':
  m.boule((0,.065,0),(.145,.065,.09),cc,a.ÉTOFFE,24,14)
  for x in(-.105,.105):m.courbe([(x,.065+cos(j*pi/12)*.045,sin(j*pi/12)*.061)for j in range(25)],.007,a.CL,a.ÉTOFFE,7)
 elif kind=='cornerledger':
  a.livre(m,.28,.32,.072,cc,i)
  for x in(-.105,.105):
   for z in(-.13,.13):box(m,x,.071,z,.050,.009,.05,a.DK,a.ÉTOFFE,.005)
 elif kind=='ribbonleaf':
  for j in range(3):box(m,j*.005,j*.015,0,.29,.015,.22,a.CL,a.ÉTOFFE,.003)
  box(m,-.07,.045,0,.035,.007,.22,cc,a.ÉTOFFE,.003)
  m.courbe([(-.07,.048,.095),(-.10,.05,.13),(-.07,.025,.16)],.006,cc,a.ÉTOFFE,7)
 elif kind=='scrolltube':
  for j in range(2):
   x=-.07+j*.14;m.fut((x,.045,-.13),(x,.045,.13),.044,.044,cc,a.BOIS,20)
   m.fut((x,.045,.13),(x,.045,.15),.049,.049,a.CL,a.BOIS,20)
 elif kind=='plantbell':
  turned(m,[(0,.12),(.04,.119),(.12,.090),(.18,.048),(.19,.035),(.19,.025),(.15,.034),(.035,.106),(0,.108)],cc,a.GRÈS)
  m.boule((0,.202,0),(.019,.017,.019),a.CL,a.GRÈS,14,8)
 elif kind=='dryflowers':
  box(m,0,0,0,.24,.03,.19,a.DK)
  for j in range(3):
   x=-.075+j*.075;m.poutre((x,.03,0),(x,.23,0),.008,a.CL);m.boule((x,.23,0),(.028,.018,.026),cc,a.ÉTOFFE,12,8)
 elif kind=='seedcells':
  box(m,0,0,0,.29,.028,.22,a.DK)
  for x in(-.09,.09):
   for z in(-.065,.065):
    with m.repere(x,.027,z):turned(m,[(0,.035),(.06,.05),(.074,.05),(.074,.043),(.06,.042),(.009,.028)],cc,a.GRÈS)
 elif kind=='spiralcookie':
  m.fut((0,0,0),(0,.035,0),.107,.108,cc,a.GRÈS,24)
  m.courbe([(cos(j*pi/12)*(.018+j*.0017),.037,sin(j*pi/12)*(.018+j*.0017))for j in range(42)],.004,a.CL,a.GRÈS,7)
 elif kind=='gridloaf':
  m.boule((0,.066,0),(.15,.066,.085),cc,a.GRÈS,24,14)
  for x in(-.07,0,.07):m.courbe([(x,.105,-.05),(x,.133-.10*abs(x),0),(x,.105,.05)],.006,a.CL,a.GRÈS,7)
 elif kind=='compotecup':
  turned(m,[(0,.063),(.025,.09),(.09,.12),(.109,.12),(.109,.108),(.076,.09),(.025,.054)],cc,a.GRÈS)
  m.fut((0,.065,0),(0,.092,0),.086,.092,a.MAT,a.GRÈS,22)
  for j in range(3):q=j*2*pi/3;m.boule((cos(q)*.045,.098,sin(q)*.045),(.024,.012,.02),a.CL,a.GRÈS,12,8)
 elif kind=='loopwallet':
  box(m,0,0,0,.24,.065,.22,cc,a.ÉTOFFE,.021);box(m,0,.064,.05,.24,.026,.13,a.DK,a.ÉTOFFE,.012)
  m.courbe([(.107,.075,.05),(.156,.074,.05),(.156,.05,0),(.116,.05,0)],.008,a.CL,a.LAITON,8)
 elif kind=='patchstrap':
  for j in range(3):box(m,-.085+j*.085,0,0,.066,.024,.22,cc,a.ÉTOFFE,.009)
  for x in(-.085,0,.085):
   for z in(-.07,0,.07):box(m,x,.024,z,.029,.004,.009,a.CL,a.ÉTOFFE,.001)
 elif kind=='bookcover':
  box(m,0,0,0,.29,.044,.23,cc,a.ÉTOFFE,.011)
  for x in(-.11,.11):box(m,x,.044,0,.035,.014,.23,a.DK,a.ÉTOFFE,.005)
  m.courbe([(-.12,.041,-.10),(0,.055,-.10),(.12,.041,-.10)],.005,a.CL,a.ÉTOFFE,7)
 elif kind=='woodhedgehog':
  m.boule((0,.061,0),(.11,.061,.067),cc,a.BOIS,24,12)
  m.boule((.093,.055,0),(.043,.031,.038),a.CL,a.BOIS,16,10)
  for j in range(7):q=j*pi/8;m.taille_douce((-.06+.06*cos(q),.113,.050*sin(q)),(.025,.04,.025),a.DK,a.BOIS,coupe=.008)
 elif kind=='clayrose':
  m.fut((0,0,0),(0,.03,0),.115,.115,cc,a.GRÈS,26)
  for j in range(6):q=j*pi/3;m.boule((cos(q)*.065,.034,sin(q)*.065),(.029,.012,.028),a.CL,a.GRÈS,16,8)
  m.boule((0,.04,0),(.029,.012,.029),a.MAT,a.GRÈS,14,8)
 elif kind=='leafchain':
  m.courbe([(-.13+j*.026,.025+sin(j*pi/10)*.025,0)for j in range(11)],.006,a.DK,a.ÉTOFFE,7)
  for j in range(5):x=-.10+j*.05;m.boule((x,.028,(-1)**j*.04),(.026,.012,.018),cc,a.ÉTOFFE,14,8)
 elif kind=='glassstand':
  turned(m,[(0,.10),(.025,.105),(.04,.042),(.20,.022)],cc,a.BOIS)
  for j in range(3):q=j*2*pi/3;m.poutre((0,.197,0),(cos(q)*.115,.218,sin(q)*.115),.019,a.CL)
 elif kind=='mendingbasket':
  turned(m,[(0,.09),(.027,.12),(.13,.145),(.15,.14),(.15,.127),(.13,.12),(.03,.084)],cc,a.BOIS)
  for j in range(3):x=-.066+j*.066;m.fut((x,.095,-.045),(x,.095,.045),.025,.025,a.CL,a.ÉTOFFE,16)
  m.courbe([(-.12,.13,0),(0,.23,0),(.12,.13,0)],.013,a.DK,a.BOIS,8)
 elif kind=='lowbookbox':
  box(m,0,0,0,.31,.033,.22,cc)
  for x in(-.143,.143):box(m,x,.032,0,.024,.12,.22,a.DK)
  for j in range(3):box(m,-.09+j*.09,.033,-.03,.076,.14,.12,a.CL,a.ÉTOFFE,.005)
  box(m,0,.032,.10,.30,.055,.022,cc)
 else:return e.item(m,kind,i,mode)
_hero_orig=v9.hero
def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);typ=PROFILES[idx][4];prod=a.ROLE[2];k=a.ART_SEED
 if typ not in ('drying','fitting','sorting'):return _hero_orig(m)
 w=2.04+.06*(k%3);p=1.04+.04*(k%2);h=.96;a.table_support(m,w,p,h,k)
 if typ=='drying':
  for x in(-.75,.12):m.poutre((x,h,-.26),(x,1.76,-.26),.072,a.DK)
  for y in(1.24,1.66):
   for z in(-.39,-.15):m.poutre((-.75,y,z),(.12,y,z),.045,a.CL)
   for j in range(6):x=-.72+j*.16;m.poutre((x,y,-.39),(x,y,-.15),.025,a.CL)
   with m.repere(-.32,y+.024,-.26):item(m,prod,2,k)
 elif typ=='fitting':
  box(m,-.40,h,-.14,.65,.075,.45,a.DK)
  for x in(-.68,-.12):m.poutre((x,h+.07,-.29),(x,1.63,-.29),.075,a.DK)
  m.poutre((-.68,1.63,-.29),(-.12,1.63,-.29),.085,a.CL)
  box(m,-.40,h+.075,-.12,.46,.05,.28,a.CL)
  with m.repere(-.40,h+.125,-.12):item(m,prod,4,k)
  for x in(-.61,-.19):box(m,x,h+.13,-.12,.065,.13,.25,a.DK)
 elif typ=='sorting':
  box(m,-.39,h,-.12,.80,.045,.52,a.DK)
  for x in(-.78,-.39,0):box(m,x,h+.044,-.12,.022,.11,.51,a.CL)
  for z in(-.37,.13):box(m,-.39,h+.044,z,.80,.11,.025,a.CL)
  for x in(-.60,-.18):
   with m.repere(x,h+.045,-.10):item(m,prod,5,k)
 v8.work_tools(m,fam,-.43,h,.30)
 with m.repere(.47,h,.12):item(m,prod,2,k)
 box(m,.5,.30,0,.66,.36,.50,a.DK);box(m,.5,.385,.25,.58,.19,.026,a.CL);box(m,.5,.47,.268,.10,.025,.017,a.ACC,a.LAITON,.005)
 box(m,0,h-.19,p*.39,w*.80,.065,.062,a.DK)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v11,k)for k in keys);old=v9.hero
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v11,k,v)
 v9.hero=hero
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v11,k,v)
  v9.hero=old
def construire_candidat(row,role_index,seed):return _scoped(v11.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v11.run,row,role_index,seed)
