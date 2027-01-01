"""Catalogue 32: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'highjointbench':(
 B(0,'dark','wood',0,0,0,.285,.034,.195),
 P(0,'raw','wood',(-.11,.033,-.057),(-.11,.164,-.057),.021),
 P(0,'raw','wood',(.11,.033,-.057),(.11,.164,-.057),.021),
 P(1,'accent','wood',(-.11,.14,-.057),(.11,.14,-.057),.02),
 B(2,'light','wood',0,.164,-.035,.274,.026,.13)),
'flaconpedestal':(
 T(0,'raw','wood',((0,.069),(.024,.094),(.039,.042),(.095,.035),(.121,.058),(.124,.057))),
 R(1,'accent','wood',.091,.046,.035,.01),
 rel(2,'light','ceramic',0,.124,0,(T(0,'light','ceramic',((0,.036),(.017,.049),(.066,.043),(.076,.024),(.076,.016),(.06,.033),(.018,.029))),))),
'raisedwritingstand':(
 B(0,'dark','wood',0,0,0,.28,.033,.20),
 P(0,'raw','wood',(-.11,.032,-.065),(-.11,.177,.04),.019),
 P(0,'raw','wood',(.11,.032,-.065),(.11,.177,.04),.019),
 B(1,'accent','wood',0,.09,.032,.24,.029,.11),
 B(2,'light','cloth',0,.177,.048,.174,.017,.089,.004)),
'squarepullring':(
 B(0,'raw','metal',0,0,0,.13,.025,.13,.007),
 B(1,'accent','metal',0,.024,0,.062,.025,.062,.004),
 R(2,'light','metal',.049,.042,.030,.009,26)),
'slantmetaltray':(
 B(0,'dark','metal',0,0,0,.26,.026,.19,.007),
 P(1,'accent','metal',(-.105,.026,-.058),(-.078,.104,-.041),.013),
 P(1,'accent','metal',(.105,.026,.058),(.078,.104,.041),.013),
 B(2,'light','metal',0,.103,0,.21,.019,.14,.006)),
'triplecandlecup':(
 R(0,'raw','metal',0,.094,.069,.019),
 P(0,'raw','metal',(0,.017,0),(0,.121,0),.017),
 P(1,'accent','metal',(-.072,.125,0),(.072,.125,0),.01),
 R(2,'light','metal',.137,.041,.028,.008),
 rel(2,'light','metal',-.072,.125,0,(R(0,'light','metal',0,.03,.021,.008),)),
 rel(2,'light','metal',.072,.125,0,(R(0,'light','metal',0,.03,.021,.008),))),
'ribbedvase':(
 T(0,'raw','ceramic',((0,.069),(.021,.097),(.091,.118),(.146,.073),(.18,.044),(.18,.033),(.14,.062),(.025,.055))),
 R(1,'accent','glaze',.06,.109,.098,.007),
 R(1,'accent','glaze',.09,.119,.109,.007),
 R(2,'light','glaze',.122,.096,.088,.007)),
'soupbowl':(
 T(0,'raw','ceramic',((0,.073),(.023,.111),(.081,.13),(.092,.13),(.092,.117),(.08,.114),(.025,.064))),
 C(1,'accent','ceramic',((-.129,.079,0),(-.16,.098,0),(-.164,.075,0),(-.127,.059,0)),.008),
 C(2,'light','ceramic',((.129,.079,0),(.16,.098,0),(.164,.075,0),(.127,.059,0)),.008)),
'pairedspotpot':(
 T(0,'raw','ceramic',((0,.073),(.021,.10),(.111,.113),(.151,.084),(.174,.078),(.174,.064),(.148,.072),(.025,.06))),
 S(1,'accent','glaze',-.111,.105,0,.012,.02,.018),
 S(2,'light','glaze',.111,.105,0,.012,.02,.018)),
'crossseampad':(
 B(0,'raw','cloth',0,0,0,.284,.037,.20,.012),
 S(1,'accent','cloth',0,.046,0,.12,.021,.084,22,10),
 C(2,'light','cloth',((-.095,.055,0),(0,.069,0),(.095,.055,0)),.004),
 C(2,'light','cloth',((0,.055,-.065),(0,.077,0),(0,.055,.065)),.004)),
'edgeweave':(
 B(0,'raw','cloth',0,0,0,.29,.025,.157,.008),
 B(1,'accent','cloth',0,.025,-.054,.25,.012,.03,.003),
 B(2,'light','cloth',0,.025,.054,.25,.012,.03,.003)),
'woolframe':(
 B(0,'dark','wood',0,0,0,.29,.034,.17),
 P(0,'raw','wood',(-.114,.033,0),(-.114,.16,0),.014),
 P(0,'raw','wood',(.114,.033,0),(.114,.16,0),.014),
 P(1,'accent','wood',(-.114,.158,0),(.114,.158,0),.01),
 S(2,'light','cloth',0,.096,0,.061,.061,.053,20,10)),
'mixedcornerledger':(
 B(0,'dark','cloth',0,0,0,.279,.016,.195,.004),
 B(0,'raw','cloth',0,.016,0,.25,.044,.175,.004),
 B(1,'accent','cloth',0,.06,0,.279,.015,.195,.004),
 B(2,'light','metal',-.116,.075,-.076,.034,.006,.034,.002),
 B(2,'detail','cloth',.116,.075,.076,.034,.006,.034,.002)),
'beltletter':(
 B(0,'raw','cloth',0,0,0,.264,.017,.186,.004),
 B(1,'accent','cloth',0,.017,-.032,.245,.011,.09,.003),
 B(2,'light','cloth',.039,.028,0,.024,.006,.185,.002)),
'cardlowstand':(
 B(0,'dark','wood',0,0,0,.25,.034,.20),
 P(0,'raw','wood',(-.094,.033,-.06),(-.094,.132,.052),.016),
 P(0,'raw','wood',(.094,.033,-.06),(.094,.132,.052),.016),
 B(1,'accent','wood',0,.061,.054,.22,.038,.025),
 B(2,'light','cloth',0,.092,.069,.169,.054,.008,.002)),
'vinerack':(
 B(0,'dark','wood',0,0,0,.28,.033,.18),
 P(0,'raw','wood',(-.11,.032,0),(-.11,.22,0),.012),
 P(0,'raw','wood',(.11,.032,0),(.11,.22,0),.012),
 P(1,'accent','wood',(-.11,.147,0),(.11,.147,0),.009),
 P(1,'accent','wood',(-.11,.217,0),(.11,.217,0),.009),
 C(2,'light','wood',((-.07,.033,0),(-.09,.085,0),(-.055,.141,.02),(0,.184,.01),(.043,.218,0)),.005)),
'roundleafpot':(
 T(0,'raw','ceramic',((0,.064),(.021,.091),(.102,.102),(.118,.101),(.118,.089),(.101,.09),(.022,.055))),
 P(1,'accent','wood',(0,.052,0),(0,.194,0),.006),
 S(2,'light','cloth',-.029,.167,0,.029,.019,.022),
 S(2,'light','cloth',.029,.167,0,.029,.019,.022),
 S(2,'detail','cloth',0,.194,.013,.022,.018,.024)),
'seedrowbox':(
 B(0,'dark','wood',0,0,0,.29,.034,.21),
 B(0,'raw','wood',-.13,.033,0,.027,.077,.20),
 B(0,'raw','wood',.13,.033,0,.027,.077,.20),
 B(1,'accent','wood',0,.033,-.03,.25,.061,.019),
 B(2,'light','wood',0,.033,.03,.25,.061,.019)),
'weaveroll':(
 S(0,'raw','ceramic',0,.05,0,.125,.05,.067,24,12),
 C(1,'accent','ceramic',((-.102,.061,-.028),(-.052,.091,.022),(0,.103,-.026),(.052,.091,.022),(.102,.061,-.028)),.009),
 C(2,'light','ceramic',((-.102,.061,.028),(-.052,.091,-.022),(0,.103,.026),(.052,.091,-.022),(.102,.061,.028)),.009)),
'fruitringcake':(
 F(0,'raw','ceramic',(0,0,0),(0,.032,0),.106,.108,26),
 R(1,'accent','ceramic',.031,.102,.083,.01),
 S(2,'light','ceramic',-.049,.043,.027,.021,.011,.019),
 S(2,'light','ceramic',.049,.043,.027,.021,.011,.019),
 S(2,'detail','ceramic',0,.043,-.055,.022,.011,.02)),
'mixednutbowl':(
 T(0,'raw','ceramic',((0,.074),(.02,.104),(.058,.132),(.068,.13),(.068,.119),(.056,.108),(.02,.063))),
 S(1,'accent','ceramic',-.045,.05,-.025,.027,.019,.024),
 S(1,'accent','ceramic',.045,.05,-.025,.027,.019,.024),
 S(2,'light','ceramic',0,.049,.035,.027,.018,.026)),
'tiedjournal':(
 B(0,'raw','cloth',0,0,0,.278,.047,.193,.012),
 B(1,'accent','cloth',0,.047,-.04,.261,.02,.108,.007),
 C(2,'light','cloth',((-.10,.068,0),(0,.078,.012),(.10,.068,0)),.005)),
'decorflapcase':(
 B(0,'raw','cloth',0,0,0,.269,.048,.20,.012),
 B(1,'accent','cloth',0,.048,.039,.249,.022,.105,.007),
 S(2,'light','metal',0,.074,.058,.019,.007,.019)),
'ringleathercase':(
 B(0,'dark','cloth',0,0,0,.26,.044,.19,.012),
 B(1,'accent','cloth',0,.044,0,.244,.034,.17,.011),
 R(2,'light','metal',.078,.031,.023,.005)),
'sittingrabbit':(
 S(0,'raw','wood',0,.066,0,.087,.066,.059,22,12),
 S(1,'accent','wood',.035,.14,0,.052,.044,.044),
 P(2,'light','wood',(.025,.174,-.019),(.017,.235,-.024),.014),
 P(2,'light','wood',(.039,.174,.019),(.054,.22,.024),.014)),
'starbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.102,.102,24),
 R(1,'accent','metal',.027,.085,.077,.006),
 P(2,'light','glaze',(-.061,.035,0),(.061,.035,0),.006),
 P(2,'light','glaze',(0,.046,-.061),(0,.046,.061),.006),
 S(2,'detail','glaze',0,.056,0,.013,.008,.013)),
'slantcharmframe':(
 B(0,'dark','wood',0,0,0,.27,.034,.17),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.221,0),.012),
 P(0,'raw','wood',(.11,.033,0),(.11,.161,0),.012),
 P(1,'accent','wood',(-.11,.22,0),(.11,.16,0),.012),
 P(2,'dark','cloth',(-.05,.203,0),(-.05,.131,0),.004),
 P(2,'dark','cloth',(.05,.178,0),(.05,.096,0),.004),
 S(2,'light','wood',-.05,.131,0,.028,.024,.021),
 S(2,'detail','wood',.05,.096,0,.025,.02,.022)),
'accessorydivider':(
 B(0,'dark','wood',0,0,0,.28,.035,.20),
 B(0,'raw','wood',-.125,.034,0,.027,.095,.19),
 B(0,'raw','wood',.125,.034,0,.027,.095,.19),
 B(1,'accent','wood',0,.034,-.082,.25,.095,.025),
 B(2,'light','wood',-.034,.034,0,.022,.084,.14)),
'linenhangrail':(
 B(0,'dark','wood',0,0,0,.273,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.179,0),.013),
 P(0,'raw','wood',(.11,.033,0),(.11,.179,0),.013),
 P(1,'accent','wood',(-.11,.179,0),(.11,.179,0),.011),
 B(2,'light','cloth',-.035,.095,0,.13,.09,.025,.007)),
'twofoodcuptray':(
 B(0,'dark','wood',0,0,0,.30,.034,.212,.010),
 rel(1,'accent','ceramic',-.075,.034,0,(T(0,'accent','ceramic',((0,.04),(.02,.06),(.053,.065),(.053,.053),(.021,.033))),)),
 rel(2,'light','ceramic',.075,.034,0,(T(0,'light','ceramic',((0,.045),(.021,.058),(.047,.063),(.047,.05),(.022,.035))),))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à traverse haute', 'highjointbench', ('584238', 'c3b48e', '9e7657', 'b9a96a', 'dbc3bc', '8d8a6b'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de porte-flacons à pied moulé', 'flaconpedestal', ('684e41', 'cdb990', '8c9884', 'c2ad6b', 'e7d1cb', '9e9979'), 'lathe'),
 ('wood', 'Maison-atelier de montage des petits écritoires à étagère', 'raisedwritingstand', ('68524c', 'd1c3aa', 'bb967d', 'c5b78b', 'eed8d3', '9f9c83'), 'sorting'),
 ('metal', 'Maison-atelier de montage de petits anneaux de tirage à plaque carrée', 'squarepullring', ('46393c', 'b6ac99', 'a07b55', 'b7a77e', 'dcc7c5', '828875'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits plateaux à pieds inclinés', 'slantmetaltray', ('504444', 'c4b7a0', '889294', 'bfae80', 'e7d2ce', '96987e'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petits porte-bougies à trois coupes', 'triplecandlecup', ('5b5053', 'cdc1b5', 'c2876c', 'c4b697', 'eedada', '969b87'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à nervures courtes', 'ribbedvase', ('604b42', 'c5baa0', '828e69', 'bcab7e', 'e1ccc8', '928d71'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites soupières à anses', 'soupbowl', ('624d4d', 'cbbfa8', 'a87971', 'c0b38a', 'ead5d2', '9c977a'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de pots à deux pastilles opposées', 'pairedspotpot', ('725a50', 'd1c4a6', '90a79a', 'c9ba88', 'f2dcd6', '9e9c7f'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à couture en croix', 'crossseampad', ('573e4e', 'c3b2a9', '867097', 'b5a49d', 'e4cbcc', '938c75'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans de deux couleurs à lisières', 'edgeweave', ('614651', 'cdbbad', 'b97a70', 'c1aa97', 'ecd3d2', '9a9379'), 'loom'),
 ('cloth', 'Maison-atelier de montage des pelotes de laine avec cadre', 'woolframe', ('5f5a5f', 'd2ccc0', '8d9fa8', 'c3bba8', 'f4e1db', 'a3a187'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits registres à coins mixtes', 'mixedcornerledger', ('52413e', 'c2ba9f', 'a77b64', 'b5ab7d', 'e1ccc6', '8c8a70'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à ceinture', 'beltletter', ('5f4944', 'cbb995', '839390', 'c1ad78', 'ebd3cb', '9a9275'), 'sorting'),
 ('paper', 'Maison-atelier de montage des porte-cartes à tablette basse', 'cardlowstand', ('634f4e', 'd4c3a6', 'b89e78', 'c6b581', 'f2dad5', 'a9a281'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vigne à deux traverses', 'vinerack', ('515b4b', 'c0c7a0', '758d5d', 'b2b376', 'dcd3cb', '8b8b6b'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles rondes', 'roundleafpot', ('586252', 'c7cba6', '889593', 'b7b983', 'e4dbd3', '949378'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petites jardinières à trois rangées', 'seedrowbox', ('5c655b', 'ccd4b3', 'b79c7a', 'bcc294', 'ede4dc', '9e9b7d'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à bandes tressées', 'weaveroll', ('684438', 'ceb383', 'c18b5d', 'caa361', 'eacec3', '99916d'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites galettes à cercle de fruits', 'fruitringcake', ('714d41', 'd5bd8e', 'b08571', 'd0af6d', 'f2d6cd', 'a29879'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de noix et graines', 'mixednutbowl', ('72544b', 'd9cba4', 'b97672', 'cdbb85', 'f1dcd3', 'a9a07e'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites trousses de carnet à lien', 'tiedjournal', ('503c3b', 'bdaa87', 'a1725c', 'b49f6b', 'e0cac2', '8e896e'), 'fitting'),
 ('leather', 'Maison-atelier de montage de petites housses à rabat décoratif', 'decorflapcase', ('5c4543', 'c9b392', '8f9690', 'bcab75', 'ebd2ca', '9b9377'), 'assembly'),
 ('leather', 'Maison-atelier de montage de petites boîtes de cuir à anneau', 'ringleathercase', ('604e4c', 'cebe9e', 'c58d6b', 'c2b384', 'f0dbd4', '9c9a80'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits lapins assis en bois', 'sittingrabbit', ('604c3e', 'c5ba92', '998163', 'baaa6e', 'e3d0c5', '948e6b'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à étoile stylisée', 'starbadge', ('684647', 'ccb79b', 'a77779', 'c4ad76', 'ecd3d0', '9a9379'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petits cadres à pendentifs obliques', 'slantcharmframe', ('5c615e', 'ccd5bb', '8e9f9b', 'bac19b', 'ece4df', '9f9c85'), 'drying'),
 ('home', 'Maison-atelier de montage de boîtes à accessoires à deux compartiments', 'accessorydivider', ('584540', 'c1b696', '9c7c69', 'b7a97c', 'e1cdc6', '938f71'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de linge suspendu', 'linenhangrail', ('5f4d45', 'c5bc94', '8a9897', 'bdad74', 'e8d4cd', '949377'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de boisson avec deux coupelles', 'twofoodcuptray', ('6a544b', 'd3c499', 'c08e70', 'cab77e', 'f1dbd2', 'a1997d'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v32:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
