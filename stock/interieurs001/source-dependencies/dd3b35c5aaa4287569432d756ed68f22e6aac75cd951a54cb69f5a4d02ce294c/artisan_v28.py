"""Catalogue 28: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'stepstool':(
 B(0,'dark','wood',0,0,0,.29,.031,.20),
 B(0,'raw','wood',-.11,.031,0,.035,.15,.17),
 B(0,'raw','wood',.11,.031,0,.035,.15,.17),
 B(1,'accent','wood',0,.10,.045,.21,.025,.077),
 B(2,'light','wood',0,.18,-.034,.27,.030,.096)),
'bellturn':(
 T(0,'raw','wood',((0,.061),(.020,.084),(.036,.048),(.102,.027),(.134,.052),(.146,.044))),
 R(1,'accent','wood',.104,.038,.027,.009),
 T(2,'light','metal',((.146,.053),(.185,.043),(.215,.018),(.215,.009),(.183,.034),(.15,.044)))),
'threadrack':(
 B(0,'dark','wood',0,0,0,.29,.035,.18),
 P(0,'raw','wood',(-.12,.034,0),(-.12,.169,0),.019),
 P(0,'raw','wood',(.12,.034,0),(.12,.169,0),.019),
 P(1,'accent','wood',(-.12,.164,0),(.12,.164,0),.011),
 F(2,'light','cloth',(-.055,.164,0),(.055,.164,0),.034,.034,22)),
'ringplate':(
 B(0,'raw','metal',0,0,0,.17,.029,.11,.008),
 B(1,'accent','metal',0,.028,0,.08,.019,.07,.005),
 R(2,'light','metal',.047,.037,.024,.009,26)),
'cupstand':(
 F(0,'raw','metal',(-.06,0,0),(-.06,.08,0),.012,.013,12),
 F(0,'raw','metal',(.03,0,.052),(.03,.08,.052),.012,.013,12),
 F(0,'raw','metal',(.03,0,-.052),(.03,.08,-.052),.012,.013,12),
 R(1,'accent','metal',.076,.079,.053,.012),
 rel(2,'light','ceramic',0,.087,0,(T(0,'light','ceramic',((0,.047),(.02,.061),(.075,.067),(.075,.056),(.022,.032))),))),
'squarecandle':(
 B(0,'raw','metal',0,0,0,.19,.021,.19,.008),
 T(1,'accent','metal',((.021,.067),(.047,.052),(.072,.027),(.087,.037))),
 F(2,'light','ceramic',(0,.087,0),(0,.184,0),.024,.021,20)),
'tieredvase':(
 T(0,'raw','ceramic',((0,.063),(.02,.091),(.066,.099),(.083,.071),(.134,.079),(.163,.051),(.191,.052),(.191,.041),(.163,.04),(.027,.053))),
 R(1,'accent','glaze',.083,.076,.065,.008),
 R(2,'light','glaze',.164,.053,.044,.008)),
'shortearbowl':(
 T(0,'raw','ceramic',((0,.064),(.023,.107),(.067,.126),(.078,.124),(.078,.113),(.066,.106),(.023,.055))),
 S(1,'accent','ceramic',-.126,.06,0,.025,.011,.029),
 S(2,'light','ceramic',.126,.06,0,.025,.011,.029)),
'liddedpot':(
 T(0,'raw','ceramic',((0,.069),(.024,.103),(.11,.109),(.133,.095),(.133,.083),(.108,.097),(.026,.06))),
 T(1,'accent','ceramic',((.13,.089),(.145,.097),(.16,.06),(.17,.016),(.16,.018),(.143,.086))),
 S(2,'light','glaze',0,.176,0,.022,.015,.022)),
'threefoldpouch':(
 B(0,'raw','cloth',0,0,0,.27,.042,.20,.012),
 B(1,'accent','cloth',-.065,.042,.024,.117,.020,.128,.006),
 B(2,'light','cloth',.065,.042,.024,.117,.020,.128,.006)),
'cordboard':(
 B(0,'dark','wood',0,0,0,.29,.034,.15,.008),
 C(1,'accent','cloth',((-.12,.04,-.026),(-.065,.053,.016),(0,.04,-.026),(.065,.053,.016),(.12,.04,-.026)),.006),
 C(2,'light','cloth',((-.12,.04,.026),(-.065,.053,-.016),(0,.04,.026),(.065,.053,-.016),(.12,.04,.026)),.006)),
'stitchedcoaster':(
 F(0,'raw','cloth',(0,0,0),(0,.021,0),.109,.109,30),
 R(1,'accent','cloth',.021,.102,.091,.005,30),
 P(2,'light','cloth',(-.055,.028,-.045),(.055,.028,.045),.0035)),
'twobookmarks':(
 B(0,'dark','cloth',0,0,0,.276,.016,.195,.004),
 B(0,'raw','cloth',0,.016,0,.25,.041,.17,.004),
 B(1,'accent','cloth',0,.057,0,.276,.015,.195,.004),
 P(2,'light','cloth',(-.054,.058,.081),(-.054,.058,.121),.004),
 P(2,'detail','cloth',(.057,.058,.081),(.057,.058,.115),.004)),
'waxstack':(
 B(0,'raw','cloth',0,0,0,.26,.017,.19,.004),
 B(1,'accent','cloth',.012,.017,-.015,.24,.016,.166,.003),
 F(2,'light','ceramic',(.047,.034,.033),(.047,.045,.033),.022,.02,16)),
'cardstand':(
 B(0,'dark','wood',0,0,0,.25,.034,.18),
 P(0,'raw','wood',(-.09,.033,-.055),(-.09,.161,.048),.016),
 P(0,'raw','wood',(.09,.033,-.055),(.09,.161,.048),.016),
 P(1,'accent','wood',(-.09,.09,.0),(.09,.09,0),.017),
 B(2,'light','cloth',0,.114,.033,.145,.045,.007,.002)),
'plantarch':(
 B(0,'dark','wood',0,0,0,.28,.035,.18),
 C(1,'accent','wood',((-.11,.034,0),(-.11,.18,0),(-.07,.23,0),(.07,.23,0),(.11,.18,0),(.11,.034,0)),.01),
 S(2,'light','cloth',-.10,.174,.008,.024,.013,.02),
 S(2,'light','cloth',-.064,.223,.008,.026,.012,.02)),
'petalpot':(
 T(0,'raw','ceramic',((0,.065),(.019,.084),(.102,.098),(.118,.098),(.118,.087),(.10,.085),(.022,.055))),
 P(1,'accent','wood',(0,.063,0),(0,.182,0),.005),
 P(2,'accent','wood',(.033,.06,-.024),(.036,.165,-.024),.005),
 S(2,'light','cloth',0,.182,0,.025,.016,.024),
 S(2,'detail','cloth',.036,.165,-.024,.021,.014,.02)),
'dividerplanter':(
 B(0,'dark','wood',0,0,0,.29,.034,.19),
 B(0,'raw','wood',-.13,.033,0,.027,.076,.18),
 B(0,'raw','wood',.13,.033,0,.027,.076,.18),
 B(1,'accent','wood',0,.033,-.073,.25,.075,.025),
 B(2,'light','wood',-.047,.033,0,.018,.065,.14),
 B(2,'light','wood',.047,.033,0,.018,.065,.14)),
'ringbread':(
 R(0,'raw','ceramic',0,.097,.046,.039,28),
 R(1,'accent','ceramic',.037,.091,.053,.012,28),
 S(2,'light','ceramic',-.058,.053,0,.018,.009,.018),
 S(2,'light','ceramic',.058,.053,0,.018,.009,.018)),
'doublebiscuits':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.099,.097,26),
 S(1,'accent','ceramic',-.038,.03,0,.025,.011,.022),
 S(2,'light','ceramic',.038,.03,0,.025,.011,.022)),
'nutplatter':(
 T(0,'raw','ceramic',((0,.073),(.018,.11),(.039,.138),(.052,.137),(.052,.123),(.037,.107),(.019,.06))),
 S(1,'accent','ceramic',-.047,.054,-.02,.024,.024,.022),
 S(1,'accent','ceramic',.044,.055,-.02,.025,.024,.022),
 S(2,'light','ceramic',0,.053,.039,.029,.021,.028)),
'doubleloopcase':(
 B(0,'raw','cloth',0,0,0,.28,.049,.19,.012),
 C(1,'accent','cloth',((-.085,.049,-.03),(-.085,.073,0),(-.085,.049,.03)),.006),
 C(2,'light','cloth',((.085,.049,-.03),(.085,.073,0),(.085,.049,.03)),.006)),
'foldwallet':(
 B(0,'raw','cloth',0,0,0,.26,.039,.18,.012),
 B(1,'accent','cloth',0,.039,-.041,.25,.022,.09,.006),
 P(2,'light','cloth',(-.097,.061,-.075),(.097,.061,-.075),.0035)),
'keepsakecase':(
 B(0,'raw','cloth',0,0,0,.27,.045,.193,.011),
 B(1,'accent','cloth',0,.045,.039,.25,.024,.105,.007),
 C(2,'light','cloth',((.04,.068,-.081),(.04,.081,0),(.04,.068,.083)),.005)),
'owlkit':(
 S(0,'raw','wood',0,.066,0,.082,.066,.059,22,12),
 S(1,'accent','wood',0,.137,0,.064,.043,.05),
 S(2,'light','wood',-.03,.146,.043,.023,.02,.012),
 S(2,'light','wood',.03,.146,.043,.023,.02,.012)),
'diamondmedal':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.103,.103,24),
 R(1,'accent','metal',.027,.086,.077,.006),
 C(2,'light','ceramic',((0,.036,-.055),(.045,.036,0),(0,.036,.055),(-.045,.036,0),(0,.036,-.055)),.005)),
'roofmobile':(
 B(0,'dark','wood',0,0,0,.28,.034,.16),
 P(0,'raw','wood',(-.112,.033,0),(-.112,.168,0),.014),
 P(0,'raw','wood',(.112,.033,0),(.112,.168,0),.014),
 P(1,'accent','wood',(-.112,.168,0),(0,.235,0),.01),
 P(1,'accent','wood',(0,.235,0),(.112,.168,0),.01),
 P(2,'dark','cloth',(0,.234,0),(0,.13,0),.004),
 S(2,'light','wood',0,.13,0,.027,.027,.023)),
'towelhandle':(
 B(0,'dark','wood',0,0,0,.27,.035,.20),
 P(0,'raw','wood',(-.108,.034,0),(-.108,.124,0),.014),
 P(0,'raw','wood',(.108,.034,0),(.108,.124,0),.014),
 C(1,'accent','wood',((-.108,.124,0),(-.064,.16,0),(.064,.16,0),(.108,.124,0)),.009),
 B(2,'light','cloth',0,.035,0,.18,.057,.12,.012)),
'washcubby':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 B(0,'raw','wood',-.126,.033,0,.025,.09,.18),
 B(0,'raw','wood',.126,.033,0,.025,.09,.18),
 B(1,'accent','wood',0,.033,0,.021,.09,.17),
 rel(2,'light','ceramic',.065,.034,0,(T(0,'light','ceramic',((0,.035),(.015,.05),(.058,.054),(.058,.045),(.018,.029))),))),
'cupringboard':(
 B(0,'dark','wood',0,0,0,.28,.035,.21,.01),
 rel(1,'accent','wood',-.065,.035,0,(R(0,'accent','wood',0,.062,.047,.012),)),
 rel(2,'light','ceramic',-.065,.035,0,(T(0,'light','ceramic',((0,.041),(.018,.048),(.085,.061),(.085,.05),(.019,.035))),))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits escabeaux de rayonnage', 'stepstool', ('5b4738', 'c3b28c', '9a7454', 'b9a676', 'ddccbf', '928b6c'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petites cloches de table', 'bellturn', ('674f3d', 'c9b38a', '84927d', 'bea673', 'e5d6ca', '9f9676'), 'lathe'),
 ('wood', 'Maison-atelier de montage des petits porte-bobines de traverse', 'threadrack', ('634f44', 'c9b9a0', 'af8c72', 'bdac8f', 'e8d9ce', '9c957c'), 'sorting'),
 ('metal', 'Maison-atelier de montage des anneaux de poignée de boîte', 'ringplate', ('493e3c', 'b6aa97', '9c7952', 'b7a48a', 'ded0c8', '878976'), 'anvil'),
 ('metal', 'Maison-atelier de montage de petits supports de tasse à trois pieds', 'cupstand', ('4f4540', 'c0b19a', '808c8d', 'bba788', 'e5d7cd', '97957b'), 'fitting'),
 ('metal', 'Maison-atelier de finition de petits bougeoirs à plateau carré', 'squarecandle', ('564d4b', 'c5b7ab', 'b67d61', 'bcab9b', 'e8dbd5', '939480'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases étroits à deux niveaux', 'tieredvase', ('635042', 'c5b89e', '7e8c66', 'bca88a', 'e3d5cb', '978e72'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petits bols à deux oreilles courtes', 'shortearbowl', ('614e49', 'c7b9a2', 'a0736a', 'bcac92', 'e8dad1', '9d9477'), 'drying'),
 ('ceramic', 'Maison-atelier de montage des pots de cuisine à couvercle', 'liddedpot', ('6d5748', 'c9ba9c', '849d8f', 'c1af8c', 'ecddd1', '9b9578'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à triple pan', 'threefoldpouch', ('5a434e', 'c3b0a7', '826e94', 'b5a1a9', 'e6d4cf', '988d76'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des petits cordons sur planche', 'cordboard', ('60474d', 'c9b5a7', 'b17469', 'bda39f', 'ead8d1', '9b9076'), 'loom'),
 ('cloth', 'Maison-atelier de préparation des dessous de verre de tissu', 'stitchedcoaster', ('5a5757', 'cac2b6', '81959d', 'bbb0ac', 'eee2d6', 'a09a80'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits registres à deux marque-pages', 'twobookmarks', ('55463e', 'c2b89d', 'a37961', 'b5a889', 'e3d5c9', '918b71'), 'press'),
 ('paper', 'Maison-atelier de montage des petites liasses à support de cire', 'waxstack', ('5e4a40', 'c7b38f', '7b8d89', 'bda680', 'e9d8ca', '9b8f72'), 'sorting'),
 ('paper', 'Maison-atelier de montage des porte-cartes de tablette', 'cardstand', ('5e4c46', 'ccb99c', 'ac946d', 'beaa85', 'ecdbd0', 'a69b7a'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits arceaux pour plantes grimpantes', 'plantarch', ('54604b', 'c0c59e', '718b5a', 'b2b082', 'dedcce', '908c6c'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots fleuris à petites tiges', 'petalpot', ('57634e', 'c3c5a0', '808f8c', 'b3b28b', 'e2e0d2', '959075'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petites jardinières à deux séparations', 'dividerplanter', ('576253', 'c4caa9', 'ab926f', 'b4b798', 'e7e5d7', '9b9476'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à couronne', 'ringbread', ('6b4938', 'ceb181', 'bd895a', 'caa06d', 'ecd7c6', '9e926e'), 'drying'),
 ('food', 'Maison-atelier de préparation des petits biscuits à deux cœurs', 'doublebiscuits', ('704e3d', 'd1b788', 'a87f6a', 'cca875', 'f0dbcc', 'a39576'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits plateaux de noix', 'nutplatter', ('6d5143', 'd1c19a', 'ad6c67', 'c5b089', 'ebddce', 'a69977'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites housses à boucles jumelles', 'doubleloopcase', ('53413b', 'bda885', '9d7059', 'b49c77', 'e2d3c5', '938a6f'), 'fitting'),
 ('leather', 'Maison-atelier de finition des portefeuilles pliants', 'foldwallet', ('5b463f', 'c5ad8c', '879089', 'b8a47d', 'e9d7c9', '9c9074'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petits porte-souvenirs à sangle', 'keepsakecase', ('5b4b44', 'c6b494', 'b98360', 'baa888', 'eadccf', '999379'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites chouettes en bois', 'owlkit', ('63513e', 'c5b890', '957f60', 'baa77a', 'e5d9c8', '998f6c'), 'lathe'),
 ('decor', 'Maison-atelier de finition des petits médaillons à losange', 'diamondmedal', ('674743', 'c8b195', '9f7172', 'c0a67e', 'ead8cf', '9b9076'), 'wheel'),
 ('decor', 'Maison-atelier de montage de petits mobiles à cadre en forme de toit', 'roofmobile', ('575e56', 'c4cbb1', '829590', 'b2b69f', 'e6e5da', '9c957e'), 'drying'),
 ('home', 'Maison-atelier de montage des petits supports de serviettes à anse', 'towelhandle', ('5b4a40', 'c1b494', '987a66', 'b7a688', 'e3d6c9', '989072'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits casiers de pots de toilette', 'washcubby', ('5e4e41', 'c1b68e', '829290', 'b9a67c', 'e6d9cc', '959074'), 'sorting'),
 ('home', 'Maison-atelier de montage de porte-gobelets de plateau', 'cupringboard', ('655143', 'cbba8f', 'b48465', 'c2ac82', 'ebdccd', '9e9276'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v28:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
