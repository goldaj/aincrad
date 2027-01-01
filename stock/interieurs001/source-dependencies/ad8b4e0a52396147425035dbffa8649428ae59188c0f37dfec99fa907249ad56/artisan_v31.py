"""Catalogue 31: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'lowworkbench':(
 B(0,'dark','wood',0,0,0,.29,.035,.20),
 B(0,'raw','wood',-.11,.034,0,.036,.10,.16),
 B(0,'raw','wood',.11,.034,0,.036,.10,.16),
 B(1,'accent','wood',0,.067,0,.19,.026,.07),
 B(2,'light','wood',0,.134,0,.28,.036,.19)),
'triplecandlebase':(
 T(0,'raw','wood',((0,.067),(.025,.092),(.043,.049),(.107,.031),(.14,.059))),
 R(1,'accent','wood',.045,.053,.043,.009),
 R(1,'accent','wood',.097,.04,.031,.009),
 R(2,'light','metal',.137,.064,.043,.008)),
'boxslantstand':(
 B(0,'dark','wood',0,0,0,.29,.033,.19),
 P(0,'raw','wood',(-.12,.032,-.06),(-.082,.14,-.035),.02),
 P(0,'raw','wood',(.12,.032,-.06),(.082,.14,-.035),.02),
 P(1,'accent','wood',(-.12,.032,.06),(-.082,.14,.035),.02),
 P(1,'accent','wood',(.12,.032,.06),(.082,.14,.035),.02),
 B(2,'light','wood',0,.137,0,.23,.03,.13)),
'rosettepull':(
 F(0,'raw','metal',(0,0,0),(0,.021,0),.073,.075,24),
 S(1,'accent','metal',-.035,.025,0,.023,.009,.023),
 S(1,'accent','metal',.035,.025,0,.023,.009,.023),
 R(2,'light','metal',.032,.039,.028,.009)),
'twintrivet':(
 R(0,'raw','metal',0,.097,.083,.012,26),
 P(1,'accent','metal',(-.071,.013,-.045),(.071,.013,-.045),.009),
 P(1,'accent','metal',(-.071,.013,.045),(.071,.013,.045),.009),
 R(2,'light','metal',.021,.067,.053,.009,26)),
'lanternbail':(
 T(0,'raw','metal',((0,.062),(.021,.071),(.035,.058),(.108,.058),(.126,.066))),
 P(1,'accent','metal',(-.052,.035,0),(-.052,.13,0),.006),
 P(1,'accent','metal',(.052,.035,0),(.052,.13,0),.006),
 C(2,'light','metal',((-.058,.125,0),(-.079,.163,0),(0,.193,0),(.079,.163,0),(.058,.125,0)),.006)),
'doublebulbvase':(
 T(0,'raw','ceramic',((0,.068),(.019,.091),(.064,.112),(.09,.073),(.125,.099),(.157,.071),(.181,.044),(.182,.033),(.151,.059),(.023,.055))),
 R(1,'accent','glaze',.09,.076,.067,.008),
 R(2,'light','glaze',.173,.05,.04,.008)),
'rightcup':(
 T(0,'raw','ceramic',((0,.064),(.023,.105),(.065,.127),(.083,.127),(.083,.114),(.067,.111),(.025,.055))),
 C(1,'accent','ceramic',((.124,.077,0),(.159,.102,0),(.166,.076,0),(.124,.056,0)),.008),
 R(2,'light','glaze',.074,.127,.116,.008)),
'flarejar':(
 T(0,'raw','ceramic',((0,.073),(.023,.102),(.11,.11),(.146,.077),(.169,.091),(.179,.095),(.179,.083),(.146,.063),(.026,.06))),
 R(1,'accent','glaze',.114,.11,.103,.008),
 R(2,'light','glaze',.173,.095,.085,.007)),
'diagonalpad':(
 B(0,'raw','cloth',0,0,0,.28,.039,.20,.012),
 S(1,'accent','cloth',0,.05,0,.119,.021,.085,22,10),
 C(2,'light','cloth',((-.098,.052,-.057),(0,.072,0),(.098,.052,.057)),.004)),
'centerweave':(
 B(0,'raw','cloth',0,0,0,.29,.024,.15,.008),
 B(1,'accent','cloth',0,.024,0,.22,.014,.058,.005),
 P(2,'light','cloth',(-.107,.041,0),(.107,.041,0),.004)),
'woolbasket':(
 T(0,'raw','wood',((0,.075),(.02,.105),(.084,.119),(.09,.118),(.09,.108),(.082,.107),(.022,.065))),
 S(1,'accent','cloth',-.04,.082,0,.045,.045,.045,20,10),
 S(2,'light','cloth',.048,.079,.014,.043,.041,.041,20,10)),
'cornerregister':(
 B(0,'dark','cloth',0,0,0,.274,.017,.19,.004),
 B(0,'raw','cloth',0,.017,0,.245,.044,.171,.004),
 B(1,'accent','cloth',0,.061,0,.274,.015,.19,.004),
 B(2,'light','metal',-.113,.076,-.071,.032,.006,.032,.002),
 B(2,'light','metal',.113,.076,-.071,.032,.006,.032,.002),
 B(2,'light','metal',.113,.076,.071,.032,.006,.032,.002)),
'doublefoldletter':(
 B(0,'raw','cloth',0,0,0,.266,.017,.18,.004),
 B(1,'accent','cloth',0,.017,-.032,.246,.01,.095,.003),
 B(2,'light','cloth',0,.027,.039,.23,.008,.072,.002)),
'noteframe':(
 B(0,'dark','wood',0,0,0,.27,.034,.18),
 P(0,'raw','wood',(-.102,.033,-.061),(-.102,.182,.045),.017),
 P(0,'raw','wood',(.102,.033,-.061),(.102,.182,.045),.017),
 P(1,'accent','wood',(-.102,.181,.045),(.102,.181,.045),.02),
 B(2,'light','cloth',0,.11,.055,.16,.056,.008,.002)),
'slantedherbstand':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 C(1,'accent','wood',((-.105,.033,-.047),(-.087,.17,.028),(0,.227,.046),(.087,.17,.028),(.105,.033,-.047)),.01),
 S(2,'light','cloth',-.081,.17,.033,.026,.014,.022)),
'twinleafcup':(
 T(0,'raw','ceramic',((0,.066),(.021,.09),(.106,.098),(.12,.098),(.12,.087),(.106,.085),(.022,.055))),
 P(1,'accent','wood',(-.028,.06,0),(-.044,.182,0),.005),
 P(1,'accent','wood',(.028,.06,0),(.044,.159,0),.005),
 S(2,'light','cloth',-.044,.182,0,.029,.014,.023),
 S(2,'light','cloth',.044,.159,0,.025,.013,.022)),
'twolevelplanter':(
 B(0,'dark','wood',0,0,0,.29,.035,.20),
 B(0,'raw','wood',-.075,.034,0,.12,.064,.15,.006),
 B(1,'accent','wood',.075,.034,0,.12,.113,.15,.006),
 rel(2,'light','ceramic',.075,.147,0,(T(0,'light','ceramic',((0,.039),(.017,.05),(.062,.056),(.062,.045),(.019,.029))),))),
'wheatroll':(
 S(0,'raw','ceramic',0,.052,0,.124,.052,.065,24,12),
 C(1,'accent','ceramic',((-.096,.07,-.029),(-.045,.093,0),(-.011,.1,.029)),.006),
 C(2,'light','ceramic',((.096,.07,-.029),(.045,.093,0),(.011,.1,.029)),.006)),
'pearltart':(
 T(0,'raw','ceramic',((0,.078),(.018,.106),(.038,.109),(.042,.095),(.035,.077),(.017,.069))),
 S(1,'accent','ceramic',-.04,.045,-.02,.024,.013,.023),
 S(1,'accent','ceramic',.04,.045,-.02,.024,.013,.023),
 S(2,'light','ceramic',0,.046,.039,.026,.014,.024)),
'almondservice':(
 T(0,'raw','ceramic',((0,.07),(.018,.106),(.057,.133),(.068,.131),(.068,.119),(.056,.109),(.019,.061))),
 S(1,'accent','ceramic',-.047,.049,-.018,.027,.02,.018),
 S(1,'accent','ceramic',.047,.049,-.018,.027,.02,.018),
 S(2,'light','ceramic',0,.05,.035,.034,.018,.02)),
'doublepassant':(
 B(0,'raw','cloth',0,0,0,.28,.048,.19,.012),
 C(1,'accent','cloth',((-.082,.047,-.034),(-.082,.075,0),(-.082,.047,.034)),.005),
 C(2,'light','cloth',((.082,.047,-.034),(.082,.075,0),(.082,.047,.034)),.005)),
'triangleflap':(
 B(0,'raw','cloth',0,0,0,.27,.047,.20,.012),
 B(1,'accent','cloth',0,.047,-.039,.245,.021,.11,.006),
 C(2,'light','cloth',((-.099,.069,-.041),(0,.074,.057),(.099,.069,-.041)),.004)),
'leatherhandlebox':(
 B(0,'dark','cloth',0,0,0,.27,.046,.19,.012),
 B(1,'accent','cloth',0,.046,0,.25,.031,.17,.01),
 C(2,'light','cloth',((-.075,.077,0),(-.04,.111,0),(.04,.111,0),(.075,.077,0)),.007)),
'horsefigurine':(
 B(0,'dark','wood',0,0,0,.26,.026,.17,.008),
 S(1,'raw','wood',-.02,.105,0,.092,.047,.043,22,12),
 P(1,'accent','wood',(-.077,.026,-.028),(-.077,.081,-.028),.018),
 P(1,'accent','wood',(.046,.026,.028),(.046,.081,.028),.018),
 S(2,'light','wood',.073,.164,0,.041,.043,.029),
 P(2,'accent','wood',(.07,.127,0),(.076,.163,0),.025)),
'leafbrooch':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.103,.103,24),
 R(1,'accent','metal',.027,.085,.077,.006),
 S(2,'light','glaze',-.04,.037,0,.022,.012,.029),
 S(2,'detail','glaze',0,.038,.023,.024,.012,.027),
 S(2,'light','glaze',.04,.037,0,.022,.012,.029)),
'cranecharm':(
 B(0,'dark','wood',0,0,0,.28,.034,.17),
 P(0,'raw','wood',(-.075,.033,0),(-.075,.22,0),.013),
 P(1,'accent','wood',(-.075,.22,0),(.12,.22,0),.011),
 P(1,'accent','wood',(-.075,.149,0),(.036,.22,0),.009),
 P(2,'dark','cloth',(.112,.22,0),(.112,.135,0),.004),
 S(2,'light','wood',.112,.135,0,.027,.027,.022)),
'sidecaddy':(
 B(0,'dark','wood',0,0,0,.29,.034,.20),
 B(0,'raw','wood',-.131,.033,0,.025,.087,.19),
 B(0,'raw','wood',.131,.033,0,.025,.087,.19),
 B(1,'accent','wood',-.05,.033,0,.024,.087,.18),
 B(2,'light','cloth',.065,.034,0,.095,.044,.11,.012)),
'linenbowlshelf':(
 B(0,'dark','wood',0,0,0,.278,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.094,0),.016),
 P(0,'raw','wood',(.11,.033,0),(.11,.094,0),.016),
 B(1,'accent','wood',0,.094,0,.24,.025,.13),
 B(2,'light','cloth',-.055,.119,0,.092,.034,.10,.01),
 rel(2,'detail','ceramic',.055,.119,0,(T(0,'detail','ceramic',((0,.035),(.018,.048),(.038,.054),(.038,.044),(.02,.027))),))),
'mealdividedtray':(
 B(0,'dark','wood',0,0,0,.30,.035,.22,.009),
 B(1,'accent','wood',0,.034,0,.023,.06,.20),
 rel(2,'light','ceramic',-.073,.035,0,(T(0,'light','ceramic',((0,.042),(.019,.062),(.038,.068),(.038,.056),(.02,.035))),)),
 S(2,'detail','ceramic',.07,.06,0,.048,.025,.039)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs de travail bas', 'lowworkbench', ('584536', 'c5b18f', '9a7855', 'b8a96d', 'dec4bc', '8b8c6a'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de porte-bougies à trois moulures', 'triplecandlebase', ('67503e', 'ceb590', '879981', 'c0ac6d', 'e9d1ca', '9b9a77'), 'lathe'),
 ('wood', 'Maison-atelier de montage de supports de boîtes à pieds évasés', 'boxslantstand', ('665348', 'd1bea9', 'b59679', 'c2b58c', 'efd7d1', '9b9c80'), 'sorting'),
 ('metal', 'Maison-atelier de montage de petites rosaces de poignée', 'rosettepull', ('463c3a', 'b8a99a', '9c7d53', 'b6a781', 'dfc8c5', '808a74'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits dessous de coupe à anneaux', 'twintrivet', ('4f4641', 'c5b3a0', '839391', 'bdad82', 'e9d2cd', '93997c'), 'fitting'),
 ('metal', 'Maison-atelier de montage de petites lanternes à deux anses décoratives', 'lanternbail', ('59514f', 'cdbcb4', 'bc8768', 'c1b498', 'efd9d8', '929b84'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à double renflement', 'doublebulbvase', ('604e40', 'c7b7a1', '7e9067', 'bbab81', 'e4cdc8', '908f70'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites coupes à anse à droite', 'rightcup', ('614f4a', 'ccbba8', 'a37a6e', 'beb28c', 'ecd5d1', '999878'), 'drying'),
 ('ceramic', 'Maison-atelier de montage des pots de réserve à rebord évasé', 'flarejar', ('705b4c', 'd1bfa5', '8aa796', 'c6b889', 'f3dbd4', '9a9c7c'), 'wheel'),
 ('cloth', 'Maison-atelier de couture de petits coussins à rayure en biais', 'diagonalpad', ('57414c', 'c5afaa', '827295', 'b4a4a0', 'e7cccc', '918e74'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à bandes centrales', 'centerweave', ('60484e', 'ceb7ad', 'b47b6d', 'bfa999', 'eed3d1', '979477'), 'loom'),
 ('cloth', 'Maison-atelier de préparation des pelotes de laine avec panier', 'woolbasket', ('5d5b5b', 'd2c7bf', '879fa4', 'c0b9a9', 'f5e0d9', '9fa184'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à trois marques de coin', 'cornerregister', ('52443c', 'c4b7a0', 'a37d62', 'b4ab80', 'e4cdc6', '8a8c6f'), 'press'),
 ('paper', 'Maison-atelier de préparation des billets à double pli', 'doublefoldletter', ('5e4b41', 'ccb595', '7e948d', 'bfac7a', 'edd3ca', '979373'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits cadres à liste de notes', 'noteframe', ('61504a', 'd4bea5', 'b29e74', 'c3b382', 'f3d9d3', 'a5a27e'), 'fitting'),
 ('garden', 'Maison-atelier de montage des supports de pots à arceau incliné', 'slantedherbstand', ('515e49', 'c2c4a1', '718f5b', 'b1b379', 'dfd4cb', '898d6a'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots de feuilles à deux tiges', 'twinleafcup', ('57644f', 'c8c7a6', '839690', 'b5b885', 'e6dbd2', '919476'), 'drying'),
 ('garden', 'Maison-atelier de montage de petites jardinières à deux étages', 'twolevelplanter', ('5a6657', 'cccfb2', 'b19c76', 'b9c095', 'eee3da', '9a9b7a'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains en épi', 'wheatroll', ('684736', 'd0b084', 'bd8d5b', 'c9a364', 'edcfc3', '97936c'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites galettes à perles sucrées', 'pearltart', ('704f3e', 'd6b98e', 'ab866e', 'ceae6f', 'f4d6cc', '9f9977'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols d’amandes', 'almondservice', ('705547', 'd9c6a3', 'b3766e', 'cab986', 'f2dbd1', 'a5a07b'), 'wheel'),
 ('leather', 'Maison-atelier de montage des pochettes à double passant', 'doublepassant', ('503f39', 'bfa788', '9d745a', 'b39f6e', 'e3cbc2', '8c8b6d'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à rabat triangulaire', 'triangleflap', ('5b4740', 'caaf92', '8a978d', 'baaa77', 'edd2c9', '989475'), 'assembly'),
 ('leather', 'Maison-atelier de montage des boîtes de cuir à petite poignée', 'leatherhandlebox', ('5e4f48', 'ceb99d', 'bf8d67', 'bfb185', 'f1dad2', '989a7d'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits chevaux sans bascule', 'horsefigurine', ('604f3c', 'c7b793', '958361', 'b9aa71', 'e6d1c5', '92906a'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à trois feuilles', 'leafbrooch', ('674844', 'cdb39b', 'a27876', 'c2ac78', 'eed3cf', '979477'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petits mobiles à potence', 'cranecharm', ('5a625a', 'ccd0ba', '889f97', 'b7bf9c', 'ede3dd', '9b9c82'), 'drying'),
 ('home', 'Maison-atelier de montage de boîtes à couture à rangement latéral', 'sidecaddy', ('58483e', 'c3b397', '987e67', 'b6a97f', 'e4cec6', '919170'), 'lathe'),
 ('home', 'Maison-atelier de montage des supports de linge et petite coupe', 'linenbowlshelf', ('5e4f42', 'c6b894', '859994', 'bbac76', 'ead4cc', '919475'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas à deux niches', 'mealdividedtray', ('685547', 'd3bf98', 'ba8e6c', 'c7b57f', 'f2dad0', '9d997a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v31:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
