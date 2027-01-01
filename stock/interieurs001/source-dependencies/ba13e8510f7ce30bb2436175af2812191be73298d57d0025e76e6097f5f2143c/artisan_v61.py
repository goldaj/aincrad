"""Catalogue 61: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'pedestalminiaturetable':(T(0,'raw','wood',((0,.078),(.019,.104),(.038,.042),(.14,.042))),T(1,'accent','wood',((.14,.056),(.168,.082),(.18,.082))),B(2,'light','wood',0,.18,0,.263,.023,.174,.005)),
'singlebuttoncase':(B(0,'dark','wood',0,0,0,.271,.083,.167,.006),B(1,'accent','wood',0,.083,0,.281,.017,.177,.003),S(2,'light','metal',0,.057,.091,.022,.016,.018)),
'collarfinial':(T(0,'raw','wood',((0,.063),(.02,.085),(.041,.045),(.073,.046))),S(1,'accent','wood',0,.117,0,.063,.044,.063),R(2,'light','wood',.072,.068,.046,.008)),
'leaningtwinringstand':(B(0,'dark','metal',0,0,0,.253,.023,.148,.005),P(0,'raw','metal',(-.096,.023,0),(-.052,.181,0),.012),P(1,'accent','metal',(.096,.023,0),(.052,.181,0),.012),C(2,'light','metal',tuple((.063*cos(i*pi/8),.169+.059*sin(i*pi/8),0)for i in range(16)),.007)),
'doublefanplaque':(B(0,'raw','metal',0,0,0,.264,.023,.174,.005),*tuple(P(1,'accent','metal',(-.066,.031,-.052),(x,.031,.042),.005)for x in(-.111,-.066,-.02)),*tuple(P(2,'light','metal',(.066,.031,-.052),(x,.031,.042),.005)for x in(.02,.066,.111))),
'diagonalcandlearm':(T(0,'raw','metal',((0,.071),(.024,.094),(.043,.023),(.154,.023))),P(1,'accent','metal',(0,.087,0),(-.082,.159,0),.009),P(2,'light','metal',(0,.087,0),(.082,.159,0),.009),*tuple(rel(2,'light','metal',x,.159,0,(R(0,'light','metal',0,.038,.027,.012),))for x in(-.082,.082))),
'twonarrowcollarjar':(T(0,'raw','ceramic',((0,.059),(.022,.095),(.083,.12),(.121,.083),(.152,.059),(.176,.064),(.176,.05),(.15,.039),(.028,.052))),R(1,'accent','glaze',.125,.083,.075,.007),R(2,'light','glaze',.162,.066,.054,.007)),
'offsethandlecup':(T(0,'raw','ceramic',((0,.056),(.02,.076),(.084,.098),(.126,.092),(.126,.077),(.085,.083),(.023,.051))),C(1,'accent','ceramic',((.083,.112,.02),(.13,.135,.02),(.149,.091,.02),(.112,.059,.02),(.084,.072,.02)),.009),R(2,'light','glaze',.119,.094,.079,.006)),
'widefootdish':(T(0,'raw','ceramic',((0,.087),(.018,.099),(.029,.11),(.061,.144),(.07,.144),(.07,.129),(.052,.118),(.021,.08))),R(1,'accent','glaze',.056,.14,.127,.006),R(2,'light','glaze',.04,.124,.114,.006)),
'archedseambag':(B(0,'raw','cloth',0,0,0,.255,.091,.17,.014),C(1,'accent','cloth',((-.106,.099,-.059),(0,.109,-.025),(.106,.099,-.059)),.006),C(2,'light','cloth',((-.106,.099,.059),(0,.109,.025),(.106,.099,.059)),.006)),
'threebandloom':(B(0,'dark','wood',0,0,0,.277,.028,.169),P(0,'raw','wood',(-.115,.028,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.218,0),.012),*tuple(B(2,'light','cloth',x,.061,0,.047,.131,.021,.003)for x in(-.071,0,.071))),
'twoflarethreadspool':(T(0,'raw','wood',((0,.061),(.022,.085),(.036,.039),(.15,.039),(.165,.084),(.191,.061))),R(1,'accent','cloth',.049,.066,.04,.055),R(2,'light','cloth',.107,.063,.04,.033)),
'doublebackbook':(B(0,'raw','cloth',0,0,0,.256,.048,.174,.004),P(1,'dark','wood',(-.12,.025,-.081),(-.12,.025,.081),.021),P(1,'dark','wood',(-.089,.025,-.081),(-.089,.025,.081),.02),B(2,'accent','cloth',.015,.031,.103,.024,.009,.038,.002)),
'crosscorddoubleseal':(B(0,'raw','cloth',0,0,0,.265,.03,.175,.004),P(1,'accent','cloth',(-.109,.037,-.07),(.109,.037,.07),.005),P(2,'light','cloth',(-.109,.04,.07),(.109,.04,-.07),.005),S(2,'detail','glaze',0,.048,0,.022,.009,.022)),
'hbookrack':(B(0,'dark','wood',0,0,0,.263,.029,.171),P(1,'accent','wood',(-.105,.029,0),(-.105,.208,0),.012),P(1,'accent','wood',(.105,.029,0),(.105,.208,0),.012),P(2,'light','wood',(-.105,.122,0),(.105,.122,0),.01),B(2,'detail','cloth',0,.13,0,.184,.023,.118,.004)),
'tworowseedbed':(B(0,'dark','wood',0,0,0,.285,.031,.182),B(1,'accent','wood',0,.031,0,.284,.056,.017),*tuple(S(2,'light','cloth',x,.054,z,.021,.023,.021)for x in(-.09,0,.09)for z in(-.048,.048))),
'forkedleafpot':(T(0,'raw','ceramic',((0,.061),(.02,.089),(.088,.108),(.098,.1),(.098,.087),(.024,.053))),P(1,'accent','wood',(0,.098,0),(0,.165,0),.008),*tuple(P(2,'light','wood',(0,.165,0),(x,.224,0),.008)for x in(-.054,.054)),*tuple(S(2,'detail','cloth',x,.231,0,.029,.018,.023)for x in(-.054,.054))),
'shortdiagtrellis':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.217,0),.011),P(1,'accent','wood',(.115,.027,0),(.115,.217,0),.011),*tuple(P(2,'light','wood',(-.115,y,0),(.115,y+.035,0),.007)for y in(.059,.122,.177))),
'doublevloafover':(S(0,'raw','wood',0,.058,0,.124,.058,.081),C(1,'accent','wood',((-.088,.094,-.033),(-.044,.115,0),(-.088,.094,.033)),.005),C(2,'light','wood',((.04,.115,-.033),(.084,.094,0),(.04,.115,.033)),.005)),
'twinfruitcream':(T(0,'raw','wood',((0,.081),(.02,.117),(.061,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.098,.008),*tuple(S(2,'light','cloth',x,.09,0,.026,.021,.023)for x in(-.064,.064)),S(2,'detail','cloth',0,.097,0,.027,.028,.027)),
'cupflatcakes':(B(0,'dark','wood',0,0,0,.294,.033,.216,.005),rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.036),(.018,.049),(.061,.054),(.061,.041),(.02,.029))),)),*tuple(rel(2,'light','wood',.073,.033,z,(T(0,'light','wood',((0,.034),(.016,.043),(.022,.039))),))for z in(-.052,.052))),
'crossrivetcase':(B(0,'raw','cloth',0,0,0,.252,.083,.161,.012),P(1,'accent','cloth',(-.106,.091,-.063),(.106,.091,.063),.008),P(2,'light','cloth',(-.106,.096,.063),(.106,.096,-.063),.008),S(2,'detail','metal',0,.112,0,.013,.008,.013)),
'twinclaspwallet':(B(0,'raw','cloth',0,0,0,.266,.092,.17,.013),rel(1,'accent','metal',-.061,.092,0,(R(0,'accent','metal',0,.024,.015,.008),)),rel(2,'light','metal',.061,.092,0,(R(0,'light','metal',0,.024,.015,.008),))),
'finnedfishfigure':(S(0,'raw','wood',-.012,.062,0,.1,.062,.047),P(1,'accent','wood',(.076,.063,0),(.119,.101,0),.011),P(1,'accent','wood',(.119,.101,.003),(.139,.063,.003),.011),P(1,'accent','wood',(.139,.063,0),(.119,.026,0),.011),*tuple(S(2,'light','wood',-.016,.06,z,.036,.012,.029)for z in(-.042,.042))),
'doubleovalpendant':(B(0,'raw','metal',0,0,0,.224,.022,.148,.005),C(1,'accent','metal',tuple((-.041+.038*cos(i*pi/8),.031,.057*sin(i*pi/8))for i in range(16)),.006),C(2,'light','metal',tuple((.041+.038*cos(i*pi/8),.032,.057*sin(i*pi/8))for i in range(16)),.006)),
'slantpostportico':(B(0,'dark','wood',0,0,0,.281,.027,.185),*tuple(P(1,'accent','wood',(x,.027,z),(x*.78,.201,z*.78),.012)for x in(-.116,.116)for z in(-.065,.065)),B(2,'light','wood',0,.201,0,.263,.019,.167)),
'yarnwinderbox':(B(0,'dark','wood',0,0,0,.281,.032,.176),S(1,'accent','cloth',-.071,.077,0,.045,.045,.043),P(2,'light','wood',(.039,.042,-.065),(.039,.042,.065),.01),P(2,'light','wood',(.039,.042,0),(.102,.042,0),.009)),
'alternatinglinenslats':(B(0,'dark','wood',0,0,0,.277,.028,.173),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),P(2,'light','wood',(-.115,.092,0),(.115,.124,0),.009),P(2,'detail','wood',(-.115,.219,0),(.115,.185,0),.009)),
'cupcitrustray':(B(0,'dark','wood',0,0,0,.294,.033,.212,.006),rel(1,'accent','ceramic',-.073,.033,0,(T(0,'accent','ceramic',((0,.039),(.019,.054),(.059,.061),(.059,.048),(.02,.033))),)),S(2,'light','wood',.069,.069,0,.053,.036,.036),*tuple(S(2,'detail','wood',x,.07,0,.013,.012,.012)for x in(.019,.119))),
'dualrampsminiature':(B(0,'dark','wood',0,0,0,.287,.031,.183),*tuple(C(1,'accent','wood',((-.125,.031,z),(-.066,.096,z),(0,.119,z),(.066,.096,z),(.125,.031,z)),.011)for z in(-.065,.065)),*tuple(P(2,'light','wood',(x,y,-.066),(x,y,.066),.008)for x,y in((-.09,.073),(-.03,.115),(.03,.115),(.09,.073)))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à pied central', 'pedestalminiaturetable', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à tiroirs et bouton de façade', 'singlebuttoncase', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites boules à collerette', 'collarfinial', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports d’anneaux à double tige inclinée', 'leaningtwinringstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en éventail double', 'doublefanplaque', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à deux branches obliques', 'diagonalcandlearm', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux collerettes étroites', 'twonarrowcollarjar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse circulaire décentrée', 'offsethandlecup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à pied large et bande intérieure', 'widefootdish', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à coutures en deux arcs', 'archedseambag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de petits métiers à tisser à trois bandes', 'threebandloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de fuseaux à deux embouts évasés', 'twoflarethreadspool', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à double dos et onglet central', 'doublebackbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde croisée et cachet double', 'crosscorddoubleseal', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de supports pour livres à cadre en H', 'hbookrack', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à deux rangées de pousses', 'tworowseedbed', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à deux branches en Y', 'forkedleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures courtes en diagonale', 'shortdiagtrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux traits en V', 'doublevloafover', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de gâteaux à deux fruits et crème centrale', 'twinfruitcream', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux à coupe et deux petites galettes', 'cupflatcakes', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride croisée et rivet', 'crossrivetcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double boucle de fermeture', 'twinclaspwallet', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits poissons à nageoires latérales', 'finnedfishfigure', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de pendentifs à double ovale', 'doubleovalpendant', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à piliers inclinés', 'slantpostportico', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit enrouleur', 'yarnwinderbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à barres obliques alternées', 'alternatinglinenslats', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation à coupe et citron sculpté', 'cupcitrustray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles à deux rampes courbes', 'dualrampsminiature', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v61:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
