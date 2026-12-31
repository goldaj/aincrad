"""Catalogue 11 : nouveaux métiers et trois armoires d'échantillons spécialisées.
Conserve le placement frontal et le trajet de V8, équipements distincts de V9.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
import artisan_v8 as v8
import artisan_v9 as v9
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
PROFILES=(
 ('wood','Atelier des petits présentoirs d’objets','woodpedestal',('62472f','c4a878','7d8c6f','b89a65','e1dbc7','aa9f86'),'lathe'),
 ('wood','Atelier des petites caisses de rangement','slatcrate',('5d4632','c1a078','859075','b39569','dfd8c5','aa9d86'),'assembly'),
 ('wood','Atelier des manches de pinceaux domestiques','brushhandle',('554039','be9e7a','7e8d76','b2946a','ded6c4','a79d88'),'lathe'),
 ('metal','Atelier des pieds de petites lampes','lampfoot',('49443a','b7a481','819185','b7a17c','dcded1','a09e90'),'anvil'),
 ('metal','Atelier des attaches de boîtes à thé','tinhinge',('4b3b34','c0a184','8a8378','b79775','e0d5c8','a99d8d'),'anvil'),
 ('metal','Atelier des petits supports de vaisselle','plateholder',('484346','baa99a','8a9496','b19d90','dfddda','a5a6a0'),'anvil'),
 ('ceramic','Atelier des pots à rainures décoratives','groovejar',('60503a','c8b99a','839a7c','b7ab82','e1e2d0','a9a58e'),'wheel'),
 ('ceramic','Atelier des plats ovalisés','ovalplate',('634c3b','c4b099','829789','b79e80','e0dccc','a9a18f'),'wheel'),
 ('ceramic','Atelier des petites coupelles à anse','handleddish',('55483d','c6b59e','869a91','b3aa99','e1e4dc','a3a99e'),'wheel'),
 ('cloth','Atelier des couvertures matelassées','quiltfold',('574351','c6b0a1','9a849c','b29ca2','e4dbe3','b0a4af'),'loom'),
 ('cloth','Atelier des rubans étoilés','starribbon',('514548','c6b3a0','89968f','b5a69c','e2ded9','aea8a1'),'loom'),
 ('cloth','Atelier des pochettes à broder','sewpouch',('5d4344','c5aa98','9d848e','b39791','e5d8d6','b19f9e'),'loom'),
 ('paper','Atelier des coffrets pour lettres pliées','foldletterbox',('4d4a3e','c6bc9d','839584','b2a57b','dce1d2','a4a58f'),'press'),
 ('paper','Atelier des feuilles reliées par ficelles','boundpages',('584742','c5b29f','948d93','b49d9c','e1dcd9','ada5a4'),'press'),
 ('paper','Atelier des petits carnets de cuisine','cookbook',('50443b','c2a887','858c7d','b39a70','dfd7c6','aa9c88'),'press'),
 ('garden','Atelier des jardinières circulaires','roundplanter',('546447','c2c299','7e9b77','b1aa7f','dbe5d1','a4a88f'),'rack'),
 ('garden','Atelier des petits piquets de plantes','plantstake',('5c6144','c6b991','839a74','b6a778','dfe1cb','a9a58b'),'rack'),
 ('garden','Atelier des entonnoirs de jardinage','plantfunnel',('46574e','b9bca6','859f93','a9b5a7','dce5db','9fa99e'),'rack'),
 ('food','Atelier des petits pains torsadés','twistloaf',('6a4b38','d0ab81','a19062','c9a26a','e8dac2','b5a086'),'assembly'),
 ('food','Atelier des corbeilles de biscuits','cookiebasket',('685341','d2c19a','8d9675','c8b28a','e6e1d0','ada58f'),'assembly'),
 ('food','Atelier des ustensiles pour épices','spicepestle',('694a35','c8ad83','8b906d','bf9d6c','e3dac6','b09e88'),'lathe'),
 ('leather','Atelier des étuis à couverts cousus','cutlerycase',('4d3e35','c1a484','7d8e76','b0946d','ddd7c6','a69c88'),'assembly'),
 ('leather','Atelier des sangles de malles','trunkstrap',('514439','bfa782','83917a','b29a6d','ded8c4','aaa087'),'assembly'),
 ('leather','Atelier des petites pochettes à boutons','buttonpouch',('59443a','c5a68a','8d9482','b89d75','e3daca','ae9f8d'),'assembly'),
 ('decor','Atelier des figurines d’oiseaux en bois','birdfigurine',('62503a','c6b58c','859577','b6a172','e1dfcb','aaa38c'),'lathe'),
 ('decor','Atelier des petits motifs de soleil en argile','sunmedal',('5d4545','c6ad9a','988695','b69e99','e4d9d8','b1a2a3'),'wheel'),
 ('decor','Atelier des coffrets de fleurs séchées','flowercase',('564752','c6b0a2','9588a0','b3a0aa','e3dbe4','b1a4b3'),'rack'),
 ('home','Atelier des porte-serviettes de table','tablenapkin',('635543','c9b993','8b9480','b7a98b','e3dfd1','aaa291'),'lathe'),
 ('home','Atelier des paniers à savons','soapbasket',('5b4a39','c0ac88','868e79','b7a17b','e0dcd1','a49f91'),'rack'),
 ('home','Atelier des petits repose-pieds','footrest',('5c4836','c2aa80','7e8d75','b49768','e1d9c7','a99c87'),'assembly'),
)
CATALOGUE=tuple((name,f'v11:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='woodpedestal':
  turned(m,[(0,.11),(.025,.11),(.045,.054),(.15,.040),(.18,.087),(.21,.105),(.22,.10)],cc,a.BOIS,24)
 elif kind=='slatcrate':
  box(m,0,0,0,.32,.045,.24,a.DK)
  for x in(-.145,.145):
   for z in(-.104,.104):box(m,x,.044,z,.025,.17,.025,a.CL)
  for y in(.071,.13,.188):
   for z in(-.104,.104):box(m,0,y,z,.27,.044,.024,cc)
   for x in(-.145,.145):box(m,x,y,0,.023,.044,.18,cc)
 elif kind=='brushhandle':
  m.fut((-.18,.031,0),(.18,.031,0),.031,.026,cc,a.BOIS,18)
  m.fut((-.18,.031,0),(-.21,.031,0),.034,.034,a.CL,a.LAITON,18)
  for j in range(3):m.fut((.18,.031,0),(.205,.031,0),.025,.023,a.DK,a.BOIS,18);break
 elif kind=='lampfoot':
  turned(m,[(0,.092),(.026,.11),(.05,.074),(.09,.043),(.19,.035),(.21,.061),(.225,.053)],cc,a.LAITON,24)
 elif kind=='tinhinge':
  for x in(-.06,.06):box(m,x,0,0,.10,.024,.13,cc,a.FER,.008)
  m.fut((0,.024,-.065),(0,.024,.065),.015,.015,a.CL,a.LAITON,16)
  for x in(-.072,.072):m.fut((x,.024,0),(x,.03,0),.011,.010,a.DK,a.FER,12)
 elif kind=='plateholder':
  box(m,0,0,0,.29,.04,.22,a.DK)
  for x in(-.09,.09):m.courbe([(x,.039,-.085),(x,.11,0),(x,.17,.065)],.017,cc,a.LAITON,8)
  m.poutre((-.09,.16,.065),(.09,.16,.065),.024,a.CL)
 elif kind=='groovejar':
  a.shell_vase(m,.11,.21,cc,a.GRÈS,0)
  for y in(.07,.12,.17):ring(m,y,.108 if y<.15 else .08,.103 if y<.15 else .075,.008,a.CL,a.GRÈS,24)
 elif kind=='ovalplate':
  m.boule((0,.024,0),(.15,.024,.10),cc,a.GRÈS,24,12)
  m.courbe([(cos(j*pi/16)*.145,.032,sin(j*pi/16)*.095)for j in range(33)],.009,a.CL,a.GRÈS,8)
 elif kind=='handleddish':
  turned(m,[(0,.08),(.022,.11),(.075,.133),(.09,.13),(.09,.115),(.065,.105),(.024,.07)],cc,a.GRÈS)
  m.courbe([(.12,.073,0),(.17,.082,0),(.172,.047,0),(.12,.045,0)],.013,a.CL,a.GRÈS,8)
 elif kind=='quiltfold':
  for j in range(3):box(m,j*.005,j*.031,0,.32,.032,.27,cc,a.ÉTOFFE,.013)
  for x in(-.10,0,.10):box(m,x,.093,0,.009,.005,.25,a.CL,a.ÉTOFFE,.002)
 elif kind=='starribbon':
  box(m,0,0,0,.31,.033,.14,cc,a.ÉTOFFE,.009)
  for j in range(3):x=-.10+j*.10;m.poutre((x-.023,.034,0),(x+.023,.034,0),.006,a.CL);m.poutre((x,.035,-.023),(x,.035,.023),.006,a.CL)
 elif kind=='sewpouch':
  box(m,0,0,0,.23,.073,.28,cc,a.ÉTOFFE,.019);box(m,0,.071,.047,.23,.028,.14,a.CL,a.ÉTOFFE,.010)
  for j in range(6):box(m,-.087+j*.034,.10,.095,.023,.004,.012,a.DK,a.ÉTOFFE,.002)
 elif kind=='foldletterbox':
  box(m,0,0,0,.31,.044,.24,a.DK)
  for x in(-.14,.14):box(m,x,.044,0,.027,.093,.24,cc)
  for z in(-.106,.106):box(m,0,.044,z,.27,.093,.026,cc)
  for j in range(4):box(m,.006*j,.045+j*.018,0,.24,.018,.18,a.CL,a.ÉTOFFE,.004)
 elif kind=='boundpages':
  for j in range(6):box(m,.003*j,j*.01,0,.30,.011,.24,a.CL,a.ÉTOFFE,.002)
  for x in(-.10,.10):m.courbe([(x,.061,-.12),(x,.072,0),(x,.061,.12)],.004,cc,a.ÉTOFFE,6)
 elif kind=='cookbook':
  a.livre(m,.25,.30,.066,cc,i)
  for j in range(3):box(m,-.08+j*.08,.066,0,.043,.005,.14,a.CL,a.ÉTOFFE,.002)
 elif kind=='roundplanter':
  turned(m,[(0,.10),(.022,.13),(.16,.145),(.17,.14),(.17,.124),(.15,.122),(.035,.09)],cc,a.GRÈS)
  for j in range(4):ang=j*pi/2;m.poutre((cos(ang)*.065,.11,sin(ang)*.065),(cos(ang)*.065,.25,sin(ang)*.065),.007,a.ACC);m.boule((cos(ang)*.078,.24,sin(ang)*.078),(.028,.016,.02),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='plantstake':
  box(m,0,0,0,.27,.035,.18,a.DK)
  for x in(-.09,0,.09):m.poutre((x,.035,0),(x,.27,0),.021,a.CL);box(m,x,.245,0,.060,.035,.019,cc)
 elif kind=='plantfunnel':
  turned(m,[(0,.025),(.10,.025),(.18,.115),(.21,.125),(.21,.109),(.17,.10),(.10,.018),(0,.018)],cc,a.LAITON)
  m.courbe([(.10,.17,0),(.15,.19,0),(.16,.14,0),(.08,.13,0)],.011,a.CL,a.LAITON,7)
 elif kind=='twistloaf':
  for j in range(2):m.courbe([(-.15+u*.30/12,.035+.015*sin(u*pi/4+j*pi),.035*cos(u*pi/4+j*pi))for u in range(13)],.034,cc,a.GRÈS,10)
 elif kind=='cookiebasket':
  box(m,0,0,0,.31,.043,.24,a.DK)
  for x in(-.14,.14):box(m,x,.042,0,.025,.09,.24,cc)
  for z in(-.107,.107):box(m,0,.042,z,.27,.09,.025,cc)
  for j in range(4):m.fut((-.10+j*.067,.043,0),(-.10+j*.067,.072,0),.043,.042,a.CL,a.GRÈS,16)
 elif kind=='spicepestle':
  turned(m,[(0,.081),(.02,.115),(.10,.137),(.13,.135),(.13,.119),(.09,.108),(.025,.071)],cc,a.GRÈS)
  m.poutre((0,.09,0),(.12,.21,0),.041,a.DK);m.boule((.12,.21,0),(.030,.030,.030),a.CL,a.BOIS,14,8)
 elif kind=='cutlerycase':
  box(m,0,0,0,.31,.059,.19,cc,a.ÉTOFFE,.018)
  for j in range(3):m.poutre((-.09+j*.09,.06,-.07),(-.09+j*.09,.066,.07),.016,a.CL)
  box(m,0,.07,.05,.30,.027,.085,a.DK,a.ÉTOFFE,.010)
 elif kind=='trunkstrap':
  ring(m,0,.118,.098,.041,cc,a.ÉTOFFE);box(m,0,.039,.115,.065,.028,.036,a.CL,a.LAITON,.006)
  for j in range(5):ang=j*2*pi/5;m.fut((cos(ang)*.109,.04,sin(ang)*.109),(cos(ang)*.109,.046,sin(ang)*.109),.005,.004,a.DK,a.BOIS,10)
 elif kind=='buttonpouch':
  box(m,0,0,0,.23,.075,.22,cc,a.ÉTOFFE,.022);box(m,0,.073,.04,.23,.028,.14,a.DK,a.ÉTOFFE,.011)
  m.fut((0,.099,.085),(0,.111,.085),.021,.020,a.CL,a.BOIS,16)
 elif kind=='birdfigurine':
  m.boule((0,.065,0),(.09,.065,.055),cc,a.BOIS,20,12);m.boule((.059,.132,0),(.043,.047,.043),a.CL,a.BOIS,18,10)
  m.taille_douce((.108,.133,0),(.051,.021,.028),a.MAT,a.BOIS,coupe=.008);m.boule((-.085,.066,0),(.045,.025,.04),cc,a.BOIS,14,8)
 elif kind=='sunmedal':
  m.fut((0,0,0),(0,.035,0),.112,.112,cc,a.GRÈS,24)
  for j in range(7):ang=j*2*pi/7;m.poutre((cos(ang)*.078,.035,sin(ang)*.078),(cos(ang)*.133,.029,sin(ang)*.133),.025,a.CL)
  m.fut((0,.035,0),(0,.052,0),.055,.052,a.MAT,a.GRÈS,20)
 elif kind=='flowercase':
  box(m,0,0,0,.29,.041,.22,a.DK)
  for x in(-.13,.13):box(m,x,.04,0,.025,.08,.22,cc)
  for z in(-.097,.097):box(m,0,.04,z,.25,.08,.025,cc)
  for j in range(3):x=-.084+j*.084;m.poutre((x,.041,-.06),(x,.105,.05),.006,a.ACC);m.boule((x,.104,.05),(.027,.018,.024),a.MAT,a.ÉTOFFE,12,8)
 elif kind=='tablenapkin':
  ring(m,0,.078,.052,.04,cc,a.BOIS,24)
  m.fut((0,.02,-.11),(0,.02,.11),.033,.033,a.CL,a.ÉTOFFE,18)
 elif kind=='soapbasket':
  turned(m,[(0,.096),(.025,.12),(.11,.14),(.12,.137),(.12,.125),(.105,.12),(.03,.092)],cc,a.BOIS)
  for y in(.045,.083):ring(m,y,.123+y*.12,.116+y*.12,.010,a.CL,a.BOIS)
  box(m,0,.075,0,.15,.05,.09,a.CL,a.GRÈS,.017)
 elif kind=='footrest':
  for x in(-.09,.09):
   for z in(-.067,.067):m.poutre((x,0,z),(x,.12,z),.026,a.DK)
  box(m,0,.118,0,.25,.042,.20,cc,a.BOIS,.017);m.boule((0,.19,0),(.113,.03,.09),a.CL,a.ÉTOFFE,18,10)
 else:return e.item(m,kind,i,mode)

def wall_detail(m):
 # Shallow sample rack explicitly varied by craft type. All support bases are on floor.
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];w=1.16+.06*(k%3);typ=idx%3
 if typ==0:
  for x in(-w*.44,w*.44):box(m,x,0,0,.10,.12,.46,a.DK);m.poutre((x,.11,-.16),(x,1.58,-.16),.075,a.DK)
  box(m,0,.12,-.07,w,.075,.46,a.CL);box(m,0,.84,-.07,w,.075,.46,a.CL);box(m,0,.91,-.20,w,.66,.06,a.DK)
  for j in range(3):x=(j-1)*w*.29;box(m,x,1.12,-.16,.21,.24,.026,(a.ACC,a.MAT,a.CL)[j],a.BOIS,.012);m.poutre((x-.067,1.18,-.142),(x+.067,1.29,-.142),.014,a.CL)
  v8.work_tools(m,fam,0,.915,0)
  with m.repere(0,.195,0):item(m,prod,3,k)
 elif typ==1:
  for x in(-w*.43,w*.43):box(m,x,0,0,.10,.12,.43,a.DK)
  box(m,0,.12,0,w,.62,.44,a.DK)
  for x in(-w*.24,w*.24):box(m,x,.19,.22,w*.42,.43,.032,a.CL);box(m,x,.39,.244,.056,.028,.014,a.ACC,a.LAITON,.005)
  box(m,0,.74,0,w,.075,.47,a.CL)
  with m.repere(-.22,.815,0):item(m,prod,3,k)
  v8.work_tools(m,fam,.22,.815,0)
 else:
  for x in(-w*.44,w*.44):box(m,x,0,0,.10,.12,.45,a.DK);m.poutre((x,.115,-.15),(x,1.56,-.15),.071,a.DK)
  for y in(.18,.73,1.35):box(m,0,y,-.04,w,.075,.44,a.CL)
  for y in(.255,.805):
   for x in(-w*.25,w*.25):
    with m.repere(x,y,0):item(m,prod,int(y*3+x*5),k)
  v8.work_tools(m,fam,0,1.425,-.04)

def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(v9,k)for k in keys);old=v8.wall_detail
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(v9,k,v)
 v8.wall_detail=wall_detail
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v9,k,v)
  v8.wall_detail=old

def construire_candidat(row,role_index,seed):return _scoped(v9.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v9.run,row,role_index,seed)
