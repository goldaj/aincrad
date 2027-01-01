"""Catalogue 70: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'arclegtable70':(B(0,'dark','wood',0,0,0,.273,.026,.186),*tuple(C(1,'raw','wood',((-.106,.026,z),(0,.139,z),(.106,.026,z)),.014)for z in(-.057,.057)),B(2,'light','wood',0,.139,0,.27,.025,.17)),
'starfrontcase70':(B(0,'dark','wood',0,0,0,.266,.084,.173,.005),B(1,'raw','wood',0,.084,0,.282,.021,.185,.004),*tuple(P(2,'accent','wood',(0,.048,.091),(x,.048+y,.091),.006)for x,y in((-.09,.021),(.09,.021),(-.09,-.021),(.09,-.021)))),
'triplecollargrip70':(T(0,'raw','wood',((0,.062),(.018,.083),(.04,.044),(.082,.064),(.133,.051),(.171,.043),(.197,.069))),R(1,'accent','wood',.066,.064,.053,.008),R(2,'light','wood',.11,.064,.056,.008),R(2,'detail','wood',.143,.055,.049,.008)),
'hooktraylamp70':(T(0,'raw','metal',((0,.073),(.018,.096),(.037,.024),(.185,.024))),C(1,'accent','metal',((0,.184,0),(.07,.215,0),(.115,.183,0)),.01),rel(2,'light','metal',.105,.161,0,(R(0,'light','metal',0,.038,.026,.014),))),
'fourleafplate70':(B(0,'raw','metal',0,0,0,.27,.024,.185,.004),S(1,'accent','metal',0,.04,0,.025,.015,.025),*tuple(S(2,'light','metal',.076*cos(i),.035,.056*sin(i),.033,.013,.024)for i in(0,1.5708,3.1416,4.7124))),
'commonbeamcandlestick70':(B(0,'dark','metal',0,0,0,.273,.026,.154),P(1,'accent','metal',(0,.026,0),(0,.112,0),.02),P(1,'light','metal',(-.092,.112,0),(.092,.112,0),.012),*tuple(rel(2,'detail','metal',x,.124,0,(R(0,'detail','metal',0,.037,.025,.013),))for x in(-.085,0,.085))),
'doublecollarjar70':(T(0,'raw','ceramic',((0,.064),(.02,.09),(.071,.115),(.111,.092),(.151,.056),(.168,.067),(.184,.063),(.184,.05),(.166,.045),(.027,.052))),R(1,'accent','glaze',.074,.119,.109,.006),R(2,'light','glaze',.149,.06,.052,.006),R(2,'detail','glaze',.178,.067,.054,.005)),
'doublebadgecup70':(T(0,'raw','ceramic',((0,.048),(.02,.072),(.084,.093),(.123,.085),(.123,.072),(.082,.08),(.022,.048))),C(1,'accent','ceramic',((.084,.119,0),(.131,.153,0),(.145,.097,0),(.083,.068,0)),.01),*tuple(S(2,'light','glaze',-.083,.081,z,.01,.018,.018)for z in(-.032,.032))),
'widepedestalcompote70':(T(0,'raw','ceramic',((0,.08),(.018,.094),(.045,.044),(.077,.048),(.11,.124),(.132,.137),(.132,.124),(.107,.105),(.081,.046))),R(1,'accent','glaze',.127,.138,.124,.006),*tuple(S(2,'light','glaze',.122*cos(i),.14,.122*sin(i),.012,.011,.012)for i in(0,2.0944,4.1888))),
'twinarchpurse70':(B(0,'raw','cloth',0,0,0,.253,.088,.168,.014),C(1,'accent','cloth',((-.105,.097,0),(-.052,.128,.03),(0,.098,0)),.007),C(2,'light','cloth',((0,.098,.004),(.052,.128,.034),(.105,.097,.004)),.006),S(2,'detail','metal',0,.108,0,.018,.009,.018)),
'twinveeweave70':(B(0,'dark','wood',0,0,0,.279,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(C(2,'light','cloth',((-.115,y,0),(0,y+.045,0),(.115,y,0)),.009)for y in(.071,.151))),
'fourknobspool70':(T(0,'raw','wood',((0,.063),(.019,.079),(.034,.033),(.151,.033),(.168,.078),(.186,.078))),R(1,'accent','cloth',.048,.065,.033,.08),*tuple(S(2,'light','wood',.044*cos(i),.196,.044*sin(i),.014,.01,.014)for i in(0,1.5708,3.1416,4.7124))),
'trianglebadgeledger70':(B(0,'raw','cloth',0,0,0,.258,.047,.177,.005),B(1,'dark','wood',0,.047,0,.262,.011,.18,.004),P(2,'accent','cloth',(-.108,.063,-.045),(.108,.063,-.045),.006),*tuple(P(2,'light','metal',a,b,.005)for a,b in(((-.033,.065,.027),(0,.065,.064)),((0,.065,.064),(.033,.065,.027)),((.033,.065,.027),(-.033,.065,.027))))),
'squaresealpack70':(B(0,'raw','cloth',0,0,0,.267,.031,.18,.004),P(1,'accent','cloth',(-.087,.038,-.079),(-.087,.038,.079),.006),B(2,'light','glaze',.046,.036,0,.042,.012,.042,.003)),
'tripodregister70':(B(0,'dark','wood',0,0,0,.27,.027,.174),*tuple(P(1,'accent','wood',(x,.027,z),(0,.148,0),.014)for x,z in((-.085,-.055),(.085,-.055),(0,.067))),B(2,'light','cloth',0,.148,0,.226,.025,.145,.004)),
'opentrianglesplanter70':(B(0,'dark','wood',0,0,0,.286,.031,.181),*tuple(P(1,'accent','wood',(x-.046,.043,-.063),(x,.043,.063),.008)for x in(-.079,0,.079)),*tuple(P(2,'light','wood',(x,.045,.063),(x+.046,.045,-.063),.008)for x in(-.079,0,.079)),P(2,'detail','wood',(-.138,.045,-.065),(.138,.045,-.065),.007)),
'archtrileafpot70':(T(0,'raw','ceramic',((0,.063),(.021,.087),(.091,.109),(.1,.101),(.1,.085),(.023,.055))),C(1,'accent','wood',((0,.098,0),(-.025,.154,0),(.044,.211,0)),.007),*tuple(S(2,'light','cloth',x,y,0,.028,.021,.028)for x,y in((-.057,.155),(.005,.178),(.044,.219)))),
'twocrosstrellis70':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(P(2,'light','wood',(-.115,y,0),(.115,y+.047,0),.007)for y in(.059,.143)),*tuple(P(2,'detail','wood',(-.115,y+.047,.016),(.115,y,.016),.007)for y in(.059,.143))),
'diaggrainloaf70':(S(0,'raw','wood',0,.055,0,.127,.055,.083),C(1,'accent','wood',((-.092,.094,0),(0,.116,0),(.092,.094,0)),.005),*tuple(S(2,'light','wood',x,.108,z,.013,.008,.009)for x,z in((-.055,-.035),(0,0),(.055,.035)))),
'circlefruitcake70':(T(0,'raw','wood',((0,.079),(.02,.113),(.063,.124),(.07,.113))),R(1,'accent','cloth',.07,.116,.099,.009),*tuple(S(2,'light','wood',.053*cos(i),.087,.053*sin(i),.025,.019,.025)for i in(0,2.0944,4.1888))),
'cupoblongslice70':(B(0,'dark','wood',0,0,0,.295,.032,.21,.005),rel(1,'accent','ceramic',-.074,.032,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.064,.057),(.064,.043),(.022,.031))),)),B(2,'light','wood',.075,.032,0,.095,.028,.129,.006)),
'doubleclaspstitch70':(B(0,'raw','cloth',0,0,0,.252,.083,.162,.012),*tuple(P(1,'accent','cloth',(-.104,.091,z),(.104,.091,z),.006)for z in(-.051,.051)),rel(2,'light','metal',0,.095,0,(R(0,'light','metal',0,.024,.015,.009),))),
'veepatchpurse70':(B(0,'raw','cloth',0,0,0,.264,.092,.17,.013),P(1,'accent','cloth',(-.104,.102,-.033),(0,.102,.056),.007),P(2,'light','cloth',(0,.102,.056),(.104,.102,-.033),.007),S(2,'detail','metal',0,.111,.056,.017,.007,.017)),
'restingbird70':(S(0,'raw','wood',0,.05,0,.09,.05,.058),S(1,'accent','wood',-.066,.108,0,.041,.039,.037),*tuple(S(2,'light','wood',.016,.071,z,.054,.027,.018)for z in(-.047,.047)),P(2,'detail','wood',(-.104,.108,0),(-.132,.108,0),.009)),
'leafcenterpin70':(B(0,'raw','metal',0,0,0,.223,.025,.15,.005),*tuple(S(1,'accent','metal',x,.038,0,.025,.018,.024)for x in(-.061,.061)),S(2,'light','glaze',0,.046,0,.032,.015,.022)),
'fronttriplerailportico70':(B(0,'dark','wood',0,0,0,.282,.028,.182),*tuple(P(1,'accent','wood',(x,.028,z),(x,.194,z),.012)for x in(-.115,.115)for z in(-.062,.062)),*tuple(P(2,'light','wood',(-.126,y,-.062),(.126,y,-.062),.01)for y in(.102,.15,.194))),
'yarncasebox70':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),B(2,'light','wood',.067,.031,0,.104,.04,.091,.005)),
'crosslinenstand70':(B(0,'dark','wood',0,0,0,.277,.028,.175),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),P(2,'light','wood',(-.115,.085,0),(.115,.192,0),.011),P(2,'detail','wood',(-.115,.192,.017),(.115,.085,.017),.009)),
'cuptwopastry70':(B(0,'dark','wood',0,0,0,.295,.033,.209,.005),rel(1,'accent','ceramic',-.074,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.052),(.063,.058),(.063,.044),(.022,.032))),)),*tuple(rel(2,'light','wood',.073,.033,z,(T(0,'light','wood',((0,.032),(.022,.04),(.036,.033))),))for z in(-.045,.045))),
'diagonalpierbridge70':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,h,z),.014)for x,h in((-.113,.092),(.113,.147))for z in(-.062,.062)),*tuple(P(2,'light','wood',(-.133,.092,z),(.133,.147,z),.017)for z in(-.055,.055))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à jambes en arc', 'arclegtable70', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à façade à nervures rayonnantes', 'starfrontcase70', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à collerette triple', 'triplecollargrip70', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à crochet et plateau', 'hooktraylamp70', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à quatre feuilles', 'fourleafplate70', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles et barre commune', 'commonbeamcandlestick70', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux cols et trois filets courts', 'doublecollarjar70', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse haute et double pastille', 'doublebadgecup70', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de compotiers à pied large et trois grains', 'widepedestalcompote70', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon en deux arcs et pièce centrale', 'twinarchpurse70', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en V', 'twinveeweave70', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à fil rond et quatre boutons', 'fourknobspool70', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture barrée et insigne triangulaire', 'trianglebadgeledger70', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et cachet carré', 'squaresealpack70', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à pied en trois branches', 'tripodregister70', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en trois triangles ouverts', 'opentrianglesplanter70', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à tiges en arc et trois feuilles', 'archtrileafpot70', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux croix', 'twocrosstrellis70', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à trois grains en diagonale', 'diaggrainloaf70', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois fruits sur un cercle', 'circlefruitcake70', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche oblongue', 'cupoblongslice70', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir et deux coutures', 'doubleclaspstitch70', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en V et grain', 'veepatchpurse70', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits oiseaux assis', 'restingbird70', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à deux perles et feuille centrale', 'leafcenterpin70', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à trois traverses frontales', 'fronttriplerailportico70', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit étui de rangement', 'yarncasebox70', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à deux montants et barre croisée', 'crosslinenstand70', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et deux pâtisseries', 'cuptwopastry70', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et rampe oblique', 'diagonalpierbridge70', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v70:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
