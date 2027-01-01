"""Catalogue 56: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'twostepminiature':(B(0,'dark','wood',0,0,0,.276,.028,.181),*tuple(P(0,'raw','wood',(x,.028,-.066),(x,.213,.066),.012)for x in(-.108,.108)),B(1,'accent','wood',0,.096,-.015,.247,.023,.084),B(2,'light','wood',0,.192,.053,.247,.023,.078)),
'twinpullbox':(B(0,'dark','wood',0,0,0,.274,.087,.169,.005),B(1,'accent','wood',0,.087,0,.285,.017,.177,.003),*tuple(S(2,'light','wood',x,.056,.095,.027,.014,.014)for x in(-.076,.076))),
'conicfootcup':(T(0,'raw','wood',((0,.079),(.019,.071),(.066,.031),(.101,.047),(.14,.099),(.149,.1),(.149,.087),(.129,.066),(.104,.04))),R(1,'accent','wood',.066,.045,.03,.008),R(2,'light','wood',.143,.101,.088,.006)),
'doubleuprightringholder':(T(0,'raw','metal',((0,.079),(.023,.105),(.041,.032))),P(1,'accent','metal',(0,.041,0),(0,.207,0),.012),C(2,'light','metal',tuple((.072*cos(i*pi/8),.141+.065*sin(i*pi/8),0)for i in range(16)),.008)),
'fanreliefplate':(B(0,'raw','metal',0,0,0,.258,.025,.173,.005),*tuple(P(1,'accent','metal',(0,.033,-.056),(x,.033,.052),.005)for x in(-.104,-.055,0,.055,.104)),C(2,'light','metal',((-.104,.033,.052),(0,.034,.078),(.104,.033,.052)),.007)),
'perforatedlampcup':(T(0,'raw','metal',((0,.072),(.021,.097),(.04,.023),(.132,.023))),R(1,'accent','metal',.132,.074,.059,.012),S(2,'light','metal',0,.15,0,.02,.018,.02)),
'ovalshouldervase':(T(0,'raw','ceramic',((0,.059),(.022,.095),(.092,.122),(.13,.105),(.157,.058),(.17,.067),(.17,.053),(.151,.04),(.028,.052))),R(1,'accent','glaze',.09,.123,.114,.006),R(2,'light','glaze',.13,.106,.096,.006)),
'halfheartcup':(T(0,'raw','ceramic',((0,.055),(.018,.075),(.091,.096),(.126,.089),(.126,.074),(.095,.083),(.021,.05))),C(1,'accent','ceramic',((.082,.115,0),(.137,.141,0),(.148,.097,0),(.092,.05,0)),.01),R(2,'light','glaze',.12,.092,.077,.006)),
'doublecollarterrine':(T(0,'raw','ceramic',((0,.078),(.018,.109),(.059,.129),(.081,.121),(.087,.131),(.092,.128),(.092,.115),(.066,.114),(.022,.071))),R(1,'accent','glaze',.059,.13,.117,.006),R(2,'light','glaze',.084,.132,.117,.007)),
'twistedhandlebag':(B(0,'raw','cloth',0,0,0,.251,.091,.169,.015),C(1,'accent','cloth',((-.102,.092,0),(-.052,.15,.018),(.052,.15,-.018),(.102,.092,0)),.01),C(2,'light','cloth',((-.102,.092,.012),(-.052,.15,-.012),(.052,.15,.012),(.102,.092,.012)),.006)),
'doublefanloom':(B(0,'dark','wood',0,0,0,.272,.027,.172),P(0,'raw','wood',(-.113,.027,0),(-.113,.218,0),.012),P(1,'accent','wood',(.113,.027,0),(.113,.218,0),.012),*tuple(P(2,'light','cloth',(-.113,.11,0),(.113,y,0),.005)for y in(.058,.11,.162,.213))),
'rolledribbonknot':(B(0,'raw','wood',0,0,0,.261,.027,.16),P(0,'accent','cloth',(-.083,.084,0),(.083,.084,0),.057),C(1,'light','cloth',((.056,.141,0),(.09,.157,.046),(.114,.112,.046)),.007),S(2,'detail','cloth',.112,.109,.046,.017,.018,.017)),
'cornerclaspbook':(B(0,'raw','cloth',0,0,0,.253,.046,.177,.004),B(1,'dark','wood',0,.046,0,.265,.012,.188,.003),B(2,'accent','metal',.099,.058,.068,.041,.009,.035,.002),S(2,'light','metal',.099,.075,.068,.012,.008,.012)),
'sidelacedletter':(B(0,'raw','cloth',0,0,0,.265,.028,.175,.004),P(1,'accent','cloth',(-.1,.035,-.069),(-.1,.035,.069),.006),S(2,'light','glaze',-.1,.043,.025,.024,.009,.024)),
'tripodbookstand':(B(0,'dark','wood',0,0,0,.266,.027,.171),*tuple(P(1,'accent','wood',(.097*cos(i),.027,.068*sin(i)),(.041*cos(i),.147,.031*sin(i)),.011)for i in(0,2.1,4.2)),B(2,'light','wood',0,.147,0,.222,.019,.14)),
'tripleleafplanter':(B(0,'dark','wood',0,0,0,.284,.038,.171),B(1,'accent','wood',0,.038,-.071,.283,.071,.02),*tuple(S(2,'light','cloth',x,.076,0,.033,.038,.033)for x in(-.089,0,.089))),
'doublecurvestempot':(T(0,'raw','ceramic',((0,.064),(.018,.088),(.091,.107),(.103,.098),(.103,.084),(.024,.056))),C(1,'accent','wood',((0,.103,0),(-.058,.159,0),(-.031,.22,0)),.007),C(2,'light','wood',((0,.103,0),(.053,.151,0),(.06,.206,0)),.007),S(2,'detail','cloth',.06,.22,0,.033,.021,.033)),
'curvedtoptrellis':(B(0,'dark','wood',0,0,0,.276,.026,.172),P(0,'raw','wood',(-.114,.026,0),(-.114,.202,0),.011),P(1,'accent','wood',(.114,.026,0),(.114,.202,0),.011),C(2,'light','wood',((-.114,.202,0),(-.057,.23,0),(0,.21,0),(.057,.23,0),(.114,.202,0)),.009)),
'triplecutloaf':(S(0,'raw','wood',0,.058,0,.128,.058,.081),C(1,'accent','wood',((-.063,.104,-.032),(-.042,.112,0),(-.063,.104,.032)),.005),*tuple(C(2,'light','wood',((x,.104,-.032),(x+.014,.119,0),(x,.104,.032)),.005)for x in(0,.061))),
'tripleknottart':(T(0,'raw','wood',((0,.083),(.02,.118),(.058,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.009),*tuple(C(2,'light','wood',((.054*cos(i),.083,.054*sin(i)),(.077*cos(i),.104,.077*sin(i)),(.086*cos(i),.082,.086*sin(i))),.009)for i in(0,2.094,4.189))),
'sliceandcuptray':(B(0,'dark','wood',0,0,0,.291,.031,.214,.006),rel(1,'accent','ceramic',-.069,.031,0,(T(0,'accent','ceramic',((0,.034),(.018,.05),(.06,.054),(.06,.041),(.02,.029))),)),B(2,'light','wood',.075,.031,0,.091,.045,.106,.006),B(2,'detail','cloth',.075,.076,0,.083,.01,.098,.003)),
'wavystrapcase':(B(0,'raw','cloth',0,0,0,.249,.082,.16,.012),C(1,'accent','cloth',((-.106,.09,-.053),(-.032,.114,-.03),(.032,.09,.03),(.106,.114,.053)),.008),S(2,'light','metal',.106,.12,.053,.014,.009,.014)),
'ovalpatchwallet':(B(0,'raw','cloth',0,0,0,.263,.093,.173,.013),S(1,'accent','cloth',0,.093,0,.087,.022,.052),*tuple(S(2,'light','metal',x,.116,0,.013,.008,.013)for x in(-.053,.053))),
'foxhightail':(S(0,'raw','wood',0,.054,0,.094,.054,.047),S(1,'accent','wood',-.084,.099,0,.046,.043,.036),C(2,'light','wood',((.075,.055,0),(.119,.086,0),(.129,.146,0),(.104,.177,0)),.018)),
'triplepetalbrooch':(T(0,'raw','metal',((0,.072),(.018,.101),(.024,.101))),*tuple(S(1,'accent','metal',.055*cos(i),.041,.055*sin(i),.025,.016,.023)for i in(0,2.094,4.189)),S(2,'light','glaze',0,.046,0,.027,.019,.027)),
'roundedkioskminiature':(B(0,'dark','wood',0,0,0,.268,.027,.181),*tuple(P(1,'accent','wood',(x,.027,z),(x,.177,z),.012)for x in(-.104,.104)for z in(-.062,.062)),*tuple(C(2,'light','wood',((x,.177,-.078),(x,.222,0),(x,.177,.078)),.011)for x in(-.104,.104))),
'yarnandspindlebox':(B(0,'dark','wood',0,0,0,.283,.029,.175),S(1,'accent','cloth',-.071,.077,0,.048,.048,.044),P(2,'light','wood',(.041,.04,-.067),(.103,.04,.067),.009)),
'doublebracetowelrack':(B(0,'dark','wood',0,0,0,.274,.027,.17),P(0,'raw','wood',(-.115,.027,0),(-.115,.221,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.221,0),.012),P(2,'light','wood',(-.115,.221,0),(.115,.221,0),.01),P(2,'detail','wood',(-.115,.089,0),(.115,.089,0),.01)),
'saucercuptray':(B(0,'dark','wood',0,0,0,.292,.034,.211,.005),rel(1,'accent','ceramic',-.069,.034,0,(T(0,'accent','ceramic',((0,.051),(.016,.069),(.025,.069),(.025,.058),(.016,.047))),)),rel(2,'light','ceramic',-.069,.05,0,(T(0,'light','ceramic',((0,.034),(.02,.046),(.079,.049),(.079,.037),(.021,.028))),)),S(2,'detail','wood',.076,.065,0,.05,.031,.041)),
'asymroofjetty':(B(0,'dark','wood',0,0,0,.286,.028,.183),*tuple(P(1,'accent','wood',(x,.028,z),(x,.168+.032*(z>0),z),.012)for x in(-.118,.118)for z in(-.061,.061)),*tuple(P(2,'light','wood',(x,.168,-.076),(x,.2,.076),.011)for x in(-.118,0,.118))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits escabeaux à deux marches', 'twostepminiature', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de boîtes à tiroir à deux poignées bombées', 'twinpullbox', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites coupes à pied conique', 'conicfootcup', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports d’anneaux à base évasée', 'doubleuprightringholder', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en éventail', 'fanreliefplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de lampes à coupelle ajourée et petit bouton', 'perforatedlampcup', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de petits vases à épaule ovale et double filet', 'ovalshouldervase', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse en demi-cœur', 'halfheartcup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de terrines à double col et fond arrondi', 'doublecollarterrine', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à poignée torsadée', 'twistedhandlebag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux éventails', 'doublefanloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de rouleaux à ruban et bout noué', 'rolledribbonknot', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à fermoir de coin', 'cornerclaspbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et cachet', 'sidelacedletter', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de chevalets de livres à trois appuis', 'tripodbookstand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à trois plantes basses', 'tripleleafplanter', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleur en tige courbe double', 'doublecurvestempot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits cadres de plantes à barre supérieure ondulée', 'curvedtoptrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à trois entailles courtes', 'triplecutloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de tartes à trois nœuds de pâte', 'tripleknottart', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche de tarte', 'sliceandcuptray', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petites gaines à bride ondulée', 'wavystrapcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert ovalisé', 'ovalpatchwallet', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de renards à queue haute', 'foxhightail', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois pétales et cœur rond', 'triplepetalbrooch', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de kiosques à auvent cylindrique', 'roundedkioskminiature', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et fuseau en travers', 'yarnandspindlebox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de supports à torchons à deux entretoises', 'doublebracetowelrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à soucoupe et tasse haute', 'saucercuptray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à toit asymétrique', 'asymroofjetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v56:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
