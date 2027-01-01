"""Catalogue 38: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'armchairmodel':(
 B(0,'dark','wood',0,0,0,.26,.034,.18),
 B(0,'raw','wood',-.094,.033,0,.035,.092,.146),
 B(0,'raw','wood',.094,.033,0,.035,.092,.146),
 B(1,'accent','wood',0,.125,0,.24,.029,.17),
 P(2,'light','wood',(-.105,.153,-.065),(-.105,.22,-.065),.016),
 P(2,'light','wood',(.105,.153,-.065),(.105,.22,-.065),.016),
 P(2,'light','wood',(-.105,.22,-.065),(-.105,.22,.07),.016),
 P(2,'light','wood',(.105,.22,-.065),(.105,.22,.07),.016)),
'bulbinkstand':(
 T(0,'raw','wood',((0,.074),(.023,.096),(.045,.054),(.086,.073),(.128,.057),(.144,.049))),
 R(1,'accent','wood',.122,.062,.053,.009),
 rel(2,'light','ceramic',0,.144,0,(T(0,'light','ceramic',((0,.037),(.018,.049),(.058,.052),(.058,.043),(.019,.03))),))),
'sideflapbox':(
 B(0,'dark','wood',0,0,0,.287,.034,.195),
 B(0,'raw','wood',-.13,.033,0,.026,.097,.19),
 B(0,'raw','wood',.13,.033,0,.026,.097,.19),
 B(1,'accent','wood',0,.033,-.082,.25,.097,.025),
 B(2,'light','wood',.057,.13,0,.15,.022,.19,.006)),
'dualrosettepull':(
 B(0,'raw','metal',0,0,0,.23,.023,.12,.005),
 F(1,'accent','metal',(-.063,.023,0),(-.063,.036,0),.039,.039,18),
 F(1,'accent','metal',(.063,.023,0),(.063,.036,0),.039,.039,18),
 C(2,'light','metal',((-.063,.036,0),(-.055,.084,0),(.055,.084,0),(.063,.036,0)),.009)),
'hcupstand':(
 B(0,'dark','metal',0,0,0,.216,.024,.145,.006),
 P(1,'accent','metal',(-.084,.024,-.056),(-.084,.089,-.056),.012),
 P(1,'accent','metal',(.084,.024,.056),(.084,.089,.056),.012),
 P(2,'light','metal',(-.084,.087,-.056),(.084,.087,.056),.01),
 R(2,'light','metal',.1,.075,.062,.009)),
'twopanelcage':(
 B(0,'raw','metal',0,0,0,.132,.025,.13,.007),
 P(0,'raw','metal',(-.051,.024,-.051),(-.051,.149,-.051),.007),
 P(0,'raw','metal',(.051,.024,.051),(.051,.149,.051),.007),
 P(1,'accent','metal',(-.051,.024,.051),(-.051,.149,.051),.007),
 P(1,'accent','metal',(.051,.024,-.051),(.051,.149,-.051),.007),
 B(2,'light','metal',-.057,.04,0,.009,.05,.101,.003),
 B(2,'light','metal',.057,.04,0,.009,.05,.101,.003),
 B(2,'detail','metal',0,.149,0,.14,.024,.133,.008)),
'thickrimvase':(
 T(0,'raw','ceramic',((0,.07),(.024,.1),(.101,.116),(.148,.076),(.175,.05),(.184,.07),(.191,.069),(.191,.051),(.171,.036),(.026,.058))),
 R(1,'accent','glaze',.102,.117,.108,.008),
 R(2,'light','glaze',.186,.071,.055,.009)),
'verticalbailbowl':(
 T(0,'raw','ceramic',((0,.074),(.024,.112),(.08,.131),(.093,.131),(.093,.118),(.08,.114),(.025,.065))),
 C(1,'accent','metal',((-.128,.084,0),(-.128,.162,0),(-.07,.211,0),(.07,.211,0),(.128,.162,0),(.128,.084,0)),.008),
 R(2,'light','glaze',.087,.132,.122,.007)),
'lowstripedpot':(
 T(0,'raw','ceramic',((0,.075),(.021,.101),(.109,.117),(.151,.085),(.174,.078),(.174,.065),(.149,.072),(.025,.064))),
 R(1,'accent','glaze',.042,.105,.094,.009),
 R(2,'light','glaze',.066,.111,.101,.008)),
'centerpanelpad':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.012),
 S(1,'accent','cloth',0,.046,0,.121,.021,.085,22,10),
 B(2,'light','cloth',0,.067,0,.076,.008,.12,.003)),
'wavetrim':(
 B(0,'raw','cloth',0,0,0,.288,.024,.167,.008),
 C(1,'accent','cloth',((-.11,.027,-.058),(-.055,.041,-.045),(0,.028,-.058),(.055,.041,-.045),(.11,.027,-.058)),.005),
 C(2,'light','cloth',((-.11,.027,.058),(-.055,.041,.045),(0,.028,.058),(.055,.041,.045),(.11,.027,.058)),.005)),
'spoolslide':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 B(0,'raw','wood',-.125,.033,0,.025,.051,.17),
 B(0,'raw','wood',.125,.033,0,.025,.051,.17),
 B(1,'accent','wood',0,.084,.025,.23,.019,.13),
 S(2,'light','cloth',0,.145,.025,.061,.042,.053,20,10)),
'sidebook':(
 B(0,'dark','cloth',0,0,0,.278,.017,.19,.004),
 B(0,'raw','cloth',0,.017,0,.25,.044,.17,.004),
 B(1,'accent','cloth',0,.061,0,.278,.016,.19,.004),
 B(2,'light','cloth',-.132,.034,0,.01,.055,.17,.004)),
'longwaxfold':(
 B(0,'raw','cloth',0,0,0,.267,.016,.184,.004),
 B(1,'accent','cloth',0,.016,-.035,.246,.01,.093,.003),
 S(2,'light','ceramic',0,.029,.026,.038,.007,.015)),
'woodcardframe':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 P(0,'raw','wood',(-.107,.033,-.063),(-.107,.17,.044),.017),
 P(0,'raw','wood',(.107,.033,-.063),(.107,.17,.044),.017),
 P(1,'accent','wood',(-.107,.17,.044),(.107,.17,.044),.018),
 B(2,'light','cloth',0,.097,.059,.171,.063,.009,.003)),
'twinplantbracket':(
 B(0,'dark','wood',0,0,0,.278,.034,.18),
 P(0,'raw','wood',(0,.033,0),(0,.23,0),.012),
 P(1,'accent','wood',(0,.22,0),(-.1,.191,0),.009),
 P(1,'accent','wood',(0,.22,0),(.1,.191,0),.009),
 P(2,'light','wood',(-.1,.191,0),(-.1,.132,0),.005),
 P(2,'light','wood',(.1,.191,0),(.1,.132,0),.005),
 S(2,'light','cloth',-.1,.132,0,.028,.024,.022),
 S(2,'detail','cloth',.1,.132,0,.028,.024,.022)),
'tallbloom':(
 T(0,'raw','ceramic',((0,.065),(.021,.091),(.108,.102),(.122,.101),(.122,.088),(.106,.09),(.023,.055))),
 P(1,'accent','wood',(-.026,.055,0),(-.035,.222,0),.005),
 P(2,'accent','wood',(.026,.055,0),(.035,.237,0),.005),
 S(2,'light','cloth',-.035,.222,0,.025,.017,.023),
 S(2,'detail','cloth',.035,.237,0,.024,.018,.024)),
'doublebarplanter':(
 B(0,'dark','wood',0,0,0,.29,.034,.204),
 B(0,'raw','wood',-.13,.033,0,.026,.072,.195),
 B(0,'raw','wood',.13,.033,0,.026,.072,.195),
 P(1,'accent','wood',(-.13,.105,-.051),(.13,.105,-.051),.009),
 P(2,'light','wood',(-.13,.105,.051),(.13,.105,.051),.009)),
'triplegrainloaf':(
 S(0,'raw','ceramic',0,.053,0,.124,.053,.071,24,12),
 S(1,'accent','ceramic',-.058,.1,0,.012,.006,.009),
 S(1,'accent','ceramic',0,.107,0,.012,.006,.009),
 S(2,'light','ceramic',.058,.1,0,.012,.006,.009)),
'coloredrimcake':(
 F(0,'raw','ceramic',(0,0,0),(0,.029,0),.103,.106,26),
 R(1,'accent','ceramic',.028,.105,.092,.01),
 S(2,'light','ceramic',0,.043,0,.06,.012,.057)),
'dryfruitbowl':(
 T(0,'raw','ceramic',((0,.072),(.02,.104),(.058,.132),(.068,.13),(.068,.119),(.056,.108),(.02,.062))),
 S(1,'accent','ceramic',-.047,.049,-.025,.028,.015,.022),
 S(1,'accent','ceramic',.047,.049,-.025,.028,.015,.022),
 S(2,'light','ceramic',0,.05,.039,.032,.014,.025)),
'verticalstitchpouch':(
 B(0,'raw','cloth',0,0,0,.276,.047,.193,.012),
 P(1,'accent','cloth',(-.074,.049,-.08),(-.074,.049,.08),.004),
 P(2,'light','cloth',(.074,.049,-.08),(.074,.049,.08),.004)),
'doublebuttoncase':(
 B(0,'raw','cloth',0,0,0,.269,.046,.202,.012),
 B(1,'accent','cloth',0,.046,.042,.25,.022,.104,.007),
 S(2,'light','metal',-.045,.074,.061,.013,.007,.013),
 S(2,'light','metal',.045,.074,.061,.013,.007,.013)),
'crossstrapbox':(
 B(0,'dark','cloth',0,0,0,.267,.046,.194,.012),
 B(1,'accent','cloth',0,.046,0,.248,.033,.174,.011),
 P(2,'light','cloth',(-.093,.082,-.071),(.093,.082,.071),.005),
 P(2,'detail','cloth',(-.093,.093,.071),(.093,.093,-.071),.005)),
'uprightbird':(
 S(0,'raw','wood',0,.057,0,.101,.057,.058,22,12),
 S(1,'accent','wood',.069,.137,0,.042,.041,.033),
 S(2,'light','wood',.11,.132,0,.025,.012,.022),
 P(2,'light','wood',(-.082,.067,0),(-.145,.116,0),.017)),
'leafbeadbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.104,.104,26),
 R(1,'accent','metal',.027,.085,.078,.006),
 S(2,'light','glaze',-.04,.038,-.015,.02,.012,.02),
 S(2,'light','glaze',.04,.038,-.015,.02,.012,.02),
 S(2,'detail','glaze',0,.038,.04,.027,.012,.02)),
'roofmodel':(
 B(0,'dark','wood',0,0,0,.28,.033,.18),
 P(0,'raw','wood',(-.105,.032,0),(-.105,.15,0),.017),
 P(0,'raw','wood',(.105,.032,0),(.105,.15,0),.017),
 P(1,'accent','wood',(-.105,.15,0),(0,.228,0),.013),
 P(1,'accent','wood',(0,.228,0),(.105,.15,0),.013),
 P(2,'light','wood',(-.105,.15,-.068),(0,.228,-.068),.012),
 P(2,'light','wood',(0,.228,-.068),(.105,.15,-.068),.012)),
'linenpartition':(
 B(0,'dark','wood',0,0,0,.285,.034,.199),
 B(0,'raw','wood',-.128,.033,0,.026,.087,.19),
 B(0,'raw','wood',.128,.033,0,.026,.087,.19),
 B(1,'accent','wood',-.042,.033,0,.022,.084,.18),
 B(2,'light','wood',.042,.033,0,.022,.084,.18)),
'brushbasin':(
 B(0,'dark','wood',0,0,0,.277,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.093,0),.016),
 P(0,'raw','wood',(.11,.033,0),(.11,.093,0),.016),
 B(1,'accent','wood',0,.093,0,.242,.025,.135),
 rel(2,'detail','ceramic',-.06,.118,0,(T(0,'detail','ceramic',((0,.037),(.018,.05),(.041,.055),(.041,.045),(.02,.028))),)),
 F(2,'light','wood',(.06,.13,-.055),(.06,.13,.055),.012,.012,16)),
'threeportiontray':(
 B(0,'dark','wood',0,0,0,.30,.034,.22,.010),
 rel(1,'accent','ceramic',-.075,.034,0,(T(0,'accent','ceramic',((0,.04),(.018,.058),(.041,.063),(.041,.052),(.019,.032))),)),
 S(2,'light','ceramic',.06,.061,-.044,.035,.027,.03),
 S(2,'detail','ceramic',.06,.06,.044,.035,.026,.03)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits fauteuils de maquette à accoudoirs', 'armchairmodel', ('5a373a', 'c0b68b', '967b66', 'bca266', 'd9bab6', '819666'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petits encriers à socle bombé', 'bulbinkstand', ('704949', 'd0c193', '8aa399', 'cbac6d', 'ebcecb', '98ab7a'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petites boîtes à volet latéral', 'sideflapbox', ('76535a', 'dad1b3', 'bfa798', 'd4bc93', 'f8dbd9', '9fb48a'), 'sorting'),
 ('metal', 'Maison-atelier de montage de petits tirants à deux rosaces', 'dualrosettepull', ('482e3e', 'b3ae96', '988064', 'baa07a', 'dabebf', '769470'), 'anvil'),
 ('metal', 'Maison-atelier de montage de petits supports de tasse à pied en H', 'hcupstand', ('583f4c', 'c7bfa3', '869da9', 'c8ad82', 'ebcfce', '90aa7f'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petites lanternes à cage à deux pans', 'twopanelcage', ('695161', 'd6cfbe', 'c69887', 'd3bb9f', 'f8dde0', '96b38e'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à rebord épaissi', 'thickrimvase', ('624044', 'c2bc9d', '7a9378', 'bfa47a', 'dfc3c2', '86996c'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petites soupières à anse verticale', 'verticalbailbowl', ('6a4855', 'cec7ab', 'a68486', 'c9b28c', 'eed2d2', '96a97b'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à bande basse', 'lowstripedpot', ('805b5e', 'dad2af', '94b8b5', 'd8bf90', 'fcdfdc', '9eb486'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à pan central', 'centerpanelpad', ('593350', 'c0b4a6', '7e75a6', 'b89d99', 'e2c2c6', '879870'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à bords ondulés', 'wavetrim', ('694159', 'd0c3b0', 'b78585', 'caa999', 'f0d0d2', '94a57a'), 'loom'),
 ('cloth', 'Maison-atelier de montage des bobines de laine à plateau coulissant', 'spoolslide', ('6d5b6d', 'dbdac9', '91b0c3', 'd2c0b0', 'fee4e1', 'a3b98e'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à bord latéral', 'sidebook', ('543640', 'bfbc9c', '9f8073', 'b8a479', 'dfc3c0', '80966b'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à tampon de cire allongée', 'longwaxfold', ('67444c', 'cec198', '819ea5', 'caac7a', 'efd0cb', '94a476'), 'sorting'),
 ('paper', 'Maison-atelier de montage des porte-cartes à cadre de bois', 'woodcardframe', ('71505c', 'ddd1af', 'bcaf93', 'd5ba89', 'fcdddb', 'a9ba88'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de fleurs à deux potences', 'twinplantbracket', ('53504d', 'bdc99d', '6d926c', 'b5ac72', 'dacac5', '7f9766'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots de fleurs à corolles hautes', 'tallbloom', ('605d5a', 'cad3a9', '86a0a8', 'c0b885', 'e8d8d3', '8ea579'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à deux traverses', 'doublebarplanter', ('6a6669', 'd5e2bc', 'bbad95', 'cbc79c', 'f7e7e2', '9eb384'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à trois graines centrales', 'triplegrainloaf', ('6a393a', 'cbb580', 'b9906c', 'cd9c5d', 'e8c5bd', '8d9d68'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites galettes à lisière colorée', 'coloredrimcake', ('794849', 'd8c591', 'ae9086', 'd9ae6f', 'f6d3cd', '9caa7a'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de fruits séchés', 'dryfruitbowl', ('805559', 'e2d9ad', 'bd878d', 'dcc08d', 'fbdfd9', 'a9b885'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites housses à deux coutures verticales', 'verticalstitchpouch', ('52313d', 'baac84', '99776b', 'b79867', 'dec1bc', '829569'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à fermeture à deux boutons', 'doublebuttoncase', ('64404b', 'ccbb95', '8da1a5', 'c5aa77', 'efcfca', '95a578'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites boîtes à lanière en croix', 'crossstrapbox', ('6e4f5a', 'd7cca7', 'c99e86', 'd1b88c', 'fadeda', '9cb287'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits oiseaux à queue relevée', 'uprightbird', ('624140', 'c2bc8f', '918672', 'bda36a', 'e1c7bf', '889a66'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à trois perles et feuille', 'leafbeadbadge', ('70414f', 'cfbf9e', 'a5828e', 'cdac78', 'f0d0d0', '94a57a'), 'wheel'),
 ('decor', 'Maison-atelier de montage de petites maquettes de toit à deux pans', 'roofmodel', ('6a626c', 'd5e3c4', '92b0b6', 'c9c6a3', 'f6e7e5', '9fb48c'), 'drying'),
 ('home', 'Maison-atelier de montage de petites boîtes à linge à deux séparations', 'linenpartition', ('5a3a42', 'beb893', '948178', 'baa278', 'dfc4c0', '879b6c'), 'lathe'),
 ('home', 'Maison-atelier de montage des supports de brosse et cuvette', 'brushbasin', ('67484d', 'c8c497', '88a3ac', 'c6ac76', 'ecd1cd', '8ea578'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec trois petites portions', 'threeportiontray', ('785559', 'dcd2a2', 'c49f8b', 'd9bc86', 'fbded8', 'a1b184'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v38:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
