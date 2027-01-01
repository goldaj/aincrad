"""Catalogue 52: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'hingedwoodbox':(B(0,'dark','wood',0,0,0,.273,.045,.171),*tuple(B(1,'raw','wood',x,.045,0,.026,.057,.168)for x in(-.123,.123)),B(2,'accent','wood',0,.102,0,.275,.018,.169),*tuple(P(2,'detail','metal',(x,.103,-.088),(x,.124,-.088),.006)for x in(-.075,.075))),
'archedwindowframe':(B(0,'raw','wood',0,0,0,.277,.024,.154),P(0,'dark','wood',(-.107,.024,0),(-.107,.165,0),.012),P(1,'accent','wood',(.107,.024,0),(.107,.165,0),.012),C(2,'light','wood',((-.107,.165,0),(-.07,.213,0),(0,.232,0),(.07,.213,0),(.107,.165,0)),.01)),
'triplebobbin':(T(0,'raw','wood',((0,.086),(.02,.086),(.036,.054),(.08,.054),(.09,.082),(.108,.082),(.12,.049),(.176,.049),(.19,.084),(.207,.084))),R(1,'accent','cloth',.056,.059,.052,.025),R(2,'light','cloth',.142,.054,.047,.03)),
'ccandlestick':(T(0,'raw','metal',((0,.088),(.02,.104),(.035,.1),(.051,.039),(.12,.037))),R(1,'light','metal',.12,.05,.034,.014),C(2,'accent','metal',((.05,.043,0),(.124,.07,0),(.126,.116,0),(.053,.133,0)),.008)),
'twistedplaque':(B(0,'raw','metal',0,0,0,.264,.021,.183,.004),C(1,'accent','metal',((-.112,.028,-.072),(-.049,.04,-.072),(.015,.028,-.072),(.079,.04,-.072),(.112,.028,-.072)),.006),C(2,'light','metal',((-.112,.028,.072),(-.049,.04,.072),(.015,.028,.072),(.079,.04,.072),(.112,.028,.072)),.006)),
'counterbell':(T(0,'raw','metal',((0,.087),(.019,.106),(.029,.106))),T(1,'accent','metal',((.029,.099),(.058,.096),(.095,.071),(.118,.027),(.124,.018))),S(2,'light','metal',0,.14,0,.023,.016,.023)),
'flarepot':(T(0,'raw','ceramic',((0,.057),(.023,.107),(.083,.128),(.094,.094),(.122,.046),(.151,.073),(.151,.058),(.12,.035),(.028,.052))),R(1,'accent','glaze',.083,.13,.119,.007),R(2,'light','glaze',.146,.074,.06,.008)),
'trihandlepot':(T(0,'raw','ceramic',((0,.065),(.019,.095),(.083,.118),(.123,.07),(.142,.069),(.142,.05),(.111,.045),(.025,.056))),*tuple(C(1,'accent','ceramic',((.078*cos(i),.119,.078*sin(i)),(.142*cos(i),.105,.142*sin(i)),(.12*cos(i),.072,.12*sin(i))),.008)for i in(0,2.1)),C(2,'light','ceramic',((.078*cos(4.2),.119,.078*sin(4.2)),(.142*cos(4.2),.105,.142*sin(4.2)),(.12*cos(4.2),.072,.12*sin(4.2))),.008)),
'footringdish':(T(0,'raw','ceramic',((0,.067),(.017,.067),(.032,.096),(.061,.144),(.07,.143),(.07,.129),(.051,.109),(.025,.069))),R(1,'accent','glaze',.065,.145,.132,.007),R(2,'light','glaze',.042,.115,.107,.006)),
'pointedflappouch':(B(0,'raw','cloth',0,0,0,.251,.087,.168,.013),C(1,'accent','cloth',((-.1,.092,.057),(0,.108,.023),(.1,.092,.057)),.009),S(2,'light','metal',0,.114,.023,.015,.008,.015)),
'twinspindleloom':(B(0,'dark','wood',0,0,0,.28,.029,.172),P(0,'raw','wood',(-.116,.029,0),(-.116,.218,0),.014),P(1,'accent','wood',(.116,.029,0),(.116,.218,0),.014),P(2,'light','wood',(-.116,.09,0),(.116,.09,0),.01),P(2,'detail','wood',(-.116,.176,0),(.116,.176,0),.01)),
'horizontalribbonroll':(B(0,'dark','wood',0,0,0,.257,.027,.169),P(0,'raw','cloth',(-.085,.087,0),(.085,.087,0),.06),C(1,'accent','cloth',((0,.148,-.01),(.052,.164,.035),(.02,.149,.063),(0,.148,-.01)),.007),C(2,'light','cloth',((0,.148,-.01),(-.052,.164,.035),(-.02,.149,.063),(0,.148,-.01)),.007)),
'twomarkerbook':(B(0,'raw','cloth',0,0,0,.261,.048,.173,.006),B(1,'dark','wood',0,.048,0,.272,.009,.184,.003),*tuple(B(2,'accent','cloth',x,.031,.102,.018,.007,.043,.002)for x in(-.041,.051))),
'markedcardbundle':(B(0,'raw','cloth',0,0,0,.228,.029,.159,.003),B(1,'accent','cloth',0,.029,0,.231,.009,.163,.002),*tuple(S(2,'light','cloth',x,.047,z,.013,.008,.013)for x,z in((-.088,-.058),(.088,-.058),(.088,.058),(-.088,.058)))),
'bookvstand':(B(0,'dark','wood',0,0,0,.264,.027,.167),P(1,'accent','wood',(-.105,.027,0),(0,.136,0),.015),P(2,'light','wood',(.105,.027,0),(0,.136,0),.015),B(2,'detail','cloth',0,.136,0,.183,.031,.12)),
'tripodplantpot':(B(0,'dark','wood',0,0,0,.251,.025,.173),*tuple(P(1,'accent','wood',(.101*cos(i),.025,.07*sin(i)),(.056*cos(i),.111,.05*sin(i)),.009)for i in(0,2.094,4.189)),T(2,'light','ceramic',((.111,.07),(.134,.096),(.191,.103),(.201,.099),(.201,.086),(.137,.063)))),
'flowerclusterpot':(T(0,'raw','ceramic',((0,.062),(.018,.087),(.087,.101),(.098,.093),(.098,.078),(.021,.055))),P(1,'accent','wood',(0,.098,0),(0,.213,0),.007),*tuple(S(2,'light','cloth',.028*cos(i),.214,.028*sin(i),.027,.023,.027)for i in(0,2.094,4.189))),
'offsetladdertrellis':(B(0,'dark','wood',0,0,0,.274,.026,.166),P(0,'raw','wood',(-.112,.026,0),(-.112,.234,0),.01),P(1,'accent','wood',(.112,.026,0),(.112,.234,0),.01),*tuple(P(2,'light','wood',(-.112,y,0),(.112,y+.021,0),.007)for y in(.071,.129,.187))),
'radialloaf':(T(0,'raw','wood',((0,.074),(.02,.11),(.061,.126),(.099,.092),(.112,.034))),C(1,'accent','wood',((0,.116,0),(.044,.109,.024),(.087,.091,.045)),.004),*tuple(C(2,'light','wood',((0,.116,0),(.045*cos(i),.109,.045*sin(i)),(.088*cos(i),.09,.088*sin(i))),.004)for i in(2.62,4.71))),
'layeredberrycake':(T(0,'raw','wood',((0,.081),(.02,.115),(.055,.121),(.059,.118))),T(1,'accent','cloth',((.059,.118),(.073,.112),(.079,.093))),*tuple(S(2,'light','cloth',x,.095,z,.016,.017,.016)for x,z in((-.05,0),(0,.045),(.05,0),(0,-.045)))),
'twinbowlmeal':(B(0,'dark','wood',0,0,0,.289,.034,.206,.006),rel(1,'accent','ceramic',-.071,.034,0,(T(0,'accent','ceramic',((0,.035),(.02,.052),(.043,.061),(.043,.05),(.02,.032))),)),rel(2,'light','ceramic',.068,.034,0,(T(0,'light','ceramic',((0,.04),(.021,.058),(.055,.066),(.055,.054),(.022,.035))),))),
'tstrapcase':(B(0,'raw','cloth',0,0,0,.252,.078,.164,.011),P(1,'accent','cloth',(0,.085,-.067),(0,.085,.067),.008),P(2,'light','cloth',(-.082,.085,.046),(.082,.085,.046),.008)),
'doubleedgestitch':(B(0,'raw','cloth',0,0,0,.26,.085,.158,.013),C(1,'accent','cloth',((-.111,.09,-.058),(.111,.09,-.058),(.111,.09,.058)),.004),C(2,'light','cloth',((.111,.09,.052),(-.111,.09,.052),(-.111,.09,-.052)),.004)),
'hedgehogornament':(S(0,'raw','wood',0,.057,0,.117,.057,.072),S(1,'accent','wood',-.094,.043,0,.049,.043,.039),*tuple(P(2,'light','wood',(x,.101,z),(x,.133,z),.008)for x,z in((-.033,-.035),(-.033,.035),(.024,0),(.065,-.028),(.065,.028)))),
'doublemedallion':(T(0,'raw','metal',((0,.077),(.016,.109),(.022,.107))),R(1,'accent','metal',.022,.094,.084,.008),R(2,'light','glaze',.023,.067,.053,.009)),
'openmillminiature':(B(0,'dark','wood',0,0,0,.271,.029,.184),*tuple(P(1,'accent','wood',(x,.029,z),(x*.72,.195,z*.72),.013)for x in(-.098,.098)for z in(-.066,.066)),B(2,'light','wood',0,.195,0,.195,.017,.142),P(2,'detail','wood',(-.067,.151,.059),(.067,.151,.059),.009)),
'crosshandlebox':(B(0,'dark','wood',0,0,0,.275,.034,.168),*tuple(B(1,'accent','wood',x,.034,0,.023,.064,.148)for x in(-.119,.119)),C(2,'light','wood',((-.119,.097,0),(-.079,.169,0),(.079,.169,0),(.119,.097,0)),.011)),
'curvedtowelrack':(B(0,'dark','wood',0,0,0,.279,.027,.173),P(0,'raw','wood',(-.112,.027,0),(-.112,.211,0),.012),P(1,'accent','wood',(.112,.027,0),(.112,.211,0),.012),C(2,'light','wood',((-.112,.211,0),(0,.234,0),(.112,.211,0)),.009)),
'jarloaftray':(B(0,'dark','wood',0,0,0,.29,.03,.214,.005),rel(1,'accent','ceramic',-.072,.03,0,(T(0,'accent','ceramic',((0,.039),(.018,.058),(.075,.054),(.082,.035),(.082,.026),(.03,.032))),)),S(2,'light','wood',.066,.06,0,.056,.03,.043)),
'pergolaminiature':(B(0,'dark','wood',0,0,0,.288,.029,.174),*tuple(P(1,'accent','wood',(x,.029,z),(x,.198,z),.012)for x in(-.116,.116)for z in(-.06,.06)),*tuple(P(2,'light','wood',(-.13,.207,z),(.13,.207,z),.01)for z in(-.06,.06)),*tuple(P(2,'detail','wood',(x,.216,-.077),(x,.216,.077),.008)for x in(-.077,.077))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de coffres à charnières bois', 'hingedwoodbox', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de petits cadres de fenêtre à arcs', 'archedwindowframe', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites bobines à triple gorge', 'triplebobbin', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de bougeoirs à poignée en C', 'ccandlestick', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques décoratives à bord torsadé', 'twistedplaque', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de petites cloches de comptoir à bouton', 'counterbell', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à épaule saillante et goulot évasé', 'flarepot', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de vases à trois petits pontets', 'trihandlepot', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à pied annulaire et deux tons', 'footringdish', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à rabat en pointe', 'pointedflappouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux fuseaux', 'twinspindleloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines couchées à ruban noué', 'horizontalribbonroll', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à deux signets verticaux', 'twomarkerbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets de cartes à coins marqués', 'markedcardbundle', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de supports de livres à équerres en V', 'bookvstand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de pots à trépied et feuilles courbes', 'tripodplantpot', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleurs à corolles en grappes', 'flowerclusterpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillis à échelons alternés', 'offsetladdertrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ronds à trois rayons', 'radialloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits entremets à deux couches et baies', 'layeredberrycake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec deux bols à repas', 'twinbowlmeal', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermeture en T', 'tstrapcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de housses à couture double périphérique', 'doubleedgestitch', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de hérissons stylisés', 'hedgehogornament', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de médaillons à deux anneaux concentriques', 'doublemedallion', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de moulins à cage ajourée', 'openmillminiature', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à accessoires avec poignée transverse', 'crosshandlebox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de supports à serviettes à traverse arquée', 'curvedtowelrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux avec pot et petit pain oblong', 'jarloaftray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pergolas à deux traverses', 'pergolaminiature', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v52:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
