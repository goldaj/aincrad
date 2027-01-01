"""Catalogue 64: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'upperbracebench':(B(0,'dark','wood',0,0,0,.285,.027,.169),*tuple(P(0,'raw','wood',(x,.027,z),(x,.136,z),.012)for x in(-.112,.112)for z in(-.055,.055)),B(1,'accent','wood',0,.136,0,.276,.021,.164),*tuple(P(2,'light','wood',(-.112,.113,z),(.112,.113,z),.01)for z in(-.055,.055))),
'twodiscbox':(B(0,'dark','wood',0,0,0,.272,.081,.167,.005),B(1,'raw','wood',0,.081,0,.282,.018,.175,.003),*tuple(rel(2,'accent','wood',x,.099,0,(R(0,'accent','wood',0,.042,.034,.006),))for x in(-.072,.072))),
'asymbulbcolumn':(T(0,'raw','wood',((0,.073),(.023,.081),(.046,.044),(.082,.069),(.115,.042),(.169,.06),(.203,.073))),R(1,'accent','wood',.111,.05,.042,.009),R(2,'light','wood',.19,.075,.065,.009)),
'dualringstand':(T(0,'raw','metal',((0,.074),(.02,.097),(.04,.023),(.183,.023))),C(1,'accent','metal',tuple((-.057+.04*cos(i*pi/8),.169+.043*sin(i*pi/8),0)for i in range(16)),.007),C(2,'light','metal',tuple((.057+.04*cos(i*pi/8),.169+.043*sin(i*pi/8),0)for i in range(16)),.007)),
'threesemicircleplate':(B(0,'raw','metal',0,0,0,.266,.023,.174,.005),*tuple(C(1,'accent','metal',((x-.031,.031,-.04),(x,.031,.013),(x+.031,.031,-.04)),.006)for x in(-.07,0)),C(2,'light','metal',((.039,.031,-.04),(.07,.031,.013),(.101,.031,-.04)),.006)),
'doublepostcuprest':(B(0,'dark','metal',0,0,0,.258,.025,.146,.004),P(0,'raw','metal',(-.089,.025,0),(-.089,.147,0),.013),P(1,'accent','metal',(.089,.025,0),(.089,.147,0),.013),*tuple(rel(2,'light','metal',x,.147,0,(R(0,'light','metal',0,.041,.028,.012),))for x in(-.089,.089))),
'centrebandjar':(T(0,'raw','ceramic',((0,.061),(.021,.097),(.081,.123),(.122,.091),(.15,.06),(.175,.068),(.175,.052),(.149,.04),(.028,.052))),R(1,'accent','glaze',.081,.125,.113,.008),R(2,'light','glaze',.121,.093,.083,.008)),
'lowloopbuttoncup':(T(0,'raw','ceramic',((0,.054),(.02,.075),(.083,.097),(.123,.091),(.123,.076),(.084,.082),(.022,.05))),C(1,'accent','ceramic',((.09,.088,0),(.146,.086,0),(.145,.044,0),(.08,.036,0)),.01),S(2,'light','glaze',.144,.069,0,.014,.017,.013)),
'triplelineddish':(T(0,'raw','ceramic',((0,.087),(.022,.108),(.054,.141),(.069,.145),(.069,.13),(.05,.118),(.022,.08))),R(1,'accent','glaze',.054,.143,.13,.006),R(2,'light','glaze',.063,.146,.131,.006)),
'twoarchstrapbag':(B(0,'raw','cloth',0,0,0,.253,.091,.169,.014),C(1,'accent','cloth',((-.106,.099,-.038),(-.062,.147,-.038),(.062,.147,-.038),(.106,.099,-.038)),.008),C(2,'light','cloth',((-.106,.099,.038),(-.062,.147,.038),(.062,.147,.038),(.106,.099,.038)),.008)),
'reversebandloom':(B(0,'dark','wood',0,0,0,.278,.029,.17),P(0,'raw','wood',(-.115,.029,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.029,0),(.115,.219,0),.012),*tuple(P(2,'light','cloth',(-.115,y+.035,0),(.115,y,0),.007)for y in(.064,.142))),
'buttonspindle':(T(0,'raw','wood',((0,.064),(.02,.081),(.034,.033),(.154,.033),(.176,.079),(.19,.079))),R(1,'accent','cloth',.045,.065,.034,.098),S(2,'light','wood',0,.202,0,.02,.012,.02)),
'dualboundsealbook':(B(0,'raw','cloth',0,0,0,.255,.048,.175,.004),B(1,'dark','wood',0,.048,0,.267,.012,.185,.003),*tuple(P(2,'accent','cloth',(-.118,.068,z),(.118,.068,z),.005)for z in(-.046,.046)),S(2,'detail','glaze',0,.071,0,.019,.01,.019)),
'triangledletterpack':(B(0,'raw','cloth',0,0,0,.266,.03,.175,.004),P(1,'accent','cloth',(-.11,.037,-.07),(0,.037,.07),.005),P(2,'light','cloth',(0,.04,.07),(.11,.04,-.07),.005),P(2,'detail','cloth',(-.11,.037,-.07),(.11,.037,-.07),.005)),
'crossregisterstand':(B(0,'dark','wood',0,0,0,.264,.029,.173),P(1,'accent','wood',(-.108,.029,0),(.108,.177,0),.013),P(1,'accent','wood',(.108,.029,.022),(-.108,.177,.022),.013),B(2,'light','wood',0,.177,0,.239,.019,.149)),
'twobandplanter':(B(0,'dark','wood',0,0,0,.286,.031,.18),*tuple(B(1,'accent','wood',0,.031,z,.28,.05,.016)for z in(-.041,.041)),*tuple(S(2,'light','cloth',x,.059,0,.028,.028,.027)for x in(-.085,0,.085))),
'shortforkpot':(T(0,'raw','ceramic',((0,.061),(.02,.088),(.088,.108),(.098,.099),(.098,.085),(.024,.055))),P(1,'accent','wood',(0,.098,0),(-.046,.189,0),.007),P(2,'light','wood',(0,.098,0),(.046,.189,0),.007),*tuple(S(2,'detail','cloth',x,.199,0,.027,.02,.027)for x in(-.046,.046))),
'pairedarchlattice':(B(0,'dark','wood',0,0,0,.277,.028,.174),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.011),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.011),*tuple(C(2,'light','wood',((x-.054,.056,0),(x,.17,0),(x+.054,.056,0)),.007)for x in(-.057,.057))),
'offsetcutloaf':(S(0,'raw','wood',0,.058,0,.126,.058,.081),C(1,'accent','wood',((-.098,.094,-.032),(-.07,.111,0),(-.042,.118,.032)),.005),C(2,'light','wood',((.042,.118,-.032),(.07,.111,0),(.098,.094,.032)),.005)),
'creamtripletcake':(T(0,'raw','wood',((0,.08),(.022,.118),(.061,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.008),*tuple(S(2,'light','cloth',.058*cos(i),.095,.058*sin(i),.025,.026,.025)for i in(0,2.1,4.2))),
'cupobliqueslices':(B(0,'dark','wood',0,0,0,.294,.033,.216,.005),rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.037),(.018,.049),(.061,.054),(.061,.041),(.02,.029))),)),*tuple(P(2,'light','wood',(.031,.057,z-.021),(.109,.057,z+.021),.023)for z in(-.048,.048))),
'dualsnapcase':(B(0,'raw','cloth',0,0,0,.253,.083,.163,.012),*tuple(P(1,'accent','cloth',(x,.092,-.069),(x,.092,.069),.008)for x in(-.052,.052)),S(2,'light','metal',0,.095,0,.018,.008,.018)),
'doublearchfoldpurse':(B(0,'raw','cloth',0,0,0,.266,.092,.169,.013),C(1,'accent','cloth',((-.108,.101,-.047),(0,.125,-.025),(.108,.101,-.047)),.006),C(2,'light','cloth',((-.108,.101,.047),(0,.125,.025),(.108,.101,.047)),.006)),
'seatedcatfigure':(S(0,'raw','wood',0,.067,0,.062,.067,.048),S(1,'accent','wood',-.008,.151,0,.048,.045,.039),*tuple(P(2,'light','wood',(x,.181,0),(x,.216,0),.012)for x in(-.035,.019)),C(2,'detail','wood',((.045,.05,0),(.084,.064,0),(.106,.108,0)),.014)),
'trianglepearlpin':(T(0,'raw','metal',((0,.072),(.018,.099),(.023,.099))),P(1,'accent','metal',(-.064,.031,-.035),(0,.031,.06),.007),P(1,'accent','metal',(0,.034,.06),(.064,.034,-.035),.007),*tuple(S(2,'light','glaze',x,.049,z,.018,.018,.018)for x,z in((-.064,-.035),(0,.06),(.064,-.035)))),
'crossroofpavilion':(B(0,'dark','wood',0,0,0,.279,.028,.184),*tuple(P(1,'accent','wood',(x,.028,z),(x,.19,z),.012)for x in(-.113,.113)for z in(-.064,.064)),P(2,'light','wood',(-.126,.19,-.072),(.126,.19,.072),.01),P(2,'detail','wood',(-.126,.208,.072),(.126,.208,-.072),.01)),
'yarnbobbinbox':(B(0,'dark','wood',0,0,0,.282,.032,.176),S(1,'accent','cloth',-.072,.077,0,.045,.045,.043),rel(2,'light','wood',.073,.032,0,(T(0,'light','wood',((0,.041),(.018,.052),(.029,.029),(.101,.029),(.12,.052))),))),
'dualsupportlinenrack':(B(0,'dark','wood',0,0,0,.277,.028,.175),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),P(2,'light','wood',(-.115,.219,0),(.115,.219,0),.01),*tuple(P(2,'detail','wood',(x,.028,.069),(x,.118,0),.008)for x in(-.115,.115))),
'cuprollpairtray':(B(0,'dark','wood',0,0,0,.292,.033,.213,.005),rel(1,'accent','ceramic',-.073,.033,0,(T(0,'accent','ceramic',((0,.039),(.02,.054),(.061,.061),(.061,.048),(.021,.033))),)),*tuple(S(2,'light','wood',.073,.066,z,.042,.033,.033)for z in(-.047,.047))),
'crossrailjetty':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,.126,z),.012)for x in(-.115,.115)for z in(-.065,.065)),B(2,'light','wood',0,.126,0,.285,.02,.169),*tuple(P(2,'detail','wood',(-.115,.15,z),(.115,.2,z),.009)for z in(-.065,.065))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux traverses hautes', 'upperbracebench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à couvercle à deux motifs ronds', 'twodiscbox', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites colonnes à deux renflements asymétriques', 'asymbulbcolumn', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à double anneau', 'dualringstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en trois demi-cercles', 'threesemicircleplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de supports de coupelles à double tige', 'doublepostcuprest', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux bandes à relief central', 'centrebandjar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anses basses et bouton décoratif', 'lowloopbuttoncup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à double rebord et trois rainures', 'triplelineddish', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à poignée à deux rubans latéraux', 'twoarchstrapbag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en biais inversé', 'reversebandloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à filet et bouton haut', 'buttonspindle', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à double bande transversale et cachet', 'dualboundsealbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à cordon en deux triangles', 'triangledletterpack', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux appuis en X', 'crossregisterstand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en deux bandes', 'twobandplanter', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleur à deux branches courtes', 'shortforkpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillis à nervures en deux arcs jumelés', 'pairedarchlattice', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux entailles décalées', 'offsetcutloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois boules de crème', 'creamtripletcake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et deux petites tranches obliques', 'cupobliqueslices', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride double et bouton', 'dualsnapcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double pli en arc', 'doublearchfoldpurse', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits chats assis', 'seatedcatfigure', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles en triangle', 'trianglepearlpin', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de pavillons à poutres entrecroisées', 'crossroofpavilion', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à accessoires avec pelote et bobine', 'yarnbobbinbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à barre et double pied de renfort', 'dualsupportlinenrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation à coupe et deux petits pains', 'cuprollpairtray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux rambardes croisées', 'crossrailjetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v64:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
