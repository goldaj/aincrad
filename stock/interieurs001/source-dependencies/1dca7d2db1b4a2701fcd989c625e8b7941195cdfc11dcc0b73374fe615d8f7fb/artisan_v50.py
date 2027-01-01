"""Catalogue 50: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'curvedbench':(
 B(0,'dark','wood',0,0,0,.285,.027,.169),
 P(0,'raw','wood',(-.114,.027,0),(-.114,.197,0),.014),P(0,'raw','wood',(.114,.027,0),(.114,.197,0),.014),
 C(1,'accent','wood',((-.114,.09,0),(0,.111,0),(.114,.09,0)),.012),
 C(2,'light','wood',((-.114,.17,.015),(0,.19,.015),(.114,.17,.015)),.012)),
'tilecaddy':(
 B(0,'dark','wood',0,0,0,.284,.031,.18),
 B(0,'raw','wood',0,.031,-.078,.282,.076,.022),
 B(1,'accent','wood',0,.031,0,.018,.068,.15),
 *tuple(B(2,'light','glaze',x,.031,z,.042,.016,.041,.002)for x,z in((-.091,-.04),(-.041,.034),(.064,-.037),(.102,.035)))),
'carvevise':(
 B(0,'dark','wood',0,0,0,.278,.029,.177),
 P(0,'raw','wood',(-.103,.029,0),(-.103,.141,0),.023),
 P(1,'accent','wood',(.103,.029,0),(.103,.141,0),.023),
 P(2,'light','metal',(-.103,.098,.017),(.142,.098,.017),.009)),
'keysethook':(
 B(0,'dark','metal',0,0,0,.25,.024,.138,.005),
 P(0,'raw','metal',(0,.024,0),(0,.212,0),.012),
 C(1,'accent','metal',((0,.21,0),(-.058,.222,0),(-.082,.182,0),(-.05,.17,0)),.008),
 rel(2,'light','metal',-.057,.158,0,(R(0,'light','metal',0,.019,.012,.008),))),
'triangularrings':(
 B(0,'dark','metal',0,0,0,.267,.021,.181,.004),
 rel(1,'accent','metal',-.07,.021,-.035,(R(0,'accent','metal',0,.046,.032,.011),)),
 rel(1,'accent','metal',.07,.021,-.035,(R(0,'accent','metal',0,.046,.032,.011),)),
 rel(2,'light','metal',0,.022,.05,(R(0,'light','metal',0,.047,.034,.011),))),
'stepdishcandle':(
 T(0,'raw','metal',((0,.06),(.02,.089),(.046,.063),(.10,.033))),
 R(1,'accent','metal',.099,.074,.054,.014),
 T(2,'light','metal',((.112,.045),(.141,.08),(.153,.078),(.153,.065),(.12,.038)))),
'doubleshouldervase':(
 T(0,'raw','ceramic',((0,.062),(.02,.096),(.073,.123),(.096,.107),(.126,.116),(.152,.078),(.177,.051),(.198,.063),(.198,.049),(.176,.038),(.024,.06))),
 R(1,'accent','glaze',.096,.111,.101,.006),
 R(2,'light','glaze',.151,.081,.072,.006)),
'hookjug':(
 T(0,'raw','ceramic',((0,.064),(.021,.098),(.084,.114),(.141,.081),(.161,.052),(.161,.039),(.142,.033),(.025,.058))),
 C(1,'accent','ceramic',((-.083,.135,0),(-.144,.173,0),(-.15,.095,0),(-.11,.062,0)),.009),
 C(2,'light','ceramic',((.081,.136,0),(.132,.169,0),(.141,.098,0),(.104,.061,0)),.009)),
'sideinlayplate':(
 T(0,'raw','ceramic',((0,.094),(.019,.14),(.046,.149),(.052,.149),(.052,.134),(.041,.122),(.018,.087))),
 S(1,'accent','glaze',-.082,.033,0,.02,.01,.025),
 S(2,'light','glaze',.082,.033,0,.02,.01,.025)),
'doublecurvebag':(
 B(0,'raw','cloth',0,0,0,.26,.086,.173,.015),
 C(1,'accent','cloth',((-.113,.087,.055),(-.069,.118,.074),(-.021,.088,.055)),.009),
 C(2,'light','cloth',((.021,.088,.055),(.069,.118,.074),(.113,.087,.055)),.009)),
'aembroidery':(
 B(0,'dark','wood',0,0,0,.271,.027,.177),
 P(0,'raw','wood',(-.119,.027,0),(-.067,.202,0),.012),
 P(1,'accent','wood',(.119,.027,0),(.067,.202,0),.012),
 R(2,'light','wood',.138,.108,.094,.014)),
'doubleknottedribbon':(
 B(0,'raw','cloth',0,0,0,.279,.024,.143,.005),
 C(1,'accent','cloth',((-.119,.029,-.045),(-.063,.093,0),(-.029,.035,.045),(-.079,.039,.022)),.007),
 C(2,'light','cloth',((.029,.029,.045),(.063,.093,0),(.119,.035,-.045),(.079,.039,-.022)),.007)),
'fronttabsbook':(
 B(0,'raw','cloth',0,0,0,.256,.045,.18,.004),
 B(1,'dark','wood',0,.045,0,.27,.012,.189,.003),
 *tuple(B(2,'accent','cloth',x,.041,.103,.024,.008,.031,.002)for x in(-.069,0,.069))),
'doublecordletter':(
 B(0,'raw','cloth',0,0,0,.268,.024,.18),
 P(1,'accent','cloth',(-.067,.031,-.078),(-.067,.031,.078),.005),
 P(2,'light','cloth',(.067,.031,-.078),(.067,.031,.078),.005)),
'squarenotestand':(
 B(0,'dark','wood',0,0,0,.258,.026,.172),
 B(1,'accent','wood',0,.026,0,.038,.128,.038,.004),
 B(2,'light','cloth',0,.154,0,.224,.017,.127,.003)),
'quadarchstand':(
 B(0,'dark','wood',0,0,0,.262,.027,.179),
 *tuple(C(1,'accent','wood',((.09*cos(i*pi/2),.027,.09*sin(i*pi/2)),(.061*cos(i*pi/2),.089,.061*sin(i*pi/2)),(.07*cos(i*pi/2),.135,.07*sin(i*pi/2))),.011)for i in range(4)),
 T(2,'light','ceramic',((.135,.071),(.156,.1),(.2,.107),(.21,.099),(.21,.084),(.157,.064)))),
'mixedleafpot':(
 T(0,'raw','ceramic',((0,.061),(.021,.092),(.084,.107),(.102,.1),(.102,.087),(.025,.059))),
 P(1,'accent','wood',(0,.102,0),(0,.236,0),.008),
 S(1,'light','cloth',-.051,.161,0,.043,.023,.038),
 S(2,'detail','cloth',.031,.207,.012,.023,.048,.016)),
'crosstritreillis':(
 B(0,'raw','wood',0,0,0,.278,.028,.177),
 P(0,'dark','wood',(-.118,.028,0),(-.118,.227,0),.012),P(0,'dark','wood',(.118,.028,0),(.118,.227,0),.012),
 C(1,'accent','wood',((-.118,.222,0),(0,.058,0),(.118,.222,0)),.008),
 C(2,'light','wood',((-.118,.059,.014),(0,.222,.014),(.118,.059,.014)),.008)),
'quadscoredloaf':(
 T(0,'raw','wood',((0,.083),(.021,.116),(.066,.13),(.104,.09),(.114,.032))),
 *tuple(C(1,'accent','wood',((x,.104,-.041),(x,.117,0),(x,.104,.041)),.005)for x in(-.061,-.021)),
 *tuple(C(2,'light','wood',((x,.106,-.041),(x,.119,0),(x,.106,.041)),.005)for x in(.021,.061))),
'pearlrimtart':(
 T(0,'raw','wood',((0,.086),(.023,.128),(.06,.131),(.069,.122))),
 R(1,'light','cloth',.069,.124,.103,.008),
 *tuple(S(2,'light','cloth',.065*cos(i*2*pi/3),.092,.065*sin(i*2*pi/3),.019,.02,.019)for i in range(3))),
'twosliceplate':(
 B(0,'dark','wood',0,0,0,.291,.03,.21,.005),
 B(1,'accent','wood',-.068,.03,-.038,.081,.032,.055,.007),
 B(1,'detail','wood',-.068,.03,.04,.078,.031,.054,.007),
 rel(2,'light','ceramic',.068,.03,0,(T(0,'light','ceramic',((0,.033),(.015,.044),(.058,.052),(.058,.04),(.017,.024))),))),
'anglebucklecase':(
 B(0,'raw','cloth',0,0,0,.273,.086,.151,.009),
 P(1,'accent','cloth',(-.098,.097,-.056),(.098,.097,.056),.007),
 rel(2,'light','metal',.082,.106,.046,(R(0,'light','metal',0,.027,.018,.007),))),
'twoarchpurse':(
 B(0,'raw','cloth',0,0,0,.254,.1,.175,.015),
 C(1,'accent','cloth',((-.114,.101,.051),(-.064,.131,.062),(-.014,.101,.051)),.008),
 C(2,'light','cloth',((.014,.101,.051),(.064,.131,.062),(.114,.101,.051)),.008)),
'roundfishornament':(
 S(0,'raw','wood',-.025,.064,0,.1,.064,.05),
 C(1,'accent','wood',((.06,.062,0),(.119,.102,.016),(.139,.063,0),(.119,.023,-.016),(.06,.062,0)),.012),
 S(2,'light','glaze',-.076,.091,.032,.012,.012,.009)),
'arcbeadpin':(
 B(0,'raw','metal',0,0,0,.211,.024,.138,.005),
 C(1,'accent','metal',((-.078,.035,-.029),(0,.035,.032),(.078,.035,-.029)),.007),
 *tuple(S(2,'light','glaze',x,.052,z,.018,.017,.018)for x,z in((-.058,-.014),(0,.032),(.058,-.014)))),
'balancewell':(
 T(0,'raw','ceramic',((0,.071),(.02,.12),(.101,.12),(.105,.105),(.105,.087),(.029,.065))),
 P(1,'accent','wood',(-.103,.105,0),(-.103,.237,0),.013),
 P(2,'light','wood',(-.103,.22,0),(.104,.163,0),.011)),
'sideyarncaddy':(
 B(0,'dark','wood',0,0,0,.283,.03,.177),
 B(1,'accent','wood',0,.03,0,.018,.058,.157),
 S(2,'light','cloth',-.073,.073,-.025,.043,.043,.042),
 S(2,'detail','cloth',.072,.075,.025,.045,.045,.04)),
'hlinenrack':(
 B(0,'dark','wood',0,0,0,.278,.027,.178),
 P(0,'raw','wood',(-.116,.027,0),(-.116,.217,0),.012),P(0,'raw','wood',(.116,.027,0),(.116,.217,0),.012),
 P(1,'accent','wood',(-.116,.123,0),(.116,.123,0),.01),
 P(2,'light','wood',(-.116,.214,0),(.116,.214,0),.011)),
'doughdishmeal':(
 B(0,'dark','wood',0,0,0,.294,.033,.216,.006),
 rel(1,'accent','ceramic',-.077,.033,0,(T(0,'accent','ceramic',((0,.042),(.016,.06),(.038,.068),(.038,.055),(.016,.038))),)),
 S(2,'light','wood',.07,.06,-.045,.042,.027,.04),
 S(2,'detail','wood',.073,.063,.045,.037,.03,.037)),
'doublerailjetty':(
 B(0,'dark','wood',0,0,0,.284,.027,.18),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.125,z),.012)for x in(-.112,.112)for z in(-.066,.066)),
 B(1,'accent','wood',0,.125,0,.28,.021,.174),
 P(2,'light','wood',(-.12,.194,-.065),(.12,.194,-.065),.01),P(2,'light','wood',(-.12,.194,.065),(.12,.194,.065),.01)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux traverses courbes', 'curvedbench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à pièces de mosaïque', 'tilecaddy', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits étaux de sculpteur à deux mâchoires', 'carvevise', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits crochets pour ensembles de clefs', 'keysethook', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à trois boucles en triangle', 'triangularrings', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de montage de bougeoirs à plateaux à étages', 'stepdishcandle', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à double épaulement', 'doubleshouldervase', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de pots à deux anses hautes en crochet', 'hookjug', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de petites coupelles à double incrustation latérale', 'sideinlayplate', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à double rabat courbe', 'doublecurvebag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des cadres de broderie à support en A', 'aembroidery', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à nœud double en diagonale', 'doubleknottedribbon', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à trois onglets frontaux', 'fronttabsbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats et double ficelle', 'doublecordletter', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur piétement carré', 'squarenotestand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vases à quatre demi-arcs', 'quadarchstand', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles rondes et fines', 'mixedleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages décoratifs à triangles croisés', 'crosstritreillis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à quatre entailles', 'quadscoredloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à trois perles et liséré', 'pearlrimtart', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à deux tranches et ramequin', 'twosliceplate', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride et boucle d’angle', 'anglebucklecase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à rabats en deux arcs', 'twoarchpurse', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits poissons ronds à queue en arc', 'roundfishornament', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à trois perles en arc', 'arcbeadpin', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes de puits à balancier', 'balancewell', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de montage des boîtes à fil et pelotes sur deux côtés', 'sideyarncaddy', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges en H avec barres hautes', 'hlinenrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec coupelle et deux pâtons', 'doughdishmeal', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de ponton à deux rambardes', 'doublerailjetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v50:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
