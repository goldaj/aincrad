"""Catalogue 71: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'inclinedtripod71':(B(0,'dark','wood',0,0,0,.273,.026,.186),*tuple(P(1,'raw','wood',(x,.026,z),(0,.164,0),.014)for x,z in((-.096,-.054),(.096,-.054),(0,.077))),B(2,'light','wood',0,.164,0,.27,.024,.169)),
'triplefrontarchcase71':(B(0,'dark','wood',0,0,0,.267,.083,.176,.005),B(1,'raw','wood',0,.083,0,.283,.021,.185,.004),*tuple(C(2,'accent','wood',((x-.033,.024,.091),(x,.069,.091),(x+.033,.024,.091)),.005)for x in(-.076,0,.076))),
'knobtriringgrip71':(T(0,'raw','wood',((0,.062),(.019,.084),(.042,.044),(.082,.064),(.135,.053),(.17,.043),(.195,.069))),R(1,'accent','wood',.082,.067,.057,.008),R(2,'light','wood',.145,.058,.049,.008),R(2,'detail','wood',.17,.056,.043,.007),S(2,'light','wood',0,.209,0,.025,.014,.025)),
'forklampstand71':(T(0,'raw','metal',((0,.072),(.018,.096),(.037,.024),(.132,.024))),*tuple(P(1,'accent','metal',(0,.132,0),(x,.209,0),.01)for x in(-.087,.087)),*tuple(rel(2,'light','metal',x,.209,0,(R(0,'light','metal',0,.036,.025,.014),))for x in(-.087,.087))),
'sixpetalplate71':(B(0,'raw','metal',0,0,0,.27,.024,.185,.004),S(1,'accent','metal',0,.04,0,.025,.015,.025),*tuple(S(2,'light','metal',.076*cos(i),.035,.059*sin(i),.024,.012,.02)for i in(0,1.0472,2.0944,3.1416,4.1888,5.236))),
'forkcandlestick71':(B(0,'dark','metal',0,0,0,.273,.026,.154),P(1,'accent','metal',(0,.026,0),(0,.174,0),.014),*tuple(P(1,'accent','metal',(0,.093,0),(x,.143,0),.012)for x in(-.087,.087)),*tuple(rel(2,'light','metal',x,h,0,(R(0,'light','metal',0,.037,.026,.013),))for x,h in((-.087,.143),(0,.174),(.087,.143)))),
'twocollarglazejarlines71':(T(0,'raw','ceramic',((0,.064),(.02,.09),(.071,.117),(.111,.092),(.143,.056),(.168,.065),(.184,.067),(.184,.052),(.165,.044),(.027,.052))),R(1,'accent','glaze',.074,.12,.108,.007),R(2,'light','glaze',.142,.06,.053,.006),R(2,'detail','glaze',.18,.069,.054,.005)),
'ringbeadcup71':(T(0,'raw','ceramic',((0,.048),(.02,.072),(.084,.093),(.123,.085),(.123,.072),(.082,.08),(.022,.048))),C(1,'accent','ceramic',((.083,.112,0),(.137,.135,0),(.147,.079,0),(.083,.055,0)),.01),S(2,'light','glaze',-.083,.126,0,.013,.012,.019)),
'narrowfootcompote71':(T(0,'raw','ceramic',((0,.065),(.018,.079),(.045,.037),(.081,.039),(.11,.124),(.132,.137),(.132,.124),(.107,.105),(.081,.045))),R(1,'accent','glaze',.103,.114,.101,.006),R(2,'light','glaze',.127,.138,.125,.006)),
'diagcordbadgepurse71':(B(0,'raw','cloth',0,0,0,.253,.088,.168,.014),P(1,'accent','cloth',(-.104,.097,-.061),(.104,.097,.061),.006),P(2,'light','cloth',(-.104,.099,.061),(.104,.099,-.061),.006),S(2,'detail','metal',0,.111,0,.019,.009,.019)),
'nweaveframe71':(B(0,'dark','wood',0,0,0,.279,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(P(2,'light','cloth',(-.115,y,0),(.115,y+.055,0),.009)for y in(.058,.136)),P(2,'detail','wood',(-.115,.218,.009),(.115,.218,.009),.008)),
'sideknobspool71':(T(0,'raw','wood',((0,.063),(.02,.081),(.035,.035),(.149,.035),(.168,.078),(.186,.078))),R(1,'accent','cloth',.048,.065,.035,.084),*tuple(S(2,'light','wood',x,.196,0,.017,.01,.017)for x in(-.052,.052))),
'diamondledger71':(B(0,'raw','cloth',0,0,0,.258,.047,.177,.005),B(1,'dark','wood',0,.047,0,.262,.011,.18,.004),*tuple(P(2,'accent','cloth',a,b,.005)for a,b in((((-.042,.064,0),(0,.064,.056))),(((0,.064,.056),(.042,.064,0))),(((.042,.064,0),(0,.064,-.056))),(((0,.064,-.056),(-.042,.064,0)))))),
'elongatedsealpack71':(B(0,'raw','cloth',0,0,0,.267,.031,.18,.004),P(1,'accent','cloth',(-.087,.038,-.079),(-.087,.038,.079),.006),S(2,'light','glaze',.046,.043,0,.035,.011,.018)),
'archregister71':(B(0,'dark','wood',0,0,0,.271,.027,.174),*tuple(C(1,'accent','wood',((-.106,.027,z),(0,.149,z),(.106,.027,z)),.012)for z in(-.052,.052)),B(2,'light','cloth',0,.149,0,.226,.025,.145,.004)),
'closeddiamondplanter71':(B(0,'dark','wood',0,0,0,.286,.031,.181),*tuple(P(1,'accent','wood',(x-.057,.043,0),(x,.043,-.063),.008)for x in(-.063,.063)),*tuple(P(2,'light','wood',(x,.045,-.063),(x+.057,.045,0),.008)for x in(-.063,.063)),*tuple(P(2,'detail','wood',(x+.057,.046,0),(x,.046,.063),.008)for x in(-.063,.063))),
'tallobliqueleafpot71':(T(0,'raw','ceramic',((0,.063),(.021,.087),(.091,.109),(.1,.101),(.1,.085),(.023,.055))),P(1,'accent','wood',(0,.098,0),(.012,.221,0),.008),P(2,'light','wood',(.006,.157,0),(-.051,.193,0),.007),*tuple(S(2,'detail','cloth',x,y,0,.028,.021,.028)for x,y in((-.051,.201),(.012,.228)))),
'opposedarchtrellis71':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),C(2,'light','wood',((-.115,.085,0),(0,.143,0),(.115,.085,0)),.007),C(2,'detail','wood',((-.115,.189,.012),(0,.131,.012),(.115,.189,.012)),.007)),
'offsetcutloaf71':(S(0,'raw','wood',0,.055,0,.128,.055,.083),C(1,'accent','wood',((-.09,.096,-.025),(-.028,.116,-.025),(.04,.106,-.025)),.005),C(2,'light','wood',((-.04,.106,.025),(.028,.116,.025),(.09,.096,.025)),.005)),
'diagnutcake71':(T(0,'raw','wood',((0,.079),(.02,.113),(.063,.124),(.07,.113))),R(1,'accent','cloth',.07,.116,.099,.009),*tuple(S(2,'light','wood',x,.087,z,.024,.02,.023)for x,z in((-.052,-.049),(0,0),(.052,.049)))),
'cupsquareslice71':(B(0,'dark','wood',0,0,0,.295,.032,.21,.005),rel(1,'accent','ceramic',-.074,.032,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.064,.057),(.064,.043),(.022,.031))),)),B(2,'light','wood',.075,.032,0,.105,.032,.105,.006)),
'longdoubleclasp71':(B(0,'raw','cloth',0,0,0,.252,.083,.162,.012),*tuple(P(1,'accent','cloth',(-.104,.091,z),(.104,.091,z),.007)for z in(-.039,.039)),B(2,'light','metal',.036,.095,0,.062,.01,.05,.003)),
'twobeadarcpurse71':(B(0,'raw','cloth',0,0,0,.265,.092,.17,.013),C(1,'accent','cloth',((-.104,.102,0),(0,.124,.047),(.104,.102,0)),.007),*tuple(S(2,'light','metal',x,.114,.032,.014,.008,.014)for x in(-.047,.047))),
'duckfigure71':(S(0,'raw','wood',0,.05,0,.097,.05,.06),S(1,'accent','wood',-.066,.108,0,.043,.037,.038),S(2,'light','wood',-.108,.103,0,.028,.011,.018),*tuple(S(2,'detail','wood',.015,.071,z,.052,.025,.016)for z in(-.047,.047))),
'diagleafpin71':(B(0,'raw','metal',0,0,0,.223,.025,.15,.005),*tuple(S(1,'accent','metal',x,.038,z,.031,.016,.025)for x,z in((-.055,-.035),(.055,.035))),S(2,'light','glaze',0,.047,0,.024,.018,.024)),
'crossarchportico71':(B(0,'dark','wood',0,0,0,.282,.028,.182),*tuple(P(1,'accent','wood',(x,.028,z),(x,.144,z),.012)for x in(-.115,.115)for z in(-.062,.062)),*tuple(C(2,'light','wood',((-.115,.144,z),(0,.206,-z),(.115,.144,-z)),.01)for z in(-.062,.062))),
'doublecombbox71':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),P(2,'light','wood',(.063,.04,-.064),(.063,.04,.064),.008),*tuple(P(2,'detail','wood',(.063,.04,z),(.106,.04,z),.005)for z in(-.047,-.021,.021,.047))),
'shelfdiaglinen71':(B(0,'dark','wood',0,0,0,.277,.028,.175),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),B(2,'light','wood',0,.055,0,.229,.018,.144),P(2,'detail','wood',(-.115,.11,.015),(.115,.194,.015),.009)),
'cupcakeslice71':(B(0,'dark','wood',0,0,0,.295,.033,.209,.005),rel(1,'accent','ceramic',-.074,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.052),(.063,.058),(.063,.044),(.022,.032))),)),B(2,'light','wood',.073,.033,0,.094,.043,.106,.006),P(2,'detail','cloth',(.026,.08,0),(.12,.08,0),.005)),
'threeparalleljetty71':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,.134,z),.014)for x in(-.113,.113)for z in(-.062,.062)),*tuple(P(2,'light','wood',(-.133,.134,z),(.133,.134,z),.014)for z in(-.055,0,.055))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à pied tripode incliné', 'inclinedtripod71', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à devanture à trois arcs', 'triplefrontarchcase71', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à bouton et trois anneaux', 'knobtriringgrip71', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à bras en Y', 'forklampstand71', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à six pétales', 'sixpetalplate71', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles et deux branches', 'forkcandlestick71', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux cols et trois filets de glaçure', 'twocollarglazejarlines71', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anneau latéral et grain au bord', 'ringbeadcup71', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de compotiers à pied étroit et double bague', 'narrowfootcompote71', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon en deux diagonales et pastille', 'diagcordbadgepurse71', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en N', 'nweaveframe71', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à double bague et deux boutons latéraux', 'sideknobspool71', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture barrée et losange central', 'diamondledger71', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et cachet allongé', 'elongatedsealpack71', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux jambes en arc', 'archregister71', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en deux losanges fermés', 'closeddiamondplanter71', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à tige haute et deux feuilles obliques', 'tallobliqueleafpot71', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux arcs opposés', 'opposedarchtrellis71', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux entailles décalées', 'offsetcutloaf71', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois noix en ligne oblique', 'diagnutcake71', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche carrée', 'cupsquareslice71', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir et bride double longueur', 'longdoubleclasp71', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert courbe et deux grains', 'twobeadarcpurse71', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits canards', 'duckfigure71', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à deux feuilles en diagonale', 'diagleafpin71', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à deux cintres croisés', 'crossarchportico71', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit peigne double', 'doublecombbox71', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette et deux diagonales', 'shelfdiaglinen71', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et part de gâteau', 'cupcakeslice71', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et trois poutres', 'threeparalleljetty71', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v71:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
