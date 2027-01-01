"""Catalogue 45: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'bookends':(
 B(0,'dark','wood',0,0,0,.284,.028,.177),
 B(0,'raw','wood',-.124,.028,0,.025,.166,.167),
 B(1,'accent','wood',.124,.028,0,.025,.123,.167),
 B(2,'light','wood',.093,.151,0,.027,.039,.127)),
'roundcaddy':(
 B(0,'dark','wood',0,0,0,.28,.03,.18),
 B(0,'raw','wood',0,.03,-.078,.28,.072,.022),
 rel(1,'accent','wood',-.073,.03,0,(R(0,'accent','wood',0,.06,.044,.055),)),
 B(2,'light','wood',.075,.03,0,.023,.058,.149)),
'jugrest':(
 B(0,'raw','wood',0,0,0,.278,.027,.178),
 P(1,'accent','wood',(-.12,.027,-.058),(.083,.112,.058),.016),
 P(1,'accent','wood',(.12,.027,-.058),(-.083,.112,.058),.016),
 R(2,'light','wood',.123,.12,.099,.022)),
'doublehook':(
 B(0,'dark','metal',0,0,0,.246,.024,.138,.005),
 P(0,'raw','metal',(0,.024,0),(0,.212,0),.013),
 C(1,'accent','metal',((0,.18,0),(-.052,.199,0),(-.081,.155,0),(-.057,.128,0)),.007),
 C(2,'light','metal',((0,.144,0),(.052,.159,0),(.081,.114,0),(.056,.097,0)),.007)),
'squaretrivet':(
 B(0,'dark','metal',0,0,0,.248,.02,.204,.004),
 P(1,'accent','metal',(-.10,.033,-.08),(.10,.033,-.08),.009),
 P(1,'accent','metal',(-.10,.033,.08),(.10,.033,.08),.009),
 P(2,'light','metal',(-.10,.033,-.08),(-.10,.033,.08),.009),
 P(2,'light','metal',(.10,.033,-.08),(.10,.033,.08),.009)),
'arcbasecandle':(
 B(0,'dark','metal',0,0,0,.225,.025,.163,.005),
 C(1,'accent','metal',((-.085,.025,0),(-.055,.084,0),(0,.121,0),(.055,.084,0),(.085,.025,0)),.014),
 F(2,'light','cloth',(0,.133,0),(0,.218,0),.024,.023,18)),
'talllipvase':(
 T(0,'raw','ceramic',((0,.062),(.02,.09),(.084,.11),(.129,.085),(.154,.05),(.212,.055),(.216,.063),(.216,.049),(.156,.039),(.024,.061))),
 R(1,'accent','glaze',.128,.087,.078,.007),
 R(2,'light','glaze',.211,.064,.053,.005)),
'trijug':(
 T(0,'raw','ceramic',((0,.064),(.021,.098),(.084,.112),(.14,.08),(.161,.052),(.161,.04),(.142,.035),(.024,.06))),
 C(1,'accent','ceramic',((.08,.136,0),(.157,.17,0),(.13,.057,0),(.102,.063,0)),.009),
 R(2,'light','glaze',.083,.113,.104,.006)),
'crossdish':(
 T(0,'raw','ceramic',((0,.099),(.021,.138),(.047,.145),(.053,.143),(.053,.131),(.041,.122),(.018,.087))),
 P(1,'accent','glaze',(-.064,.023,-.064),(.064,.023,.064),.004),
 P(2,'light','glaze',(.063,.033,-.063),(-.063,.033,.063),.004)),
'twoseampouch':(
 B(0,'raw','cloth',0,0,0,.26,.084,.173,.015),
 C(1,'accent','cloth',((-.11,.085,-.067),(-.11,.099,0),(-.11,.085,.067)),.005),
 C(2,'light','cloth',((.11,.085,-.067),(.11,.099,0),(.11,.085,.067)),.005)),
'loopshuttle':(
 B(0,'dark','wood',0,0,0,.275,.023,.105,.006),
 F(1,'accent','cloth',(-.07,.041,0),(.07,.041,0),.017,.017,16),
 C(2,'light','cloth',((.075,.043,0),(.133,.04,.021),(.127,.055,.05),(.081,.045,.032)),.005)),
'wavedribbon':(
 B(0,'raw','cloth',0,0,0,.277,.025,.137,.005),
 C(1,'accent','cloth',tuple((-.111+i*.022,.043+.01*sin(i*pi/2),.034*cos(i*pi/2))for i in range(7)),.007),
 C(2,'light','cloth',tuple((.021+i*.022,.052+.009*sin(i*pi/2),-.031*cos(i*pi/2))for i in range(5)),.006)),
'cornerbook':(
 B(0,'raw','cloth',0,0,0,.254,.045,.177,.004),
 B(1,'dark','wood',0,.045,0,.268,.012,.188,.003),
 P(2,'light','cloth',(.093,.059,.069),(.128,.079,.032),.007)),
'narrowletter':(
 B(0,'raw','cloth',0,0,0,.268,.024,.177),
 B(1,'accent','cloth',-.108,.024,0,.046,.013,.171,.003),
 B(2,'light','cloth',.108,.024,0,.046,.013,.171,.003)),
'roundnote':(
 T(0,'raw','wood',((0,.062),(.019,.085),(.046,.046),(.134,.026))),
 B(1,'accent','wood',0,.134,0,.211,.024,.108,.004),
 B(2,'light','cloth',0,.161,0,.184,.01,.093,.003)),
'curvedpotstand':(
 B(0,'dark','wood',0,0,0,.267,.029,.181),
 C(1,'accent','wood',((-.115,.029,0),(-.073,.076,0),(-.094,.13,0)),.013),
 C(1,'accent','wood',((.115,.029,0),(.073,.076,0),(.094,.13,0)),.013),
 T(2,'light','ceramic',((.129,.071),(.146,.104),(.192,.11),(.207,.1),(.207,.088),(.148,.065)))),
'trileafpot':(
 T(0,'raw','ceramic',((0,.061),(.021,.092),(.084,.109),(.104,.1),(.104,.087),(.025,.059))),
 P(1,'accent','wood',(0,.104,0),(0,.222,0),.008),
 *tuple(P(2,'light','cloth',(0,.16,0),(.058*cos(i*2*pi/3),.207,.058*sin(i*2*pi/3)),.016)for i in range(3))),
'archtrellis':(
 B(0,'raw','wood',0,0,0,.278,.027,.177),
 P(0,'dark','wood',(-.119,.027,0),(-.119,.16,0),.012),P(0,'dark','wood',(.119,.027,0),(.119,.16,0),.012),
 C(1,'accent','wood',((-.119,.16,0),(-.073,.229,0),(0,.248,0),(.073,.229,0),(.119,.16,0)),.01),
 P(2,'light','wood',(0,.027,0),(0,.245,0),.009)),
'twobun':(
 B(0,'dark','wood',0,0,0,.282,.027,.181,.005),
 S(1,'accent','wood',-.065,.066,0,.062,.039,.059),
 S(2,'light','wood',.065,.071,0,.062,.044,.062)),
'creamdotpie':(
 T(0,'raw','wood',((0,.085),(.024,.128),(.06,.13),(.069,.122))),
 R(1,'light','cloth',.069,.124,.103,.007),
 *tuple(S(2,'light','cloth',.053*cos(i*2*pi/3),.089,.053*sin(i*2*pi/3),.022,.02,.022)for i in range(3))),
'cakecup':(
 B(0,'dark','wood',0,0,0,.289,.029,.212,.006),
 B(1,'accent','wood',-.067,.029,0,.096,.061,.084,.009),
 rel(2,'light','ceramic',.068,.029,0,(T(0,'light','ceramic',((0,.032),(.014,.043),(.073,.052),(.073,.04),(.018,.024))),))),
'flatstrapcase':(
 B(0,'raw','cloth',0,0,0,.276,.087,.15,.009),
 B(1,'accent','cloth',0,.087,0,.039,.016,.155,.004),
 R(2,'light','metal',.105,.029,.019,.006)),
'crossflapbag':(
 B(0,'raw','cloth',0,0,0,.251,.10,.176,.015),
 P(1,'accent','cloth',(-.095,.109,-.06),(.095,.109,.06),.011),
 P(2,'light','cloth',(.095,.126,-.06),(-.095,.126,.06),.011)),
'hedgehog':(
 S(0,'raw','wood',0,.056,0,.079,.056,.06),
 S(1,'accent','wood',.066,.054,0,.047,.034,.039),
 *tuple(P(2,'dark','wood',(x,.084,z),(x-.014,.124,z),.008)for x in(-.055,-.02,.015)for z in(-.026,.018))),
'threeringpin':(
 B(0,'raw','metal',0,0,0,.217,.024,.139,.005),
 rel(1,'accent','metal',-.057,.024,0,(R(0,'accent','metal',0,.043,.029,.008),)),
 rel(1,'accent','metal',.057,.024,0,(R(0,'accent','metal',0,.043,.029,.008),)),
 rel(2,'light','glaze',0,.033,.046,(R(0,'light','glaze',0,.031,.023,.007),))),
'threestepmodel':(
 B(0,'dark','wood',0,0,0,.28,.028,.175),
 P(0,'raw','wood',(-.112,.028,-.057),(-.09,.22,.035),.012),P(0,'raw','wood',(.112,.028,-.057),(.09,.22,.035),.012),
 B(1,'accent','wood',0,.08,-.035,.211,.021,.063),
 B(2,'light','wood',0,.147,0,.197,.021,.061),
 B(2,'light','wood',0,.211,.033,.182,.021,.059)),
'threadlevels':(
 B(0,'dark','wood',0,0,0,.284,.03,.177),
 P(0,'raw','wood',(-.123,.03,0),(-.123,.152,0),.013),
 P(0,'raw','wood',(.123,.03,0),(.123,.152,0),.013),
 B(1,'accent','wood',0,.083,0,.284,.02,.168),
 B(2,'light','wood',0,.15,0,.28,.018,.172)),
'slopenlinen':(
 B(0,'dark','wood',0,0,0,.278,.027,.177),
 P(0,'raw','wood',(-.117,.027,0),(-.117,.221,0),.012),
 P(1,'accent','wood',(.117,.027,0),(.117,.181,0),.012),
 P(2,'light','wood',(-.117,.221,0),(.117,.181,0),.012)),
'twinrollmeal':(
 B(0,'dark','wood',0,0,0,.29,.03,.21,.005),
 S(1,'accent','wood',-.067,.063,0,.054,.033,.052),
 S(2,'light','wood',.066,.067,0,.052,.037,.058)),
'pavilionmodel':(
 B(0,'dark','wood',0,0,0,.281,.027,.179),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.192,z),.011)for x in(-.11,.11)for z in(-.066,.066)),
 B(1,'accent','wood',0,.193,0,.28,.018,.177),
 B(2,'light','wood',0,.211,0,.233,.021,.142,.006)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits repose-livres à montants étagés', 'bookends', ('54393d', 'c2bb85', '9a7566', 'baa266', 'dabab7', '7f9763'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à compartiment rond', 'roundcaddy', ('744743', 'cec297', '8aa29c', 'd3af69', 'eacacf', '92af7c'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits repose-cruches à pieds croisés', 'jugrest', ('76545e', 'dbd7b3', 'c9a297', 'd3bb99', 'f3e1db', 'a3bb88'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits crochets pour linge à double boucle', 'doublehook', ('4f2a3b', 'b4ad96', '967b6a', 'b9a674', 'dcbdba', '738f75'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à cadre carré', 'squaretrivet', ('5b3753', 'bfc8a6', '8e9ba6', 'caaf7f', 'e9ccd3', '90af80'), 'fitting'),
 ('metal', 'Maison-atelier de montage de bougeoirs à piètement arqué', 'arcbasecandle', ('6a5364', 'd8d4b8', 'ca928e', 'd1c29f', 'ffdde1', '94b492'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à lèvres hautes', 'talllipvase', ('633b42', 'bdc19e', '7e8f78', 'c4a473', 'dbbcca', '7da16b'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de pots à poignée triangulaire', 'trijug', ('674d56', 'd3caa8', 'ad7c89', 'c5b58f', 'edd5d1', '97ad76'), 'drying'),
 ('ceramic', 'Maison-atelier de peinture de petites coupelles à double motif croisé', 'crossdish', ('87575b', 'dbd1b6', '92babb', 'dec58a', 'fadede', '9bb68b'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à double couture apparente', 'twoseampouch', ('592f54', 'bcbaa6', '8370a0', 'b79c9a', 'ddc3c8', '8b9a6e'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des petites navettes à boucle de fil', 'loopshuttle', ('6e4059', 'cfc5ae', 'b88389', 'ccad96', 'f5cdd0', '8fa382'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle ondulée', 'wavedribbon', ('6e5672', 'd6e6ca', '9cacc3', 'd7c0b0', 'f9e4e9', 'a1c18d'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à page cornée', 'cornerbook', ('55383e', 'c1bc96', 'a3757a', 'b1ab79', 'e2c3bc', '7e976a'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats étroits', 'narrowletter', ('6b3d4d', 'ccc49c', '839da8', 'cdaf71', 'eeccd1', '8eaa78'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur pied rond', 'roundnote', ('715360', 'e0d7af', 'c1aa94', 'd4c08a', 'fededd', 'adbc86'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vases à jambes en S', 'curvedpotstand', ('554c4a', 'b9c89f', '6b946d', 'bbad6c', 'dcc4c7', '77996b'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles triangulées', 'trileafpot', ('5e5c5c', 'c9dca7', '8e99a5', 'c2b589', 'e1dcd8', '90aa75'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages en arc', 'archtrellis', ('726867', 'd7e2bd', 'bfa99c', 'cbce9c', 'fae7de', '9cb48a'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à double boule', 'twobun', ('6b2f3f', 'c6bc81', 'bf8c6c', 'cd9c58', 'e4c5c0', '8ba067'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à trois points de crème', 'creamdotpie', ('7d484a', 'd8c88e', 'b0888b', 'd5b86d', 'fcd1cc', '9da97c'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à gâteau coupé et coupe', 'cakecup', ('82515d', 'dedfaf', 'c2898e', 'e2c187', 'f9d9e2', 'a1c18a'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride plate et boucle', 'flatstrapcase', ('4d343c', 'bdb27f', '9e6d6c', 'b69968', 'dbc2be', '819762'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à rabat double croisé', 'crossflapbag', ('693f46', 'cbb89a', '8ea1a9', 'c9ae74', 'efccca', '90aa7b'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits hérissons à dos hérissé', 'hedgehog', ('6f4c5f', 'd9d3a8', 'cf9a86', 'd1b88e', 'f6e5dd', 'a1b586'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à trois anneaux', 'threeringpin', ('6a3e3e', 'bfbc90', '908274', 'bdaa65', 'e4c2bb', '86966c'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes d’échelle à trois marches', 'threestepmodel', ('6f3a57', 'c8c99d', 'ae818c', 'd0aa76', 'efced6', '90ab7c'), 'assembly'),
 ('home', 'Maison-atelier de montage des petites boîtes à fils à deux plateaux', 'threadlevels', ('6c656b', 'd8e9bf', '97a6be', 'c8cea4', 'fae8e7', '9eb68c'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges à traverse oblique', 'slopenlinen', ('5c3641', 'bab995', '997e79', 'bba372', 'dcbec4', '7fa46c'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec deux petits pains', 'twinrollmeal', ('65494f', 'cec895', '8b9cb0', 'c3b075', 'ecd5cd', '90a574'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de pavillon à quatre piliers', 'pavilionmodel', ('805257', 'd9d2aa', 'c3a28d', 'e0c381', 'fad9db', '9fb48a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v45:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
