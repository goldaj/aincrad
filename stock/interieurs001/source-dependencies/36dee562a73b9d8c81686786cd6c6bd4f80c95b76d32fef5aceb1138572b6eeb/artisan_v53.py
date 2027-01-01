"""Catalogue 53: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'roundbackchair':(B(0,'dark','wood',0,0,0,.244,.029,.151),*tuple(P(0,'raw','wood',(x,.029,z),(x,.105,z),.012)for x in(-.089,.089)for z in(-.052,.052)),B(1,'accent','wood',0,.105,0,.224,.022,.144),C(2,'light','wood',((-.087,.127,-.05),(-.087,.207,-.05),(0,.235,-.05),(.087,.207,-.05),(.087,.127,-.05)),.012)),
'curveddividerdrawer':(B(0,'dark','wood',0,0,0,.283,.035,.177),B(0,'raw','wood',0,.035,-.076,.277,.06,.02),*tuple(C(1,'accent','wood',((x,.045,-.063),(x+.023,.055,0),(x,.045,.063)),.009)for x in(-.06,.05)),B(2,'light','wood',0,.035,.079,.282,.063,.019)),
'doubleeggcup':(T(0,'raw','wood',((0,.06),(.02,.09),(.043,.047),(.069,.048),(.109,.08),(.127,.081),(.127,.064),(.108,.053),(.075,.035))),R(1,'accent','wood',.023,.085,.066,.007),R(2,'light','wood',.116,.082,.07,.009)),
'arclegcandle':(T(0,'raw','metal',((0,.071),(.024,.09),(.052,.031),(.147,.031))),*tuple(C(1,'accent','metal',((.077*cos(i),.024,.077*sin(i)),(.116*cos(i),.066,.116*sin(i)),(.027*cos(i),.116,.027*sin(i))),.009)for i in(0,2.1,4.2)),R(2,'light','metal',.147,.062,.047,.012)),
'ovalringholder':(B(0,'dark','metal',0,0,0,.241,.021,.149,.006),P(0,'raw','metal',(0,.021,0),(0,.138,0),.012),C(1,'accent','metal',tuple((.076*cos(i*pi/8),.141+.088*sin(i*pi/8),0)for i in range(17)),.008),S(2,'light','metal',0,.231,0,.012,.014,.011)),
'biconejar':(T(0,'raw','metal',((0,.073),(.023,.093),(.084,.099),(.084,.086),(.023,.065))),T(1,'accent','metal',((.084,.099),(.101,.078),(.114,.036))),T(2,'light','metal',((.114,.013),(.136,.028),(.151,.009)))),
'stepneckpot':(T(0,'raw','ceramic',((0,.059),(.022,.098),(.067,.119),(.1,.098),(.122,.061),(.135,.061),(.139,.074),(.162,.074),(.162,.057),(.125,.049),(.026,.05))),R(1,'accent','glaze',.1,.1,.09,.007),R(2,'light','glaze',.155,.076,.059,.006)),
'trapezoidcup':(T(0,'raw','ceramic',((0,.058),(.02,.074),(.09,.097),(.128,.092),(.128,.078),(.092,.082),(.022,.051))),C(1,'accent','ceramic',((.083,.113,0),(.143,.113,0),(.154,.063,0),(.088,.063,0)),.01),R(2,'light','glaze',.119,.095,.081,.007)),
'wavebowl':(T(0,'raw','ceramic',((0,.072),(.017,.094),(.058,.136),(.083,.142),(.083,.13),(.057,.12),(.019,.065))),C(1,'accent','glaze',tuple((.138*cos(i*pi/8),.084+.005*sin(i*pi/2),.138*sin(i*pi/8))for i in range(17)),.005),R(2,'light','glaze',.048,.128,.116,.005)),
'crosscordpouch':(S(0,'raw','cloth',0,.068,0,.105,.068,.07),C(1,'accent','cloth',((-.089,.076,-.034),(0,.139,.034),(.089,.076,-.034)),.006),C(2,'light','cloth',((-.089,.076,.034),(0,.139,-.034),(.089,.076,.034)),.006)),
'crossribframe':(B(0,'dark','wood',0,0,0,.266,.028,.163),P(0,'raw','wood',(-.114,.028,0),(-.114,.206,0),.013),P(1,'accent','wood',(.114,.028,0),(.114,.206,0),.013),P(2,'light','cloth',(-.114,.071,0),(.114,.194,0),.006),P(2,'detail','cloth',(-.114,.194,.013),(.114,.071,.013),.006)),
'spindleknot':(T(0,'raw','wood',((0,.055),(.019,.071),(.034,.025),(.155,.025),(.177,.059),(.192,.059))),R(1,'accent','cloth',.063,.062,.025,.073),C(2,'light','cloth',((.06,.132,0),(.095,.143,0),(.112,.127,.015),(.064,.102,.008)),.006)),
'raisedspinebook':(B(0,'raw','cloth',0,0,0,.239,.052,.171,.004),P(1,'dark','wood',(-.114,.03,-.078),(-.114,.03,.078),.026),*tuple(P(2,'accent','cloth',(-.13,.052,z),(-.08,.052,z),.006)for z in(-.052,0,.052))),
'ovalsealedpack':(B(0,'raw','cloth',0,0,0,.261,.031,.176,.004),P(1,'accent','cloth',(-.118,.038,0),(.118,.038,0),.005),S(2,'light','glaze',0,.046,0,.028,.009,.021)),
'readingtrestle':(B(0,'dark','wood',0,0,0,.271,.028,.182),P(0,'raw','wood',(-.092,.028,-.06),(-.092,.137,.04),.014),P(1,'accent','wood',(.092,.028,-.06),(.092,.137,.04),.014),*tuple(P(2,'light','wood',(x,.137,.04),(x,.091,-.063),.013)for x in(-.095,0,.095))),
'twinbasketloop':(T(0,'raw','wood',((0,.07),(.024,.092),(.092,.119),(.113,.113),(.113,.103),(.033,.065))),C(1,'accent','wood',((-.08,.113,-.066),(-.08,.161,0),(-.08,.113,.066)),.009),C(2,'light','wood',((.08,.113,-.066),(.08,.161,0),(.08,.113,.066)),.009)),
'fanleafpot':(T(0,'raw','ceramic',((0,.059),(.018,.087),(.084,.103),(.102,.096),(.102,.08),(.021,.055))),*tuple(P(1,'accent','wood',(0,.103,0),(.072*cos(i),.176,.047*sin(i)),.006)for i in(0,2.1,4.2)),*tuple(S(2,'light','cloth',.072*cos(i),.183,.047*sin(i),.035,.034,.023)for i in(0,2.1,4.2))),
'threeplantercells':(B(0,'raw','wood',0,0,0,.281,.03,.183),*tuple(B(1,'accent','wood',x,.03,0,.016,.06,.164)for x in(-.048,.048)),*tuple(S(2,'light','cloth',x,.052,0,.03,.022,.026)for x in(-.096,0,.096))),
'twobraidloaf':(S(0,'raw','wood',0,.056,0,.127,.056,.084),C(1,'accent','wood',((-.095,.086,-.035),(-.043,.108,-.015),(0,.114,-.035),(.043,.108,-.015),(.095,.086,-.035)),.006),C(2,'light','wood',((-.095,.086,.035),(-.043,.108,.015),(0,.114,.035),(.043,.108,.015),(.095,.086,.035)),.006)),
'fourpetalcookie':(T(0,'raw','wood',((0,.064),(.02,.097),(.038,.1),(.043,.095))),*tuple(S(1,'accent','wood',.065*cos(i),.063,.065*sin(i),.031,.02,.031)for i in(0,3.14159)),*tuple(S(2,'light','wood',.065*cos(i),.063,.065*sin(i),.031,.02,.031)for i in(1.5708,4.7124))),
'fruitslicesplate':(B(0,'dark','wood',0,0,0,.296,.028,.219,.006),rel(1,'accent','ceramic',-.069,.028,0,(T(0,'accent','ceramic',((0,.037),(.017,.052),(.043,.062),(.043,.051),(.018,.033))),S(0,'light','wood',0,.06,0,.025,.032,.025))),*tuple(B(2,'detail','wood',.073,.028,z,.083,.024,.048,.004)for z in(-.049,.049))),
'openstrapcase':(B(0,'raw','cloth',0,0,0,.243,.082,.157,.01),C(1,'accent','cloth',((-.102,.092,-.041),(0,.132,-.041),(.102,.092,-.041)),.009),R(2,'light','metal',.091,.028,.018,.009)),
'sidefoldwallet':(B(0,'raw','cloth',0,0,0,.269,.09,.152,.012),C(1,'accent','cloth',((-.111,.094,-.057),(-.081,.11,0),(-.111,.094,.057)),.006),C(2,'light','cloth',((.111,.094,-.057),(.081,.11,0),(.111,.094,.057)),.006)),
'turtlefigure':(S(0,'raw','wood',0,.056,0,.105,.056,.077),S(1,'accent','wood',-.11,.037,0,.043,.037,.034),*tuple(S(2,'light','wood',x,.028,z,.031,.028,.03)for x in(-.067,.067)for z in(-.064,.064))),
'crescentpendant':(B(0,'raw','metal',0,0,0,.217,.022,.143,.005),C(1,'accent','metal',((-.08,.03,.041),(-.067,.03,-.021),(0,.03,-.05),(.067,.03,-.021),(.08,.03,.041)),.009),*tuple(S(2,'light','glaze',x,.047,z,.017,.017,.016)for x,z in((-.045,-.021),(.045,-.021)))),
'porcharchminiature':(B(0,'dark','wood',0,0,0,.275,.027,.185),*tuple(P(1,'accent','wood',(x,.027,z),(x,.181,z),.012)for x in(-.108,.108)for z in(-.063,.063)),*tuple(C(2,'light','wood',((-.108,.181,z),(0,.231,z),(.108,.181,z)),.011)for z in(-.063,.063))),
'doubleuprightyarn':(B(0,'dark','wood',0,0,0,.284,.034,.177),rel(1,'accent','cloth',-.074,.034,0,(T(0,'accent','cloth',((0,.047),(.02,.052),(.113,.052),(.13,.04))),)),rel(2,'light','cloth',.074,.034,0,(T(0,'light','cloth',((0,.041),(.019,.05),(.099,.05),(.121,.035))),))),
'twoworkapronhooks':(B(0,'dark','wood',0,0,0,.27,.029,.161),P(0,'raw','wood',(-.111,.029,0),(-.111,.213,0),.012),P(1,'accent','wood',(.111,.029,0),(.111,.213,0),.012),*tuple(C(2,'light','metal',((x,.206,0),(x,.186,.035),(x,.21,.049)),.006)for x in(-.111,.111))),
'cupnapkintray':(B(0,'dark','wood',0,0,0,.291,.033,.209,.005),rel(1,'accent','ceramic',.076,.033,0,(T(0,'accent','ceramic',((0,.034),(.016,.043),(.074,.05),(.074,.039),(.02,.028))),)),B(2,'light','cloth',-.073,.033,0,.102,.027,.116,.004),P(2,'detail','wood',(-.111,.067,-.042),(-.031,.067,.042),.006)),
'coveredbridge':(B(0,'dark','wood',0,0,0,.287,.03,.182),*tuple(P(1,'accent','wood',(x,.03,z),(x,.158,z),.011)for x in(-.116,.116)for z in(-.063,.063)),*tuple(C(2,'light','wood',((x,.158,-.074),(x,.224,0),(x,.158,.074)),.011)for x in(-.116,.116))),
}
PROFILES=(
 ('wood', 'Maison-atelier de maquettes de chaises à dossier rond', 'roundbackchair', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de tiroirs à deux séparations courbes', 'curveddividerdrawer', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de coquetiers à double bourrelet', 'doubleeggcup', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de bougeoirs à patte arquée', 'arclegcandle', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de porte-serviettes à anneau oblong', 'ovalringholder', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de pots à couvercle à bouton biconique', 'biconejar', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à col incliné en gradins', 'stepneckpot', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse trapézoïdale', 'trapezoidcup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de saladiers à bord à vagues', 'wavebowl', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à deux cordons traversants', 'crosscordpouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à broderie à nervures croisées', 'crossribframe', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de fuseaux à fil et nœud de fin', 'spindleknot', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à dos arrondi et trois nerfs', 'raisedspinebook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets de feuillets à scellement ovale', 'ovalsealedpack', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de miniatures de tréteaux de lecture inclinés', 'readingtrestle', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de paniers hauts à deux poignées', 'twinbasketloop', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à feuilles en éventail', 'fanleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de planches de semis à trois casiers', 'threeplantercells', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux tresses', 'twobraidloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits biscuits à quatre lobes', 'fourpetalcookie', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe de fruits et deux tranches', 'fruitslicesplate', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petites gaines à bride ajourée', 'openstrapcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de sachets à deux plis latéraux', 'sidefoldwallet', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de tortues à carapace nervurée', 'turtlefigure', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de pendentifs en croissant à deux cabochons', 'crescentpendant', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches avec poutre cintrée', 'porcharchminiature', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine à deux bobines dressées', 'doubleuprightyarn', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de supports pour tabliers à deux crochets', 'twoworkapronhooks', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à gobelet et petite serviette', 'cupnapkintray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pont couvert à deux chevrons', 'coveredbridge', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v53:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
