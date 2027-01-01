"""Catalogue 34: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'foldchair':(
 P(0,'raw','wood',(-.09,.003,-.065),(-.09,.134,.071),.018),
 P(0,'raw','wood',(.09,.003,-.065),(.09,.134,.071),.018),
 P(1,'accent','wood',(-.09,.003,.065),(-.09,.134,-.071),.018),
 P(1,'accent','wood',(.09,.003,.065),(.09,.134,-.071),.018),
 B(2,'light','wood',0,.134,0,.22,.025,.17,.008)),
'twopenbase':(
 T(0,'raw','wood',((0,.079),(.019,.098),(.045,.054),(.092,.04),(.11,.06))),
 rel(1,'accent','ceramic',-.035,.11,0,(T(0,'accent','ceramic',((0,.03),(.017,.039),(.051,.042),(.051,.032),(.018,.021))),)),
 rel(2,'light','ceramic',.035,.11,0,(T(0,'light','ceramic',((0,.03),(.017,.039),(.065,.042),(.065,.032),(.018,.021))),))),
'doubleknobcase':(
 B(0,'dark','wood',0,0,0,.28,.035,.20),
 B(0,'raw','wood',-.125,.034,0,.026,.13,.19),
 B(0,'raw','wood',.125,.034,0,.026,.13,.19),
 B(1,'accent','wood',0,.061,.084,.25,.096,.027),
 S(2,'light','wood',-.066,.11,.103,.015,.013,.014),
 S(2,'light','wood',.066,.11,.103,.015,.013,.014)),
'doorknockerring':(
 B(0,'raw','metal',0,0,0,.15,.025,.12,.007),
 B(1,'accent','metal',0,.025,0,.064,.03,.053,.005),
 R(2,'light','metal',.055,.046,.032,.011)),
'tripodplatter':(
 F(0,'raw','metal',(-.066,0,0),(-.066,.081,0),.014,.016,12),
 F(0,'raw','metal',(.033,0,.057),(.033,.081,.057),.014,.016,12),
 F(0,'raw','metal',(.033,0,-.057),(.033,.081,-.057),.014,.016,12),
 R(1,'accent','metal',.079,.088,.062,.009),
 rel(2,'light','ceramic',0,.088,0,(T(0,'light','ceramic',((0,.061),(.013,.109),(.029,.125),(.029,.114),(.016,.099),(.01,.05))),))),
'squarelantern':(
 B(0,'raw','metal',0,0,0,.13,.021,.13,.005),
 P(0,'raw','metal',(-.051,.021,-.051),(-.051,.151,-.051),.007),
 P(0,'raw','metal',(.051,.021,.051),(.051,.151,.051),.007),
 P(1,'accent','metal',(-.051,.021,.051),(-.051,.151,.051),.007),
 P(1,'accent','metal',(.051,.021,-.051),(.051,.151,-.051),.007),
 B(2,'light','metal',0,.151,0,.137,.025,.137,.006)),
'flarebottle':(
 T(0,'raw','ceramic',((0,.072),(.021,.101),(.102,.116),(.148,.069),(.168,.040),(.184,.061),(.184,.049),(.165,.033),(.025,.056))),
 R(1,'accent','glaze',.102,.117,.107,.008),
 R(2,'light','glaze',.178,.059,.049,.008)),
'highhandlecup':(
 T(0,'raw','ceramic',((0,.066),(.021,.095),(.08,.106),(.095,.106),(.095,.095),(.08,.093),(.024,.057))),
 C(1,'accent','ceramic',((.103,.091,0),(.143,.121,0),(.165,.089,0),(.109,.041,0)),.009),
 R(2,'light','glaze',.087,.108,.099,.007)),
'domepot':(
 T(0,'raw','ceramic',((0,.075),(.022,.103),(.109,.114),(.133,.101),(.133,.087),(.108,.102),(.026,.064))),
 T(1,'accent','ceramic',((.132,.091),(.141,.103),(.173,.072),(.184,.019),(.174,.019),(.144,.089))),
 S(2,'light','glaze',0,.19,0,.021,.015,.021)),
'sidebolster':(
 B(0,'raw','cloth',0,0,0,.28,.039,.195,.012),
 F(1,'accent','cloth',(-.11,.052,-.057),(.11,.052,-.057),.032,.032,20),
 F(2,'light','cloth',(-.11,.052,.057),(.11,.052,.057),.032,.032,20)),
'reverseweave':(
 B(0,'raw','cloth',0,0,0,.29,.023,.163,.008),
 C(1,'accent','cloth',((-.115,.026,-.04),(-.054,.043,0),(0,.026,.04),(.054,.043,0),(.115,.026,-.04)),.005),
 C(2,'light','cloth',((-.115,.032,.04),(-.054,.049,0),(0,.032,-.04),(.054,.049,0),(.115,.032,.04)),.005)),
'twinwoolposts':(
 B(0,'dark','wood',0,0,0,.28,.035,.17),
 P(0,'raw','wood',(-.081,.034,0),(-.081,.182,0),.012),
 P(0,'raw','wood',(.081,.034,0),(.081,.182,0),.012),
 S(1,'accent','cloth',-.081,.13,0,.046,.046,.042,20,10),
 S(2,'light','cloth',.081,.13,0,.045,.045,.043,20,10)),
'threebandjournal':(
 B(0,'dark','cloth',0,0,0,.277,.017,.19,.004),
 B(0,'raw','cloth',0,.017,0,.249,.041,.17,.004),
 B(1,'accent','cloth',0,.058,0,.277,.017,.19,.005),
 B(2,'light','cloth',-.078,.075,0,.016,.005,.19,.002),
 B(2,'detail','cloth',0,.075,0,.016,.005,.19,.002),
 B(2,'light','cloth',.078,.075,0,.016,.005,.19,.002)),
'crossletter':(
 B(0,'raw','cloth',0,0,0,.265,.017,.182,.004),
 B(1,'accent','cloth',0,.017,-.036,.245,.01,.093,.003),
 P(2,'light','cloth',(-.115,.029,-.07),(.115,.029,.07),.004),
 P(2,'light','cloth',(-.115,.038,.07),(.115,.038,-.07),.004)),
'tiercards':(
 B(0,'dark','wood',0,0,0,.28,.034,.198),
 P(0,'raw','wood',(-.11,.033,-.063),(-.11,.181,.045),.017),
 P(0,'raw','wood',(.11,.033,-.063),(.11,.181,.045),.017),
 B(1,'accent','wood',0,.062,.057,.24,.055,.025),
 B(2,'light','cloth',-.065,.113,.07,.058,.043,.008,.002),
 B(2,'detail','cloth',0,.128,.045,.058,.043,.008,.002),
 B(2,'light','cloth',.065,.142,.02,.058,.043,.008,.002)),
'cuttingarch':(
 B(0,'dark','wood',0,0,0,.275,.035,.18),
 C(1,'accent','wood',((-.105,.034,0),(-.093,.165,0),(-.058,.222,0),(.058,.222,0),(.093,.165,0),(.105,.034,0)),.01),
 P(2,'light','wood',(-.094,.146,0),(.094,.146,0),.006)),
'asymbloompots':(
 T(0,'raw','ceramic',((0,.065),(.02,.091),(.11,.101),(.121,.101),(.121,.088),(.108,.088),(.022,.055))),
 P(1,'accent','wood',(-.01,.055,0),(-.046,.185,0),.005),
 P(2,'accent','wood',(.03,.055,0),(.068,.167,.02),.005),
 S(2,'light','cloth',-.046,.185,0,.027,.02,.024),
 S(2,'detail','cloth',.068,.167,.02,.023,.015,.022)),
'centergardenbox':(
 B(0,'dark','wood',0,0,0,.286,.034,.21),
 B(0,'raw','wood',-.129,.033,0,.026,.071,.20),
 B(0,'raw','wood',.129,.033,0,.026,.071,.20),
 B(1,'accent','wood',0,.033,-.086,.251,.071,.025),
 B(2,'light','wood',0,.033,0,.024,.065,.16)),
'twinbun':(
 S(0,'raw','ceramic',-.05,.05,0,.074,.05,.068,24,12),
 S(1,'accent','ceramic',.05,.05,0,.074,.05,.068,24,12),
 P(2,'light','ceramic',(-.075,.104,0),(.075,.104,0),.005)),
'fruitbiscuit':(
 F(0,'raw','ceramic',(0,0,0),(0,.028,0),.102,.103,26),
 R(1,'accent','ceramic',.028,.09,.079,.008),
 S(2,'light','ceramic',0,.037,0,.044,.019,.04)),
'grapesbowl':(
 T(0,'raw','ceramic',((0,.072),(.018,.106),(.061,.131),(.074,.131),(.074,.119),(.06,.109),(.022,.062))),
 S(1,'accent','ceramic',-.043,.06,-.019,.025,.024,.025),
 S(1,'accent','ceramic',.043,.06,-.019,.025,.024,.025),
 S(2,'light','ceramic',0,.067,.039,.025,.025,.025)),
'beltcase':(
 B(0,'raw','cloth',0,0,0,.276,.049,.192,.012),
 B(1,'accent','cloth',0,.049,-.021,.252,.023,.12,.007),
 B(2,'light','cloth',.068,.072,0,.028,.008,.19,.003)),
'oppflapcase':(
 B(0,'raw','cloth',0,0,0,.271,.047,.201,.012),
 B(1,'accent','cloth',0,.047,-.045,.251,.021,.10,.007),
 B(2,'light','cloth',0,.047,.045,.251,.021,.10,.007)),
'twoloopleatherbox':(
 B(0,'dark','cloth',0,0,0,.267,.047,.191,.012),
 B(1,'accent','cloth',0,.047,0,.248,.031,.17,.01),
 rel(2,'light','metal',-.058,.078,0,(R(0,'light','metal',0,.021,.014,.006),)),
 rel(2,'light','metal',.058,.078,0,(R(0,'light','metal',0,.021,.014,.006),))),
'fishkit':(
 S(0,'raw','wood',0,.052,0,.107,.052,.05,22,12),
 S(1,'accent','wood',-.12,.06,0,.036,.039,.012,16,10),
 S(2,'light','wood',.019,.081,.042,.042,.018,.02),
 S(2,'light','wood',.019,.081,-.042,.042,.018,.02)),
'fourpetalbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.103,.103,24),
 R(1,'accent','metal',.027,.085,.077,.006),
 S(2,'light','glaze',-.041,.037,0,.023,.012,.021),
 S(2,'light','glaze',.041,.037,0,.023,.012,.021),
 S(2,'detail','glaze',0,.037,-.041,.021,.012,.023),
 S(2,'detail','glaze',0,.037,.041,.021,.012,.023)),
'archgate':(
 B(0,'dark','wood',0,0,0,.28,.034,.17),
 P(0,'raw','wood',(-.105,.033,0),(-.105,.158,0),.018),
 P(0,'raw','wood',(.105,.033,0),(.105,.158,0),.018),
 C(1,'accent','wood',((-.105,.157,0),(-.075,.213,0),(0,.238,0),(.075,.213,0),(.105,.157,0)),.018),
 B(2,'light','wood',0,.088,.015,.19,.035,.025)),
'toiletcaddy':(
 B(0,'dark','wood',0,0,0,.279,.035,.20),
 B(0,'raw','wood',-.125,.034,0,.025,.096,.19),
 B(0,'raw','wood',.125,.034,0,.025,.096,.19),
 B(1,'accent','wood',0,.034,-.084,.25,.096,.025),
 C(2,'light','wood',((-.125,.129,0),(-.07,.20,0),(.07,.20,0),(.125,.129,0)),.009)),
'combwashshelf':(
 B(0,'dark','wood',0,0,0,.273,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.085,0),.014),
 P(0,'raw','wood',(.11,.033,0),(.11,.085,0),.014),
 B(1,'accent','wood',0,.085,0,.24,.026,.14),
 B(2,'light','cloth',-.06,.111,0,.093,.034,.09,.011),
 F(2,'detail','wood',(.041,.125,-.053),(.041,.125,.053),.012,.012,16)),
'souptray':(
 B(0,'dark','wood',0,0,0,.30,.034,.218,.01),
 rel(1,'accent','ceramic',-.075,.034,0,(T(0,'accent','ceramic',((0,.047),(.018,.067),(.046,.073),(.046,.061),(.02,.035))),)),
 S(2,'light','ceramic',.078,.062,0,.048,.028,.041)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites maquettes de chaises pliantes', 'foldchair', ('594036', 'bdb88e', '9e755f', 'b9a869', 'dcbebc', '889069'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de porte-plumes à double godet', 'twopenbase', ('6b4e41', 'c9bf92', '8e998e', 'c4ae6c', 'eacecd', '9ba179'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petites caisses de tiroirs à deux boutons', 'doubleknobcase', ('6d544e', 'cfcbae', 'bf9989', 'c9ba8e', 'f3d7d7', '9ea685'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits anneaux de heurtoir décoratifs', 'doorknockerring', ('47373a', 'b0b099', 'a07a5d', 'b7a67d', 'ddc2c5', '7d8e73'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits supports de vaisselle à trois pattes', 'tripodplatter', ('534444', 'c0bda2', '8a939e', 'c1af81', 'eacfd0', '93a07e'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petites lanternes à cage carrée', 'squarelantern', ('605255', 'cbc9b9', 'c68a78', 'c8b99a', 'f3d9de', '95a589'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à col court évasé', 'flarebottle', ('614940', 'bfbea0', '828d71', 'bcaa7d', 'e2c7c8', '8d936f'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites tasses à anse haute', 'highhandlecup', ('654d4d', 'c7c5aa', 'aa7a7b', 'c2b48b', 'edd2d4', '999f7a'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à couvercle bombé', 'domepot', ('775c52', 'cfccaa', '94aaa6', 'cdbd8b', 'f7dbda', '9da681'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à bourrelet latéral', 'sidebolster', ('583c4c', 'bdb6a9', '866f9f', 'b5a39c', 'e5c6cc', '8e9273'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à bandes inversées', 'reverseweave', ('644651', 'c9c1af', 'bb7b7a', 'c3ab98', 'efd0d4', '979b79'), 'loom'),
 ('cloth', 'Maison-atelier de montage des petites pelotes de laine avec cadre double', 'twinwoolposts', ('645c61', 'd0d4c4', '91a2b4', 'c7beab', 'f9e0df', 'a2ab89'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à trois bandes', 'threebandjournal', ('533f3c', 'bcbe9f', 'a77a6c', 'b5aa7c', 'e2c7c6', '87906e'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à fil croisé', 'crossletter', ('624944', 'c7bf97', '85949a', 'c3ae79', 'eed0cd', '979a75'), 'sorting'),
 ('paper', 'Maison-atelier de montage des supports de trois cartes en gradins', 'tiercards', ('685150', 'd2cbaa', 'bca184', 'cab884', 'f7d9d9', 'a8ac83'), 'fitting'),
 ('garden', 'Maison-atelier de montage de petits arceaux de bouture', 'cuttingarch', ('525949', 'bacba0', '758c65', 'b2b275', 'ddcecb', '869169'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à petites fleurs asymétriques', 'asymbloompots', ('5b6252', 'c3d1a8', '8a969d', 'b9ba84', 'e7d8d5', '919b78'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à casiers centraux', 'centergardenbox', ('61675d', 'cadcb7', 'bb9f86', 'c0c597', 'f2e3e0', '9da57f'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à deux bosses', 'twinbun', ('694236', 'c8b783', 'c18a65', 'caa260', 'ebc9c3', '94976b'), 'drying'),
 ('food', 'Maison-atelier de préparation des petits biscuits à fruit central', 'fruitbiscuit', ('744d41', 'd1c390', 'b2867b', 'd2b06e', 'f5d3cf', '9fa079'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de raisins', 'grapesbowl', ('77564d', 'd7d3a8', 'bd797e', 'd1be88', 'f6dbd7', 'a8aa80'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites housses à ceinture extérieure', 'beltcase', ('513a39', 'b7ae87', 'a17164', 'b49e6a', 'e1c5c2', '898f6c'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à deux rabats opposés', 'oppflapcase', ('5f4543', 'c5b994', '91979a', 'beac76', 'eecfcc', '989b77'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites boîtes de cuir à deux boucles', 'twoloopleatherbox', ('65504e', 'ccc6a2', 'c99077', 'c6b687', 'f5dad8', '9ba482'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits poissons en bois à nageoires', 'fishkit', ('614a3c', 'bfbe92', '99806b', 'baa96d', 'e4cbc5', '8f9469'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à quatre pétales', 'fourpetalbadge', ('6b4647', 'c8bd9d', 'a97883', 'c6ae77', 'efd0d2', '979b79'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites maquettes de portail cintré', 'archgate', ('616360', 'caddbf', '92a2a7', 'bec49e', 'f1e3e3', '9ea687'), 'drying'),
 ('home', 'Maison-atelier de montage de boîtes à accessoires de toilette avec anse', 'toiletcaddy', ('59433e', 'bbba96', '9c7b71', 'b7a87b', 'e2c8c6', '8e956f'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de linge et peigne', 'combwashshelf', ('624d45', 'c1c296', '8c99a1', 'bfae75', 'ebd1cf', '919b77'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas pour pain et soupe', 'souptray', ('6f564d', 'd1cc9d', 'c4917c', 'ceba81', 'f6dad6', 'a0a37f'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v34:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
