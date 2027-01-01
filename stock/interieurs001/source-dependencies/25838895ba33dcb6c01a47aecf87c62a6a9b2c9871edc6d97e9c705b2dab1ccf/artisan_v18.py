"""Catalogue 18: artisanat, archetypes de lumière de travail/vente/foyer.
Fixtures role-specific, modest warm focal contrast, unchanged mounting and routes.
"""
import artisan_v1 as a
import artisan_v5 as e
import artisan_v17 as v17
from artisan_v2 import box,turned,ring
from math import sin,cos,pi,hypot
_private_item=v17.item
PROFILES=(
 ('wood','Atelier des fabricants de casiers de tasses à poser','cupcubicle',('5c4936','c5b18a','927354','b8a678','dcd2c2','958571'),'fitting'),
 ('wood','Atelier des tourneurs de petits rouleaux à décor','carvedroller',('624d38','c8af85','788d79','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Atelier des menuisiers de plateaux à volets','flaptray',('5a493a','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Atelier des réparateurs de pieds de tasses','stemcup',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Atelier des fabricants de petits marqueurs de porte','doorbadge',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Atelier des montures de coupelles à anse','bowlholder',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Atelier des potiers de bols à bord dentelé','scallopbowl',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Atelier des potiers de vases à double renflement','doublevase',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Atelier des coupelles à motifs de galets','pebbleplate',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Atelier des étuis de voyage en tissu gaufré','quiltcase',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Atelier des petits rubans à nœud double','doublebow',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Atelier des serviettes de table à liseré','edgenapkin',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Atelier des reliures de carnets à trois onglets','tabbook',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Atelier des petits carnets de comptes à spirale de fil','threadbook',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Atelier des petits supports de reçus pliés','receiptstand',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Atelier des semis à coupelles jumelles','twinseed',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Atelier des jardinières à côtés tressés','braidplanter',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Atelier des contenants de bulbes à poser','bulbpot',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Atelier des pains de table à motif de feuille','leafbread',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Atelier des pâtisseries en forme de lune','mooncakes',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Atelier des petits plats de fruits en tranches','fruitslices',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Atelier des petits protège-poignets en cuir souple','wristpad',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Atelier des étuis de carnet à rabats croisés','crosscover',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Atelier des gaines de pinceau de voyage','brushcase',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Atelier des figurines de petits canards sculptés','woodduck',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Atelier des médaillons à motifs de gouttes','dropmedal',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Atelier des mobiles de feuilles à deux bras','leafmobile',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Atelier des supports de brosses à double rang','doublebrush',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Atelier des porte-linge à support en X','crosslinen',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Atelier des plateaux de repas à petits pieds','mealstand',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
CATALOGUE=tuple((name,f'v18:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='cupcubicle':
  box(m,0,0,0,.29,.034,.22,a.DK)
  for x in(-.13,0,.13):box(m,x,.033,0,.022,.13,.22,cc)
  box(m,0,.162,0,.29,.029,.22,a.CL)
  for x in(-.065,.065):
   with m.repere(x,.034,0):turned(m,[(0,.035),(.06,.046),(.07,.046),(.07,.038),(.011,.026)],a.CL,a.GRÈS,18)
 elif kind=='carvedroller':
  m.fut((-.10,.057,0),(.10,.057,0),.057,.057,cc,a.BOIS,24)
  for x in(-.075,-.025,.025,.075):m.courbe([(x,.057+cos(j*pi/10)*.057,sin(j*pi/10)*.057)for j in range(21)],.004,a.CL,a.BOIS,7)
  for x in(-1,1):m.poutre((x*.10,.057,0),(x*.16,.057,0),.019,a.DK)
 elif kind=='flaptray':
  box(m,0,0,0,.28,.035,.20,a.DK)
  for x in(-.128,.128):box(m,x,.034,0,.024,.07,.20,cc)
  box(m,0,.034,-.088,.26,.07,.024,a.CL)
  box(m,0,.034,.11,.26,.025,.06,cc,a.BOIS,.007)
 elif kind=='stemcup':
  turned(m,[(0,.065),(.019,.069),(.024,.031),(.08,.02),(.12,.068),(.155,.086),(.16,.083),(.16,.072),(.14,.064),(.09,.021)],cc,a.LAITON)
 elif kind=='doorbadge':
  m.fut((0,0,0),(0,.026,0),.105,.105,cc,a.LAITON,24)
  m.poutre((-.07,.031,0),(.07,.031,0),.010,a.CL,a.LAITON)
  for x in(-.045,.045):m.boule((x,.039,0),(.015,.006,.015),a.DK,a.LAITON,12,8)
 elif kind=='bowlholder':
  for x in(-.09,.09):
   box(m,x,0,0,.054,.03,.12,a.DK,a.LAITON,.006)
   m.courbe([(x,.03,-.05),(x,.105,0),(x,.03,.05)],.012,cc,a.LAITON,8)
  m.poutre((-.09,.06,-.045),(.09,.06,-.045),.012,a.CL,a.LAITON)
 elif kind=='scallopbowl':
  turned(m,[(0,.075),(.025,.11),(.09,.13),(.10,.13),(.10,.117),(.085,.113),(.026,.066)],cc,a.GRÈS)
  for j in range(10):q=j*pi/5;m.boule((cos(q)*.125,.102,sin(q)*.125),(.012,.008,.012),a.CL,a.GRÈS,10,6)
 elif kind=='doublevase':
  turned(m,[(0,.064),(.022,.086),(.077,.105),(.115,.065),(.158,.087),(.195,.058),(.22,.047),(.22,.036),(.19,.035),(.029,.053)],cc,a.GRÈS)
 elif kind=='pebbleplate':
  turned(m,[(0,.075),(.02,.12),(.08,.14),(.09,.137),(.09,.124),(.075,.118),(.022,.066)],cc,a.GRÈS)
  for j in range(5):q=j*2*pi/5;m.boule((cos(q)*.084,.071,sin(q)*.084),(.018,.012,.017),a.CL,a.ÉMAIL,12,8)
 elif kind=='quiltcase':
  box(m,0,0,0,.28,.071,.21,cc,a.ÉTOFFE,.021)
  for j in range(4):box(m,-.105+j*.07,.071,0,.007,.004,.19,a.CL,a.ÉTOFFE,.002)
 elif kind=='doublebow':
  box(m,0,0,0,.25,.02,.08,a.DK,a.ÉTOFFE,.006)
  for x in(-.045,.045):m.boule((x,.035,0),(.047,.032,.024),cc,a.ÉTOFFE,16,10)
  m.boule((0,.037,0),(.022,.023,.024),a.CL,a.ÉTOFFE,14,8)
 elif kind=='edgenapkin':
  box(m,0,0,0,.29,.028,.22,cc,a.ÉTOFFE,.009)
  for z in(-.087,.087):box(m,0,.028,z,.25,.004,.008,a.CL,a.ÉTOFFE,.002)
  for x in(-.12,.12):box(m,x,.028,0,.008,.004,.17,a.CL,a.ÉTOFFE,.002)
 elif kind=='tabbook':
  a.livre(m,.27,.30,.064,cc,i)
  for j,z in enumerate((-.09,0,.09)):box(m,.133,.035,z,.036,.006,.028,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,.002)
 elif kind=='threadbook':
  box(m,0,0,0,.27,.054,.22,a.CL,a.ÉTOFFE,.007)
  for j in range(6):z=-.09+j*.036;m.courbe([(-.128,.009,z),(-.143,.025,z),(-.128,.045,z)],.004,cc,a.ÉTOFFE,7)
 elif kind=='receiptstand':
  box(m,0,0,0,.23,.034,.19,a.DK)
  for x in(-.09,.09):m.poutre((x,.033,-.07),(x,.18,.065),.022,cc)
  box(m,0,.065,.074,.21,.115,.019,a.CL)
  for j in range(4):box(m,0,.08+j*.025,.085,.155,.003,.003,a.DK,a.ÉTOFFE,.001)
 elif kind=='twinseed':
  box(m,0,0,0,.29,.034,.18,a.DK)
  for x in(-.07,.07):
   with m.repere(x,.033,0):turned(m,[(0,.043),(.06,.056),(.072,.056),(.072,.047),(.059,.045),(.008,.035)],cc,a.GRÈS,20)
   m.poutre((x,.067,0),(x,.14,0),.006,a.CL);m.boule((x,.14,0),(.022,.012,.017),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='braidplanter':
  turned(m,[(0,.09),(.024,.12),(.13,.135),(.15,.134),(.15,.120),(.13,.116),(.029,.082)],cc,a.BOIS)
  for y in(.04,.085,.13):ring(m,y,.122+y*.10,.114+y*.10,.008,a.CL,a.BOIS)
 elif kind=='bulbpot':
  turned(m,[(0,.073),(.023,.104),(.10,.119),(.12,.116),(.12,.103),(.096,.093),(.024,.062)],cc,a.GRÈS)
  for j in range(3):q=j*2*pi/3;m.boule((cos(q)*.047,.082,sin(q)*.047),(.033,.035,.032),a.CL,a.GRÈS,16,10)
 elif kind=='leafbread':
  m.boule((0,.065,0),(.14,.065,.085),cc,a.GRÈS,24,14)
  m.courbe([(-.095,.10,0),(0,.133,0),(.095,.10,0)],.005,a.CL,a.GRÈS,7)
  for x in(-.055,0,.055):m.poutre((x,.13-.15*abs(x),0),(x+.025,.115,.04),.004,a.CL,a.GRÈS)
 elif kind=='mooncakes':
  for x in(-.075,.075):
   m.courbe([(x+cos(j*pi/10)*.052,.027,sin(j*pi/10)*.052)for j in range(2,18)],.026,cc,a.GRÈS,10)
 elif kind=='fruitslices':
  turned(m,[(0,.075),(.018,.10),(.055,.13),(.066,.13),(.066,.119),(.052,.109),(.018,.065)],cc,a.GRÈS)
  for j in range(5):
   q=j*2*pi/5
   with m.repere(cos(q)*.065,.05,sin(q)*.065):m.fut((0,0,0),(0,.017,0),.031,.031,a.CL,a.GRÈS,16)
 elif kind=='wristpad':
  ring(m,0,.11,.076,.064,cc,a.ÉTOFFE,28)
  box(m,0,.063,.078,.075,.011,.036,a.CL,a.ÉTOFFE,.004)
 elif kind=='crosscover':
  box(m,0,0,0,.29,.052,.23,cc,a.ÉTOFFE,.015)
  for x in(-.08,.08):m.poutre((x,.052,-.09),(-x,.055,.09),.005,a.CL,a.ÉTOFFE)
 elif kind=='brushcase':
  box(m,0,0,0,.29,.042,.17,cc,a.ÉTOFFE,.012)
  for z in(-.045,.045):m.poutre((-.105,.044,z),(.11,.044,z),.010,a.CL);box(m,-.09,.043,z,.054,.02,.031,a.DK,a.BOIS,.006)
  box(m,.085,.052,0,.065,.014,.17,a.CL,a.ÉTOFFE,.005)
 elif kind=='woodduck':
  m.boule((0,.052,0),(.11,.052,.05),cc,a.BOIS,24,12)
  m.boule((.072,.115,0),(.042,.044,.035),a.CL,a.BOIS,18,10)
  m.taille_douce((.115,.11,0),(.05,.022,.03),a.MAT,a.BOIS,coupe=.007)
 elif kind=='dropmedal':
  m.fut((0,0,0),(0,.029,0),.113,.113,cc,a.GRÈS,26)
  for j in range(5):q=j*2*pi/5;m.boule((cos(q)*.055,.035,sin(q)*.055),(.018,.009,.027),a.CL,a.GRÈS,14,8)
 elif kind=='leafmobile':
  box(m,0,0,0,.27,.031,.18,a.DK);m.poutre((0,.03,0),(0,.265,0),.013,cc)
  for x in(-.09,.09):
   m.poutre((0,.265,0),(x,.235,0),.006,a.CL);m.poutre((x,.235,0),(x,.14,0),.004,a.DK);m.boule((x,.14,0),(.03,.017,.024),cc,a.ÉTOFFE,14,8)
 elif kind=='doublebrush':
  box(m,0,0,0,.27,.034,.19,a.DK)
  for x in(-.08,.08):
   m.poutre((x,.033,-.06),(x,.045,.075),.019,cc)
   for j in range(3):box(m,x,.034,-.06+j*.04,.055,.025,.014,a.CL,a.BOIS,.004)
 elif kind=='crosslinen':
  for z in(-.065,.065):
   m.poutre((-.10,0,z),(.095,.18,z),.020,a.DK);m.poutre((.10,0,z),(-.095,.18,z),.020,a.CL)
  box(m,0,.176,0,.20,.030,.17,cc,a.ÉTOFFE,.009)
 elif kind=='mealstand':
  for x in(-.104,.104):
   for z in(-.073,.073):box(m,x,0,z,.04,.055,.04,a.DK)
  box(m,0,.054,0,.29,.037,.22,cc,a.BOIS,.01)
  for x in(-.138,.138):box(m,x,.09,0,.023,.027,.20,a.CL)
 elif kind=='toolroll':return _private_item(m,kind,i,mode)
 else:return e.item(m,kind,i,mode)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v17,k)for k in keys);old_light=a.eclairer;old_suspend=a.suspension
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v17,k,v)
 def role_light(d,placed):
  def fitted(d,x,z,haut,plafond,**kw):
   lev=min(range(len(a.LEVELS)),key=lambda i:abs((a.LEVELS[i+1]-.304 if i+1<len(a.LEVELS) else a.LEVELS[i]+a.U-.15)-plafond))
   choices=[(hypot(x-px,z-pz),name)for ll,px,pz,name in placed if ll==lev]
   name=min(choices)[1] if choices else ''
   if lev==len(a.LEVELS)-1:
    teinte=('efcf9e','efd7b3','e8d4af')[a.ART_SEED%3];energy=1.28 if name in ('LitGardien','CoinFoyer'+str(lev)) else 1.38;radius=4.95
   elif name=='PosteMetier':
    teinte=('f0dfc0','f3e4ce','e8ddd0')[a.ART_SEED%3];energy=1.66;radius=5.25
   elif name in ('PiecesEtal','StockReserve'):
    teinte=('ebd0ab','f1d8b4','e7d9c0')[a.ART_SEED%3];energy=1.33;radius=5.05
   else:
    teinte='edd7b8';energy=1.45;radius=5.12
   return old_suspend(d,x,z,haut,plafond,**(kw|{'teinte':teinte,'niveau':energy,'rayon':radius,'mouvement':.12 if lev==len(a.LEVELS)-1 else .18}))
  a.suspension=fitted
  try:return old_light(d,placed)
  finally:a.suspension=old_suspend
 a.eclairer=role_light
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v17,k,v)
  a.eclairer=old_light;a.suspension=old_suspend
def construire_candidat(row,role_index,seed):return _scoped(v17.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v17.run,row,role_index,seed)
