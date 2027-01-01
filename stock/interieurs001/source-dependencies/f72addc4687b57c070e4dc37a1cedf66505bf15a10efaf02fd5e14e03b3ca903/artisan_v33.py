"""Catalogue 33: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'quadtraystand':(
 B(0,'dark','wood',0,0,0,.28,.033,.20),
 P(0,'raw','wood',(-.105,.032,-.064),(-.105,.126,-.064),.02),
 P(0,'raw','wood',(.105,.032,-.064),(.105,.126,-.064),.02),
 P(1,'accent','wood',(-.105,.032,.064),(-.105,.126,.064),.02),
 P(1,'accent','wood',(.105,.032,.064),(.105,.126,.064),.02),
 B(2,'light','wood',0,.126,0,.27,.03,.19,.008)),
'bulblampbase':(
 T(0,'raw','wood',((0,.073),(.023,.096),(.05,.055),(.091,.072),(.129,.057),(.155,.029),(.165,.033))),
 R(1,'accent','metal',.12,.061,.053,.008),
 T(2,'light','wood',((.164,.036),(.181,.05),(.195,.037)))),
'tallcaddy':(
 B(0,'dark','wood',0,0,0,.29,.034,.195),
 B(0,'raw','wood',-.13,.033,0,.026,.13,.19),
 B(0,'raw','wood',.13,.033,0,.026,.13,.19),
 B(1,'accent','wood',0,.033,-.08,.25,.13,.025),
 B(2,'light','wood',0,.162,0,.29,.024,.195)),
'twinpull':(
 B(0,'raw','metal',0,0,0,.23,.023,.09,.005),
 B(1,'accent','metal',-.047,.023,0,.05,.024,.048,.005),
 B(1,'accent','metal',.047,.023,0,.05,.024,.048,.005),
 rel(2,'light','metal',-.047,.047,0,(R(0,'light','metal',0,.027,.018,.006),)),
 rel(2,'light','metal',.047,.047,0,(R(0,'light','metal',0,.027,.018,.006),))),
'crossplatterstand':(
 R(0,'raw','metal',0,.096,.083,.014),
 P(1,'accent','metal',(-.082,.014,0),(.082,.014,0),.009),
 P(2,'light','metal',(0,.031,-.082),(0,.031,.082),.009)),
'bentcandle':(
 T(0,'raw','metal',((0,.078),(.024,.095),(.043,.047),(.115,.031))),
 C(1,'accent','metal',((0,.112,0),(-.068,.14,0),(-.068,.185,0)),.01),
 C(1,'accent','metal',((0,.112,0),(.068,.14,0),(.068,.185,0)),.01),
 F(2,'light','ceramic',(-.068,.185,0),(-.068,.24,0),.019,.018,18),
 F(2,'light','ceramic',(.068,.185,0),(.068,.24,0),.019,.018,18),
 F(2,'detail','ceramic',(0,.116,0),(0,.219,0),.02,.019,18)),
'triplebandvase':(
 T(0,'raw','ceramic',((0,.067),(.021,.101),(.087,.114),(.141,.081),(.182,.049),(.182,.037),(.14,.07),(.024,.056))),
 R(1,'accent','glaze',.056,.111,.101,.008),
 R(1,'accent','glaze',.089,.115,.107,.008),
 R(2,'light','glaze',.142,.082,.073,.008)),
'soupbail':(
 T(0,'raw','ceramic',((0,.077),(.023,.112),(.079,.132),(.094,.13),(.094,.117),(.078,.114),(.025,.065))),
 C(1,'accent','metal',((-.129,.089,0),(-.129,.151,0),(0,.205,0),(.129,.151,0),(.129,.089,0)),.008),
 R(2,'light','glaze',.08,.132,.122,.007)),
'doublegroovejar':(
 T(0,'raw','ceramic',((0,.074),(.02,.097),(.06,.109),(.078,.097),(.09,.113),(.126,.112),(.144,.094),(.16,.105),(.171,.104),(.171,.091),(.147,.082),(.025,.061))),
 R(1,'accent','glaze',.094,.114,.104,.007),
 R(2,'light','glaze',.157,.106,.095,.007)),
'triplepad':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.012),
 S(1,'accent','cloth',-.071,.047,0,.048,.021,.081,20,10),
 S(1,'accent','cloth',.071,.047,0,.048,.021,.081,20,10),
 S(2,'light','cloth',0,.049,0,.046,.023,.081,20,10)),
'loopedweave':(
 B(0,'raw','cloth',0,0,0,.29,.023,.16,.008),
 C(1,'accent','cloth',((-.11,.029,-.035),(-.07,.043,.02),(-.027,.029,-.035),(.021,.043,.02),(.066,.029,-.035),(.11,.043,.02)),.005),
 C(2,'light','cloth',((-.11,.034,.035),(-.07,.05,-.02),(-.027,.034,.035),(.021,.05,-.02),(.066,.034,.035),(.11,.05,-.02)),.005)),
'doublebobbin':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.074,.033,0),(-.074,.15,0),.009),
 P(0,'raw','wood',(.074,.033,0),(.074,.15,0),.009),
 F(1,'accent','cloth',(-.074,.054,0),(-.074,.134,0),.039,.039,20),
 F(2,'light','cloth',(.074,.054,0),(.074,.134,0),.039,.039,20)),
'roundjournal':(
 B(0,'dark','cloth',0,0,0,.28,.017,.19,.007),
 B(0,'raw','cloth',0,.017,0,.25,.042,.17,.007),
 B(1,'accent','cloth',0,.059,0,.28,.017,.19,.007),
 P(2,'light','cloth',(.066,.075,-.077),(.066,.075,.105),.004)),
'bandfold':(
 B(0,'raw','cloth',0,0,0,.272,.016,.176,.004),
 B(1,'accent','cloth',0,.016,-.035,.25,.012,.09,.003),
 B(2,'light','cloth',0,.028,-.013,.238,.006,.02,.002)),
'triplecards':(
 B(0,'dark','wood',0,0,0,.28,.034,.20),
 P(0,'raw','wood',(-.108,.033,-.06),(-.108,.151,.044),.017),
 P(0,'raw','wood',(.108,.033,-.06),(.108,.151,.044),.017),
 B(1,'accent','wood',0,.074,.061,.23,.05,.025),
 B(2,'light','cloth',-.065,.113,.077,.055,.043,.008,.002),
 B(2,'detail','cloth',0,.113,.077,.055,.043,.008,.002),
 B(2,'light','cloth',.065,.113,.077,.055,.043,.008,.002)),
'threepostplant':(
 B(0,'dark','wood',0,0,0,.281,.034,.19),
 P(0,'raw','wood',(-.09,.033,-.04),(-.09,.193,-.04),.01),
 P(0,'raw','wood',(.09,.033,-.04),(.09,.193,-.04),.01),
 P(1,'accent','wood',(0,.033,.053),(0,.217,.053),.01),
 P(2,'light','wood',(-.09,.193,-.04),(0,.217,.053),.008),
 P(2,'light','wood',(0,.217,.053),(.09,.193,-.04),.008)),
'twoflowercup':(
 T(0,'raw','ceramic',((0,.062),(.018,.089),(.108,.103),(.12,.102),(.12,.09),(.107,.09),(.022,.055))),
 P(1,'accent','wood',(0,.052,0),(0,.193,0),.005),
 P(2,'accent','wood',(.042,.056,0),(.048,.15,0),.005),
 S(2,'light','cloth',0,.193,0,.028,.018,.025),
 S(2,'detail','cloth',.048,.15,0,.022,.016,.02)),
'rackplanter':(
 B(0,'dark','wood',0,0,0,.29,.033,.20),
 B(0,'raw','wood',-.13,.032,0,.025,.071,.19),
 B(0,'raw','wood',.13,.032,0,.025,.071,.19),
 B(1,'accent','wood',0,.032,-.08,.25,.071,.025),
 P(2,'light','wood',(-.10,.101,-.032),(.10,.145,-.032),.008)),
'spicedloaf':(
 S(0,'raw','ceramic',0,.051,0,.125,.051,.07,24,12),
 S(1,'accent','ceramic',-.065,.091,0,.009,.005,.006),
 S(1,'accent','ceramic',-.027,.104,.027,.009,.005,.006),
 S(2,'light','ceramic',.027,.104,-.027,.009,.005,.006),
 S(2,'light','ceramic',.065,.091,0,.009,.005,.006)),
'crosscake':(
 F(0,'raw','ceramic',(0,0,0),(0,.028,0),.105,.105,26),
 P(1,'accent','ceramic',(-.078,.032,0),(.078,.032,0),.005),
 P(2,'light','ceramic',(0,.04,-.078),(0,.04,.078),.005)),
'mixfruitbowl':(
 T(0,'raw','ceramic',((0,.074),(.02,.107),(.06,.133),(.076,.131),(.076,.119),(.058,.109),(.022,.063))),
 S(1,'accent','ceramic',-.047,.065,0,.03,.026,.026),
 S(1,'accent','ceramic',.047,.065,-.01,.028,.025,.028),
 S(2,'light','ceramic',0,.06,.045,.032,.021,.025)),
'twinseamcase':(
 B(0,'raw','cloth',0,0,0,.277,.047,.198,.012),
 P(1,'accent','cloth',(-.115,.048,-.045),(.115,.048,-.045),.004),
 P(2,'light','cloth',(-.115,.048,.045),(.115,.048,.045),.004)),
'doubleboundcase':(
 B(0,'raw','cloth',0,0,0,.272,.046,.19,.012),
 B(1,'accent','cloth',-.071,.046,0,.035,.017,.19,.006),
 B(2,'light','cloth',.071,.046,0,.035,.017,.19,.006)),
'sidejournalloop':(
 B(0,'raw','cloth',0,0,0,.27,.045,.194,.012),
 B(1,'accent','cloth',0,.045,-.035,.25,.021,.109,.007),
 C(2,'light','cloth',((.115,.05,-.05),(.148,.064,0),(.115,.05,.05)),.006)),
'wingowl':(
 S(0,'raw','wood',0,.067,0,.083,.067,.059,22,12),
 S(1,'accent','wood',0,.142,0,.065,.044,.048),
 S(2,'light','wood',-.085,.076,0,.039,.037,.032),
 S(2,'light','wood',.085,.076,0,.039,.037,.032)),
'pairedleafbrooch':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.104,.104,26),
 R(1,'accent','metal',.027,.087,.078,.006),
 S(2,'light','glaze',-.034,.038,.027,.026,.012,.022),
 S(2,'detail','glaze',.034,.038,-.027,.026,.012,.022)),
'gateornament':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.104,.033,0),(-.104,.184,0),.02),
 P(0,'raw','wood',(.104,.033,0),(.104,.184,0),.02),
 P(1,'accent','wood',(-.104,.184,0),(0,.239,0),.014),
 P(1,'accent','wood',(0,.239,0),(.104,.184,0),.014),
 B(2,'light','wood',0,.138,.013,.19,.035,.025)),
'brushdivider':(
 B(0,'dark','wood',0,0,0,.279,.035,.20),
 B(0,'raw','wood',-.126,.034,0,.026,.092,.19),
 B(0,'raw','wood',.126,.034,0,.026,.092,.19),
 B(1,'accent','wood',0,.034,0,.022,.084,.18),
 F(2,'light','wood',(-.069,.048,-.054),(-.069,.048,.064),.014,.014,16)),
'linenbasketstand':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.102,0),.015),
 P(0,'raw','wood',(.11,.033,0),(.11,.102,0),.015),
 B(1,'accent','wood',0,.102,0,.24,.024,.14),
 rel(2,'light','wood',.06,.126,0,(T(0,'light','wood',((0,.035),(.02,.052),(.05,.055),(.05,.045),(.02,.03))),)),
 B(2,'detail','cloth',-.06,.126,0,.09,.035,.10,.01)),
'cupandspoon':(
 B(0,'dark','wood',0,0,0,.29,.035,.215,.01),
 rel(1,'accent','ceramic',-.068,.035,0,(T(0,'accent','ceramic',((0,.04),(.019,.059),(.07,.063),(.07,.052),(.021,.034))),)),
 P(2,'light','wood',(.062,.041,-.06),(.062,.041,.046),.005),
 S(2,'light','wood',.062,.041,.068,.015,.006,.023)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits supports de plateaux à quatre pieds', 'quadtraystand', ('594235', 'c0b68e', 'a0715c', 'b8ab67', 'dcc0bb', '8a8d6a'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de petits pieds de lampe bombés', 'bulblampbase', ('6a4f3f', 'cbbc91', '8f948a', 'c2b069', 'e9cfcb', '9c9d79'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petits coffrets à tablette haute', 'tallcaddy', ('6b544b', 'd0c7ac', 'bf9384', 'c6bb8a', 'f1d7d4', '9ea184'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits tirants à deux anneaux', 'twinpull', ('473939', 'b3ae99', 'a2765a', 'b6a97b', 'ddc4c4', '7f8b74'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits supports de plats en croix', 'crossplatterstand', ('524542', 'c2baa1', '8b8e9a', 'bfb17e', 'e9d0ce', '949c7e'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petits porte-bougies à trois cintres', 'bentcandle', ('5e5252', 'ccc5b7', 'c68473', 'c5ba96', 'f1d9db', '95a088'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à triple bande', 'triplebandvase', ('614b3f', 'c2bca0', '84896e', 'bbad7b', 'e2c9c7', '8f9070'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites soupières à poignée haute', 'soupbail', ('644e4b', 'c9c2a9', 'ab7577', 'c0b688', 'ecd3d2', '9a9b7a'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à cannelure double', 'doublegroovejar', ('755c4f', 'd0c8a8', '94a4a1', 'cabe87', 'f5dbd7', '9da180'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à trois galbes', 'triplepad', ('583e4b', 'c0b4a9', '886b9c', 'b4a69a', 'e5c8cb', '908f74'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à bordure entrelacée', 'loopedweave', ('63474f', 'cbbeae', 'bc7676', 'c1ad95', 'eed1d2', '989779'), 'loom'),
 ('cloth', 'Maison-atelier de montage des petites bobines sur deux axes', 'doublebobbin', ('625c5e', 'd1d0c2', '919caf', 'c4bfa7', 'f7e0dc', 'a2a688'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à coin rond', 'roundjournal', ('53413b', 'bfbc9f', 'a97669', 'b4ad7a', 'e2c9c5', '898d6f'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabat en bande', 'bandfold', ('614a42', 'c9bc96', '868f96', 'c1b076', 'edd1cb', '989675'), 'sorting'),
 ('paper', 'Maison-atelier de montage des supports de trois fiches', 'triplecards', ('66514d', 'd3c7a8', 'bc9b7f', 'c7b980', 'f5d9d6', 'a8a782'), 'fitting'),
 ('garden', 'Maison-atelier de montage des supports de plantes à trois montants', 'threepostplant', ('525b48', 'bdc9a0', '778862', 'b1b573', 'ddd0ca', '888e6a'), 'rack'),
 ('garden', 'Maison-atelier de préparation des godets à fleurs à deux étages', 'twoflowercup', ('5a6350', 'c5cea7', '8b9199', 'b7bc81', 'e6d9d3', '929778'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à rampe de tiges', 'rackplanter', ('5f675a', 'cbd8b5', 'bb9981', 'bdc693', 'f0e3dd', '9da07e'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains saupoudrés de graines', 'spicedloaf', ('694435', 'cbb583', 'c38662', 'c9a55e', 'ebcbc2', '96946c'), 'drying'),
 ('food', 'Maison-atelier de préparation de petites galettes à graines en croix', 'crosscake', ('734e3f', 'd3c08f', 'b38177', 'd0b26b', 'f4d4cd', 'a09c79'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de fruits mélangés', 'mixfruitbowl', ('75564a', 'd8cfa6', 'bd7379', 'cebf84', 'f4dbd4', 'a8a57f'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites trousses à double couture', 'twinseamcase', ('513c38', 'baac87', 'a36d61', 'b3a168', 'e1c7c1', '8b8c6d'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à deux bandes de renfort', 'doubleboundcase', ('5e4641', 'c7b693', '929296', 'bcae73', 'edd0ca', '999777'), 'assembly'),
 ('leather', 'Maison-atelier de montage de petits porte-carnets à boucle latérale', 'sidejournalloop', ('63504b', 'cdc2a0', 'c98a72', 'c3b783', 'f3dad5', '9b9f81'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites chouettes aux ailes entrouvertes', 'wingowl', ('614c3b', 'c2bc92', '9b7c68', 'b9ac6b', 'e4cdc4', '91916a'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à deux feuilles', 'pairedleafbrooch', ('6a4745', 'caba9c', 'aa737f', 'c4b074', 'eed1d0', '989779'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites maquettes décoratives de portique', 'gateornament', ('5f635d', 'cbd9bd', '929ca2', 'bbc59a', 'efe3e0', '9ea186'), 'drying'),
 ('home', 'Maison-atelier de montage de petites boîtes de brosses à séparateur', 'brushdivider', ('59453d', 'beb896', '9e776e', 'b6ab79', 'e2cac5', '909270'), 'lathe'),
 ('home', 'Maison-atelier de montage des supports de linge et petite corbeille', 'linenbasketstand', ('614e43', 'c3bf95', '8d949d', 'bdb072', 'ead2cd', '929777'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec coupe et cuillère', 'cupandspoon', ('6d564a', 'd2c89b', 'c48b77', 'cbbb7d', 'f4dad3', 'a09e7e'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v33:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
