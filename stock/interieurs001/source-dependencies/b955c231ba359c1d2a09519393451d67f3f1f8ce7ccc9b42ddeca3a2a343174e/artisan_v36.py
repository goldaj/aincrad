"""Catalogue 36: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'backstool':(
 B(0,'dark','wood',0,0,0,.26,.034,.18),
 B(0,'raw','wood',-.094,.033,0,.035,.092,.146),
 B(0,'raw','wood',.094,.033,0,.035,.092,.146),
 B(1,'accent','wood',0,.125,0,.24,.028,.17),
 P(2,'light','wood',(-.094,.151,-.061),(-.094,.239,-.061),.018),
 P(2,'light','wood',(.094,.151,-.061),(.094,.239,-.061),.018),
 B(2,'light','wood',0,.219,-.061,.19,.021,.022)),
'hourglasspedestal':(
 T(0,'raw','wood',((0,.07),(.02,.096),(.041,.045),(.10,.033),(.13,.054))),
 R(1,'accent','wood',.129,.071,.053,.012),
 T(2,'light','glaze',((.141,.053),(.17,.032),(.18,.014),(.19,.032),(.22,.053)))),
'lidcaddy':(
 B(0,'dark','wood',0,0,0,.286,.034,.196),
 B(0,'raw','wood',-.13,.033,0,.026,.097,.19),
 B(0,'raw','wood',.13,.033,0,.026,.097,.19),
 B(1,'accent','wood',0,.033,-.082,.25,.097,.025),
 B(2,'light','wood',0,.13,-.032,.265,.022,.13,.006)),
'doublearchpull':(
 B(0,'raw','metal',0,0,0,.23,.025,.11,.006),
 C(1,'accent','metal',((-.085,.025,-.027),(-.07,.08,-.027),(0,.105,-.027),(.07,.08,-.027),(.085,.025,-.027)),.007),
 C(2,'light','metal',((-.085,.025,.027),(-.07,.08,.027),(0,.105,.027),(.07,.08,.027),(.085,.025,.027)),.007)),
'rectplatterstand':(
 B(0,'dark','metal',0,0,0,.21,.023,.16,.006),
 P(1,'accent','metal',(-.086,.024,-.062),(-.086,.088,-.062),.01),
 P(1,'accent','metal',(.086,.024,.062),(.086,.088,.062),.01),
 B(2,'light','metal',0,.088,0,.221,.018,.175,.006)),
'tierlantern':(
 B(0,'raw','metal',0,0,0,.133,.024,.132,.007),
 P(0,'raw','metal',(-.051,.023,-.05),(-.051,.143,-.05),.007),
 P(0,'raw','metal',(.051,.023,.05),(.051,.143,.05),.007),
 P(1,'accent','metal',(-.051,.023,.05),(-.051,.143,.05),.007),
 P(1,'accent','metal',(.051,.023,-.05),(.051,.143,-.05),.007),
 B(2,'light','metal',0,.143,0,.139,.023,.139,.006),
 B(2,'detail','metal',0,.166,0,.084,.027,.084,.008)),
'highlipvase':(
 T(0,'raw','ceramic',((0,.066),(.023,.096),(.103,.116),(.148,.065),(.173,.045),(.193,.056),(.193,.046),(.17,.035),(.025,.055))),
 R(1,'accent','glaze',.103,.116,.107,.008),
 R(2,'light','glaze',.187,.057,.048,.009)),
'stubcup':(
 T(0,'raw','ceramic',((0,.067),(.023,.104),(.068,.125),(.085,.123),(.085,.111),(.068,.109),(.024,.056))),
 P(1,'accent','ceramic',(.118,.067,0),(.151,.074,0),.012),
 S(2,'light','glaze',.151,.074,0,.018,.014,.017)),
'uppercollarjar':(
 T(0,'raw','ceramic',((0,.075),(.022,.099),(.102,.116),(.151,.082),(.174,.078),(.174,.065),(.149,.068),(.025,.064))),
 R(1,'accent','glaze',.143,.089,.08,.009),
 R(2,'light','glaze',.168,.082,.071,.01)),
'tiedpad':(
 B(0,'raw','cloth',0,0,0,.282,.037,.20,.012),
 S(1,'accent','cloth',0,.044,0,.12,.021,.086,22,10),
 C(2,'light','cloth',((-.103,.048,-.072),(-.125,.067,-.09),(-.14,.043,-.102)),.006),
 C(2,'light','cloth',((.103,.048,.072),(.125,.067,.09),(.14,.043,.102)),.006)),
'twistweave':(
 B(0,'raw','cloth',0,0,0,.286,.023,.166,.008),
 C(1,'accent','cloth',((-.115,.026,-.036),(-.058,.04,.034),(0,.027,-.036),(.058,.04,.034),(.115,.026,-.036)),.005),
 C(2,'light','cloth',((-.115,.032,.036),(-.058,.047,-.034),(0,.032,.036),(.058,.047,-.034),(.115,.032,.036)),.005)),
'woolcradle':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 C(0,'raw','wood',((-.12,.033,0),(-.085,.06,0),(-.045,.074,0)),.012),
 C(0,'raw','wood',((.12,.033,0),(.085,.06,0),(.045,.074,0)),.012),
 S(1,'accent','cloth',0,.091,0,.069,.057,.055,20,10),
 C(2,'light','cloth',((-.045,.114,-.036),(0,.146,0),(.045,.114,.036)),.005)),
'markedjournal':(
 B(0,'dark','cloth',0,0,0,.277,.018,.195,.005),
 B(0,'raw','cloth',0,.018,0,.25,.042,.177,.004),
 B(1,'accent','cloth',0,.06,0,.277,.016,.195,.005),
 B(2,'light','cloth',.073,.076,.085,.023,.007,.046,.002)),
'ovalwaxletter':(
 B(0,'raw','cloth',0,0,0,.267,.016,.183,.004),
 B(1,'accent','cloth',0,.016,-.037,.246,.01,.093,.003),
 S(2,'light','ceramic',0,.029,.028,.028,.008,.018)),
'noteeaselthree':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 P(0,'raw','wood',(-.107,.033,-.065),(-.107,.177,.046),.017),
 P(0,'raw','wood',(.107,.033,-.065),(.107,.177,.046),.017),
 B(1,'accent','wood',0,.057,.057,.23,.038,.025),
 P(2,'light','wood',(-.107,.128,.01),(.107,.128,.01),.009),
 P(2,'light','wood',(-.107,.176,.045),(.107,.176,.045),.009)),
'plantcrane':(
 B(0,'dark','wood',0,0,0,.28,.034,.177),
 P(0,'raw','wood',(-.072,.033,0),(-.072,.228,0),.014),
 P(1,'accent','wood',(-.072,.228,0),(.11,.228,0),.011),
 P(1,'accent','wood',(-.072,.153,0),(.035,.228,0),.009),
 P(2,'light','wood',(.103,.228,0),(.103,.133,0),.005),
 S(2,'light','cloth',.103,.133,0,.029,.026,.022)),
'fanpot':(
 T(0,'raw','ceramic',((0,.066),(.022,.091),(.108,.102),(.122,.101),(.122,.088),(.106,.09),(.023,.055))),
 P(1,'accent','wood',(0,.058,0),(-.054,.185,0),.005),
 P(1,'accent','wood',(0,.058,0),(.054,.185,0),.005),
 P(2,'accent','wood',(0,.058,.019),(0,.212,.019),.005),
 S(2,'light','cloth',0,.212,.019,.027,.017,.024)),
'sideplanter':(
 B(0,'dark','wood',0,0,0,.29,.034,.20),
 B(0,'raw','wood',-.132,.033,0,.025,.088,.19),
 B(0,'raw','wood',.132,.033,0,.025,.088,.19),
 B(1,'accent','wood',0,.033,-.083,.25,.088,.025),
 B(2,'light','wood',.071,.121,0,.13,.025,.175)),
'triplebun':(
 S(0,'raw','ceramic',-.07,.05,0,.055,.05,.058,24,12),
 S(1,'accent','ceramic',0,.051,0,.055,.051,.058,24,12),
 S(2,'light','ceramic',.07,.05,0,.055,.05,.058,24,12)),
'nutringcake':(
 F(0,'raw','ceramic',(0,0,0),(0,.031,0),.107,.107,26),
 R(1,'accent','ceramic',.031,.096,.079,.009),
 S(2,'light','ceramic',-.04,.042,.028,.022,.011,.019),
 S(2,'light','ceramic',.04,.042,.028,.022,.011,.019),
 S(2,'detail','ceramic',0,.042,-.05,.022,.011,.019)),
'trifruitbowl':(
 T(0,'raw','ceramic',((0,.073),(.018,.107),(.061,.133),(.074,.131),(.074,.119),(.06,.109),(.021,.062))),
 S(1,'accent','ceramic',-.043,.064,-.021,.031,.026,.027),
 S(1,'accent','ceramic',.047,.062,-.017,.029,.024,.026),
 S(2,'light','ceramic',0,.061,.041,.035,.026,.025)),
'slantstrapcase':(
 B(0,'raw','cloth',0,0,0,.276,.047,.193,.012),
 C(1,'accent','cloth',((-.102,.047,-.075),(-.076,.063,0),(-.051,.047,.075)),.006),
 C(2,'light','cloth',((.05,.047,-.075),(.076,.063,0),(.102,.047,.075)),.006)),
'decoratedcase':(
 B(0,'raw','cloth',0,0,0,.268,.046,.201,.012),
 B(1,'accent','cloth',0,.046,.039,.249,.022,.105,.007),
 S(2,'light','metal',0,.072,.062,.015,.007,.015),
 S(2,'detail','metal',.044,.072,.062,.009,.006,.009)),
'centerleatherbox':(
 B(0,'dark','cloth',0,0,0,.265,.046,.194,.012),
 B(1,'accent','cloth',0,.046,0,.246,.032,.173,.01),
 C(2,'light','cloth',((-.055,.078,0),(-.031,.118,0),(.031,.118,0),(.055,.078,0)),.007)),
'shellturtle':(
 S(0,'raw','wood',0,.045,0,.103,.045,.066,22,12),
 S(1,'accent','wood',0,.083,0,.082,.04,.061,22,10),
 S(2,'light','wood',.105,.038,0,.029,.023,.024),
 S(2,'light','wood',-.057,.023,-.065,.024,.017,.022),
 S(2,'light','wood',-.057,.023,.065,.024,.017,.022)),
'threestarbeads':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.104,.104,26),
 R(1,'accent','metal',.027,.085,.078,.006),
 S(2,'light','glaze',-.04,.037,-.02,.022,.013,.022),
 S(2,'light','glaze',.04,.037,-.02,.022,.013,.022),
 S(2,'detail','glaze',0,.037,.041,.022,.013,.022)),
'towerornament':(
 B(0,'dark','wood',0,0,0,.24,.034,.19),
 B(1,'accent','wood',0,.034,0,.095,.126,.095,.008),
 B(2,'light','wood',0,.16,0,.13,.036,.13,.011),
 B(2,'detail','wood',0,.195,0,.067,.042,.067,.012)),
'linencaddy':(
 B(0,'dark','wood',0,0,0,.28,.035,.20),
 B(0,'raw','wood',-.126,.034,0,.025,.11,.19),
 B(0,'raw','wood',.126,.034,0,.025,.11,.19),
 B(1,'accent','wood',0,.143,0,.28,.025,.20),
 B(2,'light','cloth',0,.168,0,.18,.04,.13,.012)),
'brushshelfstand':(
 B(0,'dark','wood',0,0,0,.277,.034,.18),
 P(0,'raw','wood',(-.111,.033,0),(-.111,.103,0),.016),
 P(0,'raw','wood',(.111,.033,0),(.111,.103,0),.016),
 B(1,'accent','wood',0,.103,0,.242,.024,.135),
 F(2,'light','wood',(-.08,.14,-.035),(.08,.14,-.035),.012,.012,16),
 F(2,'detail','wood',(-.07,.14,.037),(.07,.14,.037),.013,.013,16)),
'breadcuptray':(
 B(0,'dark','wood',0,0,0,.30,.034,.217,.01),
 rel(1,'accent','ceramic',-.076,.034,0,(T(0,'accent','ceramic',((0,.04),(.017,.051),(.076,.061),(.076,.049),(.018,.032))),)),
 S(2,'light','ceramic',.075,.061,0,.05,.027,.04)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits sièges à dosseret', 'backstool', ('593b39', 'c1b68a', '977b61', 'bca367', 'dbbdb7', '829469'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de sabliers décoratifs', 'hourglasspedestal', ('6d4b46', 'cfbf90', '89a192', 'c9ab6c', 'ebcfca', '97a77b'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petites boîtes à couvercle coulissant', 'lidcaddy', ('715355', 'd7cdae', 'bca38f', 'd0b990', 'f6dad6', '9cae89'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits tirants à deux poignées courbes', 'doublearchpull', ('47323d', 'b4ae95', '99805f', 'baa17b', 'dcc1c0', '779273'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits supports de vaisselle rectangulaires', 'rectplatterstand', ('554149', 'c6bda0', '859ba2', 'c6ac81', 'ebd0cd', '8fa680'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petites lanternes à cage à deux niveaux', 'tierlantern', ('64515c', 'd3cbb9', 'c3947e', 'cfb89c', 'f6dcdd', '93ad8d'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à lèvres hautes', 'highlipvase', ('614443', 'c3bc9c', '7b9373', 'bfa57b', 'e1c6c3', '87976f'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petites coupes à manche court', 'stubcup', ('674a52', 'cdc5a8', 'a5827f', 'c7b18b', 'eed3d1', '95a57c'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à collerette supérieure', 'uppercollarjar', ('7b5b59', 'd7ceaa', '91b4ac', 'd4bc8d', 'faded9', '9bae85'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à lisières nouées', 'tiedpad', ('58374f', 'c1b4a5', '7f75a1', 'b89e9a', 'e4c5c7', '889673'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à deux torsions', 'twistweave', ('664356', 'cfc1ad', 'b6837e', 'c8a898', 'f0d1d1', '93a17b'), 'loom'),
 ('cloth', 'Maison-atelier de montage des petites pelotes dans un berceau', 'woolcradle', ('685b68', 'd8d6c4', '8eacba', 'cebdad', 'fce3de', 'a0b38d'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à page marquée', 'markedjournal', ('533a3f', 'c0bc9b', 'a0806e', 'b8a57a', 'e1c6c1', '81946e'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à tampon de cire ovale', 'ovalwaxletter', ('644649', 'cdbf95', '809c9e', 'c8ab79', 'efd1ca', '93a077'), 'sorting'),
 ('paper', 'Maison-atelier de montage des chevalets de notes à trois traverses', 'noteeaselthree', ('6c5057', 'dacdaa', 'b9ab8a', 'd1b786', 'fadcd8', 'a6b487'), 'fitting'),
 ('garden', 'Maison-atelier de montage des supports de plantes à potence en bois', 'plantcrane', ('52544c', 'bec99c', '6e9267', 'b5ad73', 'dccdc6', '809569'), 'rack'),
 ('garden', 'Maison-atelier de préparation des petits pots à tiges en éventail', 'fanpot', ('5d5f57', 'c9d1a6', '859ea1', 'beb784', 'e8d9d2', '8da17a'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à étagère latérale', 'sideplanter', ('656664', 'd2deb7', 'b8a98c', 'c7c499', 'f5e6df', '9bad83'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à trois bosses', 'triplebun', ('693d39', 'ccb57f', 'ba9067', 'cd9d5e', 'eac8be', '8e9b6b'), 'drying'),
 ('food', 'Maison-atelier de préparation des galettes à cercle de noix', 'nutringcake', ('764a46', 'd7c38e', 'ad8e7f', 'd7ad6e', 'f6d4cc', '9ba67b'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de trois fruits', 'trifruitbowl', ('7b5554', 'dfd5a8', 'ba8384', 'd8bd8a', 'f9ded6', 'a6b284'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites housses à double lanière inclinée', 'slantstrapcase', ('51353c', 'bbac83', '9a7766', 'b79968', 'e0c4bd', '83936c'), 'fitting'),
 ('leather', 'Maison-atelier de finition des petites trousses à rabat décoré', 'decoratedcase', ('614248', 'cbb992', '8c9f9e', 'c3a976', 'efd0c9', '94a179'), 'assembly'),
 ('leather', 'Maison-atelier de montage de petites boîtes de cuir à poignée centrale', 'centerleatherbox', ('694f55', 'd4c8a2', 'c69a7d', 'cdb589', 'f8ddd7', '99ac86'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites tortues à carapace de bois', 'shellturtle', ('61453f', 'c3bc8e', '92866d', 'bda46b', 'e3cac0', '899869'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à trois étoiles', 'threestarbeads', ('6d434c', 'cebd9b', 'a48087', 'cbab77', 'f0d1cf', '93a17b'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites maquettes décoratives de tour', 'towerornament', ('656267', 'd2dfbf', '8facad', 'c5c3a0', 'f4e6e2', '9cae8b'), 'drying'),
 ('home', 'Maison-atelier de montage des boîtes de linge à plateau supérieur', 'linencaddy', ('593e41', 'bfb892', '958173', 'baa379', 'e1c7c1', '88996f'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de petites brosses', 'brushshelfstand', ('644a4a', 'c7c294', '87a1a5', 'c4ab75', 'ecd2cc', '8da179'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec coupe et pain', 'breadcuptray', ('735554', 'd9ce9d', 'c19b82', 'd5b983', 'f9ddd5', '9eab83'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v36:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
