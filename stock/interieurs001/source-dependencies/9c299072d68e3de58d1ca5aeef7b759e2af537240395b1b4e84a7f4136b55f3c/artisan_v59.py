"""Catalogue 59: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'armbench':(B(0,'dark','wood',0,0,0,.285,.027,.169),*tuple(P(0,'raw','wood',(x,.027,z),(x,.105,z),.012)for x in(-.112,.112)for z in(-.056,.056)),B(1,'accent','wood',0,.105,0,.267,.023,.163),*tuple(P(2,'light','wood',(x,.128,-.056),(x,.178,-.056),.011)for x in(-.112,.112)),*tuple(P(2,'light','wood',(x,.178,-.056),(x,.178,.065),.011)for x in(-.112,.112))),
'tripletopbandcoffer':(B(0,'dark','wood',0,0,0,.271,.075,.166,.005),B(1,'raw','wood',0,.075,0,.282,.018,.175,.003),*tuple(B(2,'accent','wood',x,.093,0,.016,.005,.143,.001)for x in(-.081,0,.081))),
'ridgefootcup':(T(0,'raw','wood',((0,.065),(.019,.084),(.035,.043),(.074,.042),(.102,.079),(.125,.102),(.139,.102),(.139,.084),(.117,.067),(.078,.035))),R(1,'accent','wood',.035,.051,.041,.009),R(2,'light','wood',.129,.104,.085,.007)),
'bowedringholder':(T(0,'raw','metal',((0,.074),(.02,.096),(.037,.022))),C(1,'accent','metal',((0,.037,0),(.032,.096,0),(0,.17,0)),.011),C(2,'light','metal',tuple((.057*cos(i*pi/8),.17+.057*sin(i*pi/8),0)for i in range(16)),.007)),
'doublechevronplaque':(B(0,'raw','metal',0,0,0,.267,.024,.174,.005),C(1,'accent','metal',((-.106,.034,-.054),(0,.034,-.003),(.106,.034,-.054)),.006),C(2,'light','metal',((-.106,.034,.014),(0,.034,.066),(.106,.034,.014)),.006)),
'ringbasecandlestand':(T(0,'raw','metal',((0,.074),(.02,.093),(.04,.023),(.154,.023))),R(1,'accent','metal',.052,.049,.022,.012),R(2,'light','metal',.154,.06,.044,.012)),
'steppedshouldernarrowjar':(T(0,'raw','ceramic',((0,.064),(.02,.096),(.067,.119),(.095,.119),(.109,.098),(.126,.098),(.145,.055),(.165,.058),(.165,.043),(.141,.039),(.028,.057))),R(1,'accent','glaze',.096,.119,.109,.006),R(2,'light','glaze',.128,.099,.089,.006)),
'trianglehandlevase':(T(0,'raw','ceramic',((0,.056),(.024,.094),(.092,.114),(.141,.064),(.16,.063),(.16,.048),(.136,.04),(.026,.05))),C(1,'accent','ceramic',((-.071,.131,0),(-.145,.109,0),(-.105,.056,0)),.01),C(2,'light','ceramic',((.071,.131,0),(.145,.109,0),(.105,.056,0)),.01)),
'hexdoublelipbowl':(T(0,'raw','ceramic',((0,.073),(.02,.102),(.058,.136),(.078,.141),(.078,.128),(.05,.117),(.022,.067)),12),R(1,'accent','glaze',.057,.138,.125,.006,12),R(2,'light','glaze',.073,.143,.129,.006,12)),
'uclipbag':(B(0,'raw','cloth',0,0,0,.25,.089,.162,.013),C(1,'accent','cloth',((-.108,.097,-.039),(-.046,.134,-.039),(.046,.134,-.039),(.108,.097,-.039)),.007),C(2,'light','cloth',((-.108,.097,.039),(-.046,.134,.039),(.046,.134,.039),(.108,.097,.039)),.007)),
'asymetricloom':(B(0,'dark','wood',0,0,0,.278,.029,.168),P(0,'raw','wood',(-.114,.029,0),(-.114,.216,0),.012),P(1,'accent','wood',(.114,.029,0),(.114,.216,0),.012),B(2,'light','cloth',-.064,.051,0,.069,.136,.021,.003),B(2,'detail','cloth',.048,.086,0,.073,.105,.021,.003)),
'spindlecrossribbon':(T(0,'raw','wood',((0,.068),(.02,.082),(.036,.035),(.154,.035),(.174,.078),(.189,.078))),C(1,'accent','cloth',((-.056,.057,0),(0,.095,-.056),(.056,.133,0)),.009),C(2,'light','cloth',((.056,.057,.003),(0,.095,.056),(-.056,.133,.003)),.009)),
'claspbookmarkbook':(B(0,'raw','cloth',0,0,0,.254,.049,.177,.004),B(1,'dark','wood',0,.049,0,.265,.012,.185,.003),B(2,'accent','metal',.09,.061,0,.06,.009,.023,.002),*tuple(B(2,'light','cloth',x,.036,.105,.019,.008,.035,.002)for x in(-.05,.05))),
'triplesealpack':(B(0,'raw','cloth',0,0,0,.269,.03,.175,.004),P(1,'accent','cloth',(-.109,.037,0),(.109,.037,0),.006),*tuple(S(2,'light','glaze',x,.047,0,.018,.011,.018)for x in(-.066,0,.066))),
'splayednotestand':(B(0,'dark','wood',0,0,0,.264,.029,.173),P(1,'accent','wood',(-.11,.029,0),(-.067,.169,0),.012),P(1,'accent','wood',(.11,.029,0),(.067,.169,0),.012),B(2,'light','cloth',0,.169,0,.225,.02,.133,.004)),
'doublecellseedtray':(B(0,'dark','wood',0,0,0,.286,.034,.183),B(1,'accent','wood',0,.034,0,.28,.05,.016),*tuple(S(2,'light','cloth',x,.059,z,.027,.025,.024)for x in(-.081,.081)for z in(-.045,.045))),
'curlflowerpot':(T(0,'raw','ceramic',((0,.062),(.018,.087),(.084,.106),(.101,.099),(.101,.085),(.022,.055))),C(1,'accent','wood',((0,.101,0),(.056,.144,0),(.067,.2,0),(.023,.229,0),(-.021,.215,0)),.007),S(2,'light','cloth',-.021,.224,0,.031,.022,.031)),
'doubleulattice':(B(0,'dark','wood',0,0,0,.276,.028,.169),P(0,'raw','wood',(-.114,.028,0),(-.114,.215,0),.011),P(1,'accent','wood',(.114,.028,0),(.114,.215,0),.011),*tuple(C(2,'light','wood',((-.114,y,0),(-.065,y-.024,0),(.065,y-.024,0),(.114,y,0)),.007)for y in(.111,.207))),
'doublelooploaf':(S(0,'raw','wood',0,.057,0,.126,.057,.081),C(1,'accent','wood',((-.09,.093,0),(-.058,.113,.034),(-.026,.117,0),(-.058,.114,-.034)),.005),C(2,'light','wood',((.026,.117,0),(.058,.114,-.034),(.09,.093,0),(.058,.113,.034)),.005)),
'nutdotcookie':(T(0,'raw','wood',((0,.073),(.02,.11),(.039,.118),(.044,.114))),R(1,'accent','cloth',.044,.115,.1,.005),*tuple(S(2,'light','wood',x,.055,z,.014,.011,.014)for x,z in((-.063,-.03),(0,0),(.063,.03)))),
'cupdoublecheese':(B(0,'dark','wood',0,0,0,.293,.032,.214,.005),rel(1,'accent','ceramic',-.069,.032,0,(T(0,'accent','ceramic',((0,.037),(.019,.051),(.059,.056),(.059,.044),(.021,.031))),)),*tuple(B(2,'light','wood',.072,.032,z,.086,.036,.047,.005)for z in(-.051,.051))),
'rectangleclaspwallet':(B(0,'raw','cloth',0,0,0,.252,.083,.162,.011),P(1,'accent','cloth',(-.106,.092,0),(.106,.092,0),.008),B(2,'light','metal',0,.1,0,.061,.009,.037,.003)),
'dualdiagonalwallet':(B(0,'raw','cloth',0,0,0,.266,.093,.167,.012),P(1,'accent','cloth',(-.11,.101,-.06),(.065,.101,.06),.005),P(2,'light','cloth',(-.065,.101,-.06),(.11,.101,.06),.005)),
'littleduckornament':(S(0,'raw','wood',0,.054,0,.103,.054,.064),S(1,'accent','wood',-.068,.125,0,.047,.048,.043),S(2,'light','wood',-.117,.118,0,.039,.014,.026)),
'triplediamondpendant':(B(0,'raw','metal',0,0,0,.221,.023,.148,.005),*tuple(P(1,'accent','metal',(x-.026,.031,0),(x,.031,.026),.005)for x in(-.059,0,.059)),*tuple(P(2,'light','metal',(x,.033,.026),(x+.026,.033,0),.005)for x in(-.059,0,.059)),S(2,'detail','glaze',0,.048,0,.022,.017,.022)),
'pavilioncrossbeam':(B(0,'dark','wood',0,0,0,.278,.028,.185),*tuple(P(1,'accent','wood',(x,.028,z),(x,.19,z),.012)for x in(-.112,.112)for z in(-.064,.064)),*tuple(P(2,'light','wood',(-.13,.19,z),(.13,.19,z),.01)for z in(-.064,.064)),P(2,'detail','wood',(0,.203,-.079),(0,.203,.079),.009)),
'twodividersewingbox':(B(0,'dark','wood',0,0,0,.282,.03,.178),*tuple(B(1,'accent','wood',x,.03,0,.016,.062,.157)for x in(-.052,.052)),*tuple(S(2,'light','cloth',x,.064,0,.034,.034,.034)for x in(-.093,.093))),
'threelinenslats':(B(0,'dark','wood',0,0,0,.276,.027,.169),P(0,'raw','wood',(-.114,.027,0),(-.114,.219,0),.012),P(1,'accent','wood',(.114,.027,0),(.114,.219,0),.012),*tuple(P(2,'light','wood',(-.114,y,0),(.114,y,0),.01)for y in(.076,.143,.219))),
'mealcutloaftray':(B(0,'dark','wood',0,0,0,.294,.033,.212,.006),rel(1,'accent','ceramic',-.075,.033,0,(T(0,'accent','ceramic',((0,.036),(.019,.049),(.069,.051),(.069,.041),(.02,.028))),)),S(2,'light','wood',.069,.068,0,.051,.035,.043),*tuple(C(2,'detail','wood',((.052,.099,z),(.069,.104,z),(.086,.099,z)),.004)for z in(-.016,.016))),
'twopilejetty':(B(0,'dark','wood',0,0,0,.287,.031,.182),P(1,'accent','wood',(-.113,.031,0),(-.113,.127,0),.02),P(1,'accent','wood',(.113,.031,0),(.113,.127,0),.02),B(2,'light','wood',0,.127,0,.284,.02,.168),P(2,'detail','wood',(-.118,.158,-.061),(.118,.158,-.061),.009)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux accoudoirs', 'armbench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à trois bandes incrustées', 'tripletopbandcoffer', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites coupes à collerette striée', 'ridgefootcup', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour anneau à tige courbe', 'bowedringholder', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en deux chevrons', 'doublechevronplaque', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de bougeoirs à base annulaire et bouton', 'ringbasecandlestand', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à épaule à gradins et goulot étroit', 'steppedshouldernarrowjar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de vases à deux anses en triangle', 'trianglehandlevase', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de bols hexagonaux à double lèvre', 'hexdoublelipbowl', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à deux cordons en U', 'uclipbag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes asymétriques', 'asymetricloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de fuseaux à deux rubans en biais', 'spindlecrossribbon', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à fermoir et deux signets', 'claspbookmarkbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à triple cachet', 'triplesealpack', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de présentoirs à carnet à deux pieds évasés', 'splayednotestand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à deux rangs de semis', 'doublecellseedtray', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleurs à tige spiralée', 'curlflowerpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillis à nervures en deux U', 'doubleulattice', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux petites boucles de pâte', 'doublelooploaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits biscuits à points de noix', 'nutdotcookie', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe à deux portions de fromage', 'cupdoublecheese', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride rectangulaire', 'rectangleclaspwallet', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double ligne de couture diagonale', 'dualdiagonalwallet', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits canards', 'littleduckornament', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de pendentifs à trois losanges', 'triplediamondpendant', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de pavillons à poutre double', 'pavilioncrossbeam', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine à deux séparations', 'twodividersewingbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à trois petites barres', 'threelinenslats', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux avec coupe et pain à deux sillons', 'mealcutloaftray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et rampe', 'twopilejetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v59:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
