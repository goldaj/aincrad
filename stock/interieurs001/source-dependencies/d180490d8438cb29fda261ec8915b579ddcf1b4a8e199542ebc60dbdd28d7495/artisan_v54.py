"""Catalogue 54: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'twinlegbench':(B(0,'dark','wood',0,0,0,.285,.026,.172),*tuple(P(0,'raw','wood',(x,.026,z),(x*.86,.131,z),.014)for x in(-.116,.116)for z in(-.05,.05)),B(1,'accent','wood',0,.131,0,.273,.026,.152),P(2,'light','wood',(-.107,.079,0),(.107,.079,0),.012)),
'facetedcoffer':(B(0,'dark','wood',0,0,0,.268,.084,.173,.005),B(1,'raw','wood',0,.084,0,.279,.017,.181,.003),P(2,'accent','wood',(-.085,.05,.089),(0,.076,.089),.005),P(2,'accent','wood',(0,.076,.091),(.085,.05,.091),.005),P(2,'accent','wood',(.085,.05,.093),(0,.025,.093),.005),P(2,'accent','wood',(0,.025,.089),(-.085,.05,.089),.005)),
'tworingpost':(T(0,'raw','wood',((0,.069),(.024,.084),(.042,.039),(.134,.039),(.163,.073),(.179,.073))),R(1,'accent','wood',.066,.054,.038,.012),R(2,'light','wood',.113,.051,.038,.010)),
'threebellstand':(T(0,'raw','metal',((0,.077),(.023,.096),(.043,.024),(.195,.024))),*tuple(P(1,'accent','metal',(0,.188,0),(.096*cos(i),.188,.096*sin(i)),.008)for i in(0,2.094,4.189)),*tuple(rel(2,'light','metal',.096*cos(i),.125,.096*sin(i),(T(0,'light','metal',((0,.028),(.023,.022),(.041,.009))),))for i in(0,2.094,4.189))),
'rosetteplaque':(T(0,'raw','metal',((0,.076),(.018,.115),(.025,.114))),R(1,'accent','metal',.025,.103,.087,.008),*tuple(S(2,'light','metal',.065*cos(i*pi/3),.038,.065*sin(i*pi/3),.019,.011,.019)for i in range(6))),
'triplecandletray':(B(0,'dark','metal',0,0,0,.277,.024,.143,.005),*tuple(P(1,'raw','metal',(x,.024,0),(x,.091,0),.012)for x in(-.088,0,.088)),*tuple(rel(2,'light','metal',x,.091,0,(R(0,'light','metal',0,.038,.026,.013),))for x in(-.088,0,.088))),
'offsetlipjar':(T(0,'raw','ceramic',((0,.064),(.023,.103),(.083,.121),(.128,.067),(.149,.061),(.149,.046),(.124,.041),(.025,.055))),R(1,'accent','glaze',.126,.074,.061,.008),C(2,'light','glaze',((.041,.146,-.04),(.082,.154,0),(.041,.146,.04)),.007)),
'openloopvase':(T(0,'raw','ceramic',((0,.058),(.024,.095),(.092,.114),(.141,.058),(.163,.06),(.163,.047),(.134,.04),(.028,.052))),C(1,'accent','ceramic',((-.073,.128,0),(-.13,.14,0),(-.158,.095,0),(-.112,.055,0)),.01),R(2,'light','glaze',.157,.062,.047,.006)),
'hexfootbowl':(T(0,'raw','ceramic',((0,.069),(.019,.084),(.061,.139),(.075,.143),(.075,.131),(.057,.118),(.021,.065)),12),R(1,'accent','glaze',.067,.143,.129,.006,12),R(2,'light','glaze',.028,.105,.094,.007,12)),
'threefringepouch':(B(0,'raw','cloth',0,0,0,.247,.09,.157,.013),P(1,'accent','cloth',(-.101,.097,.06),(.101,.097,.06),.008),*tuple(S(2,'light','cloth',x,.075,.09,.016,.018,.015)for x in(-.073,0,.073))),
'fivebranchloom':(B(0,'dark','wood',0,0,0,.278,.031,.168),P(0,'raw','wood',(-.117,.031,0),(-.117,.218,0),.013),P(1,'accent','wood',(.117,.031,0),(.117,.218,0),.013),*tuple(P(2,'light','cloth',(-.11,y,0),(.11,y,0),.005)for y in(.071,.098,.125,.152,.179))),
'labeledyarn':(S(0,'raw','cloth',0,.073,0,.104,.073,.065),C(1,'accent','cloth',((-.075,.11,0),(-.032,.142,.023),(.032,.142,.023),(.075,.11,0)),.008),B(2,'light','cloth',.032,.133,0,.065,.016,.05,.003)),
'tripleboundbook':(B(0,'raw','cloth',0,0,0,.257,.049,.18,.004),B(1,'dark','wood',0,.049,0,.268,.011,.185,.003),*tuple(P(2,'accent','cloth',(-.125,.067,z),(.125,.067,z),.005)for z in(-.059,0,.059))),
'crosssealedletter':(B(0,'raw','cloth',0,0,0,.263,.026,.173,.004),P(1,'accent','cloth',(-.11,.033,-.071),(.11,.033,.071),.005),P(2,'light','cloth',(-.11,.033,.071),(.11,.033,-.071),.005),S(2,'detail','glaze',0,.045,0,.023,.009,.023)),
'roundednoterack':(B(0,'dark','wood',0,0,0,.25,.028,.169),P(1,'accent','wood',(-.09,.028,0),(-.09,.166,0),.013),P(1,'accent','wood',(.09,.028,0),(.09,.166,0),.013),C(2,'light','wood',((-.09,.166,0),(-.05,.211,0),(.05,.211,0),(.09,.166,0)),.01),B(2,'detail','cloth',0,.103,0,.16,.014,.1)),
'twoherbplanter':(B(0,'raw','wood',0,0,0,.284,.031,.178),B(1,'dark','wood',0,.031,-.072,.282,.076,.022),*tuple(S(2,'light','cloth',x,.069,-.01,.04,.038,.033)for x in(-.081,.081))),
'twiststemflower':(T(0,'raw','ceramic',((0,.062),(.022,.09),(.083,.104),(.101,.097),(.101,.084),(.026,.054))),C(1,'accent','wood',((0,.101,0),(.038,.13,.025),(-.038,.167,.025),(0,.213,0)),.008),S(2,'light','cloth',0,.228,0,.036,.027,.036)),
'diamondhalfwaytrellis':(B(0,'dark','wood',0,0,0,.273,.028,.175),P(0,'raw','wood',(-.113,.028,0),(-.113,.227,0),.011),P(0,'raw','wood',(.113,.028,0),(.113,.227,0),.011),P(1,'accent','wood',(-.113,.122,0),(0,.222,0),.007),P(1,'accent','wood',(0,.222,.004),(.113,.122,.004),.007),P(1,'accent','wood',(.113,.122,0),(0,.041,0),.007),P(1,'accent','wood',(0,.041,.004),(-.113,.122,.004),.007),P(2,'light','wood',(-.113,.122,.014),(.113,.122,.014),.008)),
'crossovalbread':(S(0,'raw','wood',0,.059,0,.124,.059,.079),C(1,'accent','wood',((-.095,.093,0),(0,.121,0),(.095,.093,0)),.005),C(2,'light','wood',((0,.088,-.066),(0,.121,0),(0,.088,.066)),.005)),
'pairedberrytart':(T(0,'raw','wood',((0,.079),(.021,.118),(.052,.123),(.066,.116))),R(1,'accent','cloth',.066,.118,.098,.007),*tuple(S(2,'light','cloth',.078*cos(i*pi/4),.088,.078*sin(i*pi/4),.012,.015,.013)for i in range(8))),
'cheesecupplate':(B(0,'dark','wood',0,0,0,.294,.031,.213,.005),rel(1,'accent','ceramic',-.069,.031,0,(T(0,'accent','ceramic',((0,.033),(.019,.049),(.058,.052),(.058,.04),(.021,.027))),)),*tuple(B(2,'light','wood',.071,.031,z,.077,.034,.056,.003)for z in(-.045,.045))),
'cornerloopcase':(B(0,'raw','cloth',0,0,0,.258,.081,.166,.012),rel(1,'accent','metal',-.079,.081,-.042,(R(0,'accent','metal',0,.024,.016,.008),)),rel(2,'light','metal',.079,.081,.042,(R(0,'light','metal',0,.024,.016,.008),))),
'twinverticalstrappouch':(B(0,'raw','cloth',0,0,0,.267,.094,.169,.014),P(1,'accent','cloth',(-.066,.103,-.071),(-.066,.103,.071),.009),P(2,'light','cloth',(.066,.103,-.071),(.066,.103,.071),.009)),
'widewingbird':(S(0,'raw','wood',0,.06,0,.08,.06,.055),S(1,'accent','wood',-.068,.104,0,.034,.035,.03),*tuple(S(2,'light','wood',.012,.064,z,.074,.019,.044)for z in(-.064,.064))),
'diamondmedallion':(T(0,'raw','metal',((0,.079),(.017,.104),(.023,.104))),P(1,'accent','metal',(-.073,.031,0),(0,.031,.073),.006),P(1,'accent','metal',(0,.033,.073),(.073,.033,0),.006),P(1,'accent','metal',(.073,.031,0),(0,.031,-.073),.006),P(1,'accent','metal',(0,.033,-.073),(-.073,.033,0),.006),S(2,'light','glaze',0,.048,0,.029,.019,.029)),
'fourpostporch':(B(0,'dark','wood',0,0,0,.272,.028,.191),*tuple(P(1,'accent','wood',(x,.028,z),(x,.183,z),.011)for x in(-.108,.108)for z in(-.071,.071)),B(2,'light','wood',0,.183,0,.27,.021,.185),P(2,'detail','wood',(-.112,.143,-.071),(.112,.143,-.071),.009)),
'buttoncompartment':(B(0,'dark','wood',0,0,0,.279,.029,.181),B(1,'accent','wood',0,.029,0,.017,.055,.164),*tuple(rel(2,'light','wood',x,.029,z,(R(0,'light','wood',0,.023,.009,.006),))for x,z in((-.09,-.04),(-.049,.04),(.09,-.04),(.049,.04)))),
'shelftowelrack':(B(0,'dark','wood',0,0,0,.277,.029,.17),P(0,'raw','wood',(-.113,.029,0),(-.113,.223,0),.012),P(1,'accent','wood',(.113,.029,0),(.113,.223,0),.012),P(2,'light','wood',(-.113,.223,0),(.113,.223,0),.01),B(2,'detail','wood',0,.105,0,.225,.02,.133)),
'twinteacuptray':(B(0,'dark','wood',0,0,0,.292,.032,.217,.006),rel(1,'accent','ceramic',-.071,.032,0,(T(0,'accent','ceramic',((0,.031),(.021,.044),(.068,.048),(.068,.036),(.021,.024))),)),rel(2,'light','ceramic',.071,.032,0,(T(0,'light','ceramic',((0,.031),(.021,.044),(.068,.048),(.068,.036),(.021,.024))),))),
'twinarchfootbridge':(B(0,'dark','wood',0,0,0,.289,.028,.182),*tuple(C(1,'accent','wood',((-.128,.028,z),(-.064,.115,z),(0,.129,z),(.064,.115,z),(.128,.028,z)),.011)for z in(-.068,.068)),*tuple(P(2,'light','wood',(x,y,-.066),(x,y,.066),.008)for x,y in((-.09,.094),(0,.129),(.09,.094)))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à pieds doubles', 'twinlegbench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à motif géométrique en façade', 'facetedcoffer', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petits pilastres à deux bagues', 'tworingpost', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports de clochettes à trois branches', 'threebellstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en rosace', 'rosetteplaque', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de porte-bougies à trois coupelles', 'triplecandletray', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à col fermé et lèvre décalée', 'offsetlipjar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de vases à anse en boucle ouverte', 'openloopvase', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de bols hexagonaux à pied rond', 'hexfootbowl', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à frange de trois petits nœuds', 'threefringepouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à cinq branches', 'fivebranchloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de pelotes avec étiquette et brin tendu', 'labeledyarn', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à trois bandes de reliure', 'tripleboundbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de plis à sceau sur ruban croisé', 'crosssealedletter', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de chevalets de notes à cadre arrondi', 'roundednoterack', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à deux plantes et traverse basse', 'twoherbplanter', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à tiges torsadées', 'twiststemflower', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à losanges et traverse médiane', 'diamondhalfwaytrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains à motif de croix oblongue', 'crossovalbread', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de gâteaux à perles en quatre paires', 'pairedberrytart', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et fromage en deux morceaux', 'cheesecupplate', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petites gaines à anneaux d’angle', 'cornerloopcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double sangle verticale', 'twinverticalstrappouch', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines d’oiseaux à ailes ouvertes', 'widewingbird', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de médaillons à trame de losanges', 'diamondmedallion', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits porches à quatre piliers', 'fourpostporch', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de coffrets à deux compartiments à boutons', 'buttoncompartment', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de petits étendoirs à barre et tablette', 'shelftowelrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à thé avec deux tasses fines', 'twinteacuptray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles à deux arches', 'twinarchfootbridge', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v54:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
