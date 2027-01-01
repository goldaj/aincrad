"""Catalogue 63: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'twopedestalseat':(B(0,'dark','wood',0,0,0,.285,.027,.169),P(0,'raw','wood',(-.075,.027,0),(-.075,.133,0),.029),P(1,'accent','wood',(.075,.027,0),(.075,.133,0),.029),B(2,'light','wood',0,.133,0,.275,.023,.163)),
'fourlidstudbox':(B(0,'dark','wood',0,0,0,.273,.08,.168,.005),B(1,'raw','wood',0,.08,0,.284,.017,.177,.003),*tuple(S(2,'light','wood',x,.105,z,.013,.008,.013)for x in(-.104,.104)for z in(-.061,.061))),
'hourglasscolumn':(T(0,'raw','wood',((0,.074),(.02,.083),(.048,.061),(.107,.033),(.166,.061),(.198,.083),(.219,.074))),R(1,'accent','wood',.025,.082,.071,.008),R(2,'light','wood',.191,.083,.073,.008)),
'twouarmstand':(T(0,'raw','metal',((0,.072),(.023,.096),(.042,.023),(.183,.023))),C(1,'accent','metal',((0,.183,0),(-.078,.207,0),(-.113,.17,0),(-.091,.139,0)),.008),C(2,'light','metal',((0,.183,0),(.078,.207,0),(.113,.17,0),(.091,.139,0)),.008)),
'threecurverayplate':(B(0,'raw','metal',0,0,0,.265,.023,.174,.005),C(1,'accent','metal',((-.106,.03,-.05),(-.06,.03,.021),(0,.03,.066)),.006),C(2,'light','metal',((.106,.03,-.05),(.06,.03,.021),(0,.032,.066)),.006),P(2,'detail','metal',(0,.034,-.05),(0,.034,.066),.005)),
'threestepcandlebase':(T(0,'raw','metal',((0,.073),(.018,.099),(.031,.084),(.049,.064),(.071,.047),(.134,.026))),R(1,'accent','metal',.05,.07,.058,.009),R(2,'light','metal',.134,.064,.048,.012)),
'doubleupperjarband':(T(0,'raw','ceramic',((0,.061),(.02,.096),(.079,.12),(.119,.095),(.153,.061),(.176,.067),(.176,.052),(.149,.04),(.028,.052))),R(1,'accent','glaze',.094,.11,.099,.007),R(2,'light','glaze',.118,.097,.086,.007)),
'higharchcup':(T(0,'raw','ceramic',((0,.054),(.02,.076),(.084,.096),(.126,.09),(.126,.076),(.085,.083),(.022,.05))),C(1,'accent','ceramic',((.08,.115,0),(.126,.159,0),(.153,.12,0),(.092,.066,0)),.009),R(2,'light','glaze',.12,.093,.078,.006)),
'threedotfootbowl':(T(0,'raw','ceramic',((0,.072),(.019,.098),(.057,.138),(.077,.141),(.077,.129),(.052,.117),(.021,.065))),R(1,'accent','glaze',.069,.143,.13,.006),*tuple(S(2,'light','glaze',.119*cos(i),.079,.119*sin(i),.014,.008,.013)for i in(0,2.1,4.2))),
'archseampouch':(B(0,'raw','cloth',0,0,0,.253,.091,.168,.014),C(1,'accent','cloth',((-.106,.1,0),(-.065,.149,0),(.065,.149,0),(.106,.1,0)),.009),C(2,'light','cloth',((-.106,.1,.047),(0,.121,.047),(.106,.1,.047)),.006)),
'vbandloom':(B(0,'dark','wood',0,0,0,.277,.028,.169),P(0,'raw','wood',(-.115,.028,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.218,0),.012),*tuple(P(2,'light','cloth',(-.115,y,0),(0,y+.045,0),.006)for y in(.078,.153)),*tuple(P(2,'detail','cloth',(0,y+.045,.003),(.115,y,.003),.006)for y in(.078,.153))),
'threeknotspool':(T(0,'raw','wood',((0,.064),(.02,.08),(.034,.033),(.156,.033),(.174,.078),(.189,.078))),R(1,'accent','cloth',.042,.065,.033,.098),*tuple(S(2,'light','cloth',.065*cos(i),.096,.065*sin(i),.015,.013,.015)for i in(0,2.1,4.2))),
'cornerboundraisedbook':(B(0,'raw','cloth',0,0,0,.255,.048,.175,.004),P(1,'dark','wood',(-.118,.024,-.081),(-.118,.024,.081),.021),*tuple(B(2,'accent','metal',x,.048,z,.032,.008,.032,.002)for x in(-.101,.101)for z in(-.066,.066))),
'ovaldualsealpack':(B(0,'raw','cloth',0,0,0,.266,.03,.175,.004),*tuple(P(1,'accent','cloth',(x,.037,-.07),(x,.037,.07),.005)for x in(-.064,.064)),S(2,'light','glaze',0,.042,0,.028,.012,.02)),
'crossbracepages':(B(0,'dark','wood',0,0,0,.262,.029,.173),P(1,'accent','wood',(-.105,.029,0),(.062,.169,0),.014),P(1,'accent','wood',(.105,.029,.021),(-.062,.169,.021),.014),B(2,'light','cloth',0,.169,0,.222,.026,.13,.004)),
'triplecolplanter':(B(0,'dark','wood',0,0,0,.285,.033,.183),*tuple(B(1,'accent','wood',x,.033,0,.018,.062,.157)for x in(-.046,.046)),*tuple(S(2,'light','cloth',x,.064,0,.031,.031,.031)for x in(-.095,0,.095))),
'twocurlleafpot':(T(0,'raw','ceramic',((0,.061),(.02,.089),(.088,.108),(.098,.1),(.098,.086),(.024,.054))),C(1,'accent','wood',((0,.098,0),(-.061,.145,0),(-.04,.201,0)),.007),C(2,'light','wood',((0,.098,0),(.061,.145,0),(.04,.211,0)),.007),S(2,'detail','cloth',.04,.223,0,.028,.024,.029)),
'crossbeamplantlattice':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.011),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.011),P(2,'light','wood',(-.115,.084,0),(.115,.168,0),.008),P(2,'detail','wood',(-.115,.168,.014),(.115,.084,.014),.008)),
'edgeleafloaf':(S(0,'raw','wood',0,.057,0,.127,.057,.081),C(1,'accent','wood',((-.097,.084,-.016),(-.068,.111,-.037),(-.036,.115,-.016)),.005),C(2,'light','wood',((.036,.115,.016),(.068,.111,.037),(.097,.084,.016)),.005)),
'triplestepcake':(T(0,'raw','wood',((0,.08),(.021,.118),(.061,.124),(.069,.116))),R(1,'accent','cloth',.069,.118,.098,.008),R(2,'light','cloth',.077,.091,.077,.008),R(2,'detail','cloth',.085,.06,.045,.008)),
'cupdiagslice':(B(0,'dark','wood',0,0,0,.294,.033,.215,.005),rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.062,.055),(.062,.042),(.021,.03))),)),P(2,'light','wood',(.039,.061,-.045),(.105,.061,.045),.024)),
'cornerclosedclasp':(B(0,'raw','cloth',0,0,0,.253,.083,.164,.012),P(1,'accent','cloth',(-.106,.092,-.063),(.106,.092,.063),.008),rel(2,'light','metal',.092,.1,.051,(R(0,'light','metal',0,.026,.016,.009),))),
'doublediamondpatch':(B(0,'raw','cloth',0,0,0,.265,.092,.168,.013),C(1,'accent','cloth',((-.104,.1,0),(-.052,.1,-.049),(0,.1,0)),.006),C(2,'light','cloth',((0,.103,0),(.052,.103,-.049),(.104,.103,0)),.006),P(2,'detail','cloth',(-.104,.103,0),(.104,.103,0),.005)),
'penguinornament':(S(0,'raw','wood',0,.071,0,.067,.071,.052),S(1,'accent','wood',0,.147,0,.045,.047,.04),*tuple(S(2,'light','wood',x,.021,.033,.027,.021,.04)for x in(-.035,.035)),S(2,'detail','wood',0,.143,.045,.024,.011,.022)),
'triplecrescentpin':(B(0,'raw','metal',0,0,0,.225,.023,.148,.005),*tuple(C(1,'accent','metal',((x-.023,.032,-.023),(x,.032,.012),(x+.023,.032,-.023)),.006)for x in(-.062,0,.062)),*tuple(S(2,'light','glaze',x,.045,.011,.014,.013,.014)for x in(-.062,0,.062))),
'frontarchpavilion':(B(0,'dark','wood',0,0,0,.279,.028,.181),*tuple(P(1,'accent','wood',(x,.028,z),(x,.173,z),.012)for x in(-.114,.114)for z in(-.064,.064)),*tuple(C(2,'light','wood',((-.114,.173,z),(0,.225,z),(.114,.173,z)),.011)for z in(-.064,.064))),
'foldribbonyarnbox':(B(0,'dark','wood',0,0,0,.282,.031,.175),S(1,'accent','cloth',-.071,.077,0,.046,.046,.043),C(2,'light','cloth',((.037,.035,-.061),(.101,.078,-.027),(.037,.035,.01),(.102,.068,.052)),.009)),
'offsetthreelinenrack':(B(0,'dark','wood',0,0,0,.276,.028,.172),P(0,'raw','wood',(-.114,.028,0),(-.114,.219,0),.012),P(1,'accent','wood',(.114,.028,0),(.114,.219,0),.012),*tuple(P(2,'light','wood',(-.114,y,0),(.114,y+.019,0),.009)for y in(.063,.131,.2))),
'bowlfoldlinen':(B(0,'dark','wood',0,0,0,.294,.033,.213,.005),rel(1,'accent','ceramic',-.073,.033,0,(T(0,'accent','ceramic',((0,.041),(.018,.055),(.054,.065),(.054,.052),(.02,.035))),)),B(2,'light','cloth',.073,.033,0,.104,.026,.115,.006),B(2,'detail','cloth',.073,.059,0,.082,.015,.1,.004)),
'threepostjettyrailing':(B(0,'dark','wood',0,0,0,.288,.031,.182),*tuple(P(1,'accent','wood',(x,.031,z),(x,.118,z),.012)for x in(-.115,.115)for z in(-.064,.064)),B(2,'light','wood',0,.118,0,.285,.02,.168),*tuple(P(2,'detail','wood',(x,.138,-.064),(x,.198,-.064),.009)for x in(-.115,0,.115)),P(2,'detail','wood',(-.115,.198,-.064),(.115,.198,-.064),.009)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux pieds centraux', 'twopedestalseat', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à couvercle à quatre pastilles', 'fourlidstudbox', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de petites colonnes en sablier', 'hourglasscolumn', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à double bras en U', 'twouarmstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en trois rayons incurvés', 'threecurverayplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois étages de base', 'threestepcandlebase', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux bandes à l’épaule', 'doubleupperjarband', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse haute en arche', 'higharchcup', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de bols à pied bas et trois pastilles', 'threedotfootbowl', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à poignée et couture en arc', 'archseampouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en V', 'vbandloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de fuseaux à bande et trois petits nœuds', 'threeknotspool', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à double dos et coins renforcés', 'cornerboundraisedbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à deux liens et cachet ovale', 'ovaldualsealpack', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de présentoirs à tablettes sur équerres croisées', 'crossbracepages', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en trois colonnes', 'triplecolplanter', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleur à deux feuilles en spirale', 'twocurlleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures courtes et croisillon', 'crossbeamplantlattice', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux feuilles près du bord', 'edgeleafloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de gâteaux à trois couronnes de sucre', 'triplestepcake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche de pain en biais', 'cupdiagslice', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à bride et boucle en coin', 'cornerclosedclasp', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert losange double', 'doublediamondpatch', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits pingouins', 'penguinornament', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois petits croissants', 'triplecrescentpin', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de pavillons à deux arches frontales', 'frontarchpavilion', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit ruban plié', 'foldribbonyarnbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à trois traverses décalées', 'offsetthreelinenrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à bol et une serviette pliée', 'bowlfoldlinen', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons avec rambarde à trois poteaux', 'threepostjettyrailing', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v63:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
