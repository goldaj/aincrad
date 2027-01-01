"""Catalogue 60: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'backbracebench':(B(0,'dark','wood',0,0,0,.285,.027,.169),*tuple(P(0,'raw','wood',(x,.027,z),(x,.128,z),.012)for x in(-.111,.111)for z in(-.05,.05)),B(1,'accent','wood',0,.128,0,.275,.021,.154),P(2,'light','wood',(-.111,.081,-.05),(.111,.081,-.05),.011)),
'doublelidrailcase':(B(0,'dark','wood',0,0,0,.273,.08,.165,.005),B(1,'raw','wood',0,.08,0,.283,.017,.175,.003),*tuple(P(2,'accent','wood',(x,.103,-.063),(x,.103,.063),.008)for x in(-.101,.101))),
'groovedstoolfoot':(T(0,'raw','wood',((0,.067),(.019,.087),(.04,.04),(.102,.045),(.153,.056),(.204,.057))),C(1,'accent','wood',tuple((.047*cos(i*pi/6),.065+.005*i,.047*sin(i*pi/6))for i in range(13)),.005),R(2,'light','wood',.179,.06,.052,.009)),
'twinpolebasketstand':(B(0,'dark','metal',0,0,0,.252,.023,.153,.004),P(0,'raw','metal',(-.098,.023,0),(-.098,.218,0),.011),P(1,'accent','metal',(.098,.023,0),(.098,.218,0),.011),P(2,'light','metal',(-.098,.218,0),(.098,.218,0),.009)),
'fourarchplate':(B(0,'raw','metal',0,0,0,.265,.022,.172,.004),*tuple(C(1,'accent','metal',((x-.045,.03,-.046),(x,.03,-.008),(x+.045,.03,-.046)),.005)for x in(-.061,.061)),*tuple(C(2,'light','metal',((x-.045,.03,.046),(x,.03,.008),(x+.045,.03,.046)),.005)for x in(-.061,.061))),
'threebowcandlestand':(T(0,'raw','metal',((0,.075),(.02,.096),(.042,.023),(.146,.023))),*tuple(C(1,'accent','metal',((.024*cos(i),.085,.024*sin(i)),(.086*cos(i),.113,.086*sin(i)),(.064*cos(i),.148,.064*sin(i))),.007)for i in(0,2.1,4.2)),R(2,'light','metal',.146,.074,.059,.012)),
'curvneckbasejar':(T(0,'raw','ceramic',((0,.062),(.022,.095),(.081,.122),(.12,.087),(.151,.049),(.176,.071),(.176,.056),(.151,.036),(.026,.054))),R(1,'accent','glaze',.02,.101,.088,.007),R(2,'light','glaze',.169,.073,.057,.007)),
'twocurvehandlecup':(T(0,'raw','ceramic',((0,.054),(.018,.075),(.089,.096),(.121,.09),(.121,.076),(.089,.083),(.022,.05))),C(1,'accent','ceramic',((.083,.112,0),(.131,.135,0),(.148,.089,0),(.1,.063,0)),.01),C(2,'light','glaze',((.1,.063,0),(.126,.04,0),(.09,.038,0)),.007)),
'fourdotdish':(T(0,'raw','ceramic',((0,.083),(.02,.11),(.053,.141),(.067,.141),(.067,.125),(.048,.116),(.02,.076))),R(1,'accent','glaze',.06,.144,.127,.006),*tuple(S(2,'light','glaze',.122*cos(i*pi/2),.073,.122*sin(i*pi/2),.015,.009,.013)for i in range(4))),
'threepiecepouch':(B(0,'raw','cloth',0,0,0,.253,.091,.168,.013),C(1,'accent','cloth',((-.106,.098,0),(-.064,.151,0),(0,.163,0)),.009),C(2,'light','cloth',((0,.163,.003),(.064,.151,.003),(.106,.098,.003)),.009)),
'verticaltwinbandloom':(B(0,'dark','wood',0,0,0,.275,.027,.17),P(0,'raw','wood',(-.115,.027,0),(-.115,.216,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.216,0),.012),*tuple(P(2,'light','cloth',(x,.05,0),(x,.216,0),.006)for x in(-.055,.055)),P(2,'detail','wood',(-.115,.216,0),(.115,.216,0),.011)),
'doublebraidspindle':(T(0,'raw','wood',((0,.067),(.023,.08),(.043,.029),(.154,.029),(.177,.059),(.194,.041))),R(1,'accent','cloth',.055,.064,.03,.035),R(2,'light','cloth',.105,.064,.03,.035)),
'doublebindingridge':(B(0,'raw','cloth',0,0,0,.257,.047,.175,.003),P(1,'dark','wood',(-.12,.025,-.08),(-.12,.025,.08),.023),*tuple(P(2,'accent','cloth',(-.139,.05,z),(-.095,.05,z),.006)for z in(-.049,.049))),
'diagsealedbundle':(B(0,'raw','cloth',0,0,0,.266,.03,.174,.004),P(1,'accent','cloth',(-.111,.037,-.07),(.111,.037,.07),.006),S(2,'light','glaze',.033,.048,.021,.025,.012,.023)),
'headernotestand':(B(0,'dark','wood',0,0,0,.266,.027,.171),P(1,'accent','wood',(-.109,.027,0),(-.109,.206,0),.012),P(1,'accent','wood',(.109,.027,0),(.109,.206,0),.012),B(2,'light','cloth',0,.17,0,.215,.036,.027,.003)),
'triplecellhandletray':(B(0,'dark','wood',0,0,0,.284,.031,.18),*tuple(B(1,'accent','wood',x,.031,0,.017,.057,.157)for x in(-.047,.047)),C(2,'light','wood',((-.115,.031,0),(-.079,.145,0),(.079,.145,0),(.115,.031,0)),.011)),
'archleafpot':(T(0,'raw','ceramic',((0,.062),(.022,.089),(.087,.106),(.101,.099),(.101,.085),(.026,.055))),C(1,'accent','wood',((0,.101,0),(-.04,.17,0),(-.079,.185,0)),.007),C(2,'light','wood',((0,.101,0),(.04,.17,0),(.079,.185,0)),.007),S(2,'detail','cloth',.079,.197,0,.035,.021,.028)),
'twinarchtrellis':(B(0,'dark','wood',0,0,0,.277,.028,.174),P(0,'raw','wood',(-.115,.028,0),(-.115,.217,0),.011),P(1,'accent','wood',(.115,.028,0),(.115,.217,0),.011),*tuple(C(2,'light','wood',((-.115,y,0),(0,y+.045,0),(.115,y,0)),.008)for y in(.097,.168))),
'trileafloaf':(S(0,'raw','wood',0,.057,0,.126,.057,.08),C(1,'accent','wood',((-.092,.093,0),(-.037,.117,0),(.033,.117,0),(.092,.093,0)),.005),*tuple(C(2,'light','wood',((x-.027,.109,0),(x,.116,.032),(x+.027,.109,0)),.004)for x in(-.055,0,.055))),
'twinfruitrowscake':(T(0,'raw','wood',((0,.079),(.022,.118),(.058,.123),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.009),*tuple(S(2,'light','cloth',x,.091,z,.021,.02,.014)for x in(-.046,.046)for z in(-.045,.045))),
'roundcutbuntray':(B(0,'dark','wood',0,0,0,.294,.033,.212,.006),rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.035),(.018,.049),(.062,.054),(.062,.041),(.02,.029))),)),S(2,'light','wood',.071,.066,0,.048,.033,.046),C(2,'detail','wood',((.04,.093,0),(.071,.104,0),(.102,.093,0)),.004)),
'triloopcase':(B(0,'raw','cloth',0,0,0,.253,.082,.163,.012),P(1,'accent','cloth',(-.102,.091,0),(.102,.091,0),.008),*tuple(rel(2,'light','metal',x,.095,0,(R(0,'light','metal',0,.019,.012,.007),))for x in(-.073,0,.073))),
'wflappouch':(B(0,'raw','cloth',0,0,0,.266,.092,.166,.012),C(1,'accent','cloth',((-.111,.1,.041),(-.057,.124,.021),(0,.1,.041)),.007),C(2,'light','cloth',((0,.1,.044),(.057,.124,.021),(.111,.1,.041)),.007)),
'owldotfigure':(S(0,'raw','wood',0,.068,0,.067,.068,.052),S(1,'accent','wood',0,.145,0,.057,.053,.048),*tuple(S(2,'light','glaze',x,.154,.043,.018,.018,.01)for x in(-.025,.025))),
'fourpointstarbrooch':(T(0,'raw','metal',((0,.072),(.018,.099),(.023,.099))),*tuple(P(1,'accent','metal',(0,.03,0),(.08*cos(i),.03,.08*sin(i)),.006)for i in(0,1.5708,3.1416,4.7124)),*tuple(S(2,'light','glaze',.066*cos(i),.047,.066*sin(i),.016,.016,.016)for i in(0,1.5708,3.1416,4.7124))),
'skewedbeamkiosk':(B(0,'dark','wood',0,0,0,.274,.028,.181),*tuple(P(1,'accent','wood',(x,.028,z),(x,.171,z),.011)for x in(-.11,.11)for z in(-.062,.062)),P(2,'light','wood',(-.12,.171,-.062),(.12,.215,.062),.011),P(2,'light','wood',(-.12,.215,.062),(.12,.171,-.062),.011)),
'ribbonballbox':(B(0,'dark','wood',0,0,0,.282,.031,.176),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),C(2,'light','cloth',((.039,.035,-.065),(.095,.071,-.02),(.039,.035,.032),(.106,.055,.065)),.011)),
'lowershelflinenrack':(B(0,'dark','wood',0,0,0,.277,.027,.17),P(0,'raw','wood',(-.115,.027,0),(-.115,.214,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.214,0),.012),B(2,'light','wood',0,.072,0,.226,.02,.146),P(2,'detail','wood',(-.115,.214,0),(.115,.214,0),.01)),
'crossspoonmealtray':(B(0,'dark','wood',0,0,0,.293,.032,.214,.005),rel(1,'accent','ceramic',-.071,.032,0,(T(0,'accent','ceramic',((0,.039),(.02,.054),(.06,.061),(.06,.048),(.022,.033))),)),P(2,'light','wood',(.035,.041,-.06),(.111,.041,.046),.006),P(2,'light','wood',(.035,.049,.056),(.111,.049,-.05),.006),S(2,'detail','wood',.111,.041,.046,.018,.009,.025)),
'doublebenchjetty':(B(0,'dark','wood',0,0,0,.288,.029,.181),*tuple(P(1,'accent','wood',(x,.029,z),(x,.118,z),.012)for x in(-.116,.116)for z in(-.062,.062)),B(2,'light','wood',0,.118,0,.285,.02,.172),*tuple(B(2,'detail','wood',x,.15,0,.053,.018,.129)for x in(-.088,.088))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à traverse arrière', 'backbracebench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à couvercle et deux baguettes latérales', 'doublelidrailcase', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de pieds de tabouret à gorge spiralée', 'groovedstoolfoot', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour petits paniers à tige double', 'twinpolebasketstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en quatre arcs', 'fourarchplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de porte-bougies à trois barres courbes', 'threebowcandlestand', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à col incurvé et anneau de base', 'curvneckbasejar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse à deux courbes', 'twocurvehandlecup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à collerette à quatre pastilles', 'fourdotdish', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à poignée à trois segments', 'threepiecepouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes verticales', 'verticaltwinbandloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de fuseaux à deux tresses et embout arrondi', 'doublebraidspindle', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à dos à deux reliefs', 'doublebindingridge', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à lien oblique et cire ronde', 'diagsealedbundle', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de présentoirs à tablettes à bandeau haut', 'headernotestand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à trois casiers et poignée', 'triplecellhandletray', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleur à deux feuilles en arc', 'archleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillis à deux voûtes', 'twinarchtrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à motif de trois feuilles', 'trileafloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de gâteaux à deux rangées de fruits ovalisés', 'twinfruitrowscake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et petit pain rond fendu', 'roundcutbuntray', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride à trois passants', 'triloopcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à rabat en W', 'wflappouch', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de chouettes à yeux ronds', 'owldotfigure', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches en étoile à quatre perles', 'fourpointstarbrooch', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de kiosques à deux poutres biaisées', 'skewedbeamkiosk', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de coffrets à pelotes et rubans', 'ribbonballbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette basse et barre haute', 'lowershelflinenrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à coupe et deux petites cuillères croisées', 'crossspoonmealtray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux banquettes', 'doublebenchjetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v60:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
