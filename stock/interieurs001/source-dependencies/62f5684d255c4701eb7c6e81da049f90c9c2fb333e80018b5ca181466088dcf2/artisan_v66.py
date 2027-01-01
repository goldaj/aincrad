"""Catalogue 66: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'tripodstool66':(B(0,'dark','wood',0,0,0,.26,.025,.19),*tuple(P(1,'raw','wood',(x,.025,z),(0,.155,0),.014)for x,z in((-.091,-.064),(.091,-.064),(0,.073))),rel(2,'light','wood',0,.155,0,(T(0,'light','wood',((0,.109),(.028,.116))),))),
'chevroncase66':(B(0,'dark','wood',0,0,0,.267,.083,.176,.004),B(1,'raw','wood',0,.083,0,.283,.021,.186,.004),P(2,'accent','wood',(-.103,.108,-.065),(0,.108,.055),.007),P(2,'accent','wood',(0,.108,.055),(.103,.108,-.065),.007)),
'collargroovedgrip66':(T(0,'raw','wood',((0,.055),(.019,.079),(.04,.04),(.078,.06),(.126,.055),(.167,.041),(.189,.07))),R(1,'accent','wood',.039,.061,.041,.013),R(2,'light','wood',.112,.062,.054,.008)),
'hangingcupstand66':(T(0,'raw','metal',((0,.077),(.016,.099),(.036,.024),(.198,.024))),C(1,'accent','metal',((0,.194,0),(.07,.232,0),(.109,.201,0)),.009),rel(2,'light','metal',.105,.156,0,(R(0,'light','metal',0,.043,.033,.014),)),P(2,'detail','metal',(.105,.171,0),(.105,.201,0),.005)),
'raybranchplate66':(B(0,'raw','metal',0,0,0,.263,.023,.184,.004),S(1,'accent','metal',0,.037,0,.031,.015,.031),*tuple(P(2,'light','metal',(.035*cos(i),.03,.026*sin(i)),(.111*cos(i),.03,.075*sin(i)),.006)for i in(0,1.2566,2.5133,3.7699,5.0265))),
'stepcandlestick66':(B(0,'dark','metal',0,0,0,.278,.026,.148),*tuple(P(1,'accent','metal',(x,.026,0),(x,h,0),.014)for x,h in((-.085,.087),(0,.13),(.085,.176))),*tuple(rel(2,'light','metal',x,h,0,(R(0,'light','metal',0,.036,.025,.013),))for x,h in((-.085,.087),(0,.13),(.085,.176)))),
'inwardlipjar66':(T(0,'raw','ceramic',((0,.083),(.017,.09),(.038,.063),(.077,.116),(.131,.103),(.174,.068),(.187,.059),(.187,.045),(.164,.054),(.04,.049))),R(1,'accent','glaze',.076,.119,.108,.009),R(2,'light','glaze',.128,.106,.096,.008)),
'twinhandlecup66':(T(0,'raw','ceramic',((0,.042),(.019,.059),(.092,.086),(.122,.084),(.122,.071),(.084,.071),(.021,.046))),C(1,'accent','ceramic',((.08,.111,0),(.127,.14,0),(.14,.071,0),(.077,.055,0)),.01),C(2,'light','ceramic',((-.08,.111,0),(-.127,.14,0),(-.14,.071,0),(-.077,.055,0)),.01)),
'beadplate66':(T(0,'raw','ceramic',((0,.063),(.02,.07),(.045,.044),(.07,.116),(.09,.137),(.09,.126),(.07,.11),(.056,.05))),R(1,'accent','glaze',.082,.139,.127,.006),*tuple(S(2,'light','glaze',.12*cos(i),.1,.12*sin(i),.012,.011,.012)for i in(0,2.0944,4.1888))),
'roundpatchpurse66':(B(0,'raw','cloth',0,0,0,.25,.082,.164,.014),C(1,'accent','cloth',((-.096,.083,-.044),(-.044,.112,.02),(.032,.105,-.023),(.1,.088,.035)),.006),S(2,'light','cloth',.037,.091,.043,.039,.007,.034)),
'parallelweaveframe66':(B(0,'dark','wood',0,0,0,.279,.027,.175),P(0,'raw','wood',(-.114,.027,0),(-.114,.206,0),.012),P(1,'accent','wood',(.114,.027,0),(.114,.206,0),.012),*tuple(P(2,'light','cloth',(-.114,y,0),(.114,y+.022,0),.014)for y in(.077,.157))),
'diagonalspool66':(T(0,'raw','wood',((0,.065),(.019,.081),(.035,.035),(.149,.035),(.165,.079),(.183,.079))),R(1,'accent','cloth',.045,.064,.035,.092),P(2,'light','cloth',(-.056,.059,.03),(.056,.126,.03),.005)),
'twinwindowledger66':(B(0,'raw','cloth',0,0,0,.26,.046,.179,.005),B(1,'dark','wood',0,.046,0,.26,.012,.18,.004),*tuple(B(2,'accent','cloth',x,.058,0,.073,.006,.087,.002)for x in(-.057,.057))),
'crosscordovalseal66':(B(0,'raw','cloth',0,0,0,.267,.032,.18,.004),P(1,'accent','cloth',(-.105,.037,-.077),(.105,.037,.077),.005),P(2,'light','cloth',(-.105,.039,.077),(.105,.039,-.077),.005),S(2,'detail','glaze',0,.044,0,.029,.01,.021)),
'steppedcardrack66':(B(0,'dark','wood',0,0,0,.269,.032,.17),B(1,'accent','wood',0,.032,.031,.23,.073,.1),B(2,'light','cloth',0,.105,.055,.207,.024,.056,.003)),
'threebayplanter66':(B(0,'dark','wood',0,0,0,.289,.03,.184),*tuple(P(1,'accent','wood',(x,.041,-.077),(x,.041,.077),.008)for x in(-.047,.047)),P(2,'light','wood',(-.139,.048,-.077),(.139,.048,-.077),.008),P(2,'detail','wood',(-.139,.048,.077),(.139,.048,.077),.008)),
'archstemflower66':(T(0,'raw','ceramic',((0,.059),(.025,.088),(.091,.11),(.1,.1),(.1,.085),(.023,.055))),C(1,'accent','wood',((0,.09,0),(-.015,.15,0),(.048,.205,0)),.008),*tuple(S(2,'light','cloth',x,y,0,.028,.02,.027)for x,y in((-.039,.159),(.048,.213)))),
'curvedtieredtrellis66':(B(0,'dark','wood',0,0,0,.278,.026,.175),P(0,'raw','wood',(-.115,.026,0),(-.115,.214,0),.012),P(1,'accent','wood',(.115,.026,0),(.115,.214,0),.012),*tuple(C(2,'light','wood',((-.115,y,0),(0,y+.031,0),(.115,y,0)),.006)for y in(.069,.127,.18))),
'threegrainloaf66':(S(0,'raw','wood',0,.054,0,.126,.054,.083),C(1,'accent','wood',((-.091,.093,0),(0,.115,0),(.091,.093,0)),.005),*tuple(S(2,'light','wood',x,.109,0,.012,.008,.007)for x in(-.045,0,.045))),
'twinfruitcake66':(T(0,'raw','wood',((0,.079),(.015,.112),(.061,.125),(.07,.112))),R(1,'accent','cloth',.07,.116,.095,.011),*tuple(S(2,'light','wood',x,.087,0,.027,.019,.027)for x in(-.041,.041))),
'nutbreadtray66':(B(0,'dark','wood',0,0,0,.291,.031,.204,.004),S(1,'accent','wood',-.043,.069,0,.082,.038,.055),*tuple(S(2,'light','wood',.078,.05,z,.02,.019,.023)for z in(-.046,.046))),
'squareclasp62':(B(0,'raw','cloth',0,0,0,.251,.081,.163,.012),P(1,'accent','cloth',(-.104,.088,0),(.104,.088,0),.008),B(2,'light','metal',.034,.095,0,.039,.009,.038,.004)),
'tripletpurse66':(B(0,'raw','cloth',0,0,0,.263,.091,.168,.013),C(1,'accent','cloth',((-.103,.099,0),(0,.124,.047),(.103,.099,0)),.007),*tuple(S(2,'light','metal',x,.115,.033,.013,.01,.013)for x in(-.044,0,.044))),
'sittingrabbit66':(S(0,'raw','wood',0,.051,0,.059,.051,.056),S(1,'accent','wood',-.018,.116,0,.041,.043,.038),*tuple(S(2,'light','wood',-.02,.189,z,.017,.041,.013)for z in(-.021,.021))),
'trianglebeadpin66':(B(0,'raw','metal',0,0,0,.222,.024,.15,.005),S(1,'accent','metal',0,.036,-.042,.025,.016,.026),*tuple(S(2,'light','glaze',x,.037,.033,.024,.019,.024)for x in(-.055,.055))),
'leanportico66':(B(0,'dark','wood',0,0,0,.278,.026,.178),*tuple(P(1,'accent','wood',(x,.026,z),(x,h,z),.013)for x,h in((-.113,.183),(.113,.143))for z in(-.062,.062)),*tuple(P(2,'light','wood',(-.128,.183,z),(.128,.143,z),.014)for z in(-.062,.062))),
'yarnneedlebox66':(B(0,'dark','wood',0,0,0,.282,.031,.173),S(1,'accent','cloth',-.064,.075,0,.045,.044,.043),P(2,'light','wood',(.061,.037,-.065),(.061,.037,.065),.006),S(2,'detail','wood',.061,.039,.065,.01,.01,.01)),
'slantlinenstand66':(B(0,'dark','wood',0,0,0,.274,.026,.18),P(0,'raw','wood',(-.121,.026,0),(-.076,.201,0),.014),P(1,'accent','wood',(.121,.026,0),(.076,.201,0),.014),P(2,'light','wood',(-.076,.201,0),(.076,.201,0),.011)),
'twocuptray66':(B(0,'dark','wood',0,0,0,.292,.034,.197,.005),rel(1,'accent','ceramic',-.071,.034,0,(T(0,'accent','ceramic',((0,.038),(.018,.049),(.061,.054),(.061,.041),(.021,.029))),)),rel(2,'light','ceramic',.073,.034,0,(T(0,'light','ceramic',((0,.033),(.018,.045),(.073,.051),(.073,.039),(.021,.028))),))),
'twinarchfootbridge66':(B(0,'dark','wood',0,0,0,.288,.028,.182),*tuple(C(1,'accent','wood',((-.128,.028,z),(-.064,.115,z),(0,.131,z),(.064,.115,z),(.128,.028,z)),.012)for z in(-.061,.061)),B(2,'light','wood',0,.131,0,.279,.021,.163)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de tabourets à pied en trois branches', 'tripodstool66', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à couvercle nervuré en chevron', 'chevroncase66', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de manches tournés à collerette et grain central', 'collargroovedgrip66', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour coupelles suspendues', 'hangingcupstand66', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à branches rayonnantes', 'raybranchplate66', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois hauteurs en escalier', 'stepcandlestick66', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à lèvre rentrée et pied évasé', 'inwardlipjar66', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à deux anses saillantes', 'twinhandlecup66', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à pied haut et trois grains de bord', 'beadplate66', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon noué et pièce ronde', 'roundpatchpurse66', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes parallèles', 'parallelweaveframe66', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à croisillon et fil diagonal', 'diagonalspool66', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à double fenêtre de couverture', 'twinwindowledger66', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde croisée et cachet ovale', 'crosscordovalseal66', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-cartes à tablette en gradin', 'steppedcardrack66', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en trois bandes', 'threebayplanter66', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à feuilles rondes et tige en arc', 'archstemflower66', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures courbes étagées', 'curvedtieredtrellis66', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à trois grains en surface', 'threegrainloaf66', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à deux fruits et anneau', 'twinfruitcake66', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec pain long et deux noix', 'nutbreadtray66', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir rectangulaire', 'squareclasp62', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à boucle de trois perles', 'tripletpurse66', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits lapins assis', 'sittingrabbit66', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles triangulaires', 'trianglebeadpin66', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits porches à pente latérale', 'leanportico66', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et aiguille à bout rond', 'yarnneedlebox66', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à deux montants inclinés', 'slantlinenstand66', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec deux tasses', 'twocuptray66', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles à deux arches', 'twinarchfootbridge66', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v66:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
