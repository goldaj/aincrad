"""Catalogue 29: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'minitrestle':(
 P(0,'raw','wood',(-.12,.005,-.072),(-.07,.145,0),.02),
 P(0,'raw','wood',(.12,.005,-.072),(.07,.145,0),.02),
 P(1,'accent','wood',(-.12,.005,.072),(-.07,.145,0),.02),
 P(1,'accent','wood',(.12,.005,.072),(.07,.145,0),.02),
 B(2,'light','wood',0,.144,0,.24,.033,.08)),
'inkpedestal':(
 T(0,'raw','wood',((0,.078),(.021,.098),(.048,.046),(.094,.049),(.116,.070),(.123,.067))),
 R(1,'accent','wood',.103,.064,.053,.008),
 rel(2,'light','ceramic',0,.123,0,(T(0,'light','ceramic',((0,.042),(.019,.053),(.061,.058),(.061,.048),(.022,.035))),))),
'potcubby':(
 B(0,'dark','wood',0,0,0,.29,.035,.20),
 B(0,'raw','wood',-.13,.034,0,.027,.161,.19),
 B(0,'raw','wood',.13,.034,0,.027,.161,.19),
 B(1,'accent','wood',0,.11,0,.25,.026,.19),
 B(2,'light','wood',0,.193,0,.29,.021,.20)),
'latchplate':(
 B(0,'raw','metal',0,0,0,.23,.023,.12,.005),
 B(1,'accent','metal',-.047,.023,0,.035,.037,.06,.005),
 P(2,'light','metal',(-.067,.06,0),(.09,.06,0),.01)),
'candletree':(
 T(0,'raw','metal',((0,.077),(.022,.097),(.04,.035),(.138,.024))),
 P(1,'accent','metal',(-.073,.138,0),(.073,.138,0),.009),
 P(1,'accent','metal',(-.073,.138,0),(-.073,.17,0),.009),
 P(1,'accent','metal',(.073,.138,0),(.073,.17,0),.009),
 F(2,'light','ceramic',(-.073,.17,0),(-.073,.23,0),.019,.018,18),
 F(2,'light','ceramic',(.073,.17,0),(.073,.23,0),.019,.018,18),
 F(2,'detail','ceramic',(0,.138,0),(0,.22,0),.022,.021,18)),
'gripstand':(
 R(0,'raw','metal',0,.078,.067,.017,24),
 C(1,'accent','metal',((-.067,.016,0),(-.08,.12,0),(0,.185,0),(.08,.12,0),(.067,.016,0)),.01),
 R(2,'light','metal',.12,.079,.07,.009,24)),
'bandtumbler':(
 T(0,'raw','ceramic',((0,.06),(.02,.076),(.08,.096),(.124,.087),(.124,.076),(.08,.083),(.021,.054))),
 R(1,'accent','glaze',.055,.091,.081,.008),
 R(2,'light','glaze',.119,.089,.079,.007)),
'lipjug':(
 T(0,'raw','ceramic',((0,.066),(.023,.096),(.105,.108),(.14,.062),(.175,.052),(.175,.042),(.138,.051),(.026,.06))),
 C(1,'accent','ceramic',((-.058,.16,0),(-.127,.146,0),(-.127,.077,0),(-.101,.054,0)),.009),
 C(2,'light','glaze',((.041,.175,-.027),(.094,.181,0),(.041,.175,.027)),.007)),
'conejar':(
 T(0,'raw','ceramic',((0,.08),(.024,.106),(.12,.118),(.148,.079),(.18,.06),(.18,.049),(.146,.068),(.027,.064))),
 R(1,'accent','glaze',.116,.118,.111,.008),
 R(2,'light','glaze',.176,.063,.05,.008)),
'rollcushion':(
 B(0,'raw','cloth',0,0,0,.28,.044,.18,.012),
 F(1,'accent','cloth',(-.11,.052,0),(.11,.052,0),.039,.039,24),
 C(2,'light','cloth',((-.08,.085,-.004),(0,.093,0),(.08,.085,.004)),.004)),
'wovenpanel':(
 B(0,'raw','cloth',0,0,0,.28,.025,.17,.008),
 P(1,'accent','cloth',(-.115,.029,-.035),(.115,.029,.035),.005),
 P(2,'light','cloth',(-.115,.035,.035),(.115,.035,-.035),.005)),
'curtaintassel':(
 F(0,'raw','cloth',(0,0,0),(0,.11,0),.05,.034,24),
 C(1,'accent','cloth',((-.005,.11,0),(-.031,.15,0),(0,.19,0),(.031,.15,0),(.005,.11,0)),.006),
 R(2,'light','cloth',.08,.042,.032,.01)),
'corneralbum':(
 B(0,'dark','cloth',0,0,0,.282,.018,.20,.004),
 B(0,'raw','cloth',0,.018,0,.25,.046,.176,.004),
 B(1,'accent','cloth',0,.064,0,.282,.017,.20,.005),
 B(2,'light','metal',-.116,.081,-.079,.035,.006,.035,.002),
 B(2,'light','metal',.116,.081,.079,.035,.006,.035,.002)),
'doubleseal':(
 B(0,'raw','cloth',0,0,0,.27,.019,.16,.004),
 B(1,'accent','cloth',0,.019,-.034,.25,.01,.093,.003),
 F(2,'light','ceramic',(-.055,.028,.029),(-.055,.038,.029),.018,.017,18),
 F(2,'detail','ceramic',(.055,.028,.029),(.055,.038,.029),.018,.017,18)),
'ledgerdesk':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.11,.033,-.048),(-.11,.157,.052),.018),
 P(0,'raw','wood',(.11,.033,-.048),(.11,.157,.052),.018),
 B(1,'accent','wood',0,.097,.045,.24,.07,.027),
 B(2,'light','cloth',0,.115,.06,.17,.043,.008,.002)),
'hoopstand':(
 B(0,'dark','wood',0,0,0,.25,.034,.20),
 P(0,'raw','wood',(0,.033,0),(0,.177,0),.011),
 rel(1,'accent','wood',0,.172,0,(R(0,'accent','wood',0,.077,.064,.01),)),
 S(2,'light','cloth',.069,.183,0,.026,.014,.02),
 S(2,'light','cloth',-.069,.183,0,.026,.014,.02)),
'fourleafpot':(
 T(0,'raw','ceramic',((0,.064),(.021,.087),(.11,.102),(.123,.10),(.123,.088),(.106,.09),(.023,.054))),
 P(1,'accent','wood',(0,.055,0),(0,.178,0),.006),
 S(2,'light','cloth',-.029,.151,0,.029,.017,.019),
 S(2,'light','cloth',.029,.151,0,.029,.017,.019),
 S(2,'detail','cloth',0,.178,-.024,.018,.015,.025),
 S(2,'detail','cloth',0,.178,.024,.018,.015,.025)),
'seedhanger':(
 B(0,'dark','wood',0,0,0,.28,.033,.17),
 P(0,'raw','wood',(0,.032,0),(0,.233,0),.011),
 P(1,'accent','wood',(-.088,.22,0),(.088,.22,0),.009),
 P(2,'dark','cloth',(-.083,.22,0),(-.083,.144,0),.004),
 P(2,'dark','cloth',(.083,.22,0),(.083,.16,0),.004),
 S(2,'light','cloth',-.083,.144,0,.028,.037,.021),
 S(2,'detail','cloth',.083,.16,0,.025,.03,.021)),
'briochekit':(
 S(0,'raw','ceramic',0,.052,0,.103,.052,.082,24,12),
 S(1,'accent','ceramic',0,.108,0,.047,.03,.044,20,10),
 C(2,'light','ceramic',((-.057,.087,.033),(0,.108,.056),(.057,.087,.033)),.005)),
'rimcake':(
 F(0,'raw','ceramic',(0,0,0),(0,.034,0),.109,.106,26),
 R(1,'accent','ceramic',.033,.104,.09,.009,26),
 S(2,'light','ceramic',0,.041,0,.06,.013,.055)),
'breadnutboard':(
 B(0,'dark','wood',0,0,0,.29,.033,.21,.012),
 S(1,'accent','ceramic',-.063,.066,0,.058,.033,.049,20,10),
 S(2,'light','ceramic',.058,.053,-.036,.025,.02,.023),
 S(2,'detail','ceramic',.068,.053,.04,.027,.02,.023)),
'journalsleeve':(
 B(0,'raw','cloth',0,0,0,.278,.047,.204,.012),
 B(1,'accent','cloth',0,.046,-.034,.26,.017,.11,.006),
 C(2,'light','cloth',((-.07,.064,-.07),(.07,.074,.07)),.005)),
'clothhingepouch':(
 B(0,'raw','cloth',0,0,0,.27,.046,.207,.012),
 B(1,'accent','cloth',0,.046,-.04,.25,.02,.105,.007),
 P(2,'light','cloth',(-.116,.064,-.081),(.116,.064,-.081),.004)),
'washpouch':(
 B(0,'raw','cloth',0,0,0,.268,.05,.19,.012),
 B(1,'accent','cloth',0,.049,.043,.25,.02,.092,.008),
 R(2,'light','metal',.069,.033,.024,.007)),
'duckkit':(
 S(0,'raw','wood',0,.057,0,.106,.057,.068,22,12),
 S(1,'accent','wood',.073,.126,0,.042,.041,.039),
 S(2,'light','wood',.116,.122,0,.038,.012,.026)),
'moonbrooch':(
 F(0,'raw','ceramic',(0,0,0),(0,.028,0),.101,.101,26),
 C(1,'accent','metal',((-.007,.034,-.077),(-.051,.034,-.053),(-.071,.034,0),(-.051,.034,.053),(-.007,.034,.077)),.006),
 S(2,'light','glaze',.033,.037,.013,.024,.012,.022)),
'pendantframe':(
 B(0,'dark','wood',0,0,0,.29,.034,.17),
 P(0,'raw','wood',(-.116,.033,0),(-.116,.211,0),.012),
 P(0,'raw','wood',(.116,.033,0),(.116,.211,0),.012),
 P(1,'accent','wood',(-.116,.211,0),(.116,.211,0),.014),
 P(2,'dark','cloth',(-.065,.205,0),(-.065,.135,0),.004),
 P(2,'dark','cloth',(.065,.205,0),(.065,.151,0),.004),
 S(2,'light','wood',-.065,.135,0,.026,.023,.021),
 S(2,'detail','wood',.065,.151,0,.029,.021,.019)),
'lowhandlebox':(
 B(0,'dark','wood',0,0,0,.28,.034,.20),
 B(0,'raw','wood',-.125,.033,0,.025,.085,.20),
 B(0,'raw','wood',.125,.033,0,.025,.085,.20),
 B(1,'accent','wood',0,.033,-.087,.25,.085,.025),
 C(2,'light','metal',((-.055,.067,.096),(-.047,.062,.123),(.047,.062,.123),(.055,.067,.096)),.005)),
'soaplinenrack':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.11,0),.014),
 P(0,'raw','wood',(.11,.033,0),(.11,.11,0),.014),
 B(1,'accent','wood',0,.11,0,.24,.021,.12),
 B(2,'light','cloth',-.055,.131,0,.094,.035,.09,.012),
 B(2,'detail','ceramic',.055,.131,0,.066,.028,.049,.008)),
'drinktray':(
 B(0,'dark','wood',0,0,0,.29,.035,.20,.009),
 rel(1,'accent','ceramic',-.065,.035,0,(T(0,'accent','ceramic',((0,.042),(.017,.051),(.08,.058),(.08,.048),(.018,.034))),)),
 P(2,'light','metal',(.05,.041,-.06),(.05,.041,.047),.005),
 S(2,'light','metal',.05,.041,.067,.012,.005,.024)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits tréteaux de table', 'minitrestle', ('574838', 'c5b08f', '9a7850', 'b7a975', 'dec8bf', '90876e'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petits encriers', 'inkpedestal', ('64513e', 'ccb28e', '85977a', 'bdaa73', 'e7d3cb', '9e9379'), 'lathe'),
 ('wood', 'Maison-atelier de fabrication des petits casiers de pots à deux niveaux', 'potcubby', ('615246', 'cdb9a5', 'b19270', 'bdb190', 'ebd7d0', '9c9380'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits loquets décoratifs à traverse', 'latchplate', ('453f3c', 'b8a89a', '9c7d4e', 'b5a789', 'dfccc8', '858578'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits porte-bougies à trois tiges', 'candletree', ('4c4741', 'c3b09e', '81918a', 'baab88', 'e7d4ce', '96927e'), 'fitting'),
 ('metal', 'Maison-atelier de montage des supports de tasse à anse haute', 'gripstand', ('54504d', 'c9b7b0', 'b8835f', 'bcb09c', 'ebd9d7', '939284'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage des gobelets galbés à anneau', 'bandtumbler', ('5f5142', 'c7b6a1', '7e9062', 'baab89', 'e4d1cb', '958a74'), 'wheel'),
 ('ceramic', 'Maison-atelier de fabrication des petites cruches à lèvre courbe', 'lipjug', ('5e504a', 'cab8a6', 'a17867', 'bbb092', 'ead7d2', '9c917a'), 'drying'),
 ('ceramic', 'Maison-atelier de montage des pots à col conique', 'conejar', ('6b5a4a', 'cdbaa1', '86a38d', 'c1b48d', 'efdbd3', '9b937c'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à bourrelet', 'rollcushion', ('56444e', 'c5aeaa', '827290', 'b3a4a8', 'e7d0cf', '968978'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans de deux épaisseurs', 'wovenpanel', ('5d494e', 'ccb4ab', 'b27966', 'bca79f', 'ecd5d2', '9a8d79'), 'loom'),
 ('cloth', 'Maison-atelier de montage des pompons de rideau sur corde', 'curtaintassel', ('585a59', 'cec2bb', '839b9b', 'bbb5ad', 'f1e0d8', 'a09884'), 'drying'),
 ('paper', 'Maison-atelier de montage des albums à coins décoratifs', 'corneralbum', ('51473e', 'c4b6a0', 'a37d5d', 'b3ab88', 'e4d1c9', '8f8773'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à deux cachets', 'doubleseal', ('5b4c41', 'cab293', '7c9286', 'bcaa80', 'ebd5cb', '9a8c75'), 'sorting'),
 ('paper', 'Maison-atelier de montage des pupitres de commande', 'ledgerdesk', ('5c4f48', 'd0b9a1', 'ae9a6b', 'beaf86', 'efd9d2', 'a6997e'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de tiges à anneau', 'hoopstand', ('50614b', 'c2c3a1', '718f56', 'b0b381', 'dfd8ce', '8e886e'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à quatre feuilles', 'fourleafpot', ('54654f', 'c6c4a4', '819489', 'b2b68b', 'e4ddd3', '948d78'), 'drying'),
 ('garden', 'Maison-atelier de montage des petits supports de semences suspendues', 'seedhanger', ('556555', 'c8caae', 'ad986d', 'b4bc99', 'eae3d9', '9b927a'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits brioches à tête', 'briochekit', ('674a38', 'd0af84', 'bd8d56', 'c8a36c', 'edd3c6', '9c8e70'), 'drying'),
 ('food', 'Maison-atelier de préparation des galettes à lisière', 'rimcake', ('6d503e', 'd4b68c', 'a98467', 'cbac75', 'f2d8cd', 'a29279'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plateaux de pain et noix', 'breadnutboard', ('6b5445', 'd5c19f', 'af7265', 'c5b58a', 'eedbd0', 'a6977b'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis de carnet à passant incliné', 'journalsleeve', ('4f423b', 'bfa688', '9d7455', 'b29f76', 'e3cfc5', '918671'), 'fitting'),
 ('leather', 'Maison-atelier de finition des petites pochettes à charnière textile', 'clothhingepouch', ('584840', 'c8ac90', '889586', 'b7a87d', 'ebd4ca', '9b8d77'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites trousses de toilette à anneau', 'washpouch', ('594e46', 'cab499', 'bb895e', 'baad89', 'eddad1', '99917d'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits canards en bois', 'duckkit', ('5f523e', 'c7b693', '95835c', 'b8aa79', 'e6d5c8', '978b6e'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à demi-lune', 'moonbrooch', ('644944', 'cbb099', 'a0766f', 'bfaa7e', 'ecd5d0', '9a8d79'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petits cadres à deux pendants', 'pendantframe', ('556158', 'c8cbb6', '849b8e', 'b2bba0', 'e9e3dc', '9c9382'), 'drying'),
 ('home', 'Maison-atelier de montage des petites boîtes de rangement à poignée basse', 'lowhandlebox', ('574b40', 'c3b297', '987e62', 'b5a987', 'e4d2c9', '968c74'), 'lathe'),
 ('home', 'Maison-atelier de montage des supports de linge et savon', 'soaplinenrack', ('5b5042', 'c4b592', '83978d', 'b8aa7c', 'e8d6cd', '948d77'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de boisson avec cuillère', 'drinktray', ('635445', 'cfba94', 'b68a63', 'c2b183', 'eedacf', '9e907a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v29:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
