"""Catalogue 22: original domestic craft kits with staged assembly.
Frozen V18 scene foundation; each of 30 roles has three geometric preparation stages.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v2 import box,turned,ring
from math import sin,cos,pi
_previous_item=foundation.item
PROFILES=(
 ('wood','Maison-atelier de réparation des petits porte-livres','bookbracekit',('5b4a37','c6b28b','937453','b8a779','ddd2c1','968671'),'fitting'),
 ('wood','Maison-atelier des tourneurs de gobelets en bois','woodcupkit',('634e38','c8af85','798e78','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Maison-atelier des assembleurs de boîtes à séparation','dividerkit',('5b4a3b','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Maison-atelier des artisans de petites passoires','strainerkit',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Maison-atelier des réparateurs de charnières domestiques','hingekit',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Maison-atelier de finition de petites coupes à pied','pedestalkit',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Maison-atelier des potiers de bols à fond épais','deepbowlkit',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Maison-atelier des potiers de petites cruches émaillées','glazejugkit',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Maison-atelier des décorateurs de petites coupes florales','flowerdishkit',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Maison-atelier des réparateurs de housses de coussin','pillowkit',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Maison-atelier de tissage de galons à chevrons','chevronkit',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Maison-atelier de pliage de petits draps de toilette','washclothkit',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Maison-atelier de reliure des reçus de commerce','receiptkit',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Maison-atelier de montage des cahiers à couverture rigide','hardbookkit',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Maison-atelier de fabrication des petits chevalets d’écriture','deskboardkit',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Maison-atelier de préparation des petits pots de fleurs sèches','driedpotkit',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Maison-atelier de tri des graines à deux compartiments','seeddividerkit',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Maison-atelier des petits supports de tiges et bourgeons','budrackkit',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Maison-atelier de préparation des pains en trois tronçons','tripleloafkit',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Maison-atelier des biscuits à garniture de fruits','fruitcakekit',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Maison-atelier de préparation des assiettes de petits légumes','vegetablekit',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Maison-atelier de remise en état des sangles de sac','straprepairkit',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Maison-atelier des étuis de petit matériel de voyage','travelcasekit',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Maison-atelier des poignées de petites valises','casehandlekit',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Maison-atelier des sculpteurs de petits chats en bois','woodcatkit',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Maison-atelier des artisans de médaillons à feuilles rayonnantes','leafmedalkit',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Maison-atelier des petits mobiles de losanges en étoffe','diamondmobilekit',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Maison-atelier des assembleurs de supports de gobelets','cupholderkit',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Maison-atelier de réparation des petits coffrets de toilette','washboxkit',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Maison-atelier de menuiserie des petits plateaux à bord haut','trayrimkit',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
CATALOGUE=tuple((name,f'v22:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 phase=i%3;cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];raw=a.CL if phase==0 else cc
 if kind=='bookbracekit':
  box(m,0,0,0,.27,.034,.22,a.DK)
  for x in(-.10,.10):m.poutre((x,.033,-.075),(x,.16,.065),.023,raw)
  if phase>0:m.poutre((-.10,.16,.065),(.10,.16,.065),.022,cc)
  if phase==2:box(m,0,.051,-.065,.23,.041,.045,a.CL,a.BOIS,.008)
 elif kind=='woodcupkit':
  turned(m,[(0,.06),(.02,.08),(.09,.092),(.115,.092),(.115,.08),(.09,.077),(.022,.05)],raw,a.BOIS)
  if phase>0:ring(m,.069,.092,.087,.007,cc,a.BOIS)
  if phase==2:m.courbe([(.087,.087,0),(.13,.09,0),(.13,.045,0),(.082,.04,0)],.008,a.CL,a.BOIS,8)
 elif kind=='dividerkit':
  box(m,0,0,0,.30,.034,.22,a.DK)
  for x in(-.137,.137):box(m,x,.033,0,.025,.077,.22,raw)
  if phase>0:
   for z in(-.097,.097):box(m,0,.033,z,.27,.077,.024,cc)
  if phase==2:box(m,0,.033,0,.024,.072,.195,a.CL)
 elif kind=='strainerkit':
  ring(m,0,.124,.108,.028,raw,a.LAITON,26)
  if phase>0:
   for j in range(7):x=-.09+j*.03;l=(.106*.106-x*x)**.5;m.poutre((x,.011,-l),(x,.011,l),.004,cc)
  if phase==2:
   for j in range(7):z=-.09+j*.03;l=(.106*.106-z*z)**.5;m.poutre((-l,.017,z),(l,.017,z),.004,a.CL)
 elif kind=='hingekit':
  box(m,0,0,0,.25,.033,.20,a.DK)
  for x in(-.065,.065):box(m,x,.032,0,.11,.015,.11,raw,a.LAITON,.005)
  if phase>0:m.fut((0,.047,-.055),(0,.047,.055),.013,.013,cc,a.LAITON,18)
  if phase==2:
   for x in(-.069,.069):
    for z in(-.034,.034):m.boule((x,.048,z),(.008,.005,.008),a.CL,a.LAITON,10,6)
 elif kind=='pedestalkit':
  turned(m,[(0,.067),(.023,.08),(.043,.027),(.08,.024),(.10,.06)],raw,a.LAITON)
  if phase>0:
   with m.repere(0,.099,0):turned(m,[(0,.055),(.018,.087),(.065,.11),(.078,.11),(.078,.098),(.06,.089),(.019,.046)],cc,a.LAITON)
  if phase==2:ring(m,.156,.109,.102,.008,a.CL,a.LAITON)
 elif kind=='deepbowlkit':
  turned(m,[(0,.083),(.021,.11),(.09,.14),(.115,.13),(.115,.116),(.088,.109),(.028,.073)],raw,a.GRÈS)
  if phase>0:ring(m,.055,.126,.12,.007,cc,a.GRÈS)
  if phase==2:
   for j in range(8):q=j*pi/4;m.boule((cos(q)*.132,.109,sin(q)*.132),(.008,.005,.008),a.CL,a.ÉMAIL,10,6)
 elif kind=='glazejugkit':
  turned(m,[(0,.071),(.024,.10),(.10,.114),(.15,.077),(.195,.047),(.21,.054),(.21,.044),(.19,.035),(.028,.062)],raw,a.GRÈS)
  if phase>0:m.courbe([(.052,.185,0),(.13,.182,0),(.13,.105,0),(.105,.077,0)],.010,cc,a.GRÈS,8)
  if phase==2:ring(m,.071,.11,.104,.008,a.CL,a.ÉMAIL)
 elif kind=='flowerdishkit':
  turned(m,[(0,.079),(.02,.117),(.073,.139),(.09,.137),(.09,.124),(.075,.115),(.025,.069)],raw,a.GRÈS)
  if phase>0:
   for j in range(3+phase):q=j*2*pi/(3+phase);m.boule((cos(q)*.069,.068,sin(q)*.069),(.024,.008,.021),cc,a.ÉMAIL,12,8)
  if phase==2:m.boule((0,.057,0),(.025,.010,.025),a.CL,a.ÉMAIL,12,8)
 elif kind=='pillowkit':
  box(m,0,0,0,.29,.035,.20,raw,a.ÉTOFFE,.013)
  if phase>0:m.boule((0,.065,0),(.13,.03,.088),cc,a.ÉTOFFE,20,10)
  if phase==2:m.courbe([(-.10,.067,.067),(0,.087,.075),(.10,.067,.067)],.004,a.CL,a.ÉTOFFE,7)
 elif kind=='chevronkit':
  box(m,0,0,0,.29,.026,.13,raw,a.ÉTOFFE,.008)
  for j in range(3+phase):x=-.105+j*.044;m.poutre((x-.017,.027,-.045),(x,.03,0),.005,cc);m.poutre((x,.03,0),(x+.017,.027,.045),.005,cc)
  if phase==2:
   for z in(-.054,.054):box(m,0,.027,z,.26,.004,.006,a.CL,a.ÉTOFFE,.002)
 elif kind=='washclothkit':
  for j in range(2+phase):box(m,j*.005,j*.022,0,.27,.022,.21,raw if j%2==0 else cc,a.ÉTOFFE,.009)
  if phase==2:box(m,0,(2+phase)*.022,0,.26,.004,.021,a.CL,a.ÉTOFFE,.002)
 elif kind=='receiptkit':
  for j in range(2+phase):box(m,0,j*.013,0,.26,.013,.17,raw,a.ÉTOFFE,.003)
  top=(2+phase)*.013
  if phase>0:box(m,0,top,0,.27,.012,.19,cc,a.ÉTOFFE,.006)
  if phase==2:box(m,.075,top+.012,0,.025,.005,.19,a.CL,a.ÉTOFFE,.002)
 elif kind=='hardbookkit':
  box(m,0,0,0,.28,.018,.22,a.DK,a.ÉTOFFE,.005)
  for j in range(2+phase):box(m,0,.018+j*.014,0,.25,.014,.19,raw,a.ÉTOFFE,.003)
  if phase>0:box(m,0,.018+(2+phase)*.014,0,.28,.014,.22,cc,a.ÉTOFFE,.005)
  if phase==2:box(m,-.126,.018,0,.026,.069,.22,a.CL,a.ÉTOFFE,.008)
 elif kind=='deskboardkit':
  box(m,0,0,0,.23,.034,.19,a.DK)
  for x in(-.085,.085):m.poutre((x,.033,-.067),(x,.19,.055),.022,raw)
  if phase>0:box(m,0,.07,.07,.21,.115,.021,cc)
  if phase==2:
   for j in range(4):box(m,0,.086+j*.025,.082,.14,.003,.003,a.CL,a.ÉTOFFE,.001)
 elif kind=='driedpotkit':
  turned(m,[(0,.06),(.023,.09),(.11,.103),(.12,.10),(.12,.087),(.10,.083),(.024,.05)],raw,a.GRÈS)
  if phase>0:
   for x in(-.032,.032):m.poutre((x,.092,0),(x,.20,0),.005,cc)
  if phase==2:
   for x in(-.032,.032):m.boule((x,.20,0),(.018,.01,.018),a.CL,a.ÉTOFFE,12,8)
 elif kind=='seeddividerkit':
  box(m,0,0,0,.29,.034,.21,a.DK)
  for x in(-.13,0,.13):box(m,x,.033,0,.024,.07,.21,raw)
  for z in(-.093,.093):box(m,0,.033,z,.26,.07,.024,cc)
  if phase>0:
   for j in range(3+phase):x=-.105+(j%3)*.035;z=-.05+(j//3)*.08;m.boule((x,.041,z),(.009,.009,.012),a.CL,a.GRÈS,10,6)
  if phase==2:
   for j in range(5):x=.035+(j%3)*.035;z=-.05+(j//3)*.08;m.boule((x,.041,z),(.009,.009,.011),a.MAT,a.GRÈS,10,6)
 elif kind=='budrackkit':
  box(m,0,0,0,.27,.033,.17,a.DK)
  for j in range(3):x=-.09+j*.09;m.poutre((x,.032,0),(x,.13+phase*.025,0),.008,raw)
  if phase>0:
   for x in(-.09,0,.09):m.boule((x,.13+phase*.025,0),(.022,.012,.019),cc,a.ÉTOFFE,12,8)
  if phase==2:m.poutre((-.10,.07,0),(.10,.07,0),.009,a.CL)
 elif kind=='tripleloafkit':
  for j in range(3):
   x=-.09+j*.09;h=.028+phase*.009;m.boule((x,h,0),(.052,h,.064),raw,a.GRÈS,16,10)
   if phase>0:m.poutre((x-.02,h*1.86,0),(x+.02,h*1.86,0),.004,cc,a.GRÈS)
   if phase==2:m.boule((x,h*2-.002,.015),(.012,.004,.011),a.CL,a.GRÈS,10,6)
 elif kind=='fruitcakekit':
  m.fut((0,0,0),(0,.035,0),.109,.109,raw,a.GRÈS,24)
  if phase>0:m.fut((0,.035,0),(0,.049,0),.095,.095,cc,a.GRÈS,22)
  if phase==2:
   for j in range(4):q=j*pi/2;m.boule((cos(q)*.059,.057,sin(q)*.059),(.021,.008,.019),a.MAT,a.GRÈS,12,8)
 elif kind=='vegetablekit':
  turned(m,[(0,.075),(.02,.105),(.065,.132),(.08,.131),(.08,.117),(.064,.103),(.02,.063)],raw,a.GRÈS)
  if phase>0:
   for j in range(3+phase):q=j*2*pi/(3+phase);m.boule((cos(q)*.065,.068,sin(q)*.065),(.022,.02,.021),cc,a.GRÈS,12,8)
  if phase==2:m.poutre((0,.082,.026),(.13,.098,.026),.009,a.CL)
 elif kind=='straprepairkit':
  box(m,0,0,0,.29,.027,.11,raw,a.ÉTOFFE,.009)
  if phase>0:
   for j in range(5):box(m,-.10+j*.05,.027,.035,.028,.004,.008,cc,a.ÉTOFFE,.002)
  if phase==2:
   with m.repere(.108,.025,0):ring(m,0,.034,.024,.009,a.CL,a.LAITON,18)
 elif kind=='travelcasekit':
  box(m,0,0,0,.27,.04,.20,raw,a.ÉTOFFE,.014)
  if phase>0:box(m,0,.039,.037,.27,.024,.12,cc,a.ÉTOFFE,.008)
  if phase==2:m.courbe([(-.085,.061,.079),(0,.072,.086),(.085,.061,.079)],.005,a.CL,a.ÉTOFFE,7)
 elif kind=='casehandlekit':
  for x in(-.102,.102):box(m,x,0,0,.053,.031,.072,raw,a.ÉTOFFE,.008)
  if phase>0:m.courbe([(-.102,.03,0),(-.08,.085,0),(0,.12,0),(.08,.085,0),(.102,.03,0)],.017,cc,a.ÉTOFFE,10)
  if phase==2:
   for x in(-.102,.102):m.boule((x,.032,0),(.009,.004,.009),a.CL,a.LAITON,10,6)
 elif kind=='woodcatkit':
  m.boule((0,.055,0),(.10,.055,.046),raw,a.BOIS,22,12)
  if phase>0:m.boule((.07,.113,0),(.038,.037,.033),cc,a.BOIS,16,10)
  if phase==2:
   for z in(-.021,.021):m.taille_douce((.071,.153,z),(.022,.034,.019),a.CL,a.BOIS,coupe=.005)
   m.courbe([(-.088,.04,0),(-.13,.061,.025),(-.12,.09,.04)],.008,cc,a.BOIS,7)
 elif kind=='leafmedalkit':
  m.fut((0,0,0),(0,.029,0),.112,.112,raw,a.GRÈS,26)
  for j in range(2+phase*2):q=j*pi/3;m.poutre((cos(q)*.033,.032,sin(q)*.033),(cos(q)*.077,.032,sin(q)*.077),.018,cc,a.GRÈS)
  if phase==2:m.boule((0,.037,0),(.025,.01,.025),a.CL,a.GRÈS,12,8)
 elif kind=='diamondmobilekit':
  box(m,0,0,0,.25,.031,.17,a.DK)
  m.poutre((0,.03,0),(0,.253,0),.012,raw)
  if phase>0:
   for x in(-.08,.08):m.poutre((0,.253,0),(x,.214,0),.006,cc)
  if phase==2:
   for x in(-.08,.08):
    m.poutre((x,.214,0),(x,.17,0),.003,a.DK)
    f=[(x,.17,.004),(x+.025,.14,.004),(x,.11,.004),(x-.025,.14,.004)];b=[(u,v,-.004)for u,v,z in f]
    m.face(f,a.CL,a.ÉTOFFE);m.face(b[::-1],cc,a.ÉTOFFE)
    for j in range(4):j2=(j+1)%4;m.face([f[j],b[j],b[j2],f[j2]],cc,a.ÉTOFFE)
 elif kind=='cupholderkit':
  box(m,0,0,0,.27,.034,.17,a.DK)
  for x in(-.09,.09):m.poutre((x,.033,0),(x,.18,0),.018,raw)
  if phase>0:m.poutre((-.09,.18,0),(.09,.18,0),.019,cc)
  if phase==2:
   for x in(-.09,.09):m.courbe([(x,.18,0),(x-.012,.15,.035),(x+.012,.14,.04)],.007,a.CL,a.BOIS,7)
 elif kind=='washboxkit':
  box(m,0,0,0,.29,.036,.21,a.DK)
  for x in(-.132,.132):box(m,x,.035,0,.024,.082,.21,raw)
  if phase>0:
   for z in(-.093,.093):box(m,0,.035,z,.27,.082,.023,cc)
  if phase==2:
   with m.repere(-.065,.036,0):turned(m,[(0,.03),(.05,.039),(.06,.039),(.06,.031),(.009,.026)],a.CL,a.GRÈS,16)
   box(m,.065,.036,0,.066,.029,.08,a.MAT,a.ÉTOFFE,.008)
 elif kind=='trayrimkit':
  box(m,0,0,0,.29,.034,.22,a.DK)
  for x in(-.132,.132):box(m,x,.033,0,.024,.052,.22,raw)
  if phase>0:
   for z in(-.095,.095):box(m,0,.033,z,.27,.052,.023,cc)
  if phase==2:
   for x in(-.132,.132):m.courbe([(x,.085,-.067),(x,.12,0),(x,.085,.067)],.010,a.CL,a.BOIS,8)
 else:return _previous_item(m,kind,i,mode)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(foundation,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(foundation,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(foundation,k,v)
def construire_candidat(row,role_index,seed):return _scoped(foundation.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(foundation.run,row,role_index,seed)
