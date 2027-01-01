"""Catalogue 23: declarative, validated craft assembly stages.
Frozen V18 scene foundation. Recipe data consists only of named geometry
operations, finite bounded dimensions and explicit phase/material selections.
Each authored role has a different assembly and three actual geometry stages.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v2 import box,turned,ring
from math import sin,cos,pi,isfinite,hypot
_previous_item=foundation.item
# Each operation: required phase, geometry primitive, color slot, material, args.
def B(stage,col,mat,x,y,z,w,h,d,bevel=.004):return (stage,'box',col,mat,(x,y,z,w,h,d,bevel))
def T(stage,col,mat,profile,n=24):return (stage,'turned',col,mat,(tuple(tuple(p)for p in profile),n))
def R(stage,col,mat,y,ro,ri,h,n=24):return (stage,'ring',col,mat,(y,ro,ri,h,n))
def P(stage,col,mat,p,q,r):return (stage,'beam',col,mat,(tuple(p),tuple(q),r))
def S(stage,col,mat,x,y,z,rx,ry,rz,n=14,lev=8):return (stage,'sphere',col,mat,((x,y,z),(rx,ry,rz),n,lev))
def C(stage,col,mat,path,r,n=7):return (stage,'curve',col,mat,(tuple(tuple(p)for p in path),r,n))
def F(stage,col,mat,p,q,r0,r1,n=18):return (stage,'cylinder',col,mat,(tuple(p),tuple(q),r0,r1,n))
def rel(stage,col,mat,x,y,z,operations):return (stage,'local',col,mat,(x,y,z,tuple(operations)))
MATS={'wood':lambda:a.BOIS,'cloth':lambda:a.ÉTOFFE,'ceramic':lambda:a.GRÈS,'metal':lambda:a.LAITON,'iron':lambda:a.FER,'glaze':lambda:a.ÉMAIL}
def _finite(v):
 if isinstance(v,bool):return False
 if isinstance(v,(int,float)):return isfinite(v) and abs(v)<=100
 if isinstance(v,(tuple,list)):return all(_finite(x)for x in v)
 return False
def _validate(op,depth=0):
 assert isinstance(op,tuple)and len(op)==5 and depth<=2,op
 stage,kind,col,mat,args=op
 assert type(stage)is int and stage in (0,1,2) and col in ('raw','accent','dark','light','detail') and mat in MATS
 if kind=='local':
  assert len(args)==4 and _finite(args[:3])
  for x in args[3]:_validate(x,depth+1)
 else:
  assert _finite(args),op
  if kind=='box':assert len(args)==7 and min(args[3:6])>0 and 0<=args[6]<=min(args[3:6])*.49
  elif kind=='turned':assert len(args)==2 and len(args[0])>=2 and all(len(p)==2 and p[0]>=0 and p[1]>0 for p in args[0])and 8<=args[1]<=40
  elif kind=='ring':assert len(args)==5 and args[0]>=0 and args[1]>args[2]>0 and args[3]>0 and 8<=args[4]<=40
  elif kind=='beam':assert len(args)==3 and len(args[0])==len(args[1])==3 and args[0]!=args[1] and args[2]>0
  elif kind=='sphere':assert len(args)==4 and len(args[0])==len(args[1])==3 and min(args[1])>0 and 8<=args[2]<=32 and 4<=args[3]<=16
  elif kind=='curve':assert len(args)==3 and len(args[0])>=2 and all(len(p)==3 for p in args[0]) and all(p!=q for p,q in zip(args[0],args[0][1:])) and args[1]>0 and 5<=args[2]<=12
  elif kind=='cylinder':assert len(args)==5 and len(args[0])==len(args[1])==3 and args[0]!=args[1] and min(args[2:4])>0 and 8<=args[4]<=40
  else:raise ValueError('unsupported geometry operation '+kind)
def build_recipe(m,ops,phase,col,validated=False):
 if not validated:
  assert type(phase)is int and 0<=phase<=2 and isinstance(ops,tuple)and len(ops)<=80
  for op in ops:_validate(op)
 for step,kind,slot,mat,args in ops:
  if step>phase:continue
  cc=col[slot];material=MATS[mat]()
  if kind=='box':box(m,*args[:6],cc,material,args[6])
  elif kind=='turned':turned(m,args[0],cc,material,args[1])
  elif kind=='ring':ring(m,*args[:4],cc,material,args[4])
  elif kind=='beam':m.poutre(*args,cc,material)
  elif kind=='sphere':m.boule(args[0],args[1],cc,material,args[2],args[3])
  elif kind=='curve':m.courbe(args[0],args[1],cc,material,args[2])
  elif kind=='cylinder':m.fut(*args[:4],cc,material,args[4])
  elif kind=='local':
   with m.repere(*args[:3]):build_recipe(m,args[3],phase,col,True)
# New authored craft products. Each has base and two geometric additions.
RECIPES={
'cornerbracket':(
 B(0,'dark','wood',0,0,0,.29,.032,.20),
 P(0,'raw','wood',(-.12,.032,-.07),(-.12,.17,.07),.022),
 P(0,'raw','wood',(.12,.032,-.07),(.12,.17,.07),.022),
 P(1,'accent','wood',(-.12,.17,.07),(.12,.17,.07),.024),
 B(2,'light','wood',0,.032,-.07,.23,.05,.034)),
'carvedknob':(
 T(0,'raw','wood',((0,.055),(.018,.075),(.035,.045),(.10,.024),(.13,.045),(.15,.040))),
 R(1,'accent','wood',.10,.048,.039,.008),
 S(2,'light','wood',0,.159,0,.026,.015,.026)),
'notchtray':(
 B(0,'dark','wood',0,0,0,.30,.034,.22),
 B(0,'raw','wood',-.136,.033,0,.025,.05,.22),
 B(0,'raw','wood',.136,.033,0,.025,.05,.22),
 B(1,'accent','wood',0,.033,-.098,.27,.05,.023),
 B(2,'light','wood',0,.033,.098,.27,.05,.023)),
'tripodbasin':(
 T(0,'raw','metal',((0,.076),(.02,.11),(.08,.14),(.095,.138),(.095,.125),(.075,.111),(.025,.065))),
 R(1,'accent','metal',.06,.132,.125,.006),
 C(2,'light','metal',((-.13,.075,0),(-.17,.085,0),(-.16,.045,0),(-.12,.04,0)),.009)),
'lockplatekit':(
 B(0,'dark','wood',0,0,0,.27,.032,.20),
 B(0,'raw','metal',0,.031,0,.16,.025,.12),
 F(1,'accent','metal',(0,.056,0),(0,.077,0),.026,.026,16),
 P(2,'light','metal',(-.06,.057,0),(.06,.057,0),.009)),
'candlecupkit':(
 T(0,'raw','metal',((0,.068),(.02,.078),(.035,.035),(.105,.025),(.125,.051))),
 R(1,'accent','metal',.124,.061,.041,.018),
 F(2,'detail','cloth',(0,.124,0),(0,.20,0),.034,.033,18)),
'flowerjugkit':(
 T(0,'raw','ceramic',((0,.075),(.025,.104),(.11,.118),(.15,.09),(.20,.045),(.22,.054),(.22,.043),(.19,.035),(.029,.065))),
 C(1,'accent','ceramic',((.05,.195,0),(.13,.18,0),(.13,.105,0),(.103,.078,0)),.010),
 R(2,'light','glaze',.073,.115,.109,.007)),
'ovalbowlkit':(
 T(0,'raw','ceramic',((0,.075),(.023,.107),(.075,.136),(.09,.138),(.09,.125),(.073,.113),(.026,.066))),
 R(1,'accent','ceramic',.074,.136,.129,.006),
 S(2,'detail','glaze',.07,.075,0,.018,.009,.020),
 S(2,'detail','glaze',-.07,.075,0,.018,.009,.020)),
'glazecupkit':(
 T(0,'raw','ceramic',((0,.061),(.022,.082),(.10,.09),(.135,.095),(.135,.082),(.11,.077),(.024,.052))),
 R(1,'accent','glaze',.095,.091,.085,.007),
 C(2,'light','ceramic',((.09,.108,0),(.13,.105,0),(.13,.053,0),(.086,.045,0)),.009)),
'clothfolio':(
 B(0,'raw','cloth',0,0,0,.28,.033,.22,.009),
 B(1,'accent','cloth',.01,.032,-.025,.25,.023,.16,.008),
 C(2,'light','cloth',((-.10,.054,.045),(0,.063,.056),(.10,.054,.045)),.004)),
'wovenbevel':(
 B(0,'raw','cloth',0,0,0,.30,.025,.12,.008),
 P(1,'accent','cloth',(-.12,.026,-.045),(.12,.026,.045),.005),
 P(1,'accent','cloth',(-.12,.029,.045),(.12,.029,-.045),.005),
 B(2,'light','cloth',0,.031,.052,.27,.004,.006,.001)),
'linenbow':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.01),
 S(1,'accent','cloth',-.046,.05,0,.043,.018,.023),
 S(1,'accent','cloth',.046,.05,0,.043,.018,.023),
 S(2,'light','cloth',0,.063,0,.021,.015,.020)),
'foldregister':(
 B(0,'dark','cloth',0,0,0,.29,.016,.21,.005),
 B(0,'raw','cloth',0,.016,0,.255,.03,.18,.003),
 B(1,'accent','cloth',0,.046,0,.29,.014,.21,.005),
 B(2,'light','cloth',-.07,.06,0,.024,.005,.21,.002)),
'pairednotes':(
 B(0,'raw','cloth',0,0,0,.28,.017,.19,.004),
 B(1,'accent','cloth',.012,.017,-.015,.24,.018,.17,.004),
 F(2,'light','ceramic',(.065,.035,.038),(.065,.047,.038),.024,.024,16)),
'ledgerbrace':(
 B(0,'dark','wood',0,0,0,.25,.032,.19),
 P(0,'raw','wood',(-.09,.032,-.07),(-.09,.19,.065),.022),
 P(0,'raw','wood',(.09,.032,-.07),(.09,.19,.065),.022),
 B(1,'accent','wood',0,.069,.076,.22,.11,.022),
 B(2,'light','cloth',0,.09,.089,.16,.065,.008,.003)),
'seedcup':(
 T(0,'raw','ceramic',((0,.062),(.022,.087),(.10,.10),(.12,.10),(.12,.087),(.10,.081),(.024,.05))),
 S(1,'accent','ceramic',-.035,.076,0,.028,.029,.026),
 S(1,'accent','ceramic',.035,.076,0,.028,.029,.026),
 P(2,'light','wood',(0,.08,0),(0,.20,0),.006)),
'stemholder':(
 B(0,'dark','wood',0,0,0,.26,.034,.19),
 P(1,'accent','wood',(-.08,.033,0),(-.08,.18,0),.008),
 P(1,'accent','wood',(.08,.033,0),(.08,.18,0),.008),
 S(2,'light','cloth',-.08,.18,0,.027,.014,.022),
 S(2,'light','cloth',.08,.18,0,.027,.014,.022)),
'planterbars':(
 B(0,'dark','wood',0,0,0,.29,.033,.21),
 B(0,'raw','wood',-.133,.032,0,.025,.095,.21),
 B(0,'raw','wood',.133,.032,0,.025,.095,.21),
 B(1,'accent','wood',0,.032,-.092,.27,.095,.024),
 B(1,'accent','wood',0,.032,.092,.27,.095,.024),
 P(2,'light','wood',(-.10,.126,0),(.10,.126,0),.012)),
'roundcakekit':(
 F(0,'raw','ceramic',(0,0,0),(0,.035,0),.104,.104,24),
 F(1,'accent','ceramic',(0,.035,0),(0,.048,0),.093,.093,22),
 S(2,'detail','ceramic',-.04,.055,0,.023,.009,.021),
 S(2,'detail','ceramic',.04,.055,0,.023,.009,.021)),
'braidloaf':(
 S(0,'raw','ceramic',-.06,.04,0,.072,.04,.058,20,10),
 S(0,'raw','ceramic',.06,.04,0,.072,.04,.058,20,10),
 S(1,'accent','ceramic',0,.057,0,.054,.036,.052,16,10),
 P(2,'light','ceramic',(-.045,.086,0),(.045,.086,0),.004)),
'savourydish':(
 T(0,'raw','ceramic',((0,.075),(.018,.105),(.055,.13),(.068,.13),(.068,.117),(.052,.109),(.018,.062))),
 S(1,'accent','ceramic',-.05,.054,.02,.025,.023,.021),
 S(1,'accent','ceramic',.04,.054,-.02,.024,.022,.021),
 P(2,'light','wood',(.04,.076,.025),(.15,.091,.025),.008)),
'patchcover':(
 B(0,'raw','cloth',0,0,0,.28,.044,.21,.012),
 B(1,'accent','cloth',.04,.044,.03,.12,.013,.11,.005),
 P(2,'light','cloth',(-.015,.058,.078),(.09,.058,.078),.004)),
'foldcase':(
 B(0,'raw','cloth',0,0,0,.27,.04,.20,.014),
 B(1,'accent','cloth',0,.039,.037,.27,.024,.12,.008),
 S(2,'light','metal',0,.064,.083,.012,.005,.012,12,8)),
'leatherpull':(
 B(0,'raw','cloth',-.10,0,0,.052,.031,.07,.008),
 B(0,'raw','cloth',.10,0,0,.052,.031,.07,.008),
 C(1,'accent','cloth',((-.10,.03,0),(-.08,.085,0),(0,.12,0),(.08,.085,0),(.10,.03,0)),.017,10),
 S(2,'light','metal',-.10,.032,0,.008,.004,.008,10,6),
 S(2,'light','metal',.10,.032,0,.008,.004,.008,10,6)),
'woodtortoise':(
 S(0,'raw','wood',0,.055,0,.098,.055,.062,22,12),
 S(1,'accent','wood',.105,.038,0,.036,.027,.026,16,10),
 S(2,'light','wood',-.054,.018,-.054,.024,.018,.023,12,8),
 S(2,'light','wood',-.054,.018,.054,.024,.018,.023,12,8)),
'petalpanel':(
 F(0,'raw','ceramic',(0,0,0),(0,.029,0),.112,.112,26),
 S(1,'accent','ceramic',-.059,.034,0,.029,.009,.022),
 S(1,'accent','ceramic',.059,.034,0,.029,.009,.022),
 S(2,'light','ceramic',0,.036,-.059,.022,.009,.029),
 S(2,'light','ceramic',0,.036,.059,.022,.009,.029)),
'leafpendantstand':(
 B(0,'dark','wood',0,0,0,.25,.032,.17),
 P(0,'raw','wood',(0,.031,0),(0,.255,0),.012),
 P(1,'accent','wood',(0,.255,0),(-.085,.215,0),.006),
 P(1,'accent','wood',(0,.255,0),(.085,.215,0),.006),
 P(2,'dark','cloth',(-.085,.215,0),(-.085,.145,0),.004),
 P(2,'dark','cloth',(.085,.215,0),(.085,.145,0),.004),
 S(2,'light','cloth',-.085,.145,0,.028,.016,.023),
 S(2,'light','cloth',.085,.145,0,.028,.016,.023)),
'cupbrushcase':(
 B(0,'dark','wood',0,0,0,.28,.033,.19),
 B(0,'raw','wood',-.128,.032,0,.024,.078,.19),
 B(0,'raw','wood',.128,.032,0,.024,.078,.19),
 P(1,'accent','wood',(-.075,.046,-.06),(-.075,.05,.06),.015),
 P(1,'accent','wood',(.075,.046,-.06),(.075,.05,.06),.015),
 B(2,'light','wood',-.075,.056,-.045,.052,.026,.06,.006),
 B(2,'light','wood',.075,.056,-.045,.052,.026,.06,.006)),
'linenchest':(
 B(0,'dark','wood',0,0,0,.29,.034,.22),
 B(0,'raw','wood',-.133,.033,0,.024,.085,.22),
 B(0,'raw','wood',.133,.033,0,.024,.085,.22),
 B(1,'accent','wood',0,.033,-.098,.27,.085,.023),
 B(1,'accent','wood',0,.033,.098,.27,.085,.023),
 B(2,'light','cloth',0,.034,0,.22,.05,.16,.01)),
'trayloop':(
 B(0,'dark','wood',0,0,0,.29,.034,.22),
 B(1,'accent','wood',0,.033,-.095,.27,.05,.023),
 B(1,'accent','wood',0,.033,.095,.27,.05,.023),
 C(2,'light','wood',((-.136,.034,-.067),(-.136,.096,0),(-.136,.034,.067)),.01),
 C(2,'light','wood',((.136,.034,-.067),(.136,.096,0),(.136,.034,.067)),.01))
}
PROFILES=(
 ('wood','Maison-atelier des artisans de petites équerres de rangement','cornerbracket',('5b4a37','c6b28b','937453','b8a779','ddd2c1','968671'),'fitting'),
 ('wood','Maison-atelier de tournage des boutons de coffret galbés','carvedknob',('634e38','c8af85','798e78','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Maison-atelier de montage des plateaux à encoches','notchtray',('5b4a3b','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Maison-atelier des petites vasques à une anse','tripodbasin',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Maison-atelier de pose des plaques de coffret décoratives','lockplatekit',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Maison-atelier de montage des petits bougeoirs','candlecupkit',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Maison-atelier de décoration des petites cruches à bande','flowerjugkit',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Maison-atelier de préparation des coupelles à double motif','ovalbowlkit',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Maison-atelier de montage des tasses à anse fine','glazecupkit',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Maison-atelier de pliage de protège-carnets textiles','clothfolio',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Maison-atelier de tissage des petits bandeaux à croix','wovenbevel',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Maison-atelier de finition des textiles à nœud','linenbow',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Maison-atelier de reliure des registres à bande','foldregister',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Maison-atelier de préparation des notes cachetées','pairednotes',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Maison-atelier des assembleurs de supports de notes','ledgerbrace',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Maison-atelier de préparation des godets à pousses','seedcup',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Maison-atelier de montage des supports de fleurs sèches','stemholder',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Maison-atelier de montage des jardinières à barre','planterbars',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Maison-atelier des petites galettes à garniture double','roundcakekit',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Maison-atelier de préparation de petits pains assemblés','braidloaf',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Maison-atelier de présentation des petites assiettes salées','savourydish',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Maison-atelier de reprise des couvertures de cuir rapiécées','patchcover',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Maison-atelier de préparation des petites housses à fermoir','foldcase',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Maison-atelier de montage des petits tirants en cuir','leatherpull',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Maison-atelier de sculpture de petites tortues décoratives','woodtortoise',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Maison-atelier de mosaïque des petits panneaux à pétales','petalpanel',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Maison-atelier de montage des petits mobiles de feuilles','leafpendantstand',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Maison-atelier de montage des boîtes de brosses jumelles','cupbrushcase',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Maison-atelier des petites caisses de linge de toilette','linenchest',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Maison-atelier de montage des plateaux à deux anses hautes','trayloop',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v23:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
def item(m,kind,i=0,mode=0):
 if kind not in RECIPES:return _previous_item(m,kind,i,mode)
 phase=i%3;cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
 col={'raw':a.CL if phase==0 else cc,'accent':cc,'dark':a.DK,'light':a.CL,'detail':a.MAT}
 return build_recipe(m,RECIPES[kind],phase,col,True)
def _scoped(fn,*args):
 keys=('PROFILES','CATALOGUE','item');prev=tuple(getattr(foundation,k)for k in keys)
 for k,v in zip(keys,(PROFILES,CATALOGUE,item)):setattr(foundation,k,v)
 try:return fn(*args)
 finally:
  for k,v in zip(keys,prev):setattr(foundation,k,v)
def construire_candidat(row,role_index,seed):return _scoped(foundation.construire_candidat,row,role_index,seed)
def run(row,role_index,seed):return _scoped(foundation.run,row,role_index,seed)
