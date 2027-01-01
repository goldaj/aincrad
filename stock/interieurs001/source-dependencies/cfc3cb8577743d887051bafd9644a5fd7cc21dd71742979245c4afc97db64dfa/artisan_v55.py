"""Catalogue 55: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'diagonalbraceshelf':(B(0,'dark','wood',0,0,0,.285,.027,.169),P(0,'raw','wood',(-.12,.027,0),(-.12,.216,0),.012),P(1,'accent','wood',(.12,.027,0),(.12,.216,0),.012),B(2,'light','wood',0,.211,0,.285,.02,.157),P(2,'detail','wood',(-.119,.083,0),(0,.211,0),.01),P(2,'detail','wood',(.119,.083,0),(0,.211,.003),.01)),
'roundhandlecoffer':(B(0,'dark','wood',0,0,0,.276,.074,.164,.006),B(1,'raw','wood',0,.074,0,.284,.021,.172,.003),C(2,'accent','wood',((-.055,.095,0),(-.032,.137,0),(.032,.137,0),(.055,.095,0)),.011)),
'doublecapitalcolumn':(T(0,'raw','wood',((0,.079),(.019,.079),(.038,.041),(.172,.041),(.187,.078),(.207,.078))),R(1,'accent','wood',.047,.048,.04,.011),T(2,'light','wood',((.207,.08),(.221,.066),(.23,.053)))),
'tripodbasinrest':(T(0,'raw','metal',((0,.091),(.021,.097),(.038,.055))),*tuple(P(1,'accent','metal',(.08*cos(i),.038,.08*sin(i)),(.115*cos(i),.137,.115*sin(i)),.012)for i in(0,2.1,4.2)),R(2,'light','metal',.137,.129,.107,.013)),
'twinarchplaque':(B(0,'raw','metal',0,0,0,.268,.024,.173,.005),C(1,'accent','metal',((-.11,.032,-.052),(-.06,.04,.027),(-.01,.032,-.052)),.006),C(2,'light','metal',((.01,.032,-.052),(.06,.04,.027),(.11,.032,-.052)),.006)),
'ribbedtablelamp':(T(0,'raw','metal',((0,.075),(.02,.096),(.038,.077),(.05,.022),(.155,.022))),R(1,'accent','metal',.054,.031,.021,.015),T(2,'light','metal',((.155,.061),(.176,.079),(.19,.084),(.19,.072),(.168,.052)))),
'doublecollarjar':(T(0,'raw','ceramic',((0,.06),(.02,.096),(.102,.12),(.133,.065),(.156,.058),(.156,.045),(.129,.038),(.025,.05))),R(1,'accent','glaze',.102,.122,.11,.008),R(2,'light','glaze',.143,.066,.056,.009)),
'tallloopvase':(T(0,'raw','ceramic',((0,.054),(.024,.095),(.092,.112),(.158,.063),(.187,.062),(.187,.049),(.155,.041),(.027,.047))),C(1,'accent','ceramic',((-.075,.147,0),(-.122,.164,0),(-.137,.098,0),(-.107,.073,0)),.008),C(2,'light','ceramic',((.075,.147,0),(.122,.164,0),(.137,.098,0),(.107,.073,0)),.008)),
'doublelipplate':(T(0,'raw','ceramic',((0,.092),(.019,.112),(.039,.147),(.046,.147),(.049,.135),(.057,.135),(.057,.12),(.04,.107),(.021,.086))),R(1,'accent','glaze',.044,.149,.136,.005),R(2,'light','glaze',.054,.137,.121,.005)),
'scallopedpouch':(B(0,'raw','cloth',0,0,0,.253,.096,.164,.012),C(1,'accent','cloth',((-.11,.103,-.063),(-.055,.111,-.063),(0,.103,-.063),(.055,.111,-.063),(.11,.103,-.063)),.005),C(2,'light','cloth',((-.11,.103,.063),(-.055,.111,.063),(0,.103,.063),(.055,.111,.063),(.11,.103,.063)),.005)),
'twobandloom':(B(0,'dark','wood',0,0,0,.281,.026,.173),P(0,'raw','wood',(-.115,.026,0),(-.115,.218,0),.013),P(1,'accent','wood',(.115,.026,0),(.115,.218,0),.013),B(2,'light','cloth',-.051,.064,0,.073,.12,.021,.004),B(2,'detail','cloth',.051,.064,0,.073,.12,.021,.004)),
'boundspool':(T(0,'raw','wood',((0,.067),(.017,.077),(.032,.037),(.156,.037),(.176,.077),(.193,.077))),R(1,'accent','cloth',.045,.066,.037,.089),R(2,'light','cloth',.048,.069,.061,.012),R(2,'light','cloth',.121,.069,.061,.012)),
'cornerboundnotebook':(B(0,'raw','cloth',0,0,0,.255,.047,.176,.004),B(1,'dark','wood',0,.047,0,.269,.012,.188,.003),*tuple(B(2,'accent','metal',x,.059,z,.036,.007,.034,.002)for x in(-.109,.109)for z in(-.072,.072))),
'doublesealbundle':(B(0,'raw','cloth',0,0,0,.269,.032,.18,.004),P(1,'accent','cloth',(0,.04,-.075),(0,.04,.075),.005),S(2,'light','glaze',-.043,.044,0,.021,.012,.021),S(2,'detail','glaze',.043,.044,0,.021,.012,.021)),
'registerarmstand':(B(0,'dark','wood',0,0,0,.266,.03,.171),C(1,'accent','wood',((-.106,.03,0),(-.073,.1,0),(-.095,.177,0)),.012),C(2,'light','wood',((.106,.03,0),(.073,.1,0),(.095,.177,0)),.012),B(2,'detail','cloth',0,.177,0,.226,.03,.117)),
'plantstandsingle':(B(0,'dark','wood',0,0,0,.274,.028,.169),*tuple(P(1,'accent','wood',(x,.028,z),(x,.145,z),.01)for x in(-.109,.109)for z in(-.058,.058)),B(2,'light','wood',0,.145,0,.27,.021,.164),rel(2,'detail','ceramic',0,.166,0,(T(0,'detail','ceramic',((0,.036),(.019,.049),(.057,.052),(.057,.04),(.02,.03))),))),
'twoblossompot':(T(0,'raw','ceramic',((0,.061),(.024,.088),(.091,.109),(.099,.1),(.099,.085),(.026,.054))),P(1,'accent','wood',(0,.099,0),(-.044,.205,0),.008),P(2,'accent','wood',(0,.099,0),(.044,.231,0),.008),S(2,'light','cloth',-.044,.213,0,.033,.021,.032),S(2,'detail','cloth',.044,.238,0,.03,.02,.03)),
'doubletrianglelattice':(B(0,'dark','wood',0,0,0,.276,.027,.174),P(0,'raw','wood',(-.114,.027,0),(-.114,.21,0),.011),P(1,'accent','wood',(.114,.027,0),(.114,.21,0),.011),P(2,'light','wood',(-.114,.045,0),(0,.21,0),.008),P(2,'light','wood',(0,.21,.003),(.114,.045,.003),.008),P(2,'light','wood',(-.114,.21,.007),(0,.045,.007),.008),P(2,'light','wood',(0,.045,.011),(.114,.21,.011),.008)),
'twocrescentloaf':(T(0,'raw','wood',((0,.08),(.021,.111),(.062,.13),(.103,.091),(.117,.031))),C(1,'accent','wood',((-.085,.1,-.036),(0,.119,-.058),(.085,.1,-.036)),.005),C(2,'light','wood',((-.085,.1,.036),(0,.119,.058),(.085,.1,.036)),.005)),
'threefruitcake':(T(0,'raw','wood',((0,.078),(.019,.112),(.06,.121),(.068,.115))),R(1,'accent','cloth',.068,.117,.102,.008),*tuple(S(2,'light','cloth',.063*cos(i),.092,.063*sin(i),.029,.023,.02)for i in(0,2.094,4.189))),
'twoovalrollmeal':(B(0,'dark','wood',0,0,0,.295,.032,.216,.006),rel(1,'accent','ceramic',-.071,.032,0,(T(0,'accent','ceramic',((0,.043),(.022,.058),(.056,.067),(.056,.054),(.023,.037))),)),*tuple(S(2,'light','wood',.072,.055,z,.043,.023,.035)for z in(-.049,.049))),
'edgedcase':(B(0,'raw','cloth',0,0,0,.257,.081,.152,.014),P(1,'accent','cloth',(-.108,.09,-.057),(.108,.09,-.057),.006),P(2,'light','cloth',(-.108,.09,.057),(.108,.09,.057),.006)),
'transverselooppouch':(B(0,'raw','cloth',0,0,0,.263,.093,.167,.011),C(1,'accent','cloth',((-.112,.097,-.039),(-.065,.118,-.039),(-.016,.097,-.039)),.007),C(2,'light','cloth',((.016,.097,.039),(.065,.118,.039),(.112,.097,.039)),.007)),
'uprighthare':(S(0,'raw','wood',0,.069,0,.061,.069,.057),S(1,'accent','wood',-.012,.15,0,.047,.048,.043),*tuple(S(2,'light','wood',x,.218,0,.018,.052,.016)for x in(-.033,.013))),
'fivepetalbrooch':(T(0,'raw','metal',((0,.071),(.017,.098),(.022,.098))),*tuple(S(1,'accent','metal',.053*cos(i*2*pi/5),.036,.053*sin(i*2*pi/5),.024,.015,.022)for i in range(5)),S(2,'light','glaze',0,.045,0,.024,.02,.024)),
'gallerytower':(B(0,'dark','wood',0,0,0,.229,.027,.169),*tuple(P(1,'accent','wood',(x,.027,z),(x,.218,z),.013)for x in(-.09,.09)for z in(-.061,.061)),B(2,'light','wood',0,.131,0,.222,.021,.165),B(2,'light','wood',0,.218,0,.231,.019,.172)),
'spooncaddy':(B(0,'dark','wood',0,0,0,.275,.032,.163),B(1,'accent','wood',0,.032,-.065,.271,.063,.021),P(2,'light','wood',(-.086,.053,.015),(.064,.053,.015),.007),S(2,'light','wood',.086,.053,.015,.031,.014,.022)),
'crossleglinenstand':(B(0,'dark','wood',0,0,0,.278,.029,.175),P(1,'accent','wood',(-.114,.029,0),(.114,.21,0),.012),P(1,'accent','wood',(.114,.029,.023),(-.114,.21,.023),.012),P(2,'light','wood',(-.114,.21,0),(.114,.21,0),.011)),
'cupspoontray':(B(0,'dark','wood',0,0,0,.293,.03,.214,.005),rel(1,'accent','ceramic',-.073,.03,0,(T(0,'accent','ceramic',((0,.04),(.019,.053),(.056,.061),(.056,.047),(.02,.033))),)),*tuple(P(2,'light','wood',(x,.039,-.068),(x,.039,.037),.005)for x in(.046,.095)),*tuple(S(2,'light','wood',x,.039,.06,.015,.009,.025)for x in(.046,.095))),
'railedbelvedere':(B(0,'dark','wood',0,0,0,.286,.031,.184),*tuple(P(1,'accent','wood',(x,.031,z),(x,.185,z),.012)for x in(-.117,.117)for z in(-.067,.067)),*tuple(P(2,'light','wood',(-.117,.117,z),(.117,.117,z),.009)for z in(-.067,.067)),B(2,'detail','wood',0,.185,0,.282,.018,.175)),
}
PROFILES=(
 ('wood', 'Maison-atelier de petites étagères à deux renforts obliques', 'diagonalbraceshelf', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à poignée ronde', 'roundhandlecoffer', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites colonnes à deux chapiteaux', 'doublecapitalcolumn', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports de petites bassines à trois pieds', 'tripodbasinrest', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à deux arcs gravés', 'twinarchplaque', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de lampes de table à base striée', 'ribbedtablelamp', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à bouche échancrée et deux collerettes', 'doublecollarjar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de vases à anses verticales étroites', 'tallloopvase', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à rebords de deux étages', 'doublelipplate', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à ourlet en festons', 'scallopedpouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes parallèles', 'twobandloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à filet et deux lisières', 'boundspool', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à coins de reliure renforcés', 'cornerboundnotebook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à double sceau de cire', 'doublesealbundle', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux bras courbes', 'registerarmstand', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de pots en étagère miniature à niveau unique', 'plantstandsingle', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleurs à deux corolles hautes', 'twoblossompot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillages à deux triangles', 'doubletrianglelattice', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ronds à deux croissants', 'twocrescentloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de gâteaux à trois quartiers de fruits', 'threefruitcake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe à deux pains', 'twoovalrollmeal', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petites housses à bordure en relief', 'edgedcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double passant transversal', 'transverselooppouch', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de lièvres dressés', 'uprighthare', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de petites broches à rosette en cinq pétales', 'fivepetalbrooch', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petites tours à galeries', 'gallerytower', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à accessoires avec cuillère en bois', 'spooncaddy', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de petits porte-linges à pieds croisés', 'crossleglinenstand', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de repas avec coupe et cuillères', 'cupspoontray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de belvédères à rambardes', 'railedbelvedere', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v55:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
