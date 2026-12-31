"""Catalogue 9 : ateliers à silhouettes différenciées, enrichissement V8 conservé.
Six formes de poste (tour, presse, établi, séchoir, table d'assemblage, tréteau).
Nouvelles formes de produits et traces de fabrication. Aucune adresse.
"""
import artisan_v1 as a
import artisan_v2 as b
import artisan_v5 as e
import artisan_v6 as f
import artisan_v8 as v8
from math import sin,cos,pi
from random import Random
from artisan_v2 import box,turned,ring
# family, role, product, palette, bench typology
PROFILES=(
 ('wood','Atelier des rouleaux de cuisine tournés','rollingpin',('664a32','c7aa7b','7e8a70','b89a67','e2d9c6','ad9e88'),'lathe'),
 ('wood','Atelier des pilons de mortier','woodpestle',('604831','c4a676','819071','b49665','dfd8c4','ab9e86'),'lathe'),
 ('wood','Atelier des boutons de tiroir en bois','knobset',('574333','c4a77d','848d74','b29668','dfd7c6','a99c87'),'lathe'),
 ('metal','Atelier des rondelles à motifs','decorwasher',('45433b','b8aa89','819185','b7a17c','dcded1','a09e90'),'anvil'),
 ('metal','Atelier des petites attaches de lanternes','lampclip',('4b4137','bca384','858c7e','b79972','dfd8c9','a69d8c'),'anvil'),
 ('metal','Atelier des crochets pour ustensiles','hookset',('454841','b9b29a','85978b','b4aa8d','dde1d6','a2a59a'),'anvil'),
 ('ceramic','Atelier des gobelets cannelés','flutedcup',('624d3d','c4b79e','859b91','b6a58d','e0ded1','a49f91'),'wheel'),
 ('ceramic','Atelier des pots à collerettes','collarjar',('634c3b','c5b299','85988a','b79e80','e0dccc','a9a18f'),'wheel'),
 ('ceramic','Atelier des céramiques à points','dotbowl',('554c3e','c6b59e','879b91','b5a99a','e1e4dc','a3a99e'),'wheel'),
 ('cloth','Atelier des ceintures de tissu','fabricbelt',('574351','c6b0a1','9a849c','b29ca2','e4dbe3','b0a4af'),'loom'),
 ('cloth','Atelier des serviettes à fleurs','floraltowel',('514548','c6b3a0','89968f','b5a69c','e2ded9','aea8a1'),'loom'),
 ('cloth','Atelier des étuis de fils colorés','threadcase',('5d4344','c5aa98','9d848e','b39791','e5d8d6','b19f9e'),'loom'),
 ('paper','Atelier des pochettes de cartes','cardcase',('4d4a3e','c6bc9d','839584','b2a57b','dce1d2','a4a58f'),'press'),
 ('paper','Atelier des pages de carnet lignées','notepage',('584742','c5b29f','948d93','b49d9c','e1dcd9','ada5a4'),'press'),
 ('paper','Atelier des dossiers de plantes séchées','plantfolio',('50443b','c2a887','858c7d','b39a70','dfd7c6','aa9c88'),'press'),
 ('garden','Atelier des pots de fleurs à deux niveaux','tierpot',('546447','c2c299','7e9b77','b1aa7f','dbe5d1','a4a88f'),'rack'),
 ('garden','Atelier des paniers à terre de jardin','soilbasket',('5c6144','c6b991','839a74','b6a778','dfe1cb','a9a58b'),'rack'),
 ('garden','Atelier des jardinières à pieds','raisedpot',('46574e','b9bca6','859f93','a9b5a7','dce5db','9fa99e'),'rack'),
 ('food','Atelier des petits bols à épices douces','sweetbowl',('6a4b38','d0ab81','a19062','c9a26a','e8dac2','b5a086'),'assembly'),
 ('food','Atelier des dessous de plats','trivet',('685341','d2c19a','8d9675','c8b28a','e6e1d0','ada58f'),'assembly'),
 ('food','Atelier des petites corbeilles de pain','breadbasket',('694a35','c8ad83','8b906d','bf9d6c','e3dac6','b09e88'),'rack'),
 ('leather','Atelier des ceintures à pièces cousues','beltpatch',('4d3e35','c1a484','7d8e76','b0946d','ddd7c6','a69c88'),'assembly'),
 ('leather','Atelier des étuis de flacons de voyage','flaskcover',('514439','bfa782','83917a','b29a6d','ded8c4','aaa087'),'assembly'),
 ('leather','Atelier des étuis d’outils souples','softcase',('59443a','c5a68a','8d9482','b89d75','e3daca','ae9f8d'),'assembly'),
 ('decor','Atelier des motifs circulaires en bois','rosettewood',('62503a','c6b58c','859577','b6a172','e1dfcb','aaa38c'),'lathe'),
 ('decor','Atelier des bougeoirs à feuilles sculptées','leafholder',('5d4545','c6ad9a','988695','b69e99','e4d9d8','b1a2a3'),'wheel'),
 ('decor','Atelier des petits drapelets de fête','clothflags',('564752','c6b0a2','9588a0','b3a0aa','e3dbe4','b1a4b3'),'loom'),
 ('home','Atelier des boîtes à bâtonnets de parfum','scentbox',('635543','c9b993','8b9480','b7a98b','e3dfd1','aaa291'),'assembly'),
 ('home','Atelier des petites tables de chevet','nightstandmini',('5b4a39','c0ac88','868e79','b7a17b','e0dcd1','a49f91'),'anvil'),
 ('home','Atelier des petits paniers à couture','sewnbasket',('5c4836','c2aa80','7e8d75','b49768','e1d9c7','a99c87'),'rack'),
)
CATALOGUE=tuple((name,f'v9:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))

def item(m,kind,i=0,mode=0):
 cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3];t=(mode+i)%5
 if kind=='rollingpin':
  m.fut((-.18,.055,0),(.18,.055,0),.055,.052,cc,a.BOIS,24);m.fut((-.23,.055,0),(-.18,.055,0),.026,.026,a.DK,a.BOIS,16);m.fut((.18,.055,0),(.23,.055,0),.026,.026,a.DK,a.BOIS,16)
 elif kind=='woodpestle':
  turned(m,[(0,.047),(.035,.058),(.10,.033),(.20,.027),(.25,.042),(.28,.034)],cc,a.BOIS,24)
 elif kind=='knobset':
  box(m,0,0,0,.29,.035,.23,a.DK)
  for x in(-.09,0,.09):m.fut((x,.035,0),(x,.075,0),.022,.028,cc,a.BOIS,18);m.boule((x,.091,0),(.041,.024,.041),a.CL,a.BOIS,18,10)
 elif kind=='decorwasher':
  for j in range(3):
   with m.repere(-.09+j*.09,0,0):ring(m,0,.042,.022,.021,cc,a.LAITON,18);ring(m,.020,.034,.029,.006,a.CL,a.LAITON,18)
 elif kind=='lampclip':
  for x in(-.075,.075):box(m,x,0,0,.09,.024,.16,cc,a.FER,.008);m.courbe([(x-.04,.023,-.05),(x,.065,0),(x+.04,.023,.05)],.011,a.CL,a.LAITON,7)
 elif kind=='hookset':
  box(m,0,0,0,.27,.04,.16,a.DK)
  for x in(-.09,0,.09):m.courbe([(x,.039,-.04),(x,.09,-.02),(x,.10,.045),(x,.055,.075)],.010,cc,a.LAITON,7)
 elif kind=='flutedcup':
  a.shell_vase(m,.095,.17+.01*t,cc,a.ÉMAIL,1)
  for j in range(8):ang=j*pi/4;m.courbe([(cos(ang)*.065,.024,sin(ang)*.065),(cos(ang)*.095,.087,sin(ang)*.095),(cos(ang)*.066,.15,sin(ang)*.066)],.004,a.CL,a.ÉMAIL,6)
 elif kind=='collarjar':
  a.shell_vase(m,.105,.23,cc,a.GRÈS,0);ring(m,.195,.069,.056,.018,a.CL,a.GRÈS,24)
 elif kind=='dotbowl':
  turned(m,[(0,.08),(.022,.11),(.10,.145),(.12,.14),(.12,.126),(.092,.12),(.025,.075)],cc,a.GRÈS)
  for j in range(12):ang=j*pi/6;m.boule((cos(ang)*.142,.092,sin(ang)*.142),(.009,.010,.009),a.CL,a.ÉMAIL,10,6)
 elif kind=='fabricbelt':
  ring(m,0,.118,.098,.039,cc,a.ÉTOFFE);box(m,0,.038,.112,.060,.024,.034,a.CL,a.BOIS,.006)
  for j in range(8):ang=j*pi/4;m.poutre((cos(ang)*.11,.039,sin(ang)*.11),(cos(ang)*.105,.041,sin(ang)*.105),.004,a.CL)
 elif kind=='floraltowel':
  box(m,0,0,0,.31,.070,.26,cc,a.ÉTOFFE,.025)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.052,.072,sin(ang)*.052),(.018,.006,.028),a.CL,a.ÉTOFFE,10,6)
 elif kind=='threadcase':
  box(m,0,0,0,.30,.043,.22,a.DK)
  for x in(-.09,0,.09):m.fut((x,.043,0),(x,.117,0),.035,.035,cc,a.ÉTOFFE,16)
  for z in(-.10,.10):box(m,0,.042,z,.30,.049,.022,a.CL)
 elif kind=='cardcase':
  box(m,0,0,0,.23,.071,.29,cc,a.BOIS,.018);box(m,0,.07,0,.24,.029,.29,a.CL,a.ÉTOFFE,.010)
  box(m,0,.098,.065,.09,.011,.045,a.DK,a.BOIS,.005)
 elif kind=='notepage':
  box(m,0,0,0,.29,.04,.25,a.CL,a.ÉTOFFE,.006)
  for j in range(7):box(m,0,.04,-.102+j*.033,.23,.002,.003,a.DK,a.ÉTOFFE,.0007)
 elif kind=='plantfolio':
  a.livre(m,.30,.27,.051,cc,i);m.courbe([(-.10,.051,-.08),(0,.055,0),(.10,.051,.08)],.005,a.DK,a.ÉTOFFE,6)
  for j in range(4):m.boule((-.07+j*.045,.056,-.05+j*.03),(.026,.006,.015),a.MAT,a.ÉTOFFE,10,6)
 elif kind=='tierpot':
  a.shell_vase(m,.10,.16,cc,a.GRÈS,0)
  m.poutre((0,.121,0),(0,.31,0),.025,a.CL)
  for j in range(4):ang=j*pi/2;m.boule((cos(ang)*.037,.29,sin(ang)*.037),(.031,.016,.02),a.ACC,a.ÉTOFFE,12,8)
 elif kind=='soilbasket':
  turned(m,[(0,.10),(.025,.12),(.15,.145),(.16,.14),(.16,.126),(.14,.125),(.035,.093)],cc,a.BOIS)
  box(m,0,.055,0,.20,.080,.20,a.DK,a.GRÈS,.022)
 elif kind=='raisedpot':
  for x in(-.08,.08):
   for z in(-.06,.06):m.poutre((x,0,z),(x,.095,z),.025,a.DK)
  box(m,0,.093,0,.24,.04,.19,a.CL)
  with m.repere(0,.132,0):a.shell_vase(m,.094,.15,cc,a.GRÈS,0)
 elif kind=='sweetbowl':
  turned(m,[(0,.08),(.02,.11),(.065,.13),(.082,.126),(.082,.112),(.06,.10),(.023,.07)],a.CL,a.GRÈS)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.066,.058,sin(ang)*.066),(.025,.021,.022),cc,a.GRÈS,12,8)
 elif kind=='trivet':
  for x in(-.10,0,.10):box(m,x,0,0,.07,.036,.25,cc,a.BOIS,.012)
  for z in(-.08,.08):box(m,0,.035,z,.25,.025,.042,a.CL)
 elif kind=='breadbasket':
  box(m,0,0,0,.32,.045,.24,a.DK)
  for x in(-.145,.145):box(m,x,.044,0,.024,.10,.23,cc)
  for z in(-.104,.104):box(m,0,.044,z,.27,.10,.024,cc)
  for x in(-.085,.085):m.boule((x,.095,0),(.07,.05,.083),a.CL,a.GRÈS,18,10)
 elif kind=='beltpatch':
  ring(m,0,.120,.098,.041,cc,a.ÉTOFFE);box(m,0,.039,.114,.055,.026,.034,a.DK,a.LAITON,.006)
  for ang in(-pi/3,pi/3):
   x,z=cos(ang)*.11,sin(ang)*.11;box(m,x,.041,z,.027,.009,.025,a.CL,a.ÉTOFFE,.003)
 elif kind=='flaskcover':
  turned(m,[(0,.09),(.025,.105),(.155,.105),(.195,.058),(.21,.068)],cc,a.ÉTOFFE)
  m.courbe([(-.08,.15,0),(-.11,.22,0),(0,.27,0),(.11,.22,0),(.08,.15,0)],.008,a.CL,a.ÉTOFFE,7)
 elif kind=='softcase':
  box(m,0,0,0,.29,.06,.24,cc,a.ÉTOFFE,.022)
  for j in range(5):m.poutre((-.12+j*.055,.06,.075),(-.12+j*.055,.065,.10),.004,a.CL)
  box(m,0,.06,-.045,.29,.03,.10,a.DK,a.ÉTOFFE,.012)
 elif kind=='rosettewood':
  m.fut((0,0,0),(0,.035,0),.13,.13,cc,a.BOIS,24)
  for j in range(8):ang=j*pi/4;m.boule((cos(ang)*.082,.041,sin(ang)*.082),(.027,.009,.024),a.CL,a.BOIS,12,8)
 elif kind=='leafholder':
  ring(m,0,.112,.04,.027,cc,a.GRÈS)
  for j in range(6):ang=j*pi/3;m.boule((cos(ang)*.082,.037,sin(ang)*.082),(.037,.013,.024),cc,a.GRÈS,14,8)
  m.fut((0,0,0),(0,.13,0),.037,.034,a.CL,a.ÉTOFFE,18)
 elif kind=='clothflags':
  for j in range(4):x=(j-1.5)*.064;m.taille_douce((x,.04,0),(.051,.078,.115),(a.ACC,a.MAT,a.CL)[j%3],a.ÉTOFFE,coupe=.008)
  m.courbe([(-.13,.078,0),(0,.083,-.018),(.13,.078,0)],.005,a.DK,a.ÉTOFFE,6)
 elif kind=='scentbox':
  box(m,0,0,0,.29,.05,.18,cc,a.BOIS,.018)
  for j in range(6):m.poutre((-.11+j*.044,.050,-.07),(-.11+j*.044,.057,.07),.007,a.CL)
 elif kind=='nightstandmini':
  for x in(-.085,.085):
   for z in(-.068,.068):m.poutre((x,0,z),(x,.17,z),.026,a.DK)
  box(m,0,.16,0,.21,.045,.18,cc,a.BOIS,.017);box(m,0,.085,0,.17,.075,.14,a.DK);box(m,0,.106,.07,.048,.018,.012,a.CL,a.LAITON,.004)
 elif kind=='sewnbasket':
  turned(m,[(0,.095),(.024,.12),(.13,.145),(.145,.141),(.145,.127),(.13,.125),(.035,.09)],cc,a.BOIS)
  for y in(.05,.10):ring(m,y,.123+y*.12,.116+y*.12,.011,a.CL,a.BOIS)
  for j in range(3):m.fut((-.065+j*.065,.075,0),(-.065+j*.065,.15,0),.027,.027,(a.ACC,a.MAT,a.CL)[j],a.ÉTOFFE,16)
 else:return e.item(m,kind,i,mode)

def hero(m):
 fam,idx=a.ROLE[1].split(':')[1:];idx=int(idx);k=a.ART_SEED;prod=a.ROLE[2];typ=PROFILES[idx][4];h=.96
 w=2.0+.06*(k%3);p=1.04+.04*(k%2);a.table_support(m,w,p,h,k)
 # Deliberately different equipment silhouettes. All exposed working surfaces supported.
 if typ=='lathe':
  for x in(-.72,.18):box(m,x,h,-.14,.20,.36,.33,a.DK);m.fut((x,1.22,-.14),(x+.12,1.22,-.14),.053,.048,a.CL,a.LAITON,16)
  m.fut((-.56,1.22,-.14),(.12,1.22,-.14),.06,.06,a.MAT,a.BOIS,24)
  box(m,-.30,h+.30,.07,.67,.075,.12,a.CL);m.poutre((-.49,h+.38,.08),(-.12,h+.42,-.07),.028,a.DK)
 elif typ=='anvil':
  box(m,-.4,h,-.12,.46,.17,.39,a.DK);box(m,-.4,h+.17,-.12,.64,.095,.30,a.MAT,a.FER,.025);box(m,-.4,h+.265,-.12,.40,.06,.25,a.CL,a.FER,.014)
  with m.repere(-.4,h+.325,-.12):item(m,prod,4,k)
 elif typ=='wheel':
  m.fut((-.38,h,-.12),(-.38,h+.16,-.12),.34,.34,a.DK,a.BOIS,28)
  with m.repere(-.38,h+.16,-.12):item(m,prod,4,k)
  for j in range(3):box(m,-.67+j*.20,h,.29,.16,.029,.10,(a.ACC,a.MAT,a.CL)[j],a.GRÈS,.008)
 elif typ=='loom':
  for x in(-.72,.16):m.poutre((x,h,-.29),(x,1.85,-.29),.093,a.DK)
  for y in(h+.08,1.83):m.poutre((-.72,y,-.29),(.16,y,-.29),.095,a.CL)
  for j in range(16):x=-.65+j*.049;m.poutre((x,h+.11,-.29),(x,1.79,-.29),.008,a.MAT)
  for j in range(9):box(m,-.28,h+.14+j*.039,-.29,.75,.035,.038,(a.ACC,a.MAT,a.CL)[(j//3)%3],a.ÉTOFFE,.005)
 elif typ=='press':
  for x in(-.70,.10):m.poutre((x,h,-.24),(x,1.59,-.24),.095,a.DK)
  m.poutre((-.70,1.59,-.24),(.10,1.59,-.24),.12,a.CL)
  m.fut((-.30,1.37,-.24),(-.30,1.66,-.24),.037,.037,a.DK,a.FER,20);m.poutre((-.53,1.63,-.24),(-.07,1.63,-.24),.045,a.CL)
  box(m,-.30,h+.07,-.24,.60,.06,.42,a.DK)
  for j in range(4):box(m,-.30,h+.13+j*.012,-.24,.51,.012,.34,a.CL,a.ÉTOFFE,.002)
 elif typ=='rack':
  for x in(-.72,.12):m.poutre((x,h,-.29),(x,1.77,-.29),.080,a.DK)
  for y in(h+.15,1.47):box(m,-.30,y,-.29,.89,.075,.43,a.CL)
  for j in range(2):
   with m.repere(-.52+j*.44,1.545,-.29):item(m,prod,j,k)
  with m.repere(-.30,h+.225,-.29):item(m,prod,3,k)
 else:
  box(m,-.36,h,-.13,.67,.05,.48,a.DK)
  with m.repere(-.36,h+.05,-.13):item(m,prod,4,k)
  for x in(-.61,-.11):box(m,x,h+.05,-.13,.078,.16,.31,a.CL)
  m.poutre((-.64,h+.13,.03),(-.08,h+.13,.03),.023,a.DK)
 # Raised work-in-use tools and an explicit finished item visible in frontal view.
 v8.work_tools(m,fam,-.45,h,.29)
 with m.repere(.47,h,.12):item(m,prod,2,k)
 box(m,.50,.30,0,.66,.36,.50,a.DK);box(m,.50,.385,.25,.58,.19,.026,a.CL);box(m,.50,.47,.268,.10,.025,.017,a.ACC,a.LAITON,.005)
 # Real apron and braces, subtle detail under the working front edge.
 box(m,0,h-.19,p*.39,w*.80,.065,.062,a.DK)
 for x in(-w*.39,w*.39):box(m,x,h-.18,p*.40,.12,.08,.045,a.CL)

def stock(m):
 # Differentiated fixture orientation without sacrificing open front; V8 shelf variant for tall wares.
 idx=int(a.ROLE[1].split(':')[2]);prod=a.ROLE[2];k=a.ART_SEED;typ=PROFILES[idx][4]
 if typ in ('wheel','rack','loom'):return v8._V9_STOCK(m)
 w=1.78+.08*(k%3);p=.76+.035*(k%2)
 for x in(-w*.45,w*.45):box(m,x,0,0,.12,.12,p*.82,a.DK)
 box(m,0,.12,0,w,.57,p*.84,a.DK)
 for x in(-w*.25,w*.25):box(m,x,.19,p*.42,w*.43,.39,.027,a.CL);box(m,x,.36,p*.44,.071,.028,.017,a.ACC,a.LAITON,.006)
 box(m,0,.69,0,w,.095,p,a.CL)
 for j in range(4):
  with m.repere((j-1.5)*w*.22,.785,0):item(m,prod,j,k)
 # Elevated rear sample strip, actual mounted shelf; no decorative blank wall.
 for x in(-w*.46,w*.46):m.poutre((x,.785,-p*.37),(x,1.40,-p*.37),.075,a.DK)
 box(m,0,1.32,-p*.35,w,.075,p*.28,a.CL)
 for j in range(3):
  with m.repere((j-1)*w*.28,1.395,-p*.35):item(m,prod,j+4,k)

def _scoped(fn,*args):
 keys=('CATALOGUE','item','hero','stock');prev=tuple(getattr(v8,k)for k in keys);v8._V9_STOCK=v8.stock
 for k,v in zip(keys,(CATALOGUE,item,hero,stock)):setattr(v8,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(v8,k,v)
  del v8._V9_STOCK

def construire_candidat(row,role_index,seed):return _scoped(v8.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(v8.run,row,role_index,seed)
