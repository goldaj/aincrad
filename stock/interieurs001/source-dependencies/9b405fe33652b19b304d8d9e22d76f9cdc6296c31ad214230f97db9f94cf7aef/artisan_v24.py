"""Catalogue 24: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'cornerstoolkit':(
 B(0,'dark','wood',0,0,0,.26,.036,.20),
 P(0,'raw','wood',(-.10,.035,-.065),(-.10,.125,-.065),.026),
 P(0,'raw','wood',(.10,.035,.065),(.10,.125,.065),.026),
 P(1,'accent','wood',(-.10,.035,.065),(-.10,.125,.065),.026),
 P(1,'accent','wood',(.10,.035,-.065),(.10,.125,-.065),.026),
 B(2,'light','wood',0,.124,0,.27,.038,.21,.012)),
'steppedspoolkit':(
 T(0,'raw','wood',((0,.082),(.022,.095),(.036,.054),(.15,.054),(.17,.089))),
 R(1,'accent','wood',.066,.062,.054,.009),
 R(2,'light','wood',.122,.062,.054,.009)),
'handleboardkit':(
 B(0,'raw','wood',0,0,0,.29,.034,.21,.014),
 C(1,'accent','wood',((-.142,.033,-.06),(-.165,.065,0),(-.142,.033,.06)),.010),
 C(2,'light','wood',((.142,.033,-.06),(.165,.065,0),(.142,.033,.06)),.010)),
'pairhooks':(
 B(0,'dark','wood',0,0,0,.26,.032,.20),
 C(1,'accent','metal',((-.075,.031,-.04),(-.075,.095,-.04),(-.075,.12,.02),(-.075,.085,.045)),.009),
 C(2,'light','metal',((.075,.031,-.04),(.075,.095,-.04),(.075,.12,.02),(.075,.085,.045)),.009)),
'bowhandlekit':(
 B(0,'raw','metal',-.10,0,0,.055,.024,.064,.006),
 B(0,'raw','metal',.10,0,0,.055,.024,.064,.006),
 C(1,'accent','metal',((-.10,.024,0),(-.08,.085,0),(0,.105,0),(.08,.085,0),(.10,.024,0)),.009),
 S(2,'light','metal',-.10,.025,0,.009,.004,.009,10,6),
 S(2,'light','metal',.10,.025,0,.009,.004,.009,10,6)),
'threelegcupkit':(
 F(0,'raw','metal',(-.065,0,0),(-.065,.044,0),.017,.020,12),
 F(0,'raw','metal',(.033,0,.057),(.033,.044,.057),.017,.020,12),
 F(0,'raw','metal',(.033,0,-.057),(.033,.044,-.057),.017,.020,12),
 rel(1,'accent','metal',0,.043,0,(T(0,'accent','metal',((0,.071),(.024,.10),(.065,.125),(.075,.123),(.075,.111),(.062,.103),(.022,.064))),)),
 R(2,'light','metal',.112,.123,.115,.008)),
'doublebudjug':(
 T(0,'raw','ceramic',((0,.07),(.021,.095),(.10,.11),(.14,.077),(.19,.042),(.21,.052),(.21,.041),(.18,.034),(.026,.06))),
 C(1,'accent','ceramic',((.048,.183,0),(.126,.18,0),(.126,.10,0),(.103,.078,0)),.009),
 S(2,'light','glaze',-.103,.11,0,.009,.016,.009),
 S(2,'light','glaze',.103,.11,0,.009,.016,.009)),
'saucerfootkit':(
 T(0,'raw','ceramic',((0,.074),(.02,.081),(.04,.035),(.064,.046))),
 rel(1,'accent','ceramic',0,.063,0,(T(0,'accent','ceramic',((0,.056),(.018,.11),(.052,.13),(.06,.13),(.06,.117),(.049,.109),(.019,.052))),)),
 R(2,'light','glaze',.115,.129,.122,.008)),
'stripedjar':(
 T(0,'raw','ceramic',((0,.075),(.024,.10),(.11,.115),(.17,.092),(.19,.088),(.19,.077),(.16,.073),(.027,.065))),
 R(1,'accent','glaze',.065,.112,.105,.007),
 R(2,'light','glaze',.11,.115,.109,.007)),
'clothpadtrim':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.012),
 S(1,'accent','cloth',0,.064,0,.126,.028,.088,20,10),
 C(2,'light','cloth',((-.10,.067,.068),(0,.086,.073),(.10,.067,.068)),.004)),
'wovenrollkit':(
 F(0,'raw','cloth',(-.10,.047,0),(.10,.047,0),.047,.047,20),
 F(1,'accent','cloth',(-.068,.047,0),(-.052,.047,0),.05,.05,20),
 F(2,'light','cloth',(.052,.047,0),(.068,.047,0),.05,.05,20)),
'foldedribbonkit':(
 B(0,'raw','cloth',0,0,0,.29,.024,.12,.008),
 B(1,'accent','cloth',0,.024,0,.21,.015,.11,.005),
 B(2,'light','cloth',0,.039,0,.026,.004,.11,.0015)),
'bookmarkfolio':(
 B(0,'dark','cloth',0,0,0,.28,.016,.20,.005),
 B(0,'raw','cloth',0,.016,0,.25,.035,.18,.004),
 B(1,'accent','cloth',0,.051,0,.28,.014,.20,.005),
 P(2,'light','cloth',(.065,.065,-.08),(.065,.065,.115),.004)),
'letterbundle':(
 B(0,'raw','cloth',0,0,0,.27,.015,.19,.004),
 B(1,'accent','cloth',.012,.015,-.02,.25,.017,.17,.004),
 B(2,'light','cloth',0,.032,0,.021,.005,.19,.002)),
'notesrackkit':(
 B(0,'dark','wood',0,0,0,.27,.032,.20),
 P(0,'raw','wood',(-.10,.032,-.065),(-.10,.17,.055),.022),
 P(0,'raw','wood',(.10,.032,-.065),(.10,.17,.055),.022),
 B(1,'accent','wood',0,.075,.066,.23,.09,.024),
 B(2,'light','cloth',0,.091,.080,.17,.06,.008,.003)),
'herbstemcup':(
 T(0,'raw','ceramic',((0,.064),(.022,.091),(.10,.102),(.115,.101),(.115,.088),(.097,.083),(.024,.052))),
 P(1,'accent','wood',(-.025,.082,0),(-.025,.18,0),.006),
 P(1,'accent','wood',(.025,.082,0),(.025,.18,0),.006),
 S(2,'light','cloth',-.025,.18,0,.022,.012,.018),
 S(2,'light','cloth',.025,.18,0,.022,.012,.018)),
'seedbowlkit':(
 T(0,'raw','ceramic',((0,.073),(.022,.11),(.066,.133),(.08,.13),(.08,.117),(.066,.109),(.023,.062))),
 S(1,'accent','ceramic',-.045,.056,0,.02,.025,.022),
 S(1,'accent','ceramic',.045,.056,0,.02,.025,.022),
 S(2,'light','ceramic',0,.057,.044,.023,.023,.020)),
'twinstemstand':(
 B(0,'dark','wood',0,0,0,.27,.033,.18),
 P(0,'raw','wood',(-.09,.032,0),(-.09,.13,0),.008),
 P(1,'accent','wood',(.09,.032,0),(.09,.18,0),.008),
 S(2,'light','cloth',-.09,.13,0,.026,.013,.022),
 S(2,'light','cloth',.09,.18,0,.026,.013,.022)),
'cakediskkit':(
 F(0,'raw','ceramic',(0,0,0),(0,.036,0),.106,.106,26),
 F(1,'accent','ceramic',(0,.036,0),(0,.05,0),.091,.091,22),
 S(2,'light','ceramic',0,.057,0,.031,.009,.029)),
'loafscorekit':(
 S(0,'raw','ceramic',0,.055,0,.137,.055,.08,24,14),
 P(1,'accent','ceramic',(-.04,.105,-.025),(-.04,.105,.025),.004),
 P(2,'light','ceramic',(.04,.105,-.025),(.04,.105,.025),.004)),
'berryservicekit':(
 T(0,'raw','ceramic',((0,.073),(.022,.105),(.06,.13),(.076,.13),(.076,.118),(.061,.108),(.02,.063))),
 S(1,'accent','ceramic',-.045,.057,0,.022,.021,.022),
 S(1,'accent','ceramic',.045,.057,0,.022,.021,.022),
 S(2,'detail','ceramic',0,.061,.04,.021,.019,.02),
 S(2,'light','ceramic',0,.061,-.04,.021,.019,.02)),
'seamcoverkit':(
 B(0,'raw','cloth',0,0,0,.29,.045,.21,.012),
 B(1,'accent','cloth',.01,.044,.045,.27,.021,.11,.007),
 P(2,'light','cloth',(-.11,.066,.087),(.11,.066,.087),.004)),
'twopatchkit':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.01),
 B(1,'accent','cloth',-.058,.036,0,.10,.013,.12,.005),
 B(2,'light','cloth',.058,.036,0,.10,.013,.12,.005)),
'loopcasekit':(
 B(0,'raw','cloth',0,0,0,.27,.047,.20,.014),
 B(1,'accent','cloth',0,.046,.039,.27,.023,.12,.008),
 C(2,'light','cloth',((-.07,.068,.084),(0,.081,.09),(.07,.068,.084)),.005)),
'woodgoatkit':(
 S(0,'raw','wood',0,.058,0,.102,.058,.048,22,12),
 S(1,'accent','wood',.081,.111,0,.036,.037,.031,16,10),
 P(2,'light','wood',(.08,.143,-.016),(.064,.177,-.019),.008),
 P(2,'light','wood',(.08,.143,.016),(.064,.177,.019),.008)),
'petalringkit':(
 F(0,'raw','ceramic',(0,0,0),(0,.028,0),.112,.112,26),
 R(1,'accent','ceramic',.028,.092,.084,.006),
 S(2,'light','ceramic',-.048,.033,0,.022,.009,.020),
 S(2,'light','ceramic',.048,.033,0,.022,.009,.020)),
'woodmobilekit':(
 B(0,'dark','wood',0,0,0,.25,.032,.17),
 P(0,'raw','wood',(0,.031,0),(0,.25,0),.013),
 P(1,'accent','wood',(0,.25,0),(-.085,.214,0),.006),
 P(1,'accent','wood',(0,.25,0),(.085,.214,0),.006),
 P(2,'dark','cloth',(-.085,.214,0),(-.085,.145,0),.004),
 P(2,'dark','cloth',(.085,.214,0),(.085,.145,0),.004),
 S(2,'light','wood',-.085,.145,0,.026,.018,.02),
 S(2,'light','wood',.085,.145,0,.026,.018,.02)),
'combboxkit':(
 B(0,'dark','wood',0,0,0,.27,.033,.19),
 B(0,'raw','wood',-.123,.032,0,.024,.08,.19),
 B(0,'raw','wood',.123,.032,0,.024,.08,.19),
 B(1,'accent','wood',0,.032,-.083,.25,.08,.023),
 P(2,'light','wood',(-.09,.045,.02),(.09,.045,.02),.014)),
'linenstepkit':(
 B(0,'dark','wood',0,0,0,.28,.034,.20),
 B(0,'raw','wood',-.10,.033,0,.06,.065,.17),
 B(0,'raw','wood',.10,.033,0,.06,.065,.17),
 B(1,'accent','wood',0,.098,0,.27,.027,.17),
 B(2,'light','cloth',0,.125,0,.22,.038,.14,.012)),
'cuptraykit':(
 B(0,'dark','wood',0,0,0,.29,.034,.22),
 B(1,'accent','wood',-.133,.033,0,.024,.065,.22),
 B(1,'accent','wood',.133,.033,0,.024,.065,.22),
 rel(2,'light','ceramic',0,.034,0,(T(0,'light','ceramic',((0,.04),(.06,.052),(.075,.052),(.075,.041),(.012,.03)),16),)))
}
PROFILES=(
 ('wood','Maison-atelier de montage des petits tabourets en pièces','cornerstoolkit',('5b4a37','c6b28b','937453','b8a779','ddd2c1','968671'),'fitting'),
 ('wood','Maison-atelier de tournage des bobines à double gorge','steppedspoolkit',('634e38','c8af85','798e78','b9a372','e1d8c8','9f8d77'),'lathe'),
 ('wood','Maison-atelier des planchettes à poignée de côté','handleboardkit',('5b4a3b','c4b197','a08469','b4a58a','e0d7c8','988879'),'sorting'),
 ('metal','Maison-atelier de montage des crochets de mur jumelés','pairhooks',('49413b','b9aa96','957951','b6a58d','ded6ca','8b847b'),'anvil'),
 ('metal','Maison-atelier de montage des poignées arquées','bowhandlekit',('4b443b','bfad95','758888','b6a487','e1d9cb','978c7c'),'fitting'),
 ('metal','Maison-atelier d’assemblage des petites coupes tripodes','threelegcupkit',('4e4842','c0afa2','a77558','b3a496','e0d9cf','8f877d'),'anvil'),
 ('ceramic','Maison-atelier de montage des cruchons à deux pastilles','doublebudjug',('635341','c8b89d','778c65','bba98d','e3dbcd','9b8977'),'wheel'),
 ('ceramic','Maison-atelier de montage des soucoupes à pied élancé','saucerfootkit',('5d4d44','c6b59d','956f65','b7a991','e4dccf','9d8b78'),'drying'),
 ('ceramic','Maison-atelier de décoration des jarres à deux bandeaux','stripedjar',('65523f','c4b293','759586','b8a887','e4dbcb','978875'),'wheel'),
 ('cloth','Maison-atelier de rembourrage de petits coussins bordés','clothpadtrim',('5a464d','c6b0a6','7b6e93','b4a2ac','e6dad1','9c887b'),'fitting'),
 ('cloth','Maison-atelier des petits rouleaux de tissu à deux liens','wovenrollkit',('5c4648','c8b1a2','a67064','b8a09e','e6dacf','9b8777'),'loom'),
 ('cloth','Maison-atelier de pliage de rubans à bande centrale','foldedribbonkit',('52524e','c5baad','728d94','b2a9a7','e6e0d0','9c8d7d'),'drying'),
 ('paper','Maison-atelier de montage des carnets à signet latéral','bookmarkfolio',('55493d','c5b89c','9c7960','b4a98c','e3dbcb','958676'),'press'),
 ('paper','Maison-atelier de préparation des billets en liasses','letterbundle',('5a493b','c6af8a','708984','b8a37f','e5dac8','9b8673'),'sorting'),
 ('paper','Maison-atelier de montage des chevalets de notes courts','notesrackkit',('56473d','c7b193','9d8c64','b5a380','e4d9ca','a28e77'),'fitting'),
 ('garden','Maison-atelier de préparation des godets à deux tiges','herbstemcup',('54634a','c3c59d','6a8b59','b1b185','dee2d0','948771'),'rack'),
 ('garden','Maison-atelier de présentation des graines de trois sortes','seedbowlkit',('536249','c2c19b','758b87','aeaf8a','dee2d0','958776'),'drying'),
 ('garden','Maison-atelier des petits supports de fleurs de tailles variées','twinstemstand',('4f5d4a','bfc2a0','9c8a66','abb093','dfe3d1','978773'),'sorting'),
 ('food','Maison-atelier de préparation des galettes à cœur décoré','cakediskkit',('6b4c37','d1b180','b68959','c9a170','ecddc8','a28d73'),'drying'),
 ('food','Maison-atelier des petits pains à deux grignes','loafscorekit',('6c4d38','d0b383','9d7b65','c7a574','ecddca','a38c77'),'sorting'),
 ('food','Maison-atelier de préparation des coupes de quatre baies','berryservicekit',('654c3a','ccb991','9e645e','bca984','e3dbc8','a28c74'),'wheel'),
 ('leather','Maison-atelier des couvertures de cuir à couture frontale','seamcoverkit',('53443a','c0a884','967058','b39d7a','e2d9c7','978574'),'fitting'),
 ('leather','Maison-atelier de reprise des housses à deux pièces','twopatchkit',('57453a','c4a987','7c8c84','b3a17c','e5d9c7','9c8775'),'assembly'),
 ('leather','Maison-atelier de finition des pochettes à boucle de fil','loopcasekit',('53463b','c1ac8b','aa7b57','b1a183','e2dac9','958676'),'fitting'),
 ('decor','Maison-atelier de sculpture de petites chèvres en bois','woodgoatkit',('63543d','c8b88f','8e7f5f','b9a87d','e5dfca','9d8a71'),'lathe'),
 ('decor','Maison-atelier de décoration de médaillons à pétales latéraux','petalringkit',('63463e','c7ad90','946d6d','bba37d','e6dacd','9b8777'),'wheel'),
 ('decor','Maison-atelier de montage des petits mobiles à perles en bois','woodmobilekit',('4f594d','bfc3a8','738d87','a9af9a','dee3d4','98887b'),'drying'),
 ('home','Maison-atelier de montage des boîtes à peigne en corne factice','combboxkit',('5b4d3f','c4b493','917a65','b6a78b','e3dccb','9c8b77'),'lathe'),
 ('home','Maison-atelier de montage des supports de linge sur tablette','linenstepkit',('5a4d3c','c0b289','778e8b','b4a37b','e2dbca','958775'),'sorting'),
 ('home','Maison-atelier de montage des plateaux à gobelet intégré','cuptraykit',('5d4c3a','c6b286','a57c5c','b9a57d','e3dac7','9a8573'),'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v24:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
