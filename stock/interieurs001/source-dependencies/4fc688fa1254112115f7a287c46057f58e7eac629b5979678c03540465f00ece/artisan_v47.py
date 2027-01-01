"""Catalogue 47: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'slantreelstand':(
 B(0,'dark','wood',0,0,0,.285,.027,.178),
 P(0,'raw','wood',(-.12,.027,0),(-.088,.19,0),.014),P(0,'raw','wood',(.12,.027,0),(.088,.19,0),.014),
 P(1,'accent','wood',(-.09,.19,0),(.09,.19,0),.01),
 F(2,'light','cloth',(-.064,.19,0),(.065,.19,0),.034,.033,16)),
'hexcaddy':(
 B(0,'dark','wood',0,0,0,.284,.031,.18),
 B(0,'raw','wood',0,.031,-.078,.283,.07,.022),
 rel(1,'accent','wood',-.068,.031,0,(R(0,'accent','wood',0,.058,.043,.064,8),)),
 B(2,'light','wood',.066,.031,0,.023,.061,.146)),
'boardstand':(
 B(0,'dark','wood',0,0,0,.278,.027,.177),
 P(0,'raw','wood',(-.118,.027,0),(-.118,.215,0),.014),P(0,'raw','wood',(.118,.027,0),(.118,.215,0),.014),
 P(1,'accent','wood',(-.118,.102,0),(.118,.102,0),.011),
 P(2,'light','wood',(-.118,.211,0),(.118,.211,0),.013)),
'shorthook':(
 B(0,'dark','metal',0,0,0,.243,.025,.134,.005),
 P(0,'raw','metal',(0,.025,0),(0,.159,0),.014),
 C(1,'accent','metal',((0,.15,0),(-.062,.17,0),(-.081,.128,0)),.009),
 C(2,'light','metal',((0,.151,0),(.071,.17,0),(.086,.124,0)),.009)),
'tripletrivet':(
 B(0,'dark','metal',0,0,0,.274,.021,.185,.004),
 P(1,'accent','metal',(-.111,.036,-.06),(.111,.036,-.06),.01),
 P(1,'accent','metal',(-.111,.036,.06),(.111,.036,.06),.01),
 P(2,'light','metal',(-.112,.037,0),(.112,.037,0),.009)),
'tubularlamp':(
 T(0,'raw','metal',((0,.06),(.022,.093),(.063,.093),(.113,.066),(.138,.041))),
 R(1,'accent','metal',.137,.052,.04,.008),
 C(2,'light','metal',((.056,.103,0),(.122,.139,0),(.144,.071,0),(.094,.043,0)),.011)),
'doublegroovevase':(
 T(0,'raw','ceramic',((0,.064),(.02,.096),(.071,.11),(.092,.082),(.111,.119),(.142,.075),(.17,.05),(.185,.061),(.185,.047),(.166,.035),(.024,.06))),
 R(1,'accent','glaze',.092,.085,.075,.006),
 R(2,'light','glaze',.142,.077,.068,.006)),
'narrowsidejug':(
 T(0,'raw','ceramic',((0,.063),(.021,.097),(.086,.114),(.141,.08),(.16,.052),(.16,.04),(.142,.034),(.025,.058))),
 C(1,'accent','ceramic',((-.085,.13,0),(-.126,.15,0),(-.128,.074,0),(-.104,.052,0)),.009),
 C(2,'light','ceramic',((.082,.131,0),(.126,.15,0),(.128,.074,0),(.104,.052,0)),.009)),
'scallopdish':(
 T(0,'raw','ceramic',((0,.092),(.019,.14),(.046,.149),(.052,.149),(.052,.134),(.041,.122),(.018,.087))),
 R(1,'accent','glaze',.049,.151,.142,.004),
 *tuple(S(2,'light','glaze',.134*cos(i*2*pi/9),.053,.134*sin(i*2*pi/9),.01,.006,.01)for i in range(9))),
'archflappouch':(
 B(0,'raw','cloth',0,0,0,.259,.087,.17,.015),
 C(1,'accent','cloth',((-.106,.087,.058),(-.071,.114,.071),(0,.125,.076),(.071,.114,.071),(.106,.087,.058)),.008),
 F(2,'light','metal',(0,.125,.076),(0,.135,.076),.014,.013,16)),
'crossshuttle':(
 B(0,'dark','wood',0,0,0,.281,.024,.105,.006),
 F(1,'accent','cloth',(-.068,.04,0),(.068,.04,0),.02,.02,16),
 P(2,'light','cloth',(-.075,.063,-.027),(.077,.063,.027),.004)),
'uprightribbon':(
 B(0,'raw','cloth',0,0,0,.272,.024,.145,.004),
 C(1,'accent','cloth',((-.084,.026,0),(-.12,.095,0),(-.071,.14,0),(-.027,.073,0),(-.084,.026,0)),.007),
 C(2,'light','cloth',((.025,.027,0),(.077,.099,.009),(.123,.069,.023),(.086,.028,.022)),.007)),
'sidebooktabs':(
 B(0,'raw','cloth',0,0,0,.257,.046,.179,.004),
 B(1,'dark','wood',0,.046,0,.269,.012,.188,.003),
 *tuple(B(2,'accent','cloth',.14,.043,z,.023,.008,.024,.002)for z in(-.067,-.01,.048))),
'angledfold':(
 B(0,'raw','cloth',0,0,0,.267,.023,.176),
 P(1,'accent','cloth',(-.112,.032,-.064),(-.04,.032,.065),.007),
 P(2,'light','cloth',(.112,.032,-.064),(.046,.032,.065),.007)),
'twonoteposts':(
 B(0,'dark','wood',0,0,0,.273,.027,.17),
 P(0,'raw','wood',(-.08,.027,0),(-.08,.155,0),.011),
 P(1,'accent','wood',(.08,.027,0),(.08,.155,0),.011),
 B(2,'light','cloth',0,.155,0,.225,.017,.127,.003)),
'radialpotstand':(
 B(0,'dark','wood',0,0,0,.261,.027,.18),
 *tuple(P(1,'accent','wood',(.075*cos(i*2*pi/3),.027,.075*sin(i*2*pi/3)),(.039*cos(i*2*pi/3),.128,.039*sin(i*2*pi/3)),.013)for i in range(3)),
 T(2,'light','ceramic',((.128,.062),(.148,.096),(.187,.107),(.202,.099),(.202,.086),(.15,.061)))),
'doublefanpot':(
 T(0,'raw','ceramic',((0,.061),(.021,.092),(.084,.106),(.102,.1),(.102,.087),(.025,.059))),
 P(1,'accent','wood',(0,.102,0),(-.051,.218,0),.008),
 S(1,'light','cloth',-.064,.193,0,.039,.025,.026),
 P(2,'accent','wood',(0,.102,0),(.046,.206,0),.008),
 S(2,'detail','cloth',.07,.197,0,.04,.025,.025)),
'upperdiagtrellis':(
 B(0,'raw','wood',0,0,0,.28,.027,.177),
 P(0,'dark','wood',(-.12,.027,0),(-.12,.23,0),.012),P(0,'dark','wood',(.12,.027,0),(.12,.23,0),.012),
 P(1,'accent','wood',(-.12,.12,0),(.12,.22,0),.009),
 P(2,'light','wood',(-.12,.04,.015),(.12,.138,.015),.009)),
'asymbun':(
 B(0,'dark','wood',0,0,0,.28,.026,.18,.005),
 S(1,'accent','wood',-.08,.058,0,.044,.032,.052),
 S(2,'light','wood',.005,.07,.013,.043,.044,.061),
 S(2,'detail','wood',.084,.062,-.01,.036,.036,.054)),
'doubleseedpie':(
 T(0,'raw','wood',((0,.086),(.023,.128),(.06,.131),(.069,.122))),
 R(1,'light','cloth',.068,.124,.103,.007),
 *tuple(S(2,'accent','ceramic',rad*cos(i*pi/4),.081,rad*sin(i*pi/4),.007,.005,.008)for rad in(.052,.088)for i in range(8))),
'breadberries':(
 B(0,'dark','wood',0,0,0,.29,.03,.21,.005),
 B(1,'accent','wood',-.073,.03,0,.096,.043,.084,.009),
 S(2,'light','ceramic',.049,.06,-.044,.03,.029,.03),
 S(2,'detail','ceramic',.087,.053,.036,.025,.023,.026)),
'doublebuttoncase':(
 B(0,'raw','cloth',0,0,0,.272,.087,.15,.009),
 B(1,'accent','cloth',-.065,.087,0,.028,.014,.15,.003),
 B(2,'light','cloth',.065,.087,0,.028,.014,.15,.003),
 F(2,'detail','metal',(.065,.103,.038),(.065,.114,.038),.014,.013,16)),
'starpurse':(
 B(0,'raw','cloth',0,0,0,.251,.102,.174,.015),
 B(1,'accent','cloth',0,.102,0,.24,.025,.164,.006),
 *tuple(P(2,'light','cloth',(0,.13,.033),(.048*cos(i*2*pi/5),.13,.033+.048*sin(i*2*pi/5)),.004)for i in range(5))),
'curvedfish':(
 S(0,'raw','wood',-.027,.061,0,.102,.061,.047),
 C(1,'accent','wood',((.054,.061,0),(.133,.097,.012),(.145,.065,0),(.128,.03,-.011),(.054,.061,0)),.011),
 C(2,'light','wood',((-.04,.088,0),(-.009,.143,0),(.027,.091,0)),.009)),
'tribeadbadge':(
 B(0,'raw','metal',0,0,0,.196,.025,.143,.005),
 P(1,'accent','metal',(-.059,.038,-.038),(.059,.038,-.038),.006),
 *tuple(S(2,'light','glaze',x,.054,z,.021,.017,.019)for x,z in((-.045,-.035),(.045,-.035),(0,.045)))),
'gametablemodel':(
 B(0,'dark','wood',0,0,0,.28,.027,.18),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.15,z),.01)for x in(-.11,.11)for z in(-.065,.065)),
 B(1,'accent','wood',0,.15,0,.282,.024,.179),
 *tuple(F(2,'light','wood',(x,.174,z),(x,.19,z),.016,.014,14)for x,z in((-.06,-.045),(0,.02),(.06,-.04)))),
'yarnshuttlecaddy':(
 B(0,'dark','wood',0,0,0,.281,.029,.177),
 S(1,'accent','cloth',-.066,.071,0,.044,.042,.044),
 F(2,'light','wood',(.073,.046,-.057),(.073,.046,.057),.02,.02,16)),
'arcwovenrack':(
 B(0,'dark','wood',0,0,0,.278,.027,.177),
 P(0,'raw','wood',(-.118,.027,0),(-.118,.224,0),.012),P(0,'raw','wood',(.118,.027,0),(.118,.224,0),.012),
 C(1,'accent','wood',((-.118,.103,0),(0,.123,.012),(.118,.103,0)),.01),
 C(2,'light','wood',((-.118,.206,0),(0,.227,.013),(.118,.206,0)),.01)),
'bowlgobletmeal':(
 B(0,'dark','wood',0,0,0,.294,.033,.216,.006),
 rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.038),(.014,.054),(.058,.063),(.058,.05),(.018,.03))),)),
 rel(2,'light','ceramic',.073,.033,0,(T(0,'light','ceramic',((0,.039),(.021,.05),(.034,.026),(.066,.028),(.113,.049),(.113,.038),(.073,.022))),))),
'railmodel':(
 B(0,'dark','wood',0,0,0,.285,.027,.179),
 P(0,'raw','wood',(-.12,.027,0),(-.12,.23,0),.013),P(0,'raw','wood',(.12,.027,0),(.12,.23,0),.013),
 P(1,'accent','wood',(-.12,.093,0),(.12,.093,0),.011),
 P(2,'light','wood',(-.12,.23,0),(.12,.23,0),.013),
 *tuple(P(2,'dark','wood',(x,.093,0),(x,.23,0),.008)for x in(-.06,0,.06))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits dévidoirs à pieds inclinés', 'slantreelstand', ('59343c', 'bdba88', '997866', 'bda263', 'dab7b8', '7c9868'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à compartiment hexagonal', 'hexcaddy', ('714848', 'cfc792', '8f9d9b', 'ceae6c', 'e9cdcf', '95af79'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits supports de cartes à double traverse', 'boardstand', ('79545b', 'dbd4b4', 'c6a39c', 'd4c094', 'f8dcda', '9eba8b'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits crochets pour manteaux à branche courte', 'shorthook', ('4a293e', 'b3b096', '997b67', 'b9a375', 'd9bebf', '749470'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à trois traverses', 'tripletrivet', ('5c3c4e', 'c4c3a5', '899aa9', 'c9b27f', 'ecccd0', '90ac81'), 'fitting'),
 ('metal', 'Maison-atelier de montage de lampes à poignée tubulaire', 'tubularlamp', ('6a5065', 'd5d5bd', 'cb9789', 'd6bd9e', 'fadce4', '93b792'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à gorge double', 'doublegroovevase', ('623e42', 'c0c19b', '7e8c79', 'c1a578', 'dcc1c5', '829c6a'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de pots à deux anses étroites', 'narrowsidejug', ('6c4855', 'cec9ab', 'ac7f89', 'c8b58c', 'edd2d2', '94ae7b'), 'drying'),
 ('ceramic', 'Maison-atelier de peinture de petites coupelles à double bord festonné', 'scallopdish', ('845860', 'dcd6b1', '97b5ba', 'd9c48d', 'f9e1de', '9eb688'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à rabat en arc', 'archflappouch', ('5c2f51', 'bcb7a7', '8071a5', 'b8a195', 'e2bec7', '869971'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des petites navettes à fil croisé', 'crossshuttle', ('693f5c', 'cec8ae', 'bb8386', 'ccaa97', 'f2ced5', '90a87d'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle verticale', 'uprightribbon', ('6f5b6d', 'dbe1c9', '97abc6', 'd6c3b0', 'fce4e6', 'a1be8e'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à trois onglets latéraux', 'sidebooktabs', ('55353f', 'bebd9b', 'a47a75', 'b6a678', 'ddc2bf', '7d9a6a'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats étroits divergents', 'angledfold', ('6a404d', 'cfc499', '839aa9', 'cab076', 'efd1cc', '93a577'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur double pied', 'twonoteposts', ('764e5f', 'dbd6b2', 'c0ad94', 'd7c087', 'fcdbde', 'aabd8b'), 'fitting'),
 ('garden', 'Maison-atelier de montage de pots à support radial', 'radialpotstand', ('524d4f', 'bacd9a', '708f6c', 'b6ac6f', 'dbc7c7', '7a9968'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles en éventail double', 'doublefanpot', ('615c59', 'c9d9a8', '8b9aaa', 'c3ba84', 'e6d7d7', '8ba978'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages à diagonale haute', 'upperdiagtrellis', ('6d676a', 'd6e5bd', 'c2a999', 'cbcb9d', 'f7e8e3', '9db985'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à trois bosses asymétriques', 'asymbun', ('6c343a', 'cbb780', 'ba8b6f', 'cc9f58', 'e7c5bd', '8b9d68'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à deux rangs de graines', 'doubleseedpie', ('7d454b', 'd5c993', 'b18d86', 'dab36c', 'f7d0cf', '9cac7c'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à tranche de pain et deux baies', 'breadberries', ('81545d', 'e1dfac', 'c2868f', 'dfc28c', 'fadedd', 'a6bc89'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride double et bouton', 'doublebuttoncase', ('522f3b', 'b8b182', '9d706c', 'b99965', 'dbbfbf', '7e9867'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à rabat étoilé', 'starpurse', ('66404b', 'ccbd95', '939ca8', 'c4ad77', 'eecfca', '93aa78'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits poissons à nageoires arquées', 'curvedfish', ('724c5c', 'd9d0a9', 'cc9b8b', 'd2bd89', 'fbe0dc', '9cb489'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à trois perles triangulées', 'tribeadbadge', ('653d41', 'bebf90', '938271', 'bda766', 'e1c3c0', '879b67'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes de table de jeu', 'gametablemodel', ('703f52', 'cdc49c', 'a9808f', 'cfad76', 'f2ced3', '90a87d'), 'assembly'),
 ('home', 'Maison-atelier de montage des petites boîtes à pelote et navette', 'yarnshuttlecaddy', ('6c626c', 'd5eac4', '98abb9', 'cdc9a3', 'f5e7ea', '9db98c'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges à traverse double en arc', 'arcwovenrack', ('5b3941', 'bdb992', '997b7a', 'b8a477', 'ddc3bf', '849f6b'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec bol et coupe haute', 'bowlgobletmeal', ('6a444e', 'c9c798', '8a9fb0', 'c6b072', 'ecd2ce', '8da679'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de balustrade à deux niveaux', 'railmodel', ('7d535c', 'dad7a5', 'c89d8c', 'dbc284', 'f9dcdb', 'a2b487'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v47:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
