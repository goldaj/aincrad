"""Catalogue 27: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'mirrorstand':(
 B(0,'dark','wood',0,0,0,.26,.034,.18),
 P(0,'raw','wood',(0,.033,0),(0,.184,0),.023),
 B(1,'accent','wood',0,.12,.02,.17,.13,.024,.009),
 B(2,'light','metal',0,.135,.034,.139,.10,.008,.003)),
'penpedestal':(
 T(0,'raw','wood',((0,.064),(.025,.088),(.047,.046),(.105,.029),(.12,.043))),
 R(1,'accent','metal',.105,.043,.033,.007),
 C(2,'light','wood',((0,.119,0),(.025,.16,0),(.043,.203,0)),.006)),
'labelcabinet':(
 B(0,'dark','wood',0,0,0,.28,.035,.20),
 B(0,'raw','wood',-.125,.034,0,.027,.103,.19),
 B(0,'raw','wood',.125,.034,0,.027,.103,.19),
 B(1,'accent','wood',0,.034,-.078,.25,.102,.026),
 B(2,'light','cloth',0,.07,-.064,.094,.035,.006,.001)),
'squarehandle':(
 B(0,'raw','metal',-.094,0,0,.061,.027,.07,.006),
 B(0,'raw','metal',.094,0,0,.061,.027,.07,.006),
 C(1,'accent','metal',((-.094,.027,0),(-.094,.10,0),(.094,.10,0),(.094,.027,0)),.01),
 S(2,'light','metal',-.094,.028,.018,.009,.006,.009),
 S(2,'light','metal',.094,.028,-.018,.009,.006,.009)),
'bellpedestal':(
 T(0,'raw','metal',((0,.067),(.023,.081),(.04,.04),(.13,.027),(.134,.045))),
 T(1,'accent','metal',((.133,.06),(.17,.045),(.191,.02),(.191,.011),(.166,.035),(.138,.05))),
 S(2,'light','metal',0,.197,0,.017,.013,.017)),
'trivetkit':(
 R(0,'raw','metal',0,.09,.078,.016,24),
 P(1,'accent','metal',(-.076,.016,-.046),(0,.028,0),.008),
 P(1,'accent','metal',(.076,.016,-.046),(0,.028,0),.008),
 P(2,'light','metal',(0,.016,.09),(0,.034,0),.008)),
'slopepot':(
 T(0,'raw','ceramic',((0,.067),(.023,.09),(.10,.111),(.136,.07),(.17,.052),(.18,.068),(.18,.055),(.163,.041),(.025,.054))),
 R(1,'accent','glaze',.102,.111,.102,.008),
 C(2,'light','glaze',((-.054,.173,0),(-.092,.186,0),(-.08,.165,0)),.006)),
'earedcup':(
 T(0,'raw','ceramic',((0,.067),(.022,.11),(.071,.13),(.082,.13),(.082,.118),(.07,.111),(.023,.057))),
 C(1,'accent','ceramic',((-.126,.071,0),(-.166,.075,0),(-.152,.049,0),(-.117,.05,0)),.008),
 C(2,'light','ceramic',((.126,.071,0),(.166,.075,0),(.152,.049,0),(.117,.05,0)),.008)),
'collarjar':(
 T(0,'raw','ceramic',((0,.075),(.022,.10),(.104,.115),(.15,.077),(.174,.063),(.18,.07),(.18,.058),(.158,.059),(.026,.06))),
 R(1,'accent','glaze',.125,.105,.094,.007),
 R(2,'light','glaze',.172,.076,.061,.01)),
'quiltcase':(
 B(0,'raw','cloth',0,0,0,.28,.046,.2,.012),
 S(1,'accent','cloth',0,.057,0,.123,.02,.087,22,10),
 C(2,'light','cloth',((-.095,.062,-.055),(0,.078,0),(.095,.062,.055)),.004)),
'pomstand':(
 B(0,'dark','wood',0,0,0,.25,.033,.18),
 P(0,'raw','wood',(0,.032,0),(0,.193,0),.012),
 S(1,'accent','cloth',0,.19,0,.045,.042,.041,20,10),
 C(2,'light','cloth',((-.035,.187,.005),(-.05,.15,.022),(-.049,.135,.027)),.007)),
'travelrollkit':(
 F(0,'raw','cloth',(-.106,.054,0),(.106,.054,0),.054,.054,24),
 F(1,'accent','cloth',(-.064,.054,0),(-.05,.054,0),.057,.057,24),
 C(2,'light','cloth',((.065,.104,-.01),(.091,.123,0),(.114,.1,.02)),.006)),
'doublejournal':(
 B(0,'dark','cloth',0,0,0,.26,.016,.19,.004),
 B(0,'raw','cloth',0,.016,0,.24,.041,.17,.004),
 B(1,'accent','cloth',0,.057,0,.26,.014,.19,.004),
 B(2,'light','cloth',-.063,.071,0,.019,.005,.19,.002),
 B(2,'detail','cloth',.063,.071,0,.019,.005,.19,.002)),
'cordenvelope':(
 B(0,'raw','cloth',0,0,0,.27,.016,.18,.004),
 B(1,'accent','cloth',0,.016,-.036,.25,.012,.09,.003),
 C(2,'light','cloth',((-.1,.027,0),(0,.035,.008),(.1,.027,0)),.004)),
'noteholder':(
 B(0,'dark','wood',0,0,0,.26,.035,.18),
 P(0,'raw','wood',(-.095,.034,-.055),(-.095,.168,.051),.015),
 P(0,'raw','wood',(.095,.034,-.055),(.095,.168,.051),.015),
 B(1,'accent','wood',0,.077,.055,.20,.09,.025),
 B(2,'light','cloth',0,.087,.07,.152,.06,.008,.002)),
'hangingherb':(
 B(0,'dark','wood',0,0,0,.25,.035,.18),
 P(0,'raw','wood',(0,.034,0),(0,.235,0),.012),
 P(1,'accent','wood',(0,.234,0),(.09,.234,0),.007),
 P(1,'accent','wood',(.09,.233,0),(.09,.142,0),.005),
 S(2,'light','cloth',.09,.127,0,.035,.027,.031)),
'threeherbs':(
 T(0,'raw','ceramic',((0,.072),(.022,.105),(.109,.112),(.121,.112),(.121,.099),(.107,.098),(.023,.064))),
 P(1,'accent','wood',(-.043,.056,0),(-.043,.161,0),.005),
 P(1,'accent','wood',(.043,.056,0),(.043,.204,0),.005),
 P(2,'light','wood',(0,.056,-.036),(0,.185,-.036),.005),
 S(2,'light','cloth',0,.185,-.036,.022,.015,.017)),
'steppedplanter':(
 B(0,'dark','wood',0,0,0,.29,.034,.21),
 B(0,'raw','wood',-.07,.033,0,.11,.066,.15,.006),
 B(1,'accent','wood',.073,.033,0,.11,.115,.15,.006),
 rel(2,'light','ceramic',.073,.148,0,(T(0,'light','ceramic',((0,.037),(.017,.048),(.058,.058),(.058,.048),(.019,.03))),))),
'nestbiscuit':(
 T(0,'raw','ceramic',((0,.071),(.016,.099),(.036,.104),(.04,.087),(.031,.071),(.015,.056))),
 R(1,'accent','ceramic',.037,.091,.069,.009),
 S(2,'light','ceramic',0,.033,0,.048,.022,.041)),
'bandpastry':(
 F(0,'raw','ceramic',(-.1,.048,0),(.1,.048,0),.048,.048,22),
 F(1,'accent','ceramic',(-.055,.048,0),(-.039,.048,0),.052,.052,22),
 F(2,'light','ceramic',(.039,.048,0),(.055,.048,0),.052,.052,22)),
'cheeseboard':(
 B(0,'dark','wood',-.018,0,0,.25,.034,.19,.01),
 C(0,'raw','wood',((.107,.018,-.042),(.145,.019,-.041),(.145,.019,.041),(.107,.018,.042)),.009),
 B(1,'accent','ceramic',-.07,.034,-.015,.082,.043,.068,.008),
 B(2,'light','ceramic',.06,.034,.017,.10,.032,.066,.007)),
'combcase':(
 B(0,'raw','cloth',0,0,0,.29,.039,.14,.012),
 B(1,'accent','cloth',0,.039,-.021,.28,.018,.08,.006),
 C(2,'light','cloth',((.092,.057,.015),(.128,.07,.02),(.141,.057,.029)),.005)),
'outerpouch':(
 B(0,'raw','cloth',0,0,0,.27,.048,.19,.013),
 B(1,'accent','cloth',0,.048,.038,.25,.021,.10,.007),
 R(2,'light','metal',.069,.029,.019,.006)),
'coinbox':(
 B(0,'dark','wood',0,0,0,.26,.035,.19),
 B(0,'raw','wood',-.118,.034,0,.026,.067,.18),
 B(0,'raw','wood',.118,.034,0,.026,.067,.18),
 B(1,'accent','wood',0,.034,-.078,.225,.067,.028),
 S(2,'light','cloth',0,.066,.018,.072,.032,.052)),
'mousekit':(
 S(0,'raw','wood',0,.053,0,.096,.053,.061,22,12),
 S(1,'accent','wood',.089,.065,0,.051,.035,.035),
 S(2,'light','wood',.075,.102,-.024,.018,.021,.011),
 S(2,'light','wood',.075,.102,.024,.018,.021,.011),
 C(2,'accent','wood',((-.093,.042,0),(-.125,.031,.023),(-.146,.024,.06)),.005)),
'leafmedal':(
 F(0,'raw','ceramic',(0,0,0),(0,.028,0),.1,.1,24),
 R(1,'accent','metal',.028,.084,.076,.005),
 P(2,'light','ceramic',(0,.036,-.065),(0,.036,.065),.005),
 S(2,'light','ceramic',-.025,.04,-.011,.023,.009,.013),
 S(2,'detail','ceramic',.025,.04,.034,.023,.009,.013)),
'triplemobile':(
 B(0,'dark','wood',0,0,0,.27,.034,.17),
 P(0,'raw','wood',(0,.033,0),(0,.234,0),.012),
 P(1,'accent','wood',(-.103,.23,0),(.103,.23,0),.009),
 P(2,'dark','cloth',(-.09,.23,0),(-.09,.16,0),.0035),
 P(2,'dark','cloth',(0,.23,0),(0,.14,0),.0035),
 P(2,'dark','cloth',(.09,.23,0),(.09,.164,0),.0035),
 S(2,'light','wood',-.09,.16,0,.021,.021,.017),
 S(2,'accent','wood',0,.14,0,.019,.025,.02),
 S(2,'detail','wood',.09,.164,0,.023,.02,.019)),
'dishcaddy':(
 B(0,'dark','wood',0,0,0,.29,.034,.21),
 B(0,'raw','wood',-.129,.033,0,.025,.09,.20),
 B(0,'raw','wood',.129,.033,0,.025,.09,.20),
 B(1,'accent','wood',0,.033,-.087,.26,.09,.025),
 rel(2,'light','ceramic',0,.034,0,(T(0,'light','ceramic',((0,.038),(.018,.064),(.03,.065),(.03,.055),(.017,.034))),))),
'brushrest':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 B(0,'raw','wood',-.1,.033,0,.05,.058,.15),
 B(0,'raw','wood',.1,.033,0,.05,.058,.15),
 P(1,'accent','wood',(-.10,.091,0),(.10,.091,0),.014),
 F(2,'light','wood',(-.10,.113,0),(.1,.113,0),.012,.012,16)),
'washtray':(
 B(0,'dark','wood',0,0,0,.29,.034,.21,.009),
 rel(1,'accent','ceramic',-.071,.034,-.03,(T(0,'accent','ceramic',((0,.042),(.019,.057),(.032,.062),(.032,.052),(.018,.034))),)),
 B(2,'light','cloth',.06,.034,0,.085,.043,.083,.012),
 S(2,'detail','ceramic',-.037,.05,.068,.026,.016,.022)),
}
PROFILES=(
 ('wood', 'Maison-atelier d’assemblage de cadres de miroir à socle', 'mirrorstand', ('594937', 'c0b28e', '9f6e53', 'b8aa74', 'ddcebe', '928870'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de pieds de porte-plume', 'penpedestal', ('64503b', 'c5b28b', '888b7b', 'bca970', 'e4d7c8', '9e9279'), 'lathe'),
 ('wood', 'Maison-atelier de montage de casiers de petites étiquettes', 'labelcabinet', ('5f4f41', 'c4b7a0', 'b2846f', 'baae8b', 'e6d9cb', '9a907e'), 'sorting'),
 ('metal', 'Maison-atelier de montage de petites anses rectangulaires', 'squarehandle', ('47403b', 'b3aa99', 'a17351', 'b6a888', 'ded2c7', '87867a'), 'anvil'),
 ('metal', 'Maison-atelier de montage de supports de cloche à pied', 'bellpedestal', ('4c463e', 'bcb09b', '84858b', 'b9aa85', 'e4d8cb', '96917e'), 'fitting'),
 ('metal', 'Maison-atelier de montage de petits dessous-de-plat à trois bras', 'trivetkit', ('524d48', 'c0b5ab', 'b9755e', 'b9ad97', 'e6dbd2', '918f82'), 'anvil'),
 ('ceramic', 'Maison-atelier de décor des pots à col incliné', 'slopepot', ('615241', 'c2b8a0', '838665', 'bbac88', 'e3d7ca', '978b76'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petites coupelles à double oreille', 'earedcup', ('5e4f47', 'c3b8a3', 'a46c68', 'baaf8f', 'e7dbcf', '9c907a'), 'drying'),
 ('ceramic', 'Maison-atelier de montage des jarres à collerette', 'collarjar', ('695745', 'c4b89c', '87958c', 'beb188', 'eaddce', '99907a'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petites housses matelassées', 'quiltcase', ('58454d', 'c0b0a9', '876893', 'b4a5a7', 'e6d6ce', '988a7a'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des petits pompons sur tige', 'pomstand', ('5d484b', 'c5b4a8', 'b56d67', 'bba69c', 'e9d9cf', '9a8c79'), 'loom'),
 ('cloth', 'Maison-atelier de montage des étuis de voyage en tissu roulé', 'travelrollkit', ('565754', 'c5c0b6', '848d9a', 'b8b2a8', 'ece2d3', '9e9582'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à deux bandes', 'doublejournal', ('53483d', 'bfb89f', 'a87360', 'b4ac87', 'e3d7c8', '918875'), 'press'),
 ('paper', 'Maison-atelier de pliage des petites enveloppes à cordon', 'cordenvelope', ('5b4b3e', 'c3b290', '7f8687', 'bba97d', 'e8d9c8', '9a8b75'), 'sorting'),
 ('paper', 'Maison-atelier de montage des cadres pour petits relevés', 'noteholder', ('5a4c43', 'c7b79c', 'af8c6a', 'bbac81', 'eadbcd', 'a4967c'), 'fitting'),
 ('garden', 'Maison-atelier de montage de supports pour plantes suspendues', 'hangingherb', ('52624a', 'bdc5a0', '768559', 'b1b480', 'dedecd', '908970'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à pousses de trois hauteurs', 'threeherbs', ('54644c', 'bfc4a1', '84888a', 'b1b588', 'e1e1d0', '948c78'), 'drying'),
 ('garden', 'Maison-atelier de montage des supports de pots étagés', 'steppedplanter', ('536250', 'bfc8a9', 'ae8a6c', 'b1b994', 'e5e5d4', '998f78'), 'sorting'),
 ('food', 'Maison-atelier de préparation des biscuits en nids garnis', 'nestbiscuit', ('694b37', 'cbb183', 'c28359', 'c9a46b', 'ecd9c5', '9e8f72'), 'drying'),
 ('food', 'Maison-atelier de préparation des roulés à deux bandes', 'bandpastry', ('6d4f3b', 'cdb689', 'ac7868', 'caab72', 'efdcca', 'a29179'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits plateaux de fromages', 'cheeseboard', ('695140', 'ccbf9a', 'b06464', 'c2b285', 'e9ddcb', 'a49479'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis de peigne à fermeture latérale', 'combcase', ('51433a', 'baa887', 'a26a58', 'b3a075', 'e2d5c4', '938773'), 'fitting'),
 ('leather', 'Maison-atelier de montage des petites sacoches à boucle externe', 'outerpouch', ('58473d', 'c1ac8d', '8b8987', 'b6a77a', 'e8d8c7', '9b8c77'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites boîtes à pièces avec trousse', 'coinbox', ('574b41', 'c1b294', 'bc7b5d', 'b7aa84', 'e8dccc', '978e7b'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petites souris en bois', 'mousekit', ('61533d', 'c2b892', '9a795f', 'b9ab78', 'e5dbc7', '998c70'), 'lathe'),
 ('decor', 'Maison-atelier de décoration des petits médaillons à épi', 'leafmedal', ('644841', 'c4b096', 'a36a70', 'bea97b', 'e9d9cd', '9a8c79'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petits mobiles à trois pendants', 'triplemobile', ('535e53', 'bfc9b1', '858d8d', 'afb89b', 'e4e5d7', '9a9080'), 'drying'),
 ('home', 'Maison-atelier de montage des caisses de petites coupelles', 'dishcaddy', ('594c3f', 'beb496', '9d7465', 'b6aa86', 'e3d8c8', '988d76'), 'lathe'),
 ('home', 'Maison-atelier de montage des supports de brosse à poignée', 'brushrest', ('5b4f3f', 'bdb58f', '868b8e', 'b7a979', 'e5daca', '948c77'), 'sorting'),
 ('home', 'Maison-atelier de montage de plateaux de toilette à trois accessoires', 'washtray', ('615140', 'c6b88f', 'b77c62', 'bfae7e', 'e9dcca', '9c8d78'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v27:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
