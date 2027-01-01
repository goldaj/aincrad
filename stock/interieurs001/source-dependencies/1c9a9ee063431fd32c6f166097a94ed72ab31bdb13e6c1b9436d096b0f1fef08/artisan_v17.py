"""Catalogue 17: neutral architecture and private home furniture with three uses.
Original craft products, no copied models. All shop stock via V16's three fixtures.
"""
import artisan_v1 as a
import artisan_v5 as e
import artisan_v8 as v8
import artisan_v16 as v16
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
PROFILES=(
 ('wood','Atelier des artisans de dessous de plat à claire-voie','slattrivet',('5c4936','c5b18a','927354','b8a678','dcd2c2','958571'),'lathe'),
 ('wood','Atelier des fabricants de casiers à trois coins','triangularbin',('624d38','c8af85','788d79','b9a372','e1d8c8','9f8d77'),'fitting'),
 ('wood','Atelier des petits porte-bol démontables','bowlrest',('5a493a','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Atelier des artisans de tasses à oreille double','earcup',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Atelier des réparateurs de petits tamis','gridsieve',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Atelier des porte-anneaux décoratifs à galbe','ringpillar',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Atelier des petits pichets à pied à gradins','stepjug',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Atelier des coupes de service bicolores','splitdish',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Atelier des potiers de petites tasses hautes','tallmug',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Atelier des couturiers de coussins de banc courts','benchpad',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Atelier des tisserands de petits galons croisés','crossbraid',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Atelier des gardiens de réserves de linge plié','linenrolls',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Atelier des carnets de marché à deux rubans','tworibbon',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Atelier des enveloppes à protection de carton','cardletter',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Atelier des petits chevalets de notes','noteboard',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Atelier des coupelles à plantes rampantes','creepingpot',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Atelier des pépiniéristes de mini plantes','rootpot',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Atelier des contenants de fleurs à deux niveaux','flowertray',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Atelier des petits pains en grappe','grapeloaf',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Atelier des biscuits à petites alvéoles','honeycake',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Atelier des petites coupes de desserts aux noix','nutcream',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Atelier des réparateurs de petites sangles cousues','sewnstrap',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Atelier des garnitures de sacoche à trois poches','triplepouch',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Atelier des porte-outils domestiques à enroulement','toolroll',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Atelier des figurines de petits poissons sculptés','woodfish',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Atelier des médaillons à motifs de vagues','wavemedal',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Atelier des suspensions de petites étoiles textiles','starhanging',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Atelier des présentoirs de petites brosses rondes','roundbrush',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Atelier des coffrets pour soins quotidiens','carebox',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Atelier des plateaux de chevet à séparation','dividetray',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
CATALOGUE=tuple((name,f'v17:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 if kind=='slattrivet':
  for x in(-.095,.095):box(m,x,0,0,.033,.026,.22,a.DK)
  for j in range(5):box(m,0,.025,-.09+j*.045,.26,.022,.025,cc,a.BOIS,.004)
 elif kind=='triangularbin':
  box(m,0,0,0,.29,.035,.23,a.DK)
  for q in range(3):
   ang=q*2*pi/3;m.poutre((cos(ang)*.11,.034,sin(ang)*.10),(cos(ang)*.08,.14,sin(ang)*.075),.027,cc)
  for j in range(3):
   ang=j*2*pi/3;nxt=(j+1)*2*pi/3;m.poutre((cos(ang)*.10,.095,sin(ang)*.082),(cos(nxt)*.10,.095,sin(nxt)*.082),.025,a.CL)
 elif kind=='bowlrest':
  for x in(-.09,.09):
   box(m,x,0,0,.045,.045,.18,a.DK)
   m.courbe([(x,.043,-.07),(x,.105,0),(x,.043,.07)],.018,cc,a.BOIS,8)
  m.poutre((-.09,.06,-.07),(.09,.06,-.07),.022,a.CL)
 elif kind=='earcup':
  turned(m,[(0,.06),(.02,.08),(.09,.09),(.12,.09),(.12,.079),(.09,.077),(.021,.052)],cc,a.LAITON)
  for x in(-1,1):m.courbe([(x*.08,.09,0),(x*.12,.10,0),(x*.13,.06,0),(x*.08,.045,0)],.008,a.CL,a.LAITON,8)
 elif kind=='gridsieve':
  ring(m,0,.13,.115,.033,cc,a.LAITON,28)
  for j in range(9):x=-.10+j*.025;l=(.112*.112-x*x)**.5;m.poutre((x,.015,-l),(x,.015,l),.004,a.CL);m.poutre((-l,.022,x),(l,.022,x),.003,a.DK)
 elif kind=='ringpillar':
  turned(m,[(0,.09),(.022,.10),(.036,.058),(.06,.029),(.19,.022),(.205,.042)],cc,a.LAITON)
  for x in(-.065,.065):m.courbe([(x+cos(j*pi/10)*.038,.16+sin(j*pi/10)*.038,0)for j in range(21)],.006,a.CL,a.LAITON,8)
 elif kind=='stepjug':
  turned(m,[(0,.075),(.027,.075),(.027,.106),(.065,.106),(.13,.11),(.18,.047),(.225,.048),(.24,.056),(.24,.043),(.225,.035),(.037,.061)],cc,a.GRÈS)
  m.courbe([(.05,.20,0),(.13,.18,0),(.13,.105,0),(.10,.09,0)],.012,a.CL,a.GRÈS,8)
 elif kind=='splitdish':
  turned(m,[(0,.081),(.02,.12),(.08,.14),(.1,.14),(.1,.124),(.075,.118),(.022,.074)],cc,a.GRÈS)
  ring(m,.065,.137,.129,.010,a.CL,a.GRÈS)
 elif kind=='tallmug':
  turned(m,[(0,.068),(.02,.078),(.14,.08),(.19,.091),(.20,.091),(.20,.08),(.18,.069),(.024,.059)],cc,a.GRÈS)
  m.courbe([(.078,.16,0),(.13,.16,0),(.13,.08,0),(.078,.065,0)],.010,a.CL,a.GRÈS,8)
 elif kind=='benchpad':
  box(m,0,0,0,.29,.075,.19,cc,a.ÉTOFFE,.025)
  m.courbe([(-.11,.075,.07),(0,.085,.075),(.11,.075,.07)],.004,a.CL,a.ÉTOFFE,7)
 elif kind=='crossbraid':
  box(m,0,0,0,.31,.024,.10,cc,a.ÉTOFFE,.009)
  for j in range(7):
   x=-.13+j*.04;m.poutre((x-.013,.025,-.037),(x+.013,.028,.037),.005,a.CL);m.poutre((x-.013,.028,.037),(x+.013,.031,-.037),.004,a.MAT)
 elif kind=='linenrolls':
  for j in range(2):x=-.065+j*.13;m.fut((x,.055,-.10),(x,.055,.10),.055,.055,cc,a.ÉTOFFE,20)
  box(m,0,.109,0,.25,.004,.045,a.CL,a.ÉTOFFE,.002)
 elif kind=='tworibbon':
  a.livre(m,.27,.31,.062,cc,i)
  for x in(-.07,.07):box(m,x,.061,0,.025,.007,.31,a.CL,a.ÉTOFFE,.003)
 elif kind=='cardletter':
  box(m,0,0,0,.29,.038,.21,a.DK,a.ÉTOFFE,.006)
  box(m,0,.037,0,.25,.021,.18,a.CL,a.ÉTOFFE,.003)
  m.courbe([(-.105,.058,-.07),(0,.064,.03),(.105,.058,-.07)],.003,cc,a.ÉTOFFE,6)
 elif kind=='noteboard':
  box(m,0,0,0,.22,.034,.17,a.DK)
  for x in(-.08,.08):m.poutre((x,.033,-.06),(x,.22,.05),.022,cc)
  box(m,0,.075,.064,.19,.16,.022,a.CL)
  for j in range(4):box(m,0,.094+j*.034,.077,.14,.006,.003,a.DK,a.ÉTOFFE,.001)
 elif kind=='creepingpot':
  turned(m,[(0,.08),(.024,.12),(.08,.14),(.1,.137),(.1,.125),(.075,.115),(.026,.07)],cc,a.GRÈS)
  for j in range(4):q=j*pi/2;m.poutre((0,.079,0),(cos(q)*.11,.12,sin(q)*.11),.006,a.CL);m.boule((cos(q)*.11,.12,sin(q)*.11),(.037,.013,.022),a.ACC,a.ÉTOFFE,14,8)
 elif kind=='rootpot':
  a.shell_vase(m,.095,.115,cc,a.GRÈS,0);m.poutre((0,.082,0),(0,.24,0),.007,a.CL)
  for j in range(4):q=j*pi/2;m.boule((cos(q)*.037,.19,sin(q)*.037),(.03,.017,.024),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='flowertray':
  box(m,0,0,0,.29,.04,.22,a.DK)
  for x in(-.09,.09):
   m.fut((x,.039,0),(x,.10,0),.05,.05,cc,a.GRÈS,18)
   m.poutre((x,.10,0),(x,.19,0),.007,a.CL)
   m.boule((x,.19,0),(.028,.017,.027),a.ACC,a.ÉTOFFE,14,8)
 elif kind=='grapeloaf':
  for j in range(5):x=-.10+j*.05;m.boule((x,.039,0),(.045,.039,.048),cc,a.GRÈS,16,10)
  for j in range(4):x=-.075+j*.05;m.boule((x,.062,.032),(.035,.035,.033),a.CL,a.GRÈS,14,8)
 elif kind=='honeycake':
  m.fut((0,0,0),(0,.036,0),.112,.112,cc,a.GRÈS,28)
  for j in range(6):
   q=j*pi/3
   # Deliberately separate each small ring in projected support plane.
   with m.repere(cos(q)*.064,.035,sin(q)*.064):ring(m,0,.023,.014,.006,a.CL,a.GRÈS,12)
 elif kind=='nutcream':
  turned(m,[(0,.055),(.018,.083),(.07,.091),(.10,.091),(.10,.08),(.075,.069),(.021,.048)],cc,a.GRÈS)
  m.fut((0,.046,0),(0,.08,0),.062,.07,a.CL,a.GRÈS,22)
  for j in range(3):q=j*2*pi/3;m.boule((cos(q)*.035,.089,sin(q)*.035),(.016,.01,.015),a.MAT,a.GRÈS,12,8)
 elif kind=='sewnstrap':
  box(m,0,0,0,.31,.025,.085,cc,a.ÉTOFFE,.008)
  for z in(-.033,.033):
   for j in range(7):box(m,-.12+j*.04,.025,z,.022,.003,.006,a.CL,a.ÉTOFFE,.001)
  box(m,.115,.025,0,.045,.015,.083,a.DK,a.LAITON,.005)
 elif kind=='triplepouch':
  box(m,0,0,0,.30,.055,.18,cc,a.ÉTOFFE,.018)
  for j in range(3):x=-.095+j*.095;box(m,x,.054,.03,.085,.035,.14,a.DK,a.ÉTOFFE,.01);m.boule((x,.094,.075),(.011,.005,.01),a.CL,a.LAITON,10,6)
 elif kind=='toolroll':
  m.fut((-.10,.054,0),(.10,.054,0),.054,.054,cc,a.ÉTOFFE,22)
  for x in(-.07,.07):m.courbe([(x,.054+cos(k*pi/10)*.055,sin(k*pi/10)*.055)for k in range(21)],.004,a.CL,a.ÉTOFFE,6)
  box(m,.13,.004,0,.061,.025,.09,a.DK,a.ÉTOFFE,.006)
 elif kind=='woodfish':
  m.boule((0,.05,0),(.10,.05,.035),cc,a.BOIS,22,12)
  m.taille_douce((-.109,.05,0),(.061,.07,.029),a.CL,a.BOIS,coupe=.008)
  m.boule((.065,.077,.028),(.009,.009,.006),a.DK,a.BOIS,10,6)
 elif kind=='wavemedal':
  m.fut((0,0,0),(0,.031,0),.113,.113,cc,a.GRÈS,26)
  for z in(-.05,.05):m.courbe([(-.09+j*.018,.034,z+sin(j*pi/5)*.021)for j in range(11)],.005,a.CL,a.GRÈS,7)
 elif kind=='starhanging':
  box(m,0,0,0,.27,.031,.18,a.DK);m.poutre((0,.031,0),(0,.258,0),.013,cc)
  for x in(-.08,.08):
   m.poutre((0,.258,0),(x,.19,0),.005,a.CL)
   for j in range(5):q=j*2*pi/5;m.poutre((x,.16,0),(x+cos(q)*.035,.16+sin(q)*.035,0),.009,cc,a.ÉTOFFE)
 elif kind=='roundbrush':
  turned(m,[(0,.083),(.023,.085),(.03,.065)],cc,a.BOIS)
  for j in range(9):q=j*2*pi/9;m.poutre((cos(q)*.05,.03,sin(q)*.05),(cos(q)*.05,.084,sin(q)*.05),.007,a.CL)
  m.poutre((.077,.018,0),(.16,.027,0),.019,a.DK)
 elif kind=='carebox':
  box(m,0,0,0,.30,.038,.22,a.DK)
  for x in(-.135,.135):box(m,x,.037,0,.025,.08,.22,cc)
  for z in(-.098,.098):box(m,0,.037,z,.27,.08,.022,cc)
  for j in range(3):x=-.085+j*.085;m.boule((x,.064,0),(.031,.027,.039),a.CL,a.GRÈS,14,8)
 elif kind=='dividetray':
  box(m,0,0,0,.31,.035,.22,a.DK)
  for x in(-.14,0,.14):box(m,x,.034,0,.024,.068,.22,cc)
  for z in(-.10,.10):box(m,0,.034,z,.28,.068,.021,a.CL)
  box(m,-.075,.035,0,.10,.018,.14,a.MAT,a.ÉTOFFE,.006)
 else:return e.item(m,kind,i,mode)
def private_detail(m):
 k=a.ART_SEED;typ=k%3
 if typ==0:
  # Private reading nook: small desk, real four anchored legs, open book and stool.
  for x in(-.34,.34):
   for z in(-.18,.18):m.poutre((x,0,z),(x,.66,z),.065,a.DK)
  box(m,0,.65,0,.86,.075,.52,a.CL,a.BOIS,.014)
  with m.repere(-.19,.725,.01):e.item(m,'herbbook',1,k)
  with m.repere(.24,.725,-.04):e.item(m,'washcup',1,k)
  for x in(-.12,.12):
   for z in(.38,.57):m.poutre((x,0,z),(x,.36,z),.055,a.DK)
  box(m,0,.35,.475,.35,.06,.33,a.CL,a.BOIS,.015)
 elif typ==1:
  # Household linen sorting: low chest, roll of cloth, folded linens, personal pouch.
  for x in(-.39,.39):
   for z in(-.19,.19):box(m,x,0,z,.095,.12,.095,a.DK)
  box(m,0,.12,0,.92,.44,.49,a.DK,a.BOIS,.015)
  for x in(-.22,.22):box(m,x,.19,.248,.38,.28,.022,a.CL,a.BOIS,.009);box(m,x,.31,.266,.065,.023,.015,a.MAT,a.LAITON,.005)
  box(m,0,.56,0,.95,.065,.53,a.CL,a.BOIS,.015)
  with m.repere(-.23,.625,0):e.item(m,'towel',1,k)
  with m.repere(.24,.625,0):item(m,'toolroll',1,k)
 else:
  # An occupant's low bedside console with personal objects and a lower shelf.
  for x in(-.32,.32):
   for z in(-.19,.19):m.poutre((x,0,z),(x,.75,z),.064,a.DK)
  box(m,0,.18,0,.81,.062,.49,a.CL)
  box(m,0,.74,0,.84,.075,.52,a.CL,a.BOIS,.014)
  with m.repere(-.20,.242,0):e.item(m,'herbbook',1,k)
  with m.repere(-.21,.815,-.05):e.item(m,'washcup',2,k)
  with m.repere(.21,.815,0):e.item(m,'towel',2,k)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v16,k)for k in keys);old=v8.private_detail
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v16,k,v)
 v8.private_detail=private_detail
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v16,k,v)
  v8.private_detail=old
def construire_candidat(row,role_index,seed):return _scoped(v16.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v16.run,row,role_index,seed)
