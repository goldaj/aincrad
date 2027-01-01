"""Catalogue 25: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'framecross':(
 B(0,'dark','wood',0,0,0,.29,.035,.21),
 B(0,'raw','wood',-.128,.034,0,.03,.18,.024),
 B(0,'raw','wood',.128,.034,0,.03,.18,.024),
 B(1,'accent','wood',0,.213,0,.286,.025,.024),
 B(2,'light','wood',0,.12,0,.23,.023,.024)),
'spoolpedestal':(
 T(0,'raw','wood',((0,.083),(.024,.10),(.036,.054),(.15,.040))),
 T(1,'accent','wood',((.147,.044),(.166,.073),(.187,.075),(.19,.035))),
 R(2,'light','wood',.09,.047,.039,.009)),
'labelcaddy':(
 B(0,'dark','wood',0,0,0,.28,.033,.20),
 B(0,'raw','wood',-.12,.032,0,.035,.105,.18),
 B(0,'raw','wood',.12,.032,0,.035,.105,.18),
 B(1,'accent','wood',0,.066,.079,.21,.067,.027),
 B(2,'light','cloth',-.04,.085,.094,.084,.03,.006,.001)),
'triplepeg':(
 B(0,'raw','wood',0,0,0,.28,.035,.19),
 C(1,'accent','metal',((-.085,.034,0),(-.085,.10,.03),(-.085,.133,.066)),.009),
 C(1,'accent','metal',((.085,.034,0),(.085,.10,.03),(.085,.133,.066)),.009),
 C(2,'light','metal',((0,.034,0),(0,.12,.02),(0,.15,.07)),.009)),
'hingeplaque':(
 B(0,'dark','wood',0,0,0,.26,.033,.21),
 B(1,'accent','metal',-.04,.033,0,.08,.008,.12,.002),
 B(1,'accent','metal',.04,.033,0,.08,.008,.12,.002),
 F(2,'light','metal',(0,.043,-.063),(0,.043,.063),.008,.008,16)),
'lanternholder':(
 B(0,'dark','wood',0,0,0,.25,.034,.18),
 P(0,'raw','metal',(0,.033,0),(0,.195,0),.011),
 C(1,'accent','metal',((0,.195,0),(.06,.203,0),(.1,.18,0),(.1,.148,0)),.01),
 rel(2,'light','metal',.1,.145,0,(R(0,'light','metal',0,.029,.019,.009),))),
'flaredbowl':(
 T(0,'raw','ceramic',((0,.052),(.022,.082),(.08,.121),(.113,.145),(.113,.132),(.081,.109),(.025,.046))),
 R(1,'accent','glaze',.076,.12,.112,.006),
 R(2,'light','glaze',.106,.14,.132,.007)),
'sauceboat':(
 T(0,'raw','ceramic',((0,.060),(.025,.10),(.083,.12),(.096,.117),(.096,.106),(.078,.10),(.025,.053))),
 C(1,'accent','ceramic',((-.115,.085,0),(-.155,.079,0),(-.153,.047,0),(-.10,.038,0)),.009),
 C(2,'light','glaze',((.087,.092,-.025),(.145,.105,0),(.087,.092,.025)),.008)),
'twinearedpot':(
 T(0,'raw','ceramic',((0,.081),(.02,.103),(.125,.105),(.155,.089),(.155,.077),(.12,.094),(.024,.068))),
 C(1,'accent','ceramic',((-.092,.14,0),(-.135,.13,0),(-.14,.08,0),(-.102,.05,0)),.009),
 C(2,'light','ceramic',((.092,.14,0),(.135,.13,0),(.14,.08,0),(.102,.05,0)),.009)),
'quiltpad':(
 B(0,'raw','cloth',0,0,0,.28,.035,.22,.012),
 S(1,'accent','cloth',0,.046,0,.12,.018,.087,20,10),
 C(2,'light','cloth',((-.095,.055,-.05),(0,.066,0),(.095,.055,.05)),.004)),
'threadbundle':(
 S(0,'raw','cloth',0,.056,0,.095,.056,.07,24,12),
 C(1,'accent','cloth',((-.07,.055,-.05),(0,.105,-.035),(.07,.059,-.05)),.005),
 C(2,'light','cloth',((-.08,.055,.035),(0,.108,.028),(.08,.055,.035)),.005)),
'tasselpouch':(
 B(0,'raw','cloth',0,0,0,.27,.046,.20,.012),
 B(1,'accent','cloth',0,.045,.047,.26,.026,.10,.008),
 C(2,'light','cloth',((.09,.067,.08),(.127,.06,.11),(.14,.044,.123)),.006),
 S(2,'light','cloth',.14,.044,.123,.014,.017,.013)),
'journalcorner':(
 B(0,'dark','cloth',0,0,0,.27,.017,.20,.006),
 B(0,'raw','cloth',0,.017,0,.246,.044,.178,.003),
 B(1,'accent','cloth',0,.061,0,.27,.014,.20,.004),
 B(2,'light','metal',.112,.074,.078,.036,.006,.036,.002)),
'foldcard':(
 B(0,'raw','cloth',0,0,0,.27,.014,.18,.003),
 P(1,'accent','cloth',(-.115,.015,-.07),(.108,.065,-.07),.006),
 P(1,'accent','cloth',(-.115,.015,.07),(.108,.065,.07),.006),
 B(2,'light','cloth',.065,.047,0,.08,.007,.12,.002)),
'clipnotes':(
 B(0,'dark','wood',0,0,0,.28,.032,.20),
 B(0,'raw','cloth',0,.032,0,.23,.016,.15,.003),
 P(1,'accent','metal',(-.09,.048,-.062),(.09,.048,-.062),.006),
 C(2,'light','metal',((-.04,.049,-.062),(-.04,.071,-.045),(.04,.071,-.045),(.04,.049,-.062)),.004)),
'sproutdish':(
 T(0,'raw','ceramic',((0,.063),(.017,.103),(.046,.124),(.058,.123),(.058,.11),(.045,.109),(.018,.056))),
 P(1,'accent','wood',(0,.028,0),(0,.138,0),.005),
 S(2,'light','cloth',-.027,.13,0,.027,.014,.02),
 S(2,'light','cloth',.027,.13,0,.027,.014,.02)),
'herbtripod':(
 B(0,'dark','wood',0,0,0,.25,.032,.18),
 P(0,'raw','wood',(0,.031,0),(0,.20,0),.01),
 P(1,'accent','wood',(-.075,.031,0),(-.075,.138,0),.007),
 P(1,'accent','wood',(.075,.031,0),(.075,.161,0),.007),
 S(2,'light','cloth',0,.20,0,.027,.016,.02),
 S(2,'light','cloth',-.075,.138,0,.022,.015,.02),
 S(2,'light','cloth',.075,.161,0,.022,.015,.02)),
'labelpot':(
 T(0,'raw','ceramic',((0,.06),(.02,.086),(.11,.10),(.127,.10),(.127,.087),(.108,.085),(.023,.055))),
 P(1,'accent','wood',(0,.05,.024),(0,.193,.024),.006),
 B(2,'light','wood',0,.17,.025,.071,.032,.008,.002)),
'tartletkit':(
 T(0,'raw','ceramic',((0,.085),(.014,.108),(.044,.109),(.044,.093),(.039,.083),(.013,.079))),
 F(1,'accent','ceramic',(0,.039,0),(0,.05,0),.084,.084,22),
 S(2,'light','ceramic',0,.055,0,.035,.01,.031)),
'sandwichbiscuit':(
 F(0,'raw','ceramic',(0,0,0),(0,.025,0),.092,.099,26),
 F(1,'accent','ceramic',(0,.025,0),(0,.037,0),.089,.089,24),
 F(2,'light','ceramic',(0,.037,0),(0,.062,0),.099,.092,26)),
'fruitboard':(
 B(0,'dark','wood',0,0,0,.28,.034,.21,.009),
 S(1,'accent','ceramic',-.065,.062,0,.038,.029,.035),
 S(1,'accent','ceramic',.045,.066,-.03,.04,.033,.035),
 S(2,'light','ceramic',.053,.055,.047,.029,.022,.029)),
'sewingcase':(
 B(0,'raw','cloth',0,0,0,.27,.043,.20,.012),
 B(1,'accent','cloth',0,.042,-.045,.25,.023,.10,.006),
 P(2,'light','wood',(-.09,.047,.037),(.09,.047,.037),.005)),
'twinstrapcase':(
 B(0,'raw','cloth',0,0,0,.28,.045,.20,.012),
 C(1,'accent','cloth',((-.07,.036,-.1),(-.07,.05,-.067),(-.07,.05,.067),(-.07,.036,.1)),.005),
 C(2,'light','cloth',((.07,.036,-.1),(.07,.05,-.067),(.07,.05,.067),(.07,.036,.1)),.005)),
'keycover':(
 B(0,'raw','cloth',0,0,0,.26,.042,.17,.012),
 B(1,'accent','cloth',0,.041,-.027,.24,.021,.10,.007),
 R(2,'light','metal',.062,.026,.018,.005)),
'frogkit':(
 S(0,'raw','wood',0,.049,0,.103,.049,.07,22,12),
 S(1,'accent','wood',.065,.085,0,.06,.034,.062,20,10),
 S(2,'light','wood',.084,.114,-.037,.018,.018,.016),
 S(2,'light','wood',.084,.114,.037,.018,.018,.016)),
'sunbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.094,.094,22),
 R(1,'accent','ceramic',.027,.081,.072,.006),
 P(2,'light','ceramic',(-.07,.032,0),(.07,.032,0),.006),
 P(2,'light','ceramic',(0,.043,-.07),(0,.043,.07),.006)),
'bellframe':(
 B(0,'dark','wood',0,0,0,.28,.033,.17),
 P(0,'raw','wood',(-.11,.032,0),(-.11,.22,0),.012),
 P(0,'raw','wood',(.11,.032,0),(.11,.22,0),.012),
 P(1,'accent','wood',(-.11,.22,0),(.11,.22,0),.013),
 rel(2,'light','metal',0,.132,0,(T(0,'light','metal',((0,.052),(.045,.041),(.082,.017),(.082,.009),(.045,.031),(.009,.044))),))),
'basketpanel':(
 B(0,'dark','wood',0,0,0,.28,.034,.20),
 B(0,'raw','wood',-.126,.033,0,.027,.08,.20),
 B(0,'raw','wood',.126,.033,0,.027,.08,.20),
 B(1,'accent','wood',0,.033,-.086,.25,.08,.025),
 C(2,'light','wood',((-.125,.109,0),(0,.167,0),(.125,.109,0)),.009)),
'napkinholder':(
 B(0,'dark','wood',0,0,0,.27,.033,.18),
 P(0,'raw','wood',(-.105,.032,0),(-.105,.142,0),.011),
 P(0,'raw','wood',(.105,.032,0),(.105,.142,0),.011),
 P(1,'accent','wood',(-.105,.142,0),(.105,.142,0),.013),
 B(2,'light','cloth',0,.033,0,.18,.084,.12,.007)),
'breakfasttray':(
 B(0,'dark','wood',0,0,0,.30,.034,.22,.01),
 rel(1,'accent','ceramic',-.065,.034,0,(T(0,'accent','ceramic',((0,.041),(.012,.065),(.027,.068),(.027,.060),(.012,.035))),)),
 S(2,'light','ceramic',.075,.058,0,.047,.024,.038)),
}
PROFILES=(
 ('wood', 'Maison-atelier de assemblage des petits cadres à traverse centrale', 'framecross', ('574b3b', 'c7af8d', '996e54', 'b4aa76', 'ded3bd', '928672'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de bobine à pied large', 'spoolpedestal', ('60503d', 'caad88', '80897a', 'b6a770', 'e3dac5', '9c8e79'), 'lathe'),
 ('wood', 'Maison-atelier de montage des porte-étiquettes de casier', 'labelcaddy', ('594d41', 'c7b09b', 'a8806c', 'b2aa89', 'e3dac6', '968a7c'), 'sorting'),
 ('metal', 'Maison-atelier de montage de petites patères triples', 'triplepeg', ('45423f', 'baa798', '9b7352', 'b2a88a', 'dfd7c6', '87847c'), 'anvil'),
 ('metal', 'Maison-atelier de pose de charnières de coffret décoratives', 'hingeplaque', ('484640', 'c1ab98', '7c838a', 'b3a885', 'e3dbc8', '948d7e'), 'fitting'),
 ('metal', 'Maison-atelier de assemblage de supports de lanterne à anneau', 'lanternholder', ('4c4b48', 'c3aea6', 'af715b', 'b1a995', 'e3dccd', '8d8980'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage des petites coupes à lèvre évasée', 'flaredbowl', ('5f5445', 'c9b59f', '7d8666', 'b7ac8a', 'e4dcc9', '978978'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites saucières', 'sauceboat', ('5a4f49', 'c8b3a0', '9c6a67', 'b4ad8f', 'e6decc', '9a8c7a'), 'drying'),
 ('ceramic', 'Maison-atelier de pose de deux anses sur les petits pots', 'twinearedpot', ('635545', 'c7b197', '7d9189', 'b6ad86', 'e7dec9', '958a78'), 'wheel'),
 ('cloth', 'Maison-atelier de finition des dessous de plats matelassés', 'quiltpad', ('564751', 'c7ada8', '816894', 'b0a5a9', 'e7dbcd', '98887c'), 'fitting'),
 ('cloth', 'Maison-atelier de préparation des petites pelotes liées', 'threadbundle', ('59484d', 'caafa5', 'ad6b66', 'b5a49c', 'e8dccc', '988879'), 'loom'),
 ('cloth', 'Maison-atelier de montage des pochettes à pompon', 'tasselpouch', ('505554', 'c8b9b1', '7a8997', 'b0aea6', 'e9e3ce', '9a8f80'), 'drying'),
 ('paper', 'Maison-atelier de assemblage des petits carnets à coin renforcé', 'journalcorner', ('514a41', 'c6b59e', 'a27361', 'b0ac89', 'e4dcc7', '918677'), 'press'),
 ('paper', 'Maison-atelier de préparation des cartes de voeux pliées', 'foldcard', ('574b40', 'c8ad8d', '778486', 'b5a77d', 'e7dcc5', '988775'), 'sorting'),
 ('paper', 'Maison-atelier de montage des porte-notes à pince', 'clipnotes', ('544a43', 'cab097', 'a58867', 'b3a87f', 'e7dcc8', 'a0907a'), 'fitting'),
 ('garden', 'Maison-atelier de présentation des jeunes pousses sur petite soucoupe', 'sproutdish', ('50644e', 'c4c29f', '70855a', 'adb482', 'dfe3cc', '908772'), 'rack'),
 ('garden', 'Maison-atelier de assemblage des supports d’herbes à trois tiges', 'herbtripod', ('50644e', 'c4bf9e', '7c8689', 'abb388', 'e0e4cd', '928878'), 'drying'),
 ('garden', 'Maison-atelier de montage des pots à étiquette de planchette', 'labelpot', ('4d6050', 'c2c1a4', 'a48669', 'a9b592', 'e2e6cf', '958976'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petites tartelettes assemblées', 'tartletkit', ('674d3b', 'd2ae82', 'bc835a', 'c5a46d', 'eddec4', '9e8d74'), 'drying'),
 ('food', 'Maison-atelier de préparation des petits biscuits sandwich', 'sandwichbiscuit', ('694f3d', 'd2b186', 'a47667', 'c4a972', 'eedfc7', 'a08d79'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petites planches de fruits', 'fruitboard', ('634f40', 'cfb895', 'a66061', 'baae83', 'e6dec6', 'a08e77'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites trousses de couture', 'sewingcase', ('4f453e', 'c1a586', '9c6a59', 'afa077', 'e3dac3', '938575'), 'fitting'),
 ('leather', 'Maison-atelier de montage des étuis à deux sangles', 'twinstrapcase', ('54473f', 'c6a78a', '838786', 'b0a57a', 'e7dbc4', '998877'), 'assembly'),
 ('leather', 'Maison-atelier de finition des petits protège-clefs décoratifs', 'keycover', ('514941', 'c4ab8f', 'b2775a', 'afa682', 'e5ddc7', '938879'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites grenouilles en bois', 'frogkit', ('5f5541', 'c9b591', '947960', 'b5ab7a', 'e6e0c6', '998a72'), 'lathe'),
 ('decor', 'Maison-atelier de assemblage des petits motifs de soleil', 'sunbadge', ('604843', 'c9ab93', '9b686f', 'b8a77b', 'e8dcca', '988879'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites cloches décoratives à cadre', 'bellframe', ('4d5c53', 'c2c2ac', '7b898a', 'a7b499', 'e1e6d2', '968a7e'), 'drying'),
 ('home', 'Maison-atelier de montage de petits paniers à pan latéral', 'basketpanel', ('574e43', 'c5b195', '977466', 'b2aa88', 'e4ddc7', '988b78'), 'lathe'),
 ('home', 'Maison-atelier de montage des boîtes de serviettes à traverse', 'napkinholder', ('574f41', 'c2b08c', '7e898d', 'b1a779', 'e4ddc7', '928877'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits plateaux de petit déjeuner', 'breakfasttray', ('5b4f40', 'c9b18a', 'ad785f', 'b7aa7c', 'e6ddc5', '988776'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v25:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
