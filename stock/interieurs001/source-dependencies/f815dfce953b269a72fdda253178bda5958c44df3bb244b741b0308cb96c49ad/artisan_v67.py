"""Catalogue 67: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'archedbench67':(B(0,'dark','wood',0,0,0,.276,.028,.181),*tuple(C(1,'raw','wood',((-.106,.028,z),(-.057,.128,z),(.057,.128,z),(.106,.028,z)),.013)for z in(-.056,.056)),B(2,'light','wood',0,.128,0,.267,.025,.165)),
'triplebuttoncase67':(B(0,'dark','wood',0,0,0,.27,.078,.176,.004),B(1,'raw','wood',0,.078,0,.28,.021,.185,.004),*tuple(S(2,'accent','wood',x,.044,.091,.018,.018,.008)for x in(-.073,0,.073))),
'twinflaregrip67':(T(0,'raw','wood',((0,.06),(.02,.081),(.036,.039),(.069,.057),(.146,.049),(.17,.042),(.195,.072))),R(1,'accent','wood',.066,.064,.05,.009),R(2,'light','wood',.142,.058,.049,.008)),
'ringlampstand67':(T(0,'raw','metal',((0,.071),(.024,.094),(.039,.024),(.195,.024))),P(1,'accent','metal',(0,.195,0),(.089,.195,0),.009),rel(2,'light','metal',.105,.195,0,(R(0,'light','metal',0,.047,.034,.014),))),
'fourdiagplate67':(B(0,'raw','metal',0,0,0,.267,.024,.18,.004),S(1,'accent','metal',0,.039,0,.024,.018,.024),*tuple(P(2,'light','metal',(x*.024,.033,z*.018),(x*.112,.033,z*.069),.006)for x in(-1,1)for z in(-1,1))),
'trianglecandlestick67':(B(0,'dark','metal',0,0,0,.268,.025,.181,.004),*tuple(P(1,'accent','metal',(x,.025,z),(x,.145,z),.012)for x,z in((-.079,-.04),(.079,-.04),(0,.057))),*tuple(rel(2,'light','metal',x,.145,z,(R(0,'light','metal',0,.036,.024,.013),))for x,z in((-.079,-.04),(.079,-.04),(0,.057)))),
'twoshoulderjar67':(T(0,'raw','ceramic',((0,.061),(.02,.087),(.061,.112),(.095,.094),(.128,.102),(.171,.056),(.181,.059),(.181,.045),(.164,.044),(.023,.046))),R(1,'accent','glaze',.06,.115,.104,.007),R(2,'light','glaze',.125,.105,.094,.007)),
'roundcuprib67':(T(0,'raw','ceramic',((0,.051),(.018,.075),(.083,.092),(.125,.083),(.125,.071),(.08,.079),(.022,.048))),C(1,'accent','ceramic',((.082,.109,0),(.132,.129,0),(.149,.08,0),(.087,.054,0)),.011),P(2,'light','glaze',(-.074,.039,.037),(-.078,.101,.039),.006)),
'twinringcompote67':(T(0,'raw','ceramic',((0,.067),(.017,.08),(.045,.044),(.081,.046),(.114,.129),(.135,.138),(.135,.125),(.108,.106),(.085,.044))),R(1,'accent','glaze',.11,.119,.105,.006),R(2,'light','glaze',.13,.14,.128,.006)),
'crosscordpouch67':(B(0,'raw','cloth',0,0,0,.252,.089,.171,.014),P(1,'accent','cloth',(-.105,.096,-.064),(.105,.096,.064),.006),P(2,'light','cloth',(-.105,.098,.064),(.105,.098,-.064),.005),S(2,'detail','metal',0,.108,0,.023,.009,.023)),
'obliqueweave67':(B(0,'dark','wood',0,0,0,.277,.028,.17),P(0,'raw','wood',(-.114,.028,0),(-.114,.218,0),.012),P(1,'accent','wood',(.114,.028,0),(.114,.218,0),.012),*tuple(P(2,'light','cloth',(-.114,y,0),(.114,y+.036,0),.009)for y in(.052,.105,.158))),
'ringthreadspool67':(T(0,'raw','wood',((0,.061),(.021,.079),(.034,.033),(.151,.033),(.169,.077),(.185,.077))),R(1,'accent','cloth',.042,.064,.033,.084),R(2,'light','cloth',.126,.067,.034,.009)),
'barredledger67':(B(0,'raw','cloth',0,0,0,.256,.049,.173,.005),B(1,'dark','wood',0,.049,0,.26,.012,.178,.003),P(2,'accent','cloth',(-.111,.065,-.035),(.111,.065,-.035),.006),S(2,'light','metal',.054,.069,.032,.025,.008,.024)),
'sidecorddoublewax67':(B(0,'raw','cloth',0,0,0,.267,.031,.18,.004),P(1,'accent','cloth',(-.087,.038,-.079),(-.087,.038,.079),.006),*tuple(S(2,'light','glaze',x,.04,.019,.023,.01,.021)for x in(-.009,.069))),
'doublelegregister67':(B(0,'dark','wood',0,0,0,.271,.027,.175),*tuple(P(1,'accent','wood',(x,.027,0),(x,.149,0),.014)for x in(-.071,.071)),B(2,'light','cloth',0,.149,0,.227,.029,.151,.004)),
'diaggridplanter67':(B(0,'dark','wood',0,0,0,.283,.031,.183),P(1,'accent','wood',(-.133,.041,-.076),(.133,.041,.076),.009),P(2,'light','wood',(-.133,.043,.076),(.133,.043,-.076),.009)),
'fanleafpot67':(T(0,'raw','ceramic',((0,.065),(.019,.087),(.091,.11),(.1,.101),(.1,.084),(.021,.055))),P(1,'accent','wood',(0,.097,0),(0,.206,0),.007),*tuple(P(2,'light','wood',(0,.122,0),(x,.183,0),.006)for x in(-.067,.067)),*tuple(S(2,'detail','cloth',x,y,0,.027,.021,.027)for x,y in((-.067,.19),(0,.215),(.067,.19)))),
'twodiagtrellis67':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.116,.027,0),(-.116,.219,0),.012),P(1,'accent','wood',(.116,.027,0),(.116,.219,0),.012),P(2,'light','wood',(-.116,.073,0),(.116,.187,0),.008),P(2,'detail','wood',(-.116,.157,.015),(.116,.068,.015),.008)),
'doublegrainloaf67':(S(0,'raw','wood',0,.055,0,.129,.055,.082),C(1,'accent','wood',((-.092,.094,-.033),(0,.114,-.033),(.092,.094,-.033)),.005),*tuple(S(2,'light','wood',x,.107,.026,.014,.009,.01)for x in(-.05,.05))),
'trianglegraincake67':(T(0,'raw','wood',((0,.081),(.02,.114),(.057,.124),(.069,.114))),R(1,'accent','cloth',.068,.117,.099,.009),*tuple(S(2,'light','wood',x,.087,z,.024,.019,.024)for x,z in((-.047,-.026),(.047,-.026),(0,.043)))),
'cuptwinslicetray67':(B(0,'dark','wood',0,0,0,.292,.031,.209,.005),rel(1,'accent','ceramic',-.071,.031,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.068,.056),(.068,.043),(.022,.03))),)),*tuple(rel(2,'light','wood',.07,.031,z,(T(0,'light','wood',((0,.036),(.012,.039),(.015,.037))),))for z in(-.047,.047))),
'roundtabclasp67':(B(0,'raw','cloth',0,0,0,.248,.085,.164,.012),B(1,'accent','cloth',.055,.085,0,.111,.012,.034,.004),rel(2,'light','metal',.066,.098,0,(R(0,'light','metal',0,.022,.014,.008),))),
'triangleflappurse67':(B(0,'raw','cloth',0,0,0,.266,.091,.171,.013),P(1,'accent','cloth',(-.104,.099,-.064),(0,.101,.064),.006),P(2,'light','cloth',(0,.101,.064),(.104,.099,-.064),.006),S(2,'detail','metal',0,.107,.049,.017,.007,.017)),
'sittingsquirrel67':(S(0,'raw','wood',0,.057,0,.057,.057,.053),S(1,'accent','wood',-.026,.127,0,.041,.039,.036),C(2,'light','wood',((.035,.035,0),(.085,.082,0),(.101,.151,0),(.065,.183,0)),.023)),
'fourpetalpin67':(B(0,'raw','metal',0,0,0,.221,.024,.15,.005),*tuple(S(1,'accent','metal',.054*cos(i),.035,.047*sin(i),.028,.013,.024)for i in(0,1.57,3.1416,4.7124)),S(2,'light','glaze',0,.048,0,.027,.019,.025)),
'triplearchportico67':(B(0,'dark','wood',0,0,0,.286,.027,.181),*tuple(P(1,'accent','wood',(x,.027,z),(x,.14,z),.012)for x in(-.115,.115)for z in(-.063,0,.063)),*tuple(C(2,'light','wood',((-.115,.14,z),(0,.21,z),(.115,.14,z)),.01)for z in(-.063,0,.063))),
'yarnspindlebox67':(B(0,'dark','wood',0,0,0,.282,.031,.175),S(1,'accent','cloth',-.069,.075,0,.044,.044,.044),P(2,'light','wood',(.066,.04,-.067),(.066,.04,.067),.009),S(2,'detail','wood',.066,.043,0,.019,.014,.025)),
'steppedlinenstand67':(B(0,'dark','wood',0,0,0,.274,.028,.177),P(0,'raw','wood',(-.114,.028,0),(-.114,.214,0),.012),P(1,'accent','wood',(.114,.028,0),(.114,.214,0),.012),B(2,'light','wood',0,.079,0,.229,.02,.15),B(2,'detail','wood',0,.179,0,.229,.02,.13)),
'twobowltray67':(B(0,'dark','wood',0,0,0,.296,.032,.211,.005),rel(1,'accent','ceramic',-.072,.032,0,(T(0,'accent','ceramic',((0,.032),(.018,.048),(.043,.061),(.043,.05),(.019,.032))),)),rel(2,'light','ceramic',.074,.032,0,(T(0,'light','ceramic',((0,.033),(.016,.047),(.049,.059),(.049,.048),(.018,.031))),))),
'doubleguardbridge67':(B(0,'dark','wood',0,0,0,.288,.03,.184),*tuple(P(1,'accent','wood',(x,.03,z),(x,.117,z),.012)for x in(-.119,.119)for z in(-.068,.068)),B(2,'light','wood',0,.068,0,.285,.022,.17),*tuple(P(2,'detail','wood',(-.123,.117,z),(.123,.117,z),.009)for z in(-.068,.068))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de bancs miniatures à deux arcs', 'archedbench67', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à devanture à trois pastilles', 'triplebuttoncase67', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à deux collerettes étroites', 'twinflaregrip67', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à anneau latéral', 'ringlampstand67', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à quatre diagonales', 'fourdiagplate67', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles triangulaires', 'trianglecandlestick67', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux épaules et filet bleu', 'twoshoulderjar67', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse ronde et nervure verticale', 'roundcuprib67', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de petits compotiers à deux anneaux', 'twinringcompote67', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon en croix et médaillon', 'crosscordpouch67', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à lignes obliques', 'obliqueweave67', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à fil rond et bague à liseré', 'ringthreadspool67', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture barrée et insigne rond', 'barredledger67', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et double cachet', 'sidecorddoublewax67', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux jambes et traverse', 'doublelegregister67', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en grille diagonale', 'diaggridplanter67', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à trois feuilles en éventail', 'fanleafpot67', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux diagonales', 'twodiagtrellis67', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux grains sur deux lignes', 'doublegrainloaf67', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois grains en triangle', 'trianglegraincake67', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et deux tranches fines', 'cuptwinslicetray67', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir rond et patte', 'roundtabclasp67', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en triangle', 'triangleflappurse67', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits écureuils assis', 'sittingsquirrel67', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à quatre pétales et cœur rond', 'fourpetalpin67', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits porches à trois cintres', 'triplearchportico67', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit fuseau', 'yarnspindlebox67', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette en deux marches', 'steppedlinenstand67', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec deux bols', 'twobowltray67', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles à deux rampes', 'doubleguardbridge67', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v67:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
