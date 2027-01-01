"""Catalogue 35: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'columnstool':(
 T(0,'raw','wood',((0,.078),(.024,.102),(.041,.045),(.10,.033),(.13,.05))),
 T(1,'accent','wood',((.13,.052),(.146,.083),(.156,.10))),
 B(2,'light','wood',0,.155,0,.24,.032,.21,.012)),
'groovevasebase':(
 T(0,'raw','wood',((0,.075),(.02,.096),(.042,.056),(.07,.04),(.09,.059),(.115,.041),(.135,.057))),
 R(1,'accent','wood',.069,.046,.039,.008),
 R(1,'accent','wood',.114,.049,.04,.008),
 R(2,'light','metal',.133,.06,.045,.009)),
'frontcaddy':(
 B(0,'dark','wood',0,0,0,.285,.034,.195),
 B(0,'raw','wood',-.128,.033,0,.026,.13,.19),
 B(0,'raw','wood',.128,.033,0,.026,.13,.19),
 B(1,'accent','wood',0,.033,-.082,.25,.13,.025),
 B(2,'light','wood',0,.161,0,.285,.025,.195,.006)),
'bowpull':(
 B(0,'raw','metal',-.083,0,0,.058,.023,.067,.006),
 B(0,'raw','metal',.083,0,0,.058,.023,.067,.006),
 C(1,'accent','metal',((-.083,.023,0),(-.07,.08,0),(0,.109,0),(.07,.08,0),(.083,.023,0)),.01),
 S(2,'light','metal',-.083,.026,-.018,.009,.006,.009),
 S(2,'light','metal',.083,.026,.018,.009,.006,.009)),
'fourarmstand':(
 R(0,'raw','metal',0,.096,.082,.015),
 P(1,'accent','metal',(-.084,.015,-.03),(.084,.015,-.03),.009),
 P(1,'accent','metal',(-.084,.015,.03),(.084,.015,.03),.009),
 P(2,'light','metal',(-.03,.032,-.084),(-.03,.032,.084),.009),
 P(2,'light','metal',(.03,.032,-.084),(.03,.032,.084),.009)),
'roundhoodcandle':(
 T(0,'raw','metal',((0,.071),(.024,.095),(.043,.043),(.071,.032),(.085,.042))),
 F(1,'accent','ceramic',(0,.085,0),(0,.18,0),.023,.022,20),
 T(2,'light','metal',((.177,.065),(.192,.073),(.218,.053),(.236,.021),(.228,.02),(.209,.047),(.181,.059)))),
'bulbneckpot':(
 T(0,'raw','ceramic',((0,.069),(.024,.098),(.081,.118),(.141,.074),(.16,.06),(.179,.074),(.179,.062),(.157,.049),(.026,.056))),
 R(1,'accent','glaze',.083,.118,.109,.008),
 R(2,'light','glaze',.17,.071,.061,.007)),
'curvedcup':(
 T(0,'raw','ceramic',((0,.06),(.022,.103),(.067,.126),(.084,.125),(.084,.114),(.067,.111),(.025,.055))),
 C(1,'accent','ceramic',((-.124,.073,0),(-.149,.093,.017),(-.164,.106,.035)),.01),
 S(2,'light','glaze',-.164,.106,.035,.014,.014,.014)),
'doublecollar':(
 T(0,'raw','ceramic',((0,.075),(.021,.101),(.10,.116),(.142,.088),(.165,.079),(.165,.066),(.142,.075),(.025,.064))),
 R(1,'accent','glaze',.117,.108,.099,.009),
 R(2,'light','glaze',.156,.085,.075,.009)),
'stripedpad':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.012),
 S(1,'accent','cloth',0,.047,0,.12,.021,.085,22,10),
 C(2,'light','cloth',((-.072,.057,-.061),(-.072,.068,0),(-.072,.057,.061)),.004),
 C(2,'light','cloth',((0,.06,-.061),(0,.069,0),(0,.06,.061)),.004),
 C(2,'light','cloth',((.072,.057,-.061),(.072,.068,0),(.072,.057,.061)),.004)),
'centerloopweave':(
 B(0,'raw','cloth',0,0,0,.285,.024,.166,.008),
 C(1,'accent','cloth',((-.105,.03,0),(-.049,.039,-.047),(0,.03,0),(.049,.039,-.047),(.105,.03,0)),.006),
 C(2,'light','cloth',((-.105,.036,0),(-.049,.045,.047),(0,.036,0),(.049,.045,.047),(.105,.036,0)),.006)),
'raisedyarntray':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 P(0,'raw','wood',(-.105,.033,0),(-.105,.09,0),.017),
 P(0,'raw','wood',(.105,.033,0),(.105,.09,0),.017),
 B(1,'accent','wood',0,.09,0,.26,.026,.18),
 S(2,'light','cloth',-.051,.155,0,.044,.039,.041),
 S(2,'detail','cloth',.051,.157,0,.044,.041,.046)),
'pagejournal':(
 B(0,'dark','cloth',0,0,0,.278,.016,.195,.004),
 B(0,'raw','cloth',0,.016,0,.25,.039,.177,.004),
 B(1,'accent','cloth',0,.055,-.008,.278,.016,.177,.004),
 B(2,'light','cloth',0,.071,.074,.245,.004,.046,.001)),
'rolledfold':(
 B(0,'raw','cloth',0,0,0,.266,.017,.19,.004),
 F(1,'accent','cloth',(-.111,.031,-.052),(.111,.031,-.052),.014,.014,16),
 F(2,'light','cloth',(-.111,.031,.052),(.111,.031,.052),.014,.014,16)),
'slantedcard':(
 B(0,'dark','wood',0,0,0,.27,.034,.19),
 P(0,'raw','wood',(-.10,.033,-.068),(-.10,.164,.035),.018),
 P(0,'raw','wood',(.10,.033,-.068),(.10,.164,.035),.018),
 B(1,'accent','wood',0,.088,.048,.22,.077,.023),
 B(2,'light','cloth',0,.117,.062,.157,.058,.008,.002)),
'singlecrossplant':(
 B(0,'dark','wood',0,0,0,.27,.034,.18),
 P(0,'raw','wood',(-.104,.033,0),(-.104,.203,0),.012),
 P(0,'raw','wood',(.104,.033,0),(.104,.203,0),.012),
 P(1,'accent','wood',(-.104,.201,0),(.104,.201,0),.01),
 C(2,'light','wood',((-.104,.034,0),(-.07,.097,.012),(-.03,.147,-.008),(0,.201,0)),.005)),
'cloverpot':(
 T(0,'raw','ceramic',((0,.065),(.021,.089),(.108,.102),(.123,.101),(.123,.088),(.107,.088),(.022,.055))),
 P(1,'accent','wood',(0,.055,0),(0,.178,0),.005),
 S(2,'light','cloth',-.023,.178,0,.023,.016,.022),
 S(2,'light','cloth',.023,.178,0,.023,.016,.022),
 S(2,'detail','cloth',0,.178,.026,.022,.015,.023)),
'pedestalplanter':(
 T(0,'raw','wood',((0,.067),(.025,.09),(.043,.046),(.09,.034),(.111,.053))),
 B(1,'accent','wood',0,.11,0,.23,.033,.15),
 B(2,'light','wood',0,.142,-.065,.23,.055,.021)),
'doublecrust':(
 S(0,'raw','ceramic',0,.052,0,.125,.052,.071,24,12),
 C(1,'accent','ceramic',((-.106,.065,-.028),(-.056,.094,0),(0,.11,.027),(.056,.094,0),(.106,.065,-.028)),.008),
 C(2,'light','ceramic',((-.106,.067,.028),(-.056,.096,0),(0,.112,-.027),(.056,.096,0),(.106,.067,.028)),.008)),
'nutcake':(
 F(0,'raw','ceramic',(0,0,0),(0,.032,0),.106,.108,26),
 R(1,'accent','ceramic',.031,.096,.078,.008),
 S(2,'light','ceramic',0,.044,0,.036,.018,.03)),
'quarterberry':(
 T(0,'raw','ceramic',((0,.074),(.02,.106),(.06,.132),(.075,.132),(.075,.119),(.058,.109),(.022,.062))),
 S(1,'accent','ceramic',-.042,.062,-.042,.024,.023,.024),
 S(1,'accent','ceramic',.042,.062,.042,.024,.023,.024),
 S(2,'light','ceramic',-.042,.062,.042,.024,.023,.024),
 S(2,'detail','ceramic',.042,.062,-.042,.024,.023,.024)),
'roundstrapcase':(
 B(0,'raw','cloth',0,0,0,.275,.047,.193,.012),
 C(1,'accent','cloth',((-.08,.047,-.093),(-.08,.063,0),(-.08,.047,.093)),.006),
 C(2,'light','cloth',((.08,.047,-.093),(.08,.063,0),(.08,.047,.093)),.006)),
'stitchedclosure':(
 B(0,'raw','cloth',0,0,0,.27,.047,.201,.012),
 B(1,'accent','cloth',0,.047,.042,.25,.023,.105,.007),
 P(2,'light','cloth',(-.11,.073,.085),(.11,.073,.085),.004)),
'twohandlecase':(
 B(0,'dark','cloth',0,0,0,.266,.045,.193,.012),
 B(1,'accent','cloth',0,.045,0,.247,.034,.174,.011),
 C(2,'light','cloth',((-.076,.079,0),(-.076,.105,.028),(-.076,.079,.056)),.006),
 C(2,'light','cloth',((.076,.079,0),(.076,.105,.028),(.076,.079,.056)),.006)),
'mousebase':(
 B(0,'dark','wood',0,0,0,.26,.029,.17,.007),
 S(1,'raw','wood',-.014,.078,0,.086,.049,.052,22,12),
 S(2,'accent','wood',.077,.097,0,.039,.031,.031),
 S(2,'light','wood',.063,.128,-.021,.014,.017,.012),
 S(2,'light','wood',.063,.128,.021,.014,.017,.012)),
'threegrainbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.103,.103,24),
 R(1,'accent','metal',.027,.085,.078,.006),
 S(2,'light','glaze',-.041,.037,0,.022,.013,.018),
 S(2,'detail','glaze',0,.037,.027,.022,.013,.018),
 S(2,'light','glaze',.041,.037,0,.022,.013,.018)),
'bridgeornament':(
 B(0,'dark','wood',0,0,0,.29,.034,.15),
 C(1,'accent','wood',((-.126,.034,0),(-.08,.093,0),(0,.126,0),(.08,.093,0),(.126,.034,0)),.012),
 P(2,'light','wood',(-.08,.093,-.055),(-.08,.14,-.055),.008),
 P(2,'light','wood',(.08,.093,-.055),(.08,.14,-.055),.008),
 P(2,'light','wood',(-.08,.14,-.055),(.08,.14,-.055),.008)),
'threadcubby':(
 B(0,'dark','wood',0,0,0,.28,.034,.196),
 B(0,'raw','wood',-.125,.033,0,.025,.127,.19),
 B(0,'raw','wood',.125,.033,0,.025,.127,.19),
 B(1,'accent','wood',0,.096,0,.24,.025,.18),
 S(2,'light','cloth',0,.146,0,.05,.025,.044)),
'linenboxstand':(
 B(0,'dark','wood',0,0,0,.276,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.092,0),.016),
 P(0,'raw','wood',(.11,.033,0),(.11,.092,0),.016),
 B(1,'accent','wood',0,.092,0,.243,.023,.13),
 B(2,'light','cloth',-.06,.115,0,.09,.036,.09,.011),
 B(2,'detail','wood',.06,.115,0,.09,.053,.085,.006)),
'doublebowltray':(
 B(0,'dark','wood',0,0,0,.30,.034,.216,.009),
 rel(1,'accent','ceramic',-.076,.034,0,(T(0,'accent','ceramic',((0,.043),(.018,.062),(.049,.071),(.049,.06),(.02,.033))),)),
 rel(2,'light','ceramic',.076,.034,0,(T(0,'light','ceramic',((0,.043),(.018,.062),(.065,.071),(.065,.06),(.02,.033))),))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits tabourets à pied central', 'columnstool', ('593e37', 'bfb78c', '9a785f', 'bba668', 'dbbeba', '859269'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petits vases à triple gorge', 'groovevasebase', ('6c4d43', 'ccbf91', '8b9d8f', 'c7ad6c', 'eacfcc', '99a47a'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petites boîtes à ouverture frontale', 'frontcaddy', ('6f5451', 'd3ccae', 'bd9e8b', 'cdba8f', 'f4d9d7', '9daa87'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits tirants de meuble à traverse courbe', 'bowpull', ('47353b', 'b2af97', '9c7d5d', 'b9a47c', 'dcc2c3', '7a9073'), 'anvil'),
 ('metal', 'Maison-atelier de montage de petits supports de vaisselle à quatre bras', 'fourarmstand', ('544346', 'c3bda1', '87979f', 'c4ae81', 'ead0cf', '91a37f'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petits porte-bougies à capot rond', 'roundhoodcandle', ('625258', 'cfcab9', 'c48f7a', 'ccb99b', 'f4dbde', '94a98b'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à col court renflé', 'bulbneckpot', ('614741', 'c1bd9e', '7e9071', 'bea87c', 'e1c7c6', '8a956f'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petites coupes à manche courbé', 'curvedcup', ('664c4f', 'cac5a9', 'a77e7c', 'c5b38b', 'edd3d3', '97a27b'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à deux collerettes', 'doublecollar', ('795c55', 'd3cdaa', '92afa8', 'd1bd8c', 'f8ddda', '9caa83'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à trois bandes', 'stripedpad', ('583a4d', 'bfb5a7', '82729f', 'b7a19b', 'e4c6ca', '8b9473'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle intérieure', 'centerloopweave', ('654553', 'ccc1ae', 'b87f7b', 'c6aa98', 'efd1d3', '959e7a'), 'loom'),
 ('cloth', 'Maison-atelier de montage de bobines de laine sur plateau haut', 'raisedyarntray', ('665c64', 'd4d5c4', '8fa7b6', 'cbbeac', 'fae2df', 'a1af8b'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à page visible', 'pagejournal', ('533d3d', 'bebd9d', 'a37d6c', 'b7a87b', 'e1c7c4', '84926e'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats roulés', 'rolledfold', ('634846', 'cabf96', '82989b', 'c6ad79', 'eed1cc', '959d76'), 'sorting'),
 ('paper', 'Maison-atelier de montage des porte-cartes à cadre incliné', 'slantedcard', ('6a5153', 'd6ccaa', 'baa686', 'ceb885', 'f8dbd9', 'a7b085'), 'fitting'),
 ('garden', 'Maison-atelier de montage des supports de plantes à une traverse', 'singlecrossplant', ('52574a', 'bcca9e', '718f65', 'b4b074', 'dccec9', '839369'), 'rack'),
 ('garden', 'Maison-atelier de préparation des petits pots de fleurs à trèfle', 'cloverpot', ('5c6154', 'c6d1a7', '879a9e', 'bcb984', 'e7d9d4', '8f9e79'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à pied central', 'pedestalplanter', ('636760', 'ceddb7', 'b9a488', 'c4c598', 'f3e5e0', '9ca981'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à double croûte', 'doublecrust', ('694037', 'cab681', 'bd8d65', 'cca05f', 'eac9c1', '91996b'), 'drying'),
 ('food', 'Maison-atelier de préparation des galettes à noix centrale', 'nutcake', ('754c43', 'd4c38f', 'af8a7c', 'd5af6e', 'f5d4ce', '9da37a'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de baies en quartiers', 'quarterberry', ('795650', 'dbd4a8', 'bb7e80', 'd5be89', 'f7ddd7', 'a7ae82'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites trousses à bande ronde', 'roundstrapcase', ('51383a', 'b9ad85', '9d7464', 'b69c69', 'e0c5c0', '86916c'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à fermeture cousue', 'stitchedclosure', ('604445', 'c8b993', '8e9b9b', 'c1ab76', 'eed0cb', '969e78'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites boîtes de cuir à deux poignées', 'twohandlecase', ('675051', 'd0c7a2', 'c79579', 'cab688', 'f6dcd8', '9aa884'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites souris sur socle de bois', 'mousebase', ('61483d', 'c1bd90', '95836b', 'bca76c', 'e3cbc3', '8c9669'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à trois grains', 'threegrainbadge', ('6c4549', 'cbbd9c', 'a67c84', 'c9ad77', 'efd1d1', '959e7a'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites maquettes décoratives de pont', 'bridgeornament', ('636363', 'cedebf', '90a7a9', 'c2c49f', 'f2e5e3', '9daa89'), 'drying'),
 ('home', 'Maison-atelier de montage des petites boîtes de couture à étagère', 'threadcubby', ('59413f', 'bdb994', '987e71', 'b9a67a', 'e1c8c4', '8b976f'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de linge et boîte', 'linenboxstand', ('634c47', 'c4c295', '899da2', 'c2ad75', 'ebd2ce', '8f9e78'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec deux bols', 'doublebowltray', ('715650', 'd5cd9d', 'c2967e', 'd2ba82', 'f7dcd6', '9fa781'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v35:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
