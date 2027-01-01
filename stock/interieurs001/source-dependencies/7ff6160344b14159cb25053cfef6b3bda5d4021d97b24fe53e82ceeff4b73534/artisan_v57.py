"""Catalogue 57: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'slatbackbench':(B(0,'dark','wood',0,0,0,.285,.027,.169),*tuple(P(0,'raw','wood',(x,.027,z),(x,.105,z),.012)for x in(-.111,.111)for z in(-.057,.057)),B(1,'accent','wood',0,.105,0,.281,.021,.162),*tuple(P(2,'light','wood',(x,.126,-.061),(x,.218,-.061),.01)for x in(-.11,0,.11)),P(2,'light','wood',(-.11,.218,-.061),(.11,.218,-.061),.012)),
'tieredlidbox':(B(0,'dark','wood',0,0,0,.27,.078,.167,.005),B(1,'raw','wood',0,.078,0,.281,.016,.175,.003),B(2,'accent','wood',0,.094,0,.237,.018,.137,.004)),
'doublebulbfoot':(T(0,'raw','wood',((0,.07),(.02,.083),(.036,.039),(.074,.069),(.103,.039),(.142,.069),(.17,.043),(.206,.061))),R(1,'accent','wood',.106,.048,.039,.008),R(2,'light','wood',.196,.064,.05,.009)),
'threehookstand':(T(0,'raw','metal',((0,.073),(.023,.096),(.037,.022),(.208,.022))),*tuple(P(1,'accent','metal',(0,.176,0),(.098*cos(i),.176,.098*sin(i)),.008)for i in(0,2.1,4.2)),*tuple(C(2,'light','metal',((.098*cos(i),.176,.098*sin(i)),(.116*cos(i),.144,.116*sin(i)),(.09*cos(i),.129,.09*sin(i))),.006)for i in(0,2.1,4.2))),
'triplelineplaque':(B(0,'raw','metal',0,0,0,.263,.023,.174,.005),P(1,'accent','metal',(-.109,.032,-.046),(.109,.032,-.046),.006),P(2,'light','metal',(-.109,.032,0),(.109,.032,0),.006),P(2,'light','metal',(-.109,.032,.046),(.109,.032,.046),.006)),
'domedlamp':(T(0,'raw','metal',((0,.078),(.021,.097),(.04,.023),(.168,.023))),T(1,'accent','metal',((.168,.069),(.184,.07),(.216,.04),(.229,.016))),S(2,'light','metal',0,.239,0,.017,.01,.017)),
'flarecollarvase':(T(0,'raw','ceramic',((0,.06),(.02,.094),(.081,.121),(.12,.078),(.157,.071),(.174,.089),(.174,.074),(.154,.057),(.032,.053))),R(1,'accent','glaze',.074,.12,.111,.008),R(2,'light','glaze',.166,.089,.073,.008)),
'shapedscup':(T(0,'raw','ceramic',((0,.053),(.018,.074),(.083,.097),(.123,.092),(.123,.076),(.084,.082),(.023,.05))),C(1,'accent','ceramic',((.087,.116,0),(.136,.129,0),(.141,.099,0),(.107,.078,0),(.126,.055,0),(.084,.047,0)),.009),R(2,'light','glaze',.116,.094,.079,.006)),
'tripodfootdish':(T(0,'raw','ceramic',((0,.063),(.019,.074),(.049,.139),(.061,.144),(.061,.129),(.042,.122),(.018,.059))),*tuple(S(1,'accent','ceramic',.061*cos(i),.021,.061*sin(i),.021,.021,.021)for i in(0,2.1,4.2)),R(2,'light','glaze',.055,.146,.13,.006)),
'threecordpouch':(S(0,'raw','cloth',0,.068,0,.107,.068,.071),R(1,'accent','cloth',.112,.064,.053,.012),*tuple(C(2,'light','cloth',((x,.124,0),(x+.019,.151,.02),(x+.035,.124,0)),.006)for x in(-.065,-.018,.029))),
'diagonalbandloom':(B(0,'dark','wood',0,0,0,.274,.028,.169),P(0,'raw','wood',(-.115,.028,0),(-.115,.214,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.214,0),.012),*tuple(P(2,'light','cloth',(-.115,y,0),(.115,y+.035,0),.007)for y in(.052,.13))),
'twinbraidedspool':(T(0,'raw','wood',((0,.061),(.018,.079),(.032,.029),(.166,.029),(.18,.079),(.196,.079))),R(1,'accent','cloth',.04,.061,.03,.044),R(2,'light','cloth',.108,.061,.03,.044)),
'titleplatebook':(B(0,'raw','cloth',0,0,0,.257,.047,.175,.004),B(1,'dark','wood',0,.047,0,.268,.012,.185,.003),B(2,'accent','metal',0,.059,0,.108,.008,.055,.003)),
'triplecordpacket':(B(0,'raw','cloth',0,0,0,.266,.03,.175,.004),*tuple(P(1,'accent','cloth',(x,.037,-.075),(x,.037,.075),.005)for x in(-.087,0)),P(2,'light','cloth',(.087,.037,-.075),(.087,.037,.075),.005)),
'inclinedpageframe':(B(0,'dark','wood',0,0,0,.263,.027,.174),P(1,'accent','wood',(-.099,.027,-.062),(-.099,.167,.053),.012),P(1,'accent','wood',(.099,.027,-.062),(.099,.167,.053),.012),P(2,'light','wood',(-.099,.167,.053),(.099,.167,.053),.011),B(2,'detail','cloth',0,.112,0,.171,.025,.105)),
'crosspotstand':(B(0,'dark','wood',0,0,0,.271,.029,.168),P(1,'accent','wood',(-.11,.029,0),(.11,.149,0),.013),P(1,'accent','wood',(.11,.029,.022),(-.11,.149,.022),.013),T(2,'light','ceramic',((.149,.07),(.17,.096),(.224,.105),(.235,.096),(.235,.081),(.177,.065)))),
'fernthreepot':(T(0,'raw','ceramic',((0,.062),(.019,.089),(.089,.107),(.098,.099),(.098,.084),(.024,.055))),C(1,'accent','wood',((0,.098,0),(-.036,.167,0),(-.094,.202,0)),.007),*tuple(S(2,'light','cloth',x,y,0,.037,.015,.025)for x,y in((-.028,.151),(-.06,.182),(-.089,.204)))),
'archedbracetrellis':(B(0,'dark','wood',0,0,0,.278,.029,.171),P(0,'raw','wood',(-.115,.029,0),(-.115,.211,0),.011),P(1,'accent','wood',(.115,.029,0),(.115,.211,0),.011),P(2,'light','wood',(-.115,.052,0),(.115,.211,0),.008),C(2,'detail','wood',((-.115,.211,0),(0,.232,0),(.115,.211,0)),.009)),
'doubleparallelcutloaf':(S(0,'raw','wood',0,.056,0,.124,.056,.084),C(1,'accent','wood',((-.089,.09,-.031),(0,.116,-.046),(.089,.09,-.031)),.005),C(2,'light','wood',((-.089,.09,.031),(0,.116,.046),(.089,.09,.031)),.005)),
'leafpearltart':(T(0,'raw','wood',((0,.079),(.022,.118),(.06,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.009),*tuple(S(2,'light','cloth',.069*cos(i),.09,.069*sin(i),.016,.019,.016)for i in(0,2.1,4.2)),S(2,'detail','cloth',0,.086,0,.031,.013,.017)),
'fruitbiscuittray':(B(0,'dark','wood',0,0,0,.295,.032,.215,.006),rel(1,'accent','ceramic',-.071,.032,0,(T(0,'accent','ceramic',((0,.041),(.02,.057),(.052,.064),(.052,.05),(.022,.035))),)),S(2,'light','wood',-.071,.094,0,.032,.028,.031),rel(2,'detail','wood',.073,.032,0,(T(0,'detail','wood',((0,.045),(.015,.052),(.02,.051))),))),
'sideclaspcase':(B(0,'raw','cloth',0,0,0,.253,.083,.162,.012),P(1,'accent','cloth',(-.099,.092,.043),(.099,.092,.043),.008),*tuple(S(2,'light','metal',x,.105,.043,.013,.007,.013)for x in(-.091,.091))),
'semicirclepatchpurse':(B(0,'raw','cloth',0,0,0,.266,.092,.169,.012),C(1,'accent','cloth',((-.105,.1,0),(-.065,.118,.045),(0,.125,.061),(.065,.118,.045),(.105,.1,0)),.006),S(2,'light','metal',0,.132,.061,.014,.006,.014)),
'squirrelcurlfigure':(S(0,'raw','wood',0,.058,0,.074,.058,.046),S(1,'accent','wood',-.056,.128,0,.046,.048,.035),C(2,'light','wood',((.059,.063,0),(.112,.107,0),(.116,.17,0),(.074,.19,0),(.054,.153,0)),.016)),
'ovalpointbrooch':(B(0,'raw','metal',0,0,0,.224,.022,.149,.005),C(1,'accent','metal',tuple((.09*cos(i*pi/8),.032,.053*sin(i*pi/8))for i in range(16)),.006),*tuple(S(2,'light','glaze',x,.046,0,.017,.018,.017)for x in(-.051,0,.051))),
'doublegallerymill':(B(0,'dark','wood',0,0,0,.268,.027,.182),*tuple(P(1,'accent','wood',(x,.027,z),(x*.8,.215,z*.8),.012)for x in(-.108,.108)for z in(-.065,.065)),B(2,'light','wood',0,.115,0,.226,.018,.15),B(2,'light','wood',0,.215,0,.22,.018,.148)),
'crochetyarnbox':(B(0,'dark','wood',0,0,0,.28,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),C(2,'light','metal',((.045,.04,-.063),(.045,.04,.055),(.074,.04,.073),(.087,.04,.055)),.005)),
'slanttowelrack':(B(0,'dark','wood',0,0,0,.278,.027,.175),P(0,'raw','wood',(-.116,.027,0),(-.116,.214,0),.012),P(1,'accent','wood',(.116,.027,0),(.116,.214,0),.012),P(2,'light','wood',(-.116,.091,0),(.116,.124,0),.009),P(2,'detail','wood',(-.116,.181,0),(.116,.214,0),.009)),
'bowlfruittray':(B(0,'dark','wood',0,0,0,.293,.033,.212,.006),rel(1,'accent','ceramic',-.073,.033,0,(T(0,'accent','ceramic',((0,.041),(.018,.055),(.053,.065),(.053,.052),(.02,.036))),)),S(2,'light','wood',.068,.068,0,.05,.035,.038)),
'bankbridge':(B(0,'dark','wood',0,0,0,.287,.03,.181),*tuple(B(1,'accent','wood',x,.03,0,.055,.09,.17)for x in(-.107,.107)),B(2,'light','wood',0,.12,0,.286,.018,.167),*tuple(P(2,'detail','wood',(-.116,.143,z),(.116,.143,z),.01)for z in(-.064,.064))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à dossier ajouré', 'slatbackbench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de petits coffrets à couvercle à deux niveaux', 'tieredlidbox', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de pieds de table à deux renflements', 'doublebulbfoot', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour trois porte-clefs', 'threehookstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en trois lignes', 'triplelineplaque', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de suspensions à petite coupole', 'domedlamp', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à bouche évasée et épaule en anneau', 'flarecollarvase', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse en S', 'shapedscup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à trois pieds et bourrelet', 'tripodfootdish', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon en trois boucles', 'threecordpouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes obliques', 'diagonalbandloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à deux bandes tressées', 'twinbraidedspool', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à plaque de titre', 'titleplatebook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à trois bandes de ficelle', 'triplecordpacket', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de présentoirs de pages à cadre incliné', 'inclinedpageframe', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de petits supports pour pots à pied croisé', 'crosspotstand', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fougère à trois nervures', 'fernthreepot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillis à barre diagonale et arc', 'archedbracetrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux incisions parallèles courbes', 'doubleparallelcutloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de tartes à trois perles et feuille centrale', 'leafpearltart', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe de fruits et biscuit', 'fruitbiscuittray', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermeture à deux rivets latéraux', 'sideclaspcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en demi-cercle', 'semicirclepatchpurse', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines d’écureuils à queue recourbée', 'squirrelcurlfigure', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches ovales à trois points', 'ovalpointbrooch', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits moulins à deux galeries', 'doublegallerymill', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et crochet miniature', 'crochetyarnbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de supports de serviettes à traverse double en biais', 'slanttowelrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à bol et petit fruit rond', 'bowlfruittray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles à deux supports de rive', 'bankbridge', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v57:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
