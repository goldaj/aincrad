"""Catalogue 72: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'crossbench72':(B(0,'dark','wood',0,0,0,.273,.026,.186),*tuple(P(1,'raw','wood',(x,.026,-.058),(x,.145,.058),.014)for x in(-.089,.089)),*tuple(P(2,'accent','wood',(x,.026,.058),(x,.145,-.058),.014)for x in(-.089,.089)),B(2,'light','wood',0,.145,0,.272,.024,.169)),
'twinfrontdiamondcase72':(B(0,'dark','wood',0,0,0,.267,.083,.176,.005),B(1,'raw','wood',0,.083,0,.283,.021,.185,.004),*tuple(P(2,'accent','wood',(x-.035,.045,.091),(x,.073,.091),.005)for x in(-.065,.065)),*tuple(P(2,'light','wood',(x,.073,.092),(x+.035,.045,.092),.005)for x in(-.065,.065)),*tuple(P(2,'detail','wood',(x+.035,.045,.093),(x,.017,.093),.005)for x in(-.065,.065))),
'asymcollargrip72':(T(0,'raw','wood',((0,.062),(.018,.083),(.04,.044),(.082,.064),(.133,.051),(.171,.043),(.197,.069))),R(1,'accent','wood',.066,.071,.053,.008),R(2,'light','wood',.151,.053,.043,.012)),
'archlampstand72':(T(0,'raw','metal',((0,.075),(.019,.094),(.039,.024),(.116,.024))),C(1,'accent','metal',((0,.116,0),(.049,.207,0),(.105,.157,0)),.011),rel(2,'light','metal',.105,.157,0,(R(0,'light','metal',0,.039,.025,.013),))),
'acornreliefplate72':(B(0,'raw','metal',0,0,0,.27,.024,.185,.004),C(1,'accent','metal',((-.106,.03,-.05),(0,.03,.063),(.106,.03,-.05)),.007),*tuple(S(2,'light','metal',x,.04,z,.022,.015,.022)for x,z in((-.064,-.008),(0,.061),(.064,-.008)))),
'veecandlestick72':(B(0,'dark','metal',0,0,0,.273,.026,.154),P(1,'accent','metal',(0,.026,0),(0,.115,0),.018),*tuple(P(1,'accent','metal',(0,.115,0),(x,.154,0),.012)for x in(-.085,.085)),*tuple(rel(2,'light','metal',x,h,0,(R(0,'light','metal',0,.037,.026,.013),))for x,h in((-.085,.154),(0,.127),(.085,.154)))),
'closedneckjar72':(T(0,'raw','ceramic',((0,.064),(.02,.09),(.071,.117),(.111,.092),(.151,.049),(.177,.055),(.184,.057),(.184,.044),(.163,.041),(.027,.052))),R(1,'accent','glaze',.074,.12,.108,.007),R(2,'light','glaze',.177,.059,.046,.006)),
'diamondhandlecup72':(T(0,'raw','ceramic',((0,.048),(.02,.072),(.084,.093),(.123,.085),(.123,.072),(.082,.08),(.022,.048))),C(1,'accent','ceramic',((.083,.112,0),(.138,.136,0),(.153,.087,0),(.083,.055,0)),.01),P(2,'light','glaze',(-.075,.035,0),(-.082,.102,0),.006)),
'quartetcompote72':(T(0,'raw','ceramic',((0,.081),(.017,.095),(.045,.044),(.081,.039),(.11,.124),(.132,.137),(.132,.124),(.107,.105),(.081,.045))),R(1,'accent','glaze',.127,.138,.125,.006),*tuple(S(2,'light','glaze',.122*cos(i),.14,.122*sin(i),.011,.011,.011)for i in(0,1.5708,3.1416,4.7124))),
'triplearchpurse72':(B(0,'raw','cloth',0,0,0,.253,.088,.168,.014),C(1,'accent','cloth',((-.105,.097,0),(-.07,.116,.029),(-.035,.097,0)),.006),*tuple(C(2,'light','cloth',((x-.035,.097,0),(x,.116,.029),(x+.035,.097,0)),.006)for x in(0,.07))),
'diamondweave72':(B(0,'dark','wood',0,0,0,.279,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(C(2,'light','cloth',((-.115,y,0),(0,y+.045,0),(.115,y,0)),.009)for y in(.071,.151)),C(2,'detail','cloth',((-.115,.142,.017),(0,.097,.017),(.115,.142,.017)),.008)),
'tripleknobspool72':(T(0,'raw','wood',((0,.063),(.02,.081),(.035,.035),(.149,.035),(.168,.078),(.186,.078))),R(1,'accent','cloth',.048,.065,.035,.084),*tuple(S(2,'light','wood',.048*cos(i),.196,.048*sin(i),.015,.01,.015)for i in(0,2.0944,4.1888))),
'veebadgeledger72':(B(0,'raw','cloth',0,0,0,.258,.047,.177,.005),B(1,'dark','wood',0,.047,0,.262,.011,.18,.004),P(2,'accent','cloth',(-.108,.063,-.045),(.108,.063,-.045),.006),P(2,'light','metal',(-.043,.065,.018),(0,.065,.066),.006),P(2,'detail','metal',(0,.065,.066),(.043,.065,.018),.006)),
'twosealpack72':(B(0,'raw','cloth',0,0,0,.267,.031,.18,.004),*tuple(P(1,'accent','cloth',(x,.038,-.079),(x,.038,.079),.006)for x in(-.065,.065)),*tuple(S(2,'light','glaze',x,.043,0,.018,.011,.018)for x in(-.03,.03))),
'roundregisterback72':(T(0,'dark','wood',((0,.082),(.018,.101),(.034,.024),(.132,.024))),B(1,'accent','wood',0,.132,0,.219,.026,.143,.004),*tuple(P(2,'light','cloth',(x,.162,-.056),(x,.162,.056),.007)for x in(-.074,.074))),
'chevronborderplanter72':(B(0,'dark','wood',0,0,0,.286,.031,.181),*tuple(P(1,'accent','wood',(x-.055,.043,-.063),(x,.043,.063),.008)for x in(-.063,.063)),*tuple(P(2,'light','wood',(x,.045,.063),(x+.055,.045,-.063),.008)for x in(-.063,.063)),P(2,'detail','wood',(-.138,.046,.064),(.138,.046,.064),.007)),
'unequalstemleafpot72':(T(0,'raw','ceramic',((0,.063),(.021,.087),(.091,.109),(.1,.101),(.1,.085),(.023,.055))),P(1,'accent','wood',(0,.098,0),(-.036,.176,0),.008),P(2,'light','wood',(0,.098,0),(.057,.215,0),.008),*tuple(S(2,'detail','cloth',x,y,0,.029,.021,.028)for x,y in((-.036,.183),(.057,.223)))),
'stackedtriangle72':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(C(2,'light','wood',((-.115,y,0),(0,y+.046,0),(.115,y,0)),.007)for y in(.064,.145)),*tuple(P(2,'detail','wood',(-.115,y,.012),(.115,y,.012),.007)for y in(.064,.145))),
'fourshortcutloaf72':(S(0,'raw','wood',0,.055,0,.128,.055,.083),*tuple(P(1,'accent','wood',(x-.02,.108,-.023),(x+.02,.108,-.023),.004)for x in(-.05,.05)),*tuple(P(2,'light','wood',(x-.02,.108,.023),(x+.02,.108,.023),.004)for x in(-.05,.05))),
'centraldotcake72':(T(0,'raw','wood',((0,.079),(.02,.113),(.063,.124),(.07,.113))),R(1,'accent','cloth',.07,.116,.099,.009),*tuple(S(2,'light','wood',.05*cos(i),.087,.05*sin(i),.023,.02,.023)for i in(0,2.0944,4.1888)),S(2,'detail','cloth',0,.079,0,.014,.009,.014)),
'cuptwosquaretray72':(B(0,'dark','wood',0,0,0,.295,.032,.21,.005),rel(1,'accent','ceramic',-.074,.032,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.064,.057),(.064,.043),(.022,.031))),)),*tuple(B(2,'light','wood',.075,.032,z,.072,.022,.07,.005)for z in(-.046,.046))),
'crossclasp72':(B(0,'raw','cloth',0,0,0,.252,.083,.162,.012),P(1,'accent','cloth',(-.104,.091,-.05),(.104,.091,.05),.007),P(2,'light','cloth',(-.104,.093,.05),(.104,.093,-.05),.007),rel(2,'detail','metal',0,.099,0,(R(0,'detail','metal',0,.024,.015,.009),))),
'threebeadarc72':(B(0,'raw','cloth',0,0,0,.265,.092,.17,.013),C(1,'accent','cloth',((-.104,.102,0),(0,.124,.047),(.104,.102,0)),.007),*tuple(S(2,'light','metal',x,.114,.032,.013,.008,.013)for x in(-.052,0,.052))),
'catfigure72':(S(0,'raw','wood',0,.059,0,.059,.059,.052),S(1,'accent','wood',-.013,.132,0,.041,.039,.037),*tuple(S(2,'light','wood',-.015,.176,z,.014,.023,.013)for z in(-.024,.024)),C(2,'detail','wood',((.04,.034,0),(.081,.046,.04),(.111,.061,.058)),.015)),
'obliqueleafpin72':(B(0,'raw','metal',0,0,0,.223,.025,.15,.005),S(1,'accent','metal',0,.041,-.028,.03,.015,.023),*tuple(S(2,'light','glaze',x,.045,.029,.019,.016,.019)for x in(-.061,0,.061))),
'archchevronportico72':(B(0,'dark','wood',0,0,0,.282,.028,.182),*tuple(P(1,'accent','wood',(x,.028,z),(x,.144,z),.012)for x in(-.115,.115)for z in(-.062,.062)),*tuple(C(2,'light','wood',((-.115,.144,z),(0,.206,z),(.115,.144,z)),.01)for z in(-.062,.062)),P(2,'detail','wood',(0,.206,-.062),(.115,.144,.062),.01)),
'barredcasebox72':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),B(2,'light','wood',.067,.031,0,.104,.04,.091,.005),*tuple(P(2,'detail','wood',(.028,.075,z),(.105,.075,z),.004)for z in(-.025,.025))),
'shelftwodiaglinen72':(B(0,'dark','wood',0,0,0,.277,.028,.175),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),B(2,'light','wood',0,.055,0,.229,.018,.144),*tuple(P(2,'detail','wood',(-.115,y,.015),(.115,y+.043,.015),.009)for y in(.105,.17))),
'pearcuptreat72':(B(0,'dark','wood',0,0,0,.295,.033,.209,.005),rel(1,'accent','ceramic',-.074,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.052),(.063,.058),(.063,.044),(.022,.032))),)),rel(2,'light','wood',.073,.033,0,(T(0,'light','wood',((0,.033),(.025,.049),(.058,.034),(.083,.018),(.09,.012))),)),P(2,'detail','wood',(.073,.123,0),(.076,.143,0),.005)),
'highguardjetty72':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,.151,z),.014)for x in(-.113,.113)for z in(-.062,.062)),B(2,'light','wood',0,.076,0,.284,.021,.168),*tuple(P(2,'detail','wood',(-.133,.151,z),(.133,.151,z),.012)for z in(-.062,.062))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux supports en X', 'crossbench72', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à devanture à deux losanges', 'twinfrontdiamondcase72', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à collerette asymétrique', 'asymcollargrip72', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à bras en arc', 'archlampstand72', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à deux branches et trois glands', 'acornreliefplate72', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles et barre en V', 'veecandlestick72', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à col fermé et deux anneaux de glaçure', 'closedneckjar72', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse en losange et nervure', 'diamondhandlecup72', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de compotiers à pied large et quatre grains', 'quartetcompote72', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon en trois arcs courbes', 'triplearchpurse72', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en losange', 'diamondweave72', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à fil rond et trois pastilles', 'tripleknobspool72', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture barrée et insigne en V', 'veebadgeledger72', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à double corde et deux petits cachets', 'twosealpack72', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à pied circulaire et dossier double', 'roundregisterback72', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en deux chevrons et bordure', 'chevronborderplanter72', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à deux tiges de longueurs différentes', 'unequalstemleafpot72', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux triangles étagés', 'stackedtriangle72', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à quatre entailles courtes', 'fourshortcutloaf72', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois noix et point central', 'centraldotcake72', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et deux petites tranches carrées', 'cuptwosquaretray72', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir et double bride croisée', 'crossclasp72', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en arc et trois grains', 'threebeadarc72', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits chats assis', 'catfigure72', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles et feuille oblique', 'obliqueleafpin72', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à deux cintres et chevrons', 'archchevronportico72', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit étui à barrettes', 'barredcasebox72', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette et deux barres obliques', 'shelftwodiaglinen72', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et une poire', 'pearcuptreat72', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et rambarde haute', 'highguardjetty72', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v72:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
