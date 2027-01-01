"""Catalogue 62: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'leanlegtable':(B(0,'dark','wood',0,0,0,.285,.027,.169),P(0,'raw','wood',(-.118,.027,0),(-.07,.176,0),.018),P(1,'accent','wood',(.118,.027,0),(.07,.176,0),.018),B(2,'light','wood',0,.176,0,.277,.024,.159,.004)),
'twinarchpullcoffer':(B(0,'dark','wood',0,0,0,.272,.083,.167,.005),B(1,'raw','wood',0,.083,0,.283,.017,.177,.003),*tuple(C(2,'accent','metal',((x-.025,.056,.092),(x,.074,.109),(x+.025,.056,.092)),.006)for x in(-.069,.069))),
'doublegadroonedcolumn':(T(0,'raw','wood',((0,.067),(.02,.081),(.04,.04),(.081,.064),(.109,.041),(.15,.064),(.175,.044),(.209,.069))),R(1,'accent','wood',.101,.049,.041,.009),R(2,'light','wood',.2,.071,.061,.009)),
'leaninglamphook':(T(0,'raw','metal',((0,.071),(.024,.096),(.042,.023))),P(1,'accent','metal',(0,.042,0),(.031,.205,0),.012),C(2,'light','metal',((.031,.205,0),(.09,.218,0),(.115,.177,0),(.071,.155,0)),.008)),
'triplechevronplate':(B(0,'raw','metal',0,0,0,.267,.023,.174,.005),C(1,'accent','metal',((-.106,.03,-.056),(0,.03,-.011),(.106,.03,-.056)),.005),*tuple(C(2,'light','metal',((-.106,.031,z),(0,.031,z+.035),(.106,.031,z)),.005)for z in(-.011,.036))),
'twintraycandle':(T(0,'raw','metal',((0,.072),(.021,.098),(.042,.023),(.13,.023))),R(1,'accent','metal',.13,.073,.059,.013),T(2,'light','metal',((.143,.053),(.164,.03),(.172,.033))),R(2,'light','metal',.172,.057,.044,.011)),
'triplecollarpot':(T(0,'raw','ceramic',((0,.06),(.02,.096),(.079,.12),(.119,.077),(.15,.059),(.176,.068),(.176,.052),(.149,.04),(.028,.052))),R(1,'accent','glaze',.12,.079,.07,.006),R(2,'light','glaze',.147,.062,.054,.006),R(2,'light','glaze',.169,.07,.053,.006)),
'lowhandlevase':(T(0,'raw','ceramic',((0,.057),(.023,.096),(.092,.114),(.141,.063),(.164,.067),(.164,.052),(.138,.042),(.028,.052))),C(1,'accent','ceramic',((-.105,.083,0),(-.147,.073,0),(-.139,.032,0),(-.09,.029,0)),.009),C(2,'light','ceramic',((.105,.083,0),(.147,.073,0),(.139,.032,0),(.09,.029,0)),.009)),
'widefootlinedish':(T(0,'raw','ceramic',((0,.085),(.022,.106),(.052,.141),(.069,.145),(.069,.129),(.049,.116),(.025,.079))),R(1,'accent','glaze',.049,.139,.125,.007),R(2,'light','glaze',.062,.147,.13,.007)),
'threebridlebag':(B(0,'raw','cloth',0,0,0,.251,.092,.169,.014),P(1,'accent','cloth',(-.108,.1,.047),(.108,.1,.047),.006),*tuple(C(2,'light','cloth',((x-.02,.101,.047),(x,.13,.047),(x+.02,.101,.047)),.006)for x in(-.068,0,.068))),
'crossbandsloom':(B(0,'dark','wood',0,0,0,.276,.028,.169),P(0,'raw','wood',(-.115,.028,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.218,0),.012),*tuple(B(2,'light','cloth',0,y,0,.206,.037,.021,.003)for y in(.081,.161))),
'widebandthreadspool':(T(0,'raw','wood',((0,.064),(.02,.08),(.034,.033),(.156,.033),(.174,.078),(.189,.078))),R(1,'accent','cloth',.04,.064,.033,.103),S(2,'light','cloth',.064,.132,0,.018,.016,.018)),
'doubletitlebook':(B(0,'raw','cloth',0,0,0,.255,.048,.175,.004),B(1,'dark','wood',0,.048,0,.268,.012,.185,.003),*tuple(B(2,'accent','metal',x,.06,0,.073,.008,.051,.003)for x in(-.055,.055))),
'wrappedsealpacket':(B(0,'raw','cloth',0,0,0,.266,.03,.175,.004),P(1,'accent','cloth',(-.111,.037,.04),(.111,.037,.04),.005),P(2,'light','cloth',(0,.04,-.071),(0,.04,.071),.005),S(2,'detail','glaze',0,.052,.04,.023,.009,.023)),
'slantregisterframe':(B(0,'dark','wood',0,0,0,.263,.029,.173),P(1,'accent','wood',(-.105,.029,0),(-.105,.208,0),.012),P(1,'accent','wood',(.105,.029,0),(.105,.208,0),.012),P(2,'light','wood',(-.105,.083,0),(.105,.116,0),.009),P(2,'detail','wood',(-.105,.175,0),(.105,.208,0),.009)),
'twodiagseedtray':(B(0,'dark','wood',0,0,0,.286,.031,.18),P(1,'accent','wood',(-.116,.046,-.07),(.116,.046,.07),.01),P(2,'light','wood',(-.116,.05,.07),(.116,.05,-.07),.009),S(2,'detail','cloth',0,.069,0,.031,.021,.031)),
'twofanleafpot':(T(0,'raw','ceramic',((0,.061),(.02,.088),(.088,.107),(.098,.099),(.098,.084),(.024,.054))),C(1,'accent','wood',((0,.098,0),(-.024,.151,0),(-.079,.208,0)),.007),C(2,'light','wood',((0,.098,0),(.024,.151,0),(.079,.208,0)),.007),*tuple(S(2,'detail','cloth',x,.215,0,.031,.017,.026)for x in(-.079,.079))),
'twobowtrellis':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.216,0),.011),P(1,'accent','wood',(.115,.027,0),(.115,.216,0),.011),*tuple(C(2,'light','wood',((-.115,y,0),(0,y+.031,0),(.115,y,0)),.007)for y in(.074,.151))),
'zigzagloaf':(S(0,'raw','wood',0,.057,0,.126,.057,.081),C(1,'accent','wood',((-.093,.094,-.028),(-.04,.114,-.01),(0,.12,-.031),(.043,.114,-.01),(.091,.094,-.028)),.004),C(2,'light','wood',((-.093,.094,.028),(-.04,.114,.01),(0,.12,.031),(.043,.114,.01),(.091,.094,.028)),.004)),
'triplecreamcake':(T(0,'raw','wood',((0,.08),(.022,.118),(.061,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.009),*tuple(P(2,'light','cloth',(-.067,.084,z),(.067,.084,z),.008)for z in(-.044,0,.044))),
'cupthickslices':(B(0,'dark','wood',0,0,0,.293,.032,.215,.005),rel(1,'accent','ceramic',-.071,.032,0,(T(0,'accent','ceramic',((0,.037),(.019,.051),(.06,.055),(.06,.043),(.022,.031))),)),*tuple(B(2,'light','wood',.071,.032,z,.081,.047,.052,.006)for z in(-.049,.049))),
'crossloopwallet':(B(0,'raw','cloth',0,0,0,.253,.083,.163,.012),P(1,'accent','cloth',(-.105,.092,-.063),(.105,.092,.063),.008),P(2,'light','cloth',(-.105,.098,.063),(.105,.098,-.063),.008),R(2,'detail','metal',.106,.027,.017,.008)),
'transversefoldcase':(B(0,'raw','cloth',0,0,0,.264,.092,.169,.013),C(1,'accent','cloth',((-.109,.1,-.041),(0,.119,-.041),(.109,.1,-.041)),.006),C(2,'light','cloth',((-.109,.1,.041),(0,.119,.041),(.109,.1,.041)),.006)),
'swanminiature':(S(0,'raw','wood',0,.058,0,.106,.058,.058),C(1,'accent','wood',((-.074,.079,0),(-.098,.124,0),(-.078,.176,0),(-.046,.164,0)),.018),S(2,'light','wood',-.043,.165,0,.025,.02,.018)),
'doublevleafbrooch':(B(0,'raw','metal',0,0,0,.221,.023,.148,.005),P(1,'accent','metal',(-.082,.031,-.04),(0,.031,.04),.007),P(1,'accent','metal',(0,.034,.04),(.082,.034,-.04),.007),*tuple(S(2,'light','glaze',x,.048,0,.023,.017,.019)for x in(-.043,.043))),
'threepillarporch':(B(0,'dark','wood',0,0,0,.276,.027,.183),*tuple(P(1,'accent','wood',(x,.027,z),(x,.192,z),.012)for x,z in((-.112,-.065),(.112,-.065),(0,.066))),B(2,'light','wood',0,.192,0,.274,.021,.179)),
'doublewinderbox':(B(0,'dark','wood',0,0,0,.281,.031,.175),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),*tuple(P(2,'light','wood',(x,.042,-.065),(x,.042,.065),.008)for x in(.047,.094))),
'uunderbracelinenrack':(B(0,'dark','wood',0,0,0,.277,.028,.174),P(0,'raw','wood',(-.114,.028,0),(-.114,.219,0),.012),P(1,'accent','wood',(.114,.028,0),(.114,.219,0),.012),C(2,'light','wood',((-.114,.124,0),(-.065,.08,0),(.065,.08,0),(.114,.124,0)),.009),P(2,'detail','wood',(-.114,.219,0),(.114,.219,0),.009)),
'cupnutmeal':(B(0,'dark','wood',0,0,0,.295,.033,.212,.006),rel(1,'accent','ceramic',-.073,.033,0,(T(0,'accent','ceramic',((0,.039),(.019,.054),(.059,.061),(.059,.048),(.02,.033))),)),*tuple(S(2,'light','wood',.071,.057,z,.029,.024,.028)for z in(-.043,.043))),
'dualslopejetty':(B(0,'dark','wood',0,0,0,.287,.031,.181),*tuple(P(1,'accent','wood',(x,.031,z),(x,.159,z),.012)for x in(-.115,.115)for z in(-.064,.064)),*tuple(P(2,'light','wood',(x,.159,-.075),(x,.225,0),.011)for x in(-.115,0,.115)),*tuple(P(2,'detail','wood',(x,.225,.003),(x,.159,.075),.011)for x in(-.115,0,.115))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à deux pieds obliques', 'leanlegtable', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à deux poignées de façade', 'twinarchpullcoffer', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites colonnes à deux godrons', 'doublegadroonedcolumn', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à anneau oblique', 'leaninglamphook', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en trois chevrons', 'triplechevronplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à deux coupelles et anneau', 'twintraycandle', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à lèvre à trois bourrelets', 'triplecollarpot', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de vases à anses basses et rebord haut', 'lowhandlevase', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à pied large et double ligne', 'widefootlinedish', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à couture à trois petites brides', 'threebridlebag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes transversales', 'crossbandsloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à une bande large et petits nœuds', 'widebandthreadspool', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à deux plaques de titre', 'doubletitlebook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde enveloppante et cachet', 'wrappedsealpacket', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux traverses en biais', 'slantregisterframe', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en deux diagonales', 'twodiagseedtray', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleur à deux tiges en éventail', 'twofanleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux demi-ponts', 'twobowtrellis', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux entailles en zigzag', 'zigzagloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois bandes de crème', 'triplecreamcake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe à deux tranches épaisses', 'cupthickslices', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride croisée et passant', 'crossloopwallet', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double pli transversal', 'transversefoldcase', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits cygnes à cou courbe', 'swanminiature', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à deux feuilles en V', 'doublevleafbrooch', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de petits porches à trois piliers', 'threepillarporch', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et fuseau en double', 'doublewinderbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à traverse basse en U', 'uunderbracelinenrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation à coupe et deux petites noix', 'cupnutmeal', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à toit à deux pans', 'dualslopejetty', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v62:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
