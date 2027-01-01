"""Catalogue 30: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'cupbuffet':(
 B(0,'dark','wood',0,0,0,.29,.034,.20),
 P(0,'raw','wood',(-.116,.033,-.064),(-.116,.13,-.064),.02),
 P(0,'raw','wood',(.116,.033,-.064),(.116,.13,-.064),.02),
 B(1,'accent','wood',0,.127,-.04,.27,.028,.12),
 rel(2,'light','ceramic',0,.155,-.04,(T(0,'light','ceramic',((0,.042),(.019,.059),(.035,.065),(.035,.054),(.02,.034))),))),
'duplexturn':(
 T(0,'raw','wood',((0,.073),(.023,.096),(.046,.044),(.10,.033),(.13,.058),(.135,.057))),
 T(1,'accent','wood',((.134,.053),(.15,.077),(.166,.059),(.18,.043))),
 R(2,'light','metal',.174,.047,.036,.009)),
'smallpartition':(
 B(0,'dark','wood',0,0,0,.28,.036,.20),
 B(0,'raw','wood',-.125,.035,0,.027,.093,.19),
 B(0,'raw','wood',.125,.035,0,.027,.093,.19),
 B(1,'accent','wood',0,.035,-.083,.25,.093,.025),
 B(2,'light','wood',0,.035,.01,.024,.077,.14)),
'roundpull':(
 F(0,'raw','metal',(0,0,0),(0,.018,0),.064,.066,24),
 T(1,'accent','metal',((.018,.032),(.027,.036),(.051,.025))),
 R(2,'light','metal',.051,.039,.028,.01)),
'vaseeasel':(
 B(0,'dark','wood',0,0,0,.25,.035,.19),
 P(0,'raw','metal',(-.095,.035,-.06),(-.065,.178,.04),.011),
 P(0,'raw','metal',(.095,.035,-.06),(.065,.178,.04),.011),
 P(1,'accent','metal',(-.077,.096,0),(.077,.096,0),.009),
 rel(2,'light','ceramic',0,.106,0,(T(0,'light','ceramic',((0,.041),(.025,.051),(.083,.041),(.083,.031),(.027,.032))),))),
'crownstand':(
 T(0,'raw','metal',((0,.075),(.024,.095),(.043,.038),(.129,.027),(.147,.045))),
 R(1,'accent','metal',.146,.089,.057,.011),
 F(2,'light','ceramic',(0,.158,0),(0,.232,0),.024,.021,20)),
'layerlip':(
 T(0,'raw','ceramic',((0,.068),(.021,.098),(.081,.11),(.14,.08),(.153,.05),(.166,.069),(.18,.073),(.18,.061),(.156,.039),(.024,.058))),
 R(1,'accent','glaze',.155,.054,.047,.008),
 R(2,'light','glaze',.173,.073,.064,.007)),
'sidecup':(
 T(0,'raw','ceramic',((0,.061),(.021,.10),(.068,.125),(.083,.122),(.083,.111),(.068,.108),(.022,.055))),
 P(1,'accent','ceramic',(.119,.067,0),(.158,.085,0),.012),
 S(2,'light','glaze',.158,.085,0,.014,.014,.014)),
'twomoldpot':(
 T(0,'raw','ceramic',((0,.077),(.022,.101),(.109,.119),(.147,.093),(.164,.079),(.164,.066),(.144,.08),(.024,.064))),
 R(1,'accent','glaze',.06,.112,.101,.008),
 R(2,'light','glaze',.12,.115,.104,.007)),
'twopadtrim':(
 B(0,'raw','cloth',0,0,0,.29,.038,.20,.012),
 S(1,'accent','cloth',-.063,.047,0,.06,.02,.082,20,10),
 S(2,'light','cloth',.063,.047,0,.06,.02,.082,20,10)),
'diamondbraid':(
 B(0,'raw','cloth',0,0,0,.27,.023,.174,.008),
 C(1,'accent','cloth',((-.106,.027,0),(-.052,.035,-.058),(0,.027,0),(.052,.035,-.058),(.106,.027,0)),.005),
 C(2,'light','cloth',((-.106,.027,0),(-.052,.035,.058),(0,.034,0),(.052,.035,.058),(.106,.027,0)),.005)),
'rollholder':(
 B(0,'dark','wood',0,0,0,.28,.034,.17),
 P(0,'raw','wood',(-.112,.033,0),(-.112,.111,0),.014),
 P(0,'raw','wood',(.112,.033,0),(.112,.111,0),.014),
 P(1,'accent','wood',(-.112,.111,0),(.112,.111,0),.012),
 F(2,'light','cloth',(-.07,.111,0),(.07,.111,0),.051,.051,20)),
'outeralbum':(
 B(0,'dark','cloth',0,0,0,.28,.018,.20,.005),
 B(0,'raw','cloth',0,.018,0,.25,.039,.178,.004),
 B(1,'accent','cloth',0,.057,0,.28,.017,.20,.004),
 B(2,'light','cloth',.082,.057,.105,.019,.009,.05,.002)),
'shortletter':(
 B(0,'raw','cloth',0,0,0,.26,.016,.167,.004),
 B(1,'accent','cloth',0,.016,-.025,.245,.012,.075,.003),
 S(2,'light','ceramic',0,.029,.022,.021,.005,.021)),
'notetwinstand':(
 B(0,'dark','wood',0,0,0,.27,.034,.20),
 P(0,'raw','wood',(-.099,.033,-.06),(-.099,.144,.045),.018),
 P(0,'raw','wood',(.099,.033,-.06),(.099,.144,.045),.018),
 B(1,'accent','wood',0,.061,.052,.23,.062,.025),
 B(2,'light','cloth',-.045,.105,.068,.07,.041,.008,.002),
 B(2,'detail','cloth',.045,.105,.068,.07,.041,.008,.002)),
'roseholder':(
 B(0,'dark','wood',0,0,0,.25,.033,.18),
 P(0,'raw','wood',(0,.032,0),(0,.217,0),.01),
 P(1,'accent','wood',(0,.132,0),(-.048,.178,.01),.005),
 S(2,'light','cloth',0,.217,0,.029,.021,.028),
 S(2,'detail','cloth',-.048,.178,.01,.023,.018,.02)),
'threebudpot':(
 T(0,'raw','ceramic',((0,.065),(.021,.092),(.107,.102),(.121,.101),(.121,.088),(.106,.09),(.023,.054))),
 P(1,'accent','wood',(-.037,.055,0),(-.044,.181,0),.005),
 P(1,'accent','wood',(.037,.055,0),(.044,.193,0),.005),
 P(2,'accent','wood',(0,.055,.034),(0,.219,.034),.005),
 S(2,'light','cloth',-.044,.181,0,.022,.015,.02),
 S(2,'light','cloth',.044,.193,0,.022,.015,.02),
 S(2,'detail','cloth',0,.219,.034,.024,.018,.02)),
'cuttingcubby':(
 B(0,'dark','wood',0,0,0,.29,.034,.20),
 B(0,'raw','wood',-.13,.033,0,.027,.084,.19),
 B(0,'raw','wood',.13,.033,0,.027,.084,.19),
 B(1,'accent','wood',0,.033,0,.022,.084,.18),
 rel(2,'light','ceramic',-.063,.034,0,(T(0,'light','ceramic',((0,.034),(.016,.052),(.056,.055),(.056,.046),(.017,.029))),))),
'seedloaf':(
 S(0,'raw','ceramic',0,.054,0,.123,.054,.073,24,12),
 S(1,'accent','ceramic',-.045,.102,-.019,.011,.006,.009),
 S(1,'accent','ceramic',.045,.102,-.019,.011,.006,.009),
 S(2,'light','ceramic',-.045,.102,.019,.011,.006,.009),
 S(2,'light','ceramic',.045,.102,.019,.011,.006,.009)),
'duotart':(
 T(0,'raw','ceramic',((0,.082),(.018,.108),(.037,.11),(.04,.096),(.033,.077),(.017,.071))),
 S(1,'accent','ceramic',-.036,.034,0,.036,.017,.033),
 S(2,'light','ceramic',.036,.034,0,.036,.017,.033)),
'biscuitfruittray':(
 B(0,'dark','wood',0,0,0,.29,.035,.21,.011),
 F(1,'accent','ceramic',(-.067,.035,0),(-.067,.064,0),.047,.047,22),
 S(2,'light','ceramic',.057,.06,-.035,.029,.025,.026),
 S(2,'detail','ceramic',.065,.059,.046,.026,.024,.024)),
'roundedfoldcase':(
 B(0,'raw','cloth',0,0,0,.28,.043,.20,.012),
 B(1,'accent','cloth',0,.043,-.043,.25,.026,.107,.012),
 C(2,'light','cloth',((-.104,.068,-.011),(0,.074,.015),(.104,.068,-.011)),.004)),
'cordsleeve':(
 B(0,'raw','cloth',0,0,0,.273,.047,.186,.012),
 B(1,'accent','cloth',0,.046,.033,.25,.021,.093,.007),
 C(2,'light','cloth',((-.096,.07,.057),(0,.079,.084),(.096,.07,.057)),.005)),
'doubletonguepouch':(
 B(0,'raw','cloth',0,0,0,.269,.049,.19,.012),
 B(1,'accent','cloth',-.055,.049,.027,.054,.022,.12,.007),
 B(2,'light','cloth',.055,.049,.027,.054,.022,.12,.007)),
'spiralmouse':(
 S(0,'raw','wood',0,.053,0,.103,.053,.065,22,12),
 S(1,'accent','wood',.09,.072,0,.047,.036,.039),
 C(2,'light','wood',((-.102,.05,0),(-.135,.045,.02),(-.146,.04,.055),(-.113,.036,.067),(-.094,.035,.043)),.005),
 S(2,'light','wood',.079,.115,.025,.018,.018,.012)),
'beadbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.028,0),.103,.103,24),
 R(1,'accent','metal',.028,.087,.078,.007),
 S(2,'light','glaze',-.041,.039,0,.021,.013,.021),
 S(2,'detail','glaze',0,.041,0,.021,.015,.021),
 S(2,'light','glaze',.041,.039,0,.021,.013,.021)),
'asymmobile':(
 B(0,'dark','wood',0,0,0,.26,.034,.17),
 P(0,'raw','wood',(-.055,.033,0),(-.055,.241,0),.013),
 P(1,'accent','wood',(-.055,.24,0),(.12,.193,0),.01),
 P(2,'dark','cloth',(.11,.195,0),(.11,.116,0),.004),
 S(2,'light','wood',.11,.116,0,.028,.024,.022)),
'twotrayshelf':(
 B(0,'dark','wood',0,0,0,.295,.035,.205),
 B(0,'raw','wood',-.133,.034,0,.025,.162,.197),
 B(0,'raw','wood',.133,.034,0,.025,.162,.197),
 B(1,'accent','wood',0,.106,0,.245,.025,.19),
 B(2,'light','wood',0,.195,0,.295,.023,.205)),
'linenrails':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.112,.033,0),(-.112,.156,0),.015),
 P(0,'raw','wood',(.112,.033,0),(.112,.156,0),.015),
 P(1,'accent','wood',(-.112,.103,0),(.112,.103,0),.012),
 P(2,'light','wood',(-.112,.156,0),(.112,.156,0),.012),
 B(2,'light','cloth',0,.168,0,.152,.025,.07,.008)),
'jugcuptray':(
 B(0,'dark','wood',0,0,0,.30,.034,.22,.012),
 rel(1,'accent','ceramic',-.07,.034,0,(T(0,'accent','ceramic',((0,.04),(.02,.052),(.073,.051),(.092,.04),(.092,.031),(.021,.034))),)),
 rel(2,'light','ceramic',.075,.034,0,(T(0,'light','ceramic',((0,.034),(.016,.048),(.047,.054),(.047,.043),(.018,.027))),))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits porte-coupes de buffet', 'cupbuffet', ('584438', 'c3b48e', '9d7353', 'b7aa70', 'dfc7bc', '8d8a6d'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petits chandeliers à double pied', 'duplexturn', ('664e3f', 'cbb78e', '89937e', 'beac6f', 'e9d3c9', '9c9779'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petits coffrets à casiers amovibles', 'smallpartition', ('645048', 'cdbfa6', 'b68f75', 'bfb48d', 'eed8cf', '9b9881'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits anneaux de tirage sur support rond', 'roundpull', ('463b3c', 'b6ac99', '9f7851', 'b5a884', 'e0cbc5', '828877'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits chevalets de vase', 'vaseeasel', ('4e4442', 'c2b59e', '858d8e', 'bbad84', 'e9d4cc', '94967e'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petits chandeliers à couronne', 'crownstand', ('574e4f', 'c9bdb1', 'bd8064', 'beb399', 'eedad6', '929785'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à lèvres étagées', 'layerlip', ('604d42', 'c5baa0', '818b65', 'baac84', 'e5d0c8', '928d73'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites coupes à manche latéral', 'sidecup', ('604d4b', 'c9bda6', 'a5746b', 'bcb28e', 'ecd7d0', '9a957a'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de pots à moulure double', 'twomoldpot', ('6e584c', 'cdc0a2', '8ba092', 'c3b78a', 'f2dcd2', '9a987d'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins bordés de deux pans', 'twopadtrim', ('57404e', 'c3b2a9', '856d93', 'b3a5a3', 'e8cfcc', '938c77'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans en losange', 'diamondbraid', ('5f464f', 'cbb9ab', 'b6756a', 'bda99b', 'eed5d0', '989179'), 'loom'),
 ('cloth', 'Maison-atelier de montage des rouleaux de tissu sur socle', 'rollholder', ('5b585b', 'cec8bc', '8898a0', 'bdb8aa', 'f4e1d7', '9f9d85'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits albums à signet externe', 'outeralbum', ('52433e', 'c2ba9f', 'a67860', 'b3ac83', 'e5d0c6', '8c8a72'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabat court', 'shortletter', ('5d4942', 'c9b793', '808e8a', 'bdac7c', 'edd5c9', '989075'), 'sorting'),
 ('paper', 'Maison-atelier de montage des porte-notes à deux supports', 'notetwinstand', ('5f4d4a', 'd0bfa2', 'b39770', 'c0b283', 'f2dad1', 'a59e7f'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de roses à tige', 'roseholder', ('515d4b', 'c0c7a0', '748a59', 'b0b47c', 'e0d7cb', '8b8b6d'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots de fleurs à trois boutons', 'threebudpot', ('566250', 'c5c9a4', '85908d', 'b3b887', 'e6ddd1', '929178'), 'drying'),
 ('garden', 'Maison-atelier de montage des petits casiers de boutures', 'cuttingcubby', ('586357', 'c8d0af', 'b29572', 'b6bf96', 'ede4d8', '9a977b'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à quatre graines', 'seedloaf', ('684638', 'ceb383', 'c08859', 'c8a467', 'eed2c3', '99916f'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites tartelettes à deux décors', 'duotart', ('6f4d3f', 'd3bb8c', 'ad806b', 'ccae71', 'f4d8cb', 'a09679'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plateaux de biscuits et fruits', 'biscuitfruittray', ('6e5247', 'd5c7a0', 'b46f6a', 'c7b887', 'f1dccf', 'a59c7c'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites trousses de carnet à rabat arrondi', 'roundedfoldcase', ('503e3b', 'bdaa87', 'a06f58', 'b2a071', 'e4cec2', '8e8970'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis décoratifs à cordon', 'cordsleeve', ('5a4541', 'c7b190', '8c918a', 'b8aa79', 'edd4c8', '999177'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites pochettes à double languette', 'doubletonguepouch', ('5c4c48', 'caba9a', 'c08663', 'bcb086', 'f0dbd0', '98967e'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites souris à queue spiralée', 'spiralmouse', ('604e3e', 'c5ba92', '987e5f', 'b8ab74', 'e7d4c5', '948e6d'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à trois perles', 'beadbadge', ('664645', 'cab599', 'a47273', 'c0ac7a', 'eed5ce', '989179'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petits pendants à cadre asymétrique', 'asymmobile', ('585f5a', 'c8d1b7', '899893', 'b4be9d', 'ece4db', '9b9883'), 'drying'),
 ('home', 'Maison-atelier de montage des boîtes de rangement à deux tablettes', 'twotrayshelf', ('584740', 'c1b696', '9b7965', 'b5aa82', 'e5d1c6', '938f73'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de linge à barres', 'linenrails', ('5d4d43', 'c3ba92', '879391', 'b9ac78', 'ead6cb', '929177'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits plateaux pour cruche et coupe', 'jugcuptray', ('665247', 'cfc095', 'bb8768', 'c4b480', 'f1dbce', '9d957b'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v30:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
