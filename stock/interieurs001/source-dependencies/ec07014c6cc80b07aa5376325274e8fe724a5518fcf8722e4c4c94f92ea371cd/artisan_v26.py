"""Catalogue 26: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'ladderstand':(
 B(0,'dark','wood',0,0,0,.26,.034,.19),
 P(0,'raw','wood',(-.10,.033,-.07),(-.10,.218,.048),.018),
 P(0,'raw','wood',(.10,.033,-.07),(.10,.218,.048),.018),
 P(1,'accent','wood',(-.10,.103,-.026),(.10,.103,-.026),.019),
 P(2,'light','wood',(-.10,.17,.018),(.10,.17,.018),.019)),
'balusterkit':(
 T(0,'raw','wood',((0,.062),(.022,.082),(.039,.042),(.102,.035),(.138,.067),(.16,.055))),
 R(1,'accent','wood',.106,.045,.033,.01),
 T(2,'light','wood',((.158,.048),(.177,.059),(.186,.042)))),
'bowlshelf':(
 B(0,'dark','wood',0,0,0,.29,.034,.21),
 B(0,'raw','wood',-.13,.033,0,.027,.107,.20),
 B(0,'raw','wood',.13,.033,0,.027,.107,.20),
 B(1,'accent','wood',0,.033,0,.024,.10,.19),
 B(2,'light','wood',0,.13,0,.29,.023,.20)),
'pullring':(
 B(0,'raw','wood',0,0,0,.25,.034,.19),
 B(1,'accent','metal',0,.033,0,.09,.013,.087,.003),
 R(2,'light','metal',.046,.037,.026,.008)),
'vasecage':(
 R(0,'raw','metal',0,.099,.085,.014,26),
 C(1,'accent','metal',((-.085,.013,0),(-.095,.10,0),(-.066,.17,0)),.007),
 C(1,'accent','metal',((.085,.013,0),(.095,.10,0),(.066,.17,0)),.007),
 R(2,'light','metal',.165,.076,.065,.008,26)),
'bailcup':(
 T(0,'raw','metal',((0,.067),(.022,.089),(.117,.109),(.129,.106),(.129,.095),(.116,.095),(.024,.059))),
 C(1,'accent','metal',((-.101,.118,0),(-.105,.18,0),(0,.205,0),(.105,.18,0),(.101,.118,0)),.007),
 R(2,'light','metal',.1,.109,.102,.008)),
'shortneck':(
 T(0,'raw','ceramic',((0,.069),(.024,.096),(.095,.117),(.151,.073),(.163,.044),(.184,.046),(.184,.035),(.162,.034),(.027,.059))),
 R(1,'accent','glaze',.096,.117,.11,.008),
 R(2,'light','glaze',.163,.046,.039,.008)),
'butterbell':(
 T(0,'raw','ceramic',((0,.07),(.017,.116),(.032,.122),(.032,.11),(.02,.104))),
 T(1,'accent','ceramic',((.026,.092),(.063,.093),(.095,.075),(.119,.043),(.12,.018),(.111,.019),(.092,.066),(.028,.082))),
 S(2,'light','glaze',0,.128,0,.021,.015,.021)),
'tworimbowl':(
 T(0,'raw','ceramic',((0,.058),(.027,.092),(.079,.118),(.112,.131),(.112,.119),(.079,.105),(.028,.049))),
 R(1,'accent','glaze',.075,.118,.108,.008),
 R(2,'light','glaze',.103,.13,.121,.008)),
'knottedpad':(
 B(0,'raw','cloth',0,0,0,.28,.036,.20,.012),
 S(1,'accent','cloth',0,.045,0,.124,.022,.085,22,10),
 C(2,'light','cloth',((.105,.047,.067),(.126,.072,.089),(.145,.044,.104)),.005),
 S(2,'light','cloth',.126,.07,.089,.014,.01,.014)),
'yarntray':(
 B(0,'dark','wood',0,0,0,.29,.033,.20,.01),
 S(1,'accent','cloth',-.064,.071,0,.048,.038,.045),
 S(2,'light','cloth',.056,.077,0,.051,.044,.049)),
'fringemat':(
 B(0,'raw','cloth',0,0,0,.26,.024,.18,.006),
 B(1,'accent','cloth',0,.024,0,.22,.012,.15,.003),
 P(2,'light','cloth',(-.08,.014,.089),(-.08,.014,.124),.0035),
 P(2,'light','cloth',(0,.014,.089),(0,.014,.124),.0035),
 P(2,'light','cloth',(.08,.014,.089),(.08,.014,.124),.0035)),
'journalstrap':(
 B(0,'dark','cloth',0,0,0,.26,.015,.19,.004),
 B(0,'raw','cloth',0,.015,0,.238,.038,.17,.004),
 B(1,'accent','cloth',0,.053,0,.26,.015,.19,.004),
 C(2,'light','cloth',((.078,.055,-.095),(.078,.07,-.069),(.078,.07,.069),(.078,.055,.095)),.004)),
'cardseal':(
 B(0,'raw','cloth',0,0,0,.26,.016,.19,.004),
 B(1,'accent','cloth',0,.016,-.04,.24,.01,.09,.003),
 F(2,'light','ceramic',(0,.027,.03),(0,.037,.03),.023,.022,18)),
'recordstand':(
 B(0,'dark','wood',0,0,0,.27,.034,.19),
 P(0,'raw','wood',(-.106,.033,-.065),(-.106,.18,.059),.017),
 P(0,'raw','wood',(.106,.033,-.065),(.106,.18,.059),.017),
 B(1,'accent','wood',0,.058,.068,.25,.075,.027),
 B(2,'light','cloth',0,.119,.078,.17,.05,.009,.003)),
'budflowercup':(
 T(0,'raw','ceramic',((0,.063),(.02,.087),(.12,.095),(.13,.095),(.13,.084),(.117,.083),(.021,.055))),
 P(1,'accent','wood',(0,.06,0),(-.013,.216,0),.005),
 S(2,'light','cloth',-.013,.216,0,.025,.021,.022),
 S(2,'detail','cloth',.014,.204,.014,.019,.016,.018)),
'creeperstand':(
 B(0,'dark','wood',0,0,0,.24,.035,.18),
 P(0,'raw','wood',(0,.034,0),(0,.235,0),.009),
 C(1,'accent','wood',((0,.04,0),(.028,.085,.02),(-.022,.135,-.015),(.025,.182,.02),(0,.233,0)),.005),
 S(2,'light','cloth',.026,.18,.028,.026,.01,.019),
 S(2,'light','cloth',-.025,.135,-.02,.024,.01,.018)),
'cuttingtray':(
 B(0,'dark','wood',0,0,0,.3,.034,.19),
 rel(1,'accent','ceramic',-.075,.034,0,(T(0,'accent','ceramic',((0,.035),(.018,.056),(.068,.063),(.068,.052),(.02,.028))),)),
 rel(1,'accent','ceramic',.075,.034,0,(T(0,'accent','ceramic',((0,.035),(.018,.056),(.068,.063),(.068,.052),(.02,.028))),)),
 P(2,'light','wood',(-.075,.067,0),(-.075,.157,0),.006),
 P(2,'light','wood',(.075,.067,0),(.075,.172,0),.006)),
'triplecake':(
 F(0,'raw','ceramic',(0,0,0),(0,.031,0),.105,.108,24),
 S(1,'accent','ceramic',-.04,.046,0,.033,.015,.031),
 S(1,'accent','ceramic',.04,.046,0,.033,.015,.031),
 S(2,'light','ceramic',0,.05,.047,.033,.019,.032)),
'braidedroll':(
 S(0,'raw','ceramic',0,.051,0,.12,.051,.061,22,12),
 C(1,'accent','ceramic',((-.10,.057,-.035),(-.06,.091,.012),(-.01,.106,-.026),(.046,.092,.02),(.098,.057,-.03)),.013),
 C(2,'light','ceramic',((-.10,.057,.035),(-.06,.091,-.012),(-.01,.106,.026),(.046,.092,-.02),(.098,.057,.03)),.013)),
'fruitquarters':(
 T(0,'raw','ceramic',((0,.072),(.018,.103),(.058,.132),(.068,.13),(.068,.117),(.056,.109),(.021,.061))),
 S(1,'accent','ceramic',-.045,.06,-.018,.032,.025,.022),
 S(1,'accent','ceramic',.045,.06,-.018,.032,.025,.022),
 S(2,'light','ceramic',0,.058,.043,.041,.018,.024)),
'passantcase':(
 B(0,'raw','cloth',0,0,0,.27,.044,.20,.012),
 B(1,'accent','cloth',0,.044,-.035,.25,.021,.12,.008),
 C(2,'light','cloth',((-.042,.066,.015),(-.042,.078,.04),(.042,.078,.04),(.042,.066,.015)),.005)),
'doubleflap':(
 B(0,'raw','cloth',0,0,0,.28,.047,.20,.012),
 B(1,'accent','cloth',-.066,.047,.02,.12,.02,.15,.007),
 B(2,'light','cloth',.066,.047,.02,.12,.02,.15,.007)),
'tokenpouch':(
 B(0,'raw','cloth',0,0,0,.26,.043,.19,.012),
 B(1,'accent','cloth',0,.042,-.028,.24,.02,.12,.007),
 R(2,'light','metal',.062,.025,.015,.007)),
'hedgehogkit':(
 S(0,'raw','wood',0,.064,0,.106,.064,.073,22,12),
 S(1,'accent','wood',.093,.055,0,.044,.032,.034),
 P(2,'light','wood',(-.06,.105,-.027),(-.075,.143,-.035),.009),
 P(2,'light','wood',(-.015,.124,0),(-.028,.159,0),.009),
 P(2,'light','wood',(.03,.113,.025),(.032,.147,.033),.009)),
'rosedisk':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.102,.102,28),
 R(1,'accent','metal',.027,.085,.078,.006),
 S(2,'light','glaze',-.039,.035,0,.022,.01,.022),
 S(2,'light','glaze',.039,.035,0,.022,.01,.022),
 S(2,'light','glaze',0,.035,.039,.022,.01,.022)),
'windtoy':(
 B(0,'dark','wood',0,0,0,.25,.034,.19),
 P(0,'raw','wood',(0,.033,0),(0,.245,0),.011),
 P(1,'accent','wood',(-.093,.23,0),(.093,.23,0),.007),
 B(2,'light','wood',-.073,.23,0,.08,.063,.016,.004),
 B(2,'light','wood',.073,.17,0,.08,.063,.016,.004)),
'handledcaddy':(
 B(0,'dark','wood',0,0,0,.28,.035,.20),
 B(0,'raw','wood',-.125,.034,0,.028,.095,.20),
 B(0,'raw','wood',.125,.034,0,.028,.095,.20),
 B(1,'accent','wood',0,.034,-.087,.25,.095,.025),
 C(2,'light','wood',((-.125,.127,0),(-.09,.19,0),(.09,.19,0),(.125,.127,0)),.009)),
'washrack':(
 B(0,'dark','wood',0,0,0,.27,.034,.21),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.087,0),.013),
 P(0,'raw','wood',(.11,.033,0),(.11,.087,0),.013),
 P(1,'accent','wood',(-.11,.087,0),(.11,.087,0),.012),
 B(2,'light','cloth',0,.098,0,.19,.036,.08,.012)),
'twinmugtray':(
 B(0,'dark','wood',0,0,0,.29,.034,.21,.009),
 rel(1,'accent','ceramic',-.065,.034,0,(T(0,'accent','ceramic',((0,.036),(.015,.048),(.073,.057),(.073,.047),(.017,.029))),)),
 rel(2,'light','ceramic',.065,.034,0,(T(0,'light','ceramic',((0,.036),(.017,.046),(.087,.054),(.087,.044),(.019,.028))),))),
}
PROFILES=(
 ('wood', 'Maison-atelier d’ssemblage des petits présentoirs à échelon', 'ladderstand', ('59483b', 'c5b28c', '9a724f', 'b8a879', 'dcd1be', '958670'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de petits pieds de meuble à bulbe', 'balusterkit', ('634e3e', 'c9b188', '828e76', 'bba674', 'e2d9c7', 'a08f78'), 'lathe'),
 ('wood', 'Maison-atelier de montage des porte-bols à deux niches', 'bowlshelf', ('5d4c43', 'c7b59c', 'ab8669', 'b8aa8e', 'e3dac9', '9b8c7c'), 'sorting'),
 ('metal', 'Maison-atelier de montage de petits anneaux de tirage de tiroirs', 'pullring', ('473f3f', 'b8aa97', '9c774d', 'b6a68d', 'ddd5c7', '8a847a'), 'anvil'),
 ('metal', 'Maison-atelier d’ssemblage de supports de vase en fil', 'vasecage', ('4b4441', 'c0af98', '7e8886', 'b8a789', 'e2daca', '988e7d'), 'fitting'),
 ('metal', 'Maison-atelier de montage de coupelles à anse mobile', 'bailcup', ('504a4a', 'c3b3a7', 'b27758', 'b7a99a', 'e3dcd0', '928b80'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage des petits vases à col court', 'shortneck', ('615145', 'c7b89e', '7e8a61', 'bbaa8d', 'e2daca', '9a8976'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des beurriers à cloche', 'butterbell', ('5d4d4a', 'c7b7a0', '9e6f63', 'b9ac93', 'e5ddce', '9e8d79'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de petits bols à deux étages', 'tworimbowl', ('675447', 'c7b698', '809786', 'bcad8b', 'e7decc', '9a8c78'), 'wheel'),
 ('cloth', 'Maison-atelier de finition des coussins à nœud de coin', 'knottedpad', ('584451', 'c5b0a7', '826c8f', 'b4a3ac', 'e5d9ce', '9b887a'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des mini pelotes sur plateau', 'yarntray', ('5c464e', 'c9b3a5', 'af7062', 'baa3a0', 'e7dbce', '9c8978'), 'loom'),
 ('cloth', 'Maison-atelier de préparation des petites nappes à franges', 'fringemat', ('545456', 'c8beb2', '7d8f94', 'b6aeab', 'e9e3d1', '9f9180'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à élastique', 'journalstrap', ('534741', 'c4b89d', 'a3775c', 'b4aa8c', 'e2dac8', '948675'), 'press'),
 ('paper', 'Maison-atelier de préparation de petits cartons à joli sceau', 'cardseal', ('5a4941', 'c7b18d', '798982', 'baa681', 'e6dbc7', '9c8874'), 'sorting'),
 ('paper', 'Maison-atelier de montage des étagères pour fiches de commande', 'recordstand', ('584945', 'cab598', 'a88e64', 'b9a884', 'e7dccb', 'a5927a'), 'fitting'),
 ('garden', 'Maison-atelier de préparation de godets à fleurs en boutons', 'budflowercup', ('52614e', 'c2c59e', '718955', 'b1b285', 'dde1cd', '938770'), 'rack'),
 ('garden', 'Maison-atelier de montage de supports de pousses rampantes', 'creeperstand', ('53624f', 'c3c39e', '7e8b85', 'b0b28c', 'dfe3cf', '968977'), 'drying'),
 ('garden', 'Maison-atelier de préparation des trois godets de boutures', 'cuttingtray', ('515f52', 'c2c6a5', 'a78c66', 'afb597', 'e2e6d2', '9a8b76'), 'sorting'),
 ('food', 'Maison-atelier de préparation des gâteaux individuels à trois portions', 'triplecake', ('694a3b', 'd0b181', 'bd8755', 'c9a270', 'ebdcc5', 'a18d72'), 'drying'),
 ('food', 'Maison-atelier de montage des petits pains tressés', 'braidedroll', ('6c4d3e', 'd1b586', 'a67b63', 'c9a876', 'eddec9', 'a48e78'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petites coupes de fruits en quartiers', 'fruitquarters', ('674e42', 'cfbd96', 'a9665e', 'c0ae88', 'e6dec9', 'a59077'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites housses à passant', 'passantcase', ('51423e', 'bfa885', '9d6e54', 'b39e7a', 'e1d8c4', '968573'), 'fitting'),
 ('leather', 'Maison-atelier d’ssemblage des petits étuis à rabat double', 'doubleflap', ('574540', 'c5ab8a', '858c82', 'b5a47e', 'e6dac6', '9d8976'), 'assembly'),
 ('leather', 'Maison-atelier de finition des porte-jetons cachés sous une boucle', 'tokenpouch', ('554843', 'c4b090', 'b57d57', 'b5a687', 'e5ddca', '988a79'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits hérissons en bois', 'hedgehogkit', ('615241', 'c7b890', '957d5b', 'b9a97d', 'e4dec7', '9c8a70'), 'lathe'),
 ('decor', 'Maison-atelier de montage de petits pendentifs à rosette', 'rosedisk', ('634644', 'c8af93', '9d6d6b', 'bda67f', 'e7dbcc', '9c8978'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites girouettes de table', 'windtoy', ('515b55', 'c2c7ad', '7e8f87', 'adb49e', 'e1e6d5', '9b8c7e'), 'drying'),
 ('home', 'Maison-atelier de montage de boîtes à accessoires avec poignée', 'handledcaddy', ('594b43', 'c3b494', '987861', 'b6a88b', 'e2dbc8', '9b8b76'), 'lathe'),
 ('home', 'Maison-atelier de montage des supports d’éponges et brosses', 'washrack', ('5a4d42', 'c1b48c', '808e89', 'b6a67d', 'e3dcc9', '968976'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits plateaux servis à deux godets', 'twinmugtray', ('5f4e42', 'c9b68b', 'b07e5c', 'bdaa81', 'e6ddc8', '9d8976'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v26:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
