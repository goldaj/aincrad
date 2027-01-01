"""Catalogue 68: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'trestletable68':(B(0,'dark','wood',0,0,0,.276,.025,.181),*tuple(P(1,'raw','wood',(x,.025,z),(x,.145,0),.014)for x in(-.089,.089)for z in(-.067,.067)),B(2,'light','wood',0,.145,0,.277,.025,.174)),
'twinframecase68':(B(0,'dark','wood',0,0,0,.267,.082,.177,.005),B(1,'raw','wood',0,.082,0,.283,.021,.185,.004),*tuple(C(2,'accent','wood',((x-.038,.02,.09),(x-.038,.066,.09),(x+.038,.066,.09),(x+.038,.02,.09)),.006)for x in(-.065,.065))),
'flaredknobgrip68':(T(0,'raw','wood',((0,.083),(.021,.094),(.042,.041),(.093,.066),(.148,.048),(.177,.059),(.202,.068))),R(1,'accent','wood',.082,.071,.061,.008),S(2,'light','wood',0,.216,0,.029,.015,.029)),
'twostemlampstand68':(T(0,'raw','metal',((0,.065),(.021,.091),(.039,.032),(.07,.032))),*tuple(P(1,'accent','metal',(0,.07,0),(x,.182,0),.009)for x in(-.073,.073)),P(2,'light','metal',(-.073,.182,0),(.073,.182,0),.012)),
'threewaveplate68':(B(0,'raw','metal',0,0,0,.27,.024,.185,.004),C(1,'accent','metal',((-.106,.03,-.05),(-.035,.035,-.028),(.035,.035,-.072),(.106,.03,-.05)),.006),*tuple(C(2,'light','metal',((-.106,.03,z),(-.035,.035,z+.022),(.035,.035,z-.023),(.106,.03,z)),.005)for z in(0,.05))),
'arccandlestick68':(B(0,'dark','metal',0,0,0,.272,.026,.186),*tuple(P(1,'accent','metal',(x,.026,z),(x,.136,z),.014)for x,z in((-.087,.025),(0,-.047),(.087,.025))),*tuple(rel(2,'light','metal',x,.136,z,(R(0,'light','metal',0,.037,.026,.014),))for x,z in((-.087,.025),(0,-.047),(.087,.025)))),
'twogroovejar68':(T(0,'raw','ceramic',((0,.067),(.017,.087),(.061,.116),(.088,.098),(.118,.111),(.147,.063),(.18,.055),(.18,.043),(.163,.04),(.028,.052))),R(1,'accent','glaze',.085,.102,.093,.006),R(2,'light','glaze',.147,.067,.058,.006)),
'highhandlecup68':(T(0,'raw','ceramic',((0,.048),(.021,.07),(.084,.093),(.125,.089),(.125,.076),(.082,.081),(.021,.046))),C(1,'accent','ceramic',((.085,.119,0),(.128,.155,0),(.148,.103,0),(.089,.069,0)),.01),S(2,'light','glaze',-.083,.081,0,.01,.025,.025)),
'widefootplate68':(T(0,'raw','ceramic',((0,.083),(.017,.096),(.041,.045),(.061,.104),(.083,.138),(.087,.142),(.087,.13),(.072,.116),(.041,.061))),R(1,'accent','glaze',.065,.115,.104,.005),R(2,'light','glaze',.083,.144,.13,.005)),
'wavepatchpurse68':(B(0,'raw','cloth',0,0,0,.252,.088,.169,.014),C(1,'accent','cloth',((-.106,.097,0),(-.036,.102,.034),(.036,.103,-.034),(.106,.097,0)),.007),*tuple(S(2,'light','cloth',x,.097,-.04,.025,.008,.024)for x in(-.056,.056))),
'verticalweave68':(B(0,'dark','wood',0,0,0,.277,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),P(2,'light','wood',(-.115,.218,0),(.115,.218,0),.009),*tuple(P(2,'detail','cloth',(x,.032,0),(x,.218,0),.014)for x in(-.04,.04))),
'biasdoublethread68':(T(0,'raw','wood',((0,.065),(.018,.081),(.036,.035),(.149,.035),(.17,.079),(.186,.079))),R(1,'accent','cloth',.048,.065,.035,.092),P(2,'light','cloth',(-.053,.06,.034),(.052,.126,.034),.005),R(2,'detail','cloth',.127,.067,.057,.007)),
'squareledger68':(B(0,'raw','cloth',0,0,0,.259,.049,.176,.004),B(1,'dark','wood',0,.049,0,.262,.011,.179,.003),B(2,'accent','cloth',0,.06,0,.088,.011,.081,.003),*tuple(P(2,'light','cloth',(x,.065,-.076),(x,.065,-.053),.005)for x in(-.09,0,.09))),
'doubleparallelwax68':(B(0,'raw','cloth',0,0,0,.266,.031,.18,.004),*tuple(P(1,'accent','cloth',(x,.037,-.077),(x,.037,.077),.005)for x in(-.045,.045)),S(2,'light','glaze',0,.043,0,.025,.01,.025)),
'roundregisterstand68':(T(0,'dark','wood',((0,.081),(.019,.101),(.035,.022),(.13,.022))),B(1,'accent','wood',0,.13,0,.21,.023,.139,.004),*tuple(P(2,'light','cloth',(x,.157,-.057),(x,.157,.057),.006)for x in(-.06,.06))),
'triangularplanter68':(B(0,'dark','wood',0,0,0,.287,.031,.181),*tuple(P(1,'accent','wood',(x-.047,.042,-.067),(x,.042,.067),.008)for x in(-.078,0,.078)),*tuple(P(2,'light','wood',(x,.043,.067),(x+.047,.043,-.067),.008)for x in(-.078,0,.078))),
'roundleafduopot68':(T(0,'raw','ceramic',((0,.062),(.02,.089),(.091,.11),(.101,.102),(.101,.086),(.023,.055))),P(1,'accent','wood',(0,.1,0),(-.054,.185,0),.008),P(2,'light','wood',(0,.1,0),(.057,.213,0),.008),*tuple(S(2,'detail','cloth',x,y,0,.031,.021,.029)for x,y in((-.054,.193),(.057,.221)))),
'invertedvtrellis68':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(C(2,'light','wood',((-.115,y,0),(0,y-.034,0),(.115,y,0)),.007)for y in(.096,.168,.218))),
'shorttwocutloaf68':(S(0,'raw','wood',0,.055,0,.128,.055,.083),C(1,'accent','wood',((-.071,.104,-.027),(0,.118,-.027),(.071,.104,-.027)),.004),C(2,'light','wood',((-.071,.104,.027),(0,.118,.027),(.071,.104,.027)),.004)),
'arcnutcake68':(T(0,'raw','wood',((0,.081),(.019,.113),(.063,.125),(.07,.113))),R(1,'accent','cloth',.07,.116,.099,.009),*tuple(S(2,'light','wood',x,.09,z,.024,.022,.023)for x,z in((-.056,.023),(0,-.033),(.056,.023)))),
'cupovalbread68':(B(0,'dark','wood',0,0,0,.293,.031,.206,.005),rel(1,'accent','ceramic',-.071,.031,0,(T(0,'accent','ceramic',((0,.038),(.018,.048),(.062,.057),(.062,.044),(.023,.03))),)),S(2,'light','wood',.073,.063,0,.056,.032,.069)),
'doubletabclasp68':(B(0,'raw','cloth',0,0,0,.252,.082,.164,.012),P(1,'accent','cloth',(-.102,.089,0),(.102,.089,0),.008),*tuple(rel(2,'light','metal',x,.096,0,(R(0,'light','metal',0,.021,.014,.008),))for x in(-.052,.052))),
'archedbadgepurse68':(B(0,'raw','cloth',0,0,0,.264,.092,.17,.013),C(1,'accent','cloth',((-.104,.1,0),(0,.121,.047),(.104,.1,0)),.007),P(2,'light','cloth',(-.039,.111,-.024),(.039,.111,.024),.009)),
'hedgehogfigure68':(S(0,'raw','wood',0,.052,0,.103,.052,.065),S(1,'accent','wood',-.094,.043,0,.041,.038,.034),*tuple(S(2,'light','wood',x,.103,z,.012,.019,.012)for x in(-.03,.026,.072)for z in(-.029,.029))),
'threeleafpin68':(B(0,'raw','metal',0,0,0,.224,.025,.153,.005),*tuple(S(1,'accent','metal',.047*cos(i),.036,.044*sin(i),.03,.013,.024)for i in(0,2.0944,4.1888)),S(2,'light','glaze',0,.049,0,.024,.018,.024)),
'diagbeamportico68':(B(0,'dark','wood',0,0,0,.282,.028,.181),*tuple(P(1,'accent','wood',(x,.028,z),(x,.192,z),.012)for x in(-.115,.115)for z in(-.062,.062)),P(2,'light','wood',(-.115,.192,-.062),(.115,.192,.062),.01),P(2,'detail','wood',(-.115,.192,.048),(.115,.195,-.048),.01)),
'yarncombbox68':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.067,.076,0,.045,.045,.043),P(2,'light','wood',(.049,.04,-.064),(.049,.04,.064),.008),*tuple(P(2,'detail','wood',(.049,.04,z),(.101,.04,z),.005)for z in(-.05,-.025,0,.025,.05))),
'twinthinshelf68':(B(0,'dark','wood',0,0,0,.275,.028,.172),P(0,'raw','wood',(-.115,.028,0),(-.115,.217,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.217,0),.012),*tuple(B(2,'light','wood',0,y,0,.229,.016,.147)for y in(.082,.162))),
'cupappletray68':(B(0,'dark','wood',0,0,0,.294,.033,.206,.005),rel(1,'accent','ceramic',-.077,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.053),(.063,.057),(.063,.044),(.022,.032))),)),S(2,'light','wood',.071,.077,0,.043,.044,.042),P(2,'detail','wood',(.071,.119,0),(.074,.141,0),.005)),
'parallelpierbridge68':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,.134,z),.013)for x in(-.111,.111)for z in(-.061,.061)),*tuple(P(2,'light','wood',(-.134,.134,z),(.134,.134,z),.018)for z in(-.052,.052))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à deux tréteaux', 'trestletable68', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à deux cadres de façade', 'twinframecase68', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à base évasée et bouton', 'flaredknobgrip68', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à deux tiges ouvertes', 'twostemlampstand68', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à trois bandes ondulées', 'threewaveplate68', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles en arc', 'arccandlestick68', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux gorges et col étroit', 'twogroovejar68', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse haute et pastille latérale', 'highhandlecup68', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à pied large et double liseré', 'widefootplate68', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon ondulé et deux pièces', 'wavepatchpurse68', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes verticales', 'verticalweave68', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à double bague et fil en biais', 'biasdoublethread68', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture crantée et carré central', 'squareledger68', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à double corde et cachet rond', 'doubleparallelwax68', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à pied circulaire et deux brides', 'roundregisterstand68', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en trois triangles', 'triangularplanter68', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à feuilles rondes sur deux tiges', 'roundleafduopot68', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures courbes en V inversé', 'invertedvtrellis68', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux entailles courtes', 'shorttwocutloaf68', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois noix en arc', 'arcnutcake68', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et morceau de pain ovale', 'cupovalbread68', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir double et bride', 'doubletabclasp68', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert courbe et pastille oblique', 'archedbadgepurse68', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits hérissons', 'hedgehogfigure68', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois feuilles et perle', 'threeleafpin68', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits porches à deux traverses diagonales', 'diagbeamportico68', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit peigne', 'yarncombbox68', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à deux tablettes fines', 'twinthinshelf68', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et pomme', 'cupappletray68', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et poutres parallèles', 'parallelpierbridge68', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v68:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
