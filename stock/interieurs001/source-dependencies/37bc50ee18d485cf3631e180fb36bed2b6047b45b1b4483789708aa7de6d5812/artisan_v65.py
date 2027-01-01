"""Catalogue 65: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'crosspedestaltable':(B(0,'dark','wood',0,0,0,.266,.027,.169),P(0,'raw','wood',(0,.027,0),(0,.164,0),.027),*tuple(P(1,'accent','wood',(0,.055,0),(.11*cos(i),.03,.065*sin(i)),.012)for i in(0,1.57,3.1416,4.7124)),B(2,'light','wood',0,.164,0,.266,.023,.163)),
'pairfrontinlaycase':(B(0,'dark','wood',0,0,0,.273,.081,.167,.005),B(1,'raw','wood',0,.081,0,.282,.018,.175,.003),*tuple(P(2,'accent','wood',(x-.026,.055,.091),(x+.026,.055,.091),.006)for x in(-.069,.069))),
'twogroovehandle':(T(0,'raw','wood',((0,.068),(.022,.082),(.045,.044),(.073,.064),(.105,.04),(.139,.061),(.171,.046),(.205,.073))),R(1,'accent','wood',.096,.051,.041,.009),R(2,'light','wood',.163,.057,.046,.009)),
'forkedlampstand':(T(0,'raw','metal',((0,.074),(.02,.097),(.04,.023),(.183,.023))),C(1,'accent','metal',((0,.183,0),(-.066,.212,0),(-.109,.17,0)),.008),C(2,'light','metal',((0,.183,.005),(.066,.212,0),(.109,.17,0)),.008)),
'triplearcplate':(B(0,'raw','metal',0,0,0,.267,.023,.173,.005),C(1,'accent','metal',((-.106,.03,-.05),(0,.03,.065),(.106,.03,-.05)),.006),*tuple(C(2,'light','metal',((-r,.031,-.04),(0,.031,r*.65), (r,.031,-.04)),.005)for r in(.071,.041))),
'rowcandlestick':(B(0,'dark','metal',0,0,0,.272,.024,.145,.004),*tuple(P(1,'accent','metal',(x,.024,0),(x,.12,0),.013)for x in(-.084,0,.084)),*tuple(rel(2,'light','metal',x,.12,0,(R(0,'light','metal',0,.038,.026,.012),))for x in(-.084,0,.084))),
'threeglazejarlines':(T(0,'raw','ceramic',((0,.061),(.021,.097),(.081,.121),(.123,.091),(.151,.059),(.176,.066),(.176,.051),(.148,.04),(.028,.052))),R(1,'accent','glaze',.08,.124,.113,.007),R(2,'light','glaze',.118,.096,.086,.006),R(2,'light','glaze',.169,.067,.053,.006)),
'beadedcuphandle':(T(0,'raw','ceramic',((0,.054),(.02,.075),(.083,.097),(.123,.09),(.123,.076),(.084,.082),(.022,.05))),C(1,'accent','ceramic',((.085,.11,0),(.135,.139,0),(.15,.083,0),(.091,.059,0)),.009),S(2,'light','glaze',.149,.093,0,.013,.017,.013)),
'fourbandbowl':(T(0,'raw','ceramic',((0,.072),(.02,.099),(.058,.136),(.078,.142),(.078,.13),(.057,.118),(.022,.067))),R(1,'accent','glaze',.038,.119,.105,.005),R(1,'accent','glaze',.049,.131,.119,.005),R(2,'light','glaze',.059,.138,.125,.005),R(2,'light','glaze',.072,.143,.13,.005)),
'doublehandlestitch':(B(0,'raw','cloth',0,0,0,.254,.091,.168,.013),C(1,'accent','cloth',((-.106,.098,0),(-.062,.153,0),(.062,.153,0),(.106,.098,0)),.009),*tuple(P(2,'light','cloth',(-.102,.1,z),(.102,.1,z),.005)for z in(-.055,.055))),
'crossbandsloomv65':(B(0,'dark','wood',0,0,0,.278,.029,.17),P(0,'raw','wood',(-.115,.029,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.029,0),(.115,.219,0),.012),P(2,'light','cloth',(-.115,.056,0),(.115,.196,0),.009),P(2,'detail','cloth',(-.115,.196,.019),(.115,.056,.019),.009)),
'doubleknobspool':(T(0,'raw','wood',((0,.064),(.02,.08),(.034,.033),(.156,.033),(.174,.078),(.189,.078))),R(1,'accent','cloth',.064,.064,.033,.062),*tuple(S(2,'light','wood',x,.197,0,.018,.009,.018)for x in(-.039,.039))),
'diagboundbook':(B(0,'raw','cloth',0,0,0,.255,.048,.175,.004),P(1,'dark','wood',(-.118,.025,-.081),(-.118,.025,.081),.021),P(2,'accent','cloth',(-.099,.054,-.074),(.105,.054,.074),.006)),
'sidecordtripleseal':(B(0,'raw','cloth',0,0,0,.266,.03,.175,.004),P(1,'accent','cloth',(-.104,.037,-.07),(-.104,.037,.07),.005),*tuple(S(2,'light','glaze',x,.041,0,.018,.011,.018)for x in(-.07,0,.07))),
'forkregisterstand':(B(0,'dark','wood',0,0,0,.265,.029,.173),P(1,'accent','wood',(0,.029,0),(0,.122,0),.017),*tuple(P(2,'light','wood',(0,.122,0),(x,.184,0),.012)for x in(-.086,.086)),B(2,'detail','cloth',0,.184,0,.219,.023,.129,.004)),
'twindiamondplanter':(B(0,'dark','wood',0,0,0,.286,.031,.18),*tuple(P(1,'accent','wood',(x-.055,.043,0),(x,.043,-.063),.008)for x in(-.062,.062)),*tuple(P(2,'light','wood',(x,.046,-.063),(x+.055,.046,0),.008)for x in(-.062,.062)),*tuple(P(2,'detail','wood',(x-.055,.043,0),(x,.043,.063),.008)for x in(-.062,.062))),
'vleafplantpot':(T(0,'raw','ceramic',((0,.061),(.02,.089),(.088,.108),(.098,.1),(.098,.085),(.024,.055))),P(1,'accent','wood',(0,.098,0),(-.062,.205,0),.007),P(2,'light','wood',(0,.098,0),(.062,.205,0),.007),*tuple(S(2,'detail','cloth',x,.215,0,.033,.018,.028)for x in(-.062,.062))),
'vshorttrellis':(B(0,'dark','wood',0,0,0,.276,.028,.173),P(0,'raw','wood',(-.115,.028,0),(-.115,.217,0),.011),P(1,'accent','wood',(.115,.028,0),(.115,.217,0),.011),*tuple(P(2,'light','wood',(-.115,y,0),(0,y+.045,0),.007)for y in(.067,.141)),*tuple(P(2,'detail','wood',(0,y+.045,.003),(.115,y,.003),.007)for y in(.067,.141))),
'longtwocutloaf':(S(0,'raw','wood',0,.057,0,.127,.057,.081),C(1,'accent','wood',((-.092,.094,-.028),(0,.119,-.028),(.092,.094,-.028)),.004),C(2,'light','wood',((-.092,.094,.028),(0,.119,.028),(.092,.094,.028)),.004)),
'threenutstripcake':(T(0,'raw','wood',((0,.08),(.022,.118),(.061,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.009),*tuple(S(2,'light','wood',x,.09,0,.022,.021,.022)for x in(-.058,0,.058))),
'cuproundcheesetray':(B(0,'dark','wood',0,0,0,.294,.033,.216,.005),rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.037),(.018,.049),(.061,.054),(.061,.041),(.02,.029))),)),rel(2,'light','wood',.073,.033,0,(T(0,'light','wood',((0,.052),(.024,.054),(.026,.052))),))),
'twoloopclasp':(B(0,'raw','cloth',0,0,0,.253,.083,.162,.012),P(1,'accent','cloth',(-.106,.092,0),(.106,.092,0),.008),*tuple(rel(2,'light','metal',x,.097,0,(R(0,'light','metal',0,.023,.015,.008),))for x in(-.065,.065))),
'overlayarcpurse':(B(0,'raw','cloth',0,0,0,.265,.092,.169,.013),C(1,'accent','cloth',((-.105,.1,0),(0,.124,.052),(.105,.1,0)),.006),C(2,'light','cloth',((-.08,.103,0),(0,.118,.028),(.08,.103,0)),.006)),
'restingbearfigure':(S(0,'raw','wood',0,.048,0,.106,.048,.066),S(1,'accent','wood',-.084,.074,0,.048,.042,.044),*tuple(S(2,'light','wood',-.084,.104,z,.019,.018,.019)for z in(-.035,.035))),
'centralleafpin':(B(0,'raw','metal',0,0,0,.222,.023,.148,.005),*tuple(S(1,'accent','metal',x,.035,0,.039,.013,.023)for x in(-.053,.053)),S(2,'light','glaze',0,.049,0,.025,.019,.025)),
'upperbeamportico':(B(0,'dark','wood',0,0,0,.279,.028,.183),*tuple(P(1,'accent','wood',(x,.028,z),(x,.187,z),.012)for x in(-.113,.113)for z in(-.064,.064)),*tuple(P(2,'light','wood',(-.126,.187,z),(.126,.187,z),.01)for z in(-.064,0,.064))),
'yarnbuttonpair':(B(0,'dark','wood',0,0,0,.282,.031,.175),S(1,'accent','cloth',-.071,.077,0,.046,.046,.043),*tuple(rel(2,'light','wood',.071,.031,z,(R(0,'light','wood',0,.024,.009,.007),))for z in(-.045,.045))),
'shelfdoublelinenstand':(B(0,'dark','wood',0,0,0,.277,.028,.173),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),B(2,'light','wood',0,.041,0,.226,.018,.146),*tuple(P(2,'detail','wood',(-.115,y,0),(.115,y,0),.01)for y in(.153,.219))),
'cuproundpastry':(B(0,'dark','wood',0,0,0,.294,.033,.212,.006),rel(1,'accent','ceramic',-.073,.033,0,(T(0,'accent','ceramic',((0,.039),(.019,.054),(.059,.061),(.059,.048),(.02,.033))),)),rel(2,'light','wood',.074,.033,0,(T(0,'light','wood',((0,.046),(.021,.058),(.038,.055))),))),
'crosspierjetty':(B(0,'dark','wood',0,0,0,.288,.03,.182),P(1,'accent','wood',(-.115,.03,0),(.075,.132,0),.014),P(1,'accent','wood',(.115,.03,.023),(-.075,.132,.023),.014),B(2,'light','wood',0,.132,0,.286,.022,.172)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à pied cruciforme', 'crosspedestaltable', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à deux barrettes de façade', 'pairfrontinlaycase', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites poignées à double gorge', 'twogroovehandle', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes avec crochet double', 'forkedlampstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en trois arcs concentriques', 'triplearcplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles en rangée', 'rowcandlestick', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à une épaule et trois filets de glaçure', 'threeglazejarlines', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse à deux points et petite perle', 'beadedcuphandle', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de bols à pied bas et quatre bandes fines', 'fourbandbowl', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à poignée à couture double', 'doublehandlestitch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en X', 'crossbandsloomv65', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de fuseaux à bande fine et deux boutons', 'doubleknobspool', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à double dos et bande diagonale', 'diagboundbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et trois cachets', 'sidecordtripleseal', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux traverses en Y', 'forkregisterstand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en deux losanges', 'twindiamondplanter', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleur à deux feuilles en V', 'vleafplantpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures courtes en V', 'vshorttrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux entailles longues', 'longtwocutloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois noix et filet de sucre', 'threenutstripcake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche de fromage ronde', 'cuproundcheesetray', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride et deux passants', 'twoloopclasp', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en deux arcs superposés', 'overlayarcpurse', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits ours couchés', 'restingbearfigure', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à deux feuilles et perle centrale', 'centralleafpin', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits porches à trois traverses hautes', 'upperbeamportico', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et paire de boutons', 'yarnbuttonpair', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette et deux barres', 'shelfdoublelinenstand', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation à coupe et pâtisserie ronde', 'cuproundpastry', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et croisée', 'crosspierjetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v65:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
