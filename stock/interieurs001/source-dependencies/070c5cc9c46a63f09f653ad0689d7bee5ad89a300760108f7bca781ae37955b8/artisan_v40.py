"""Catalogue 40: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'narrowstep':(
 B(0,'dark','wood',0,0,0,.29,.035,.19),
 P(0,'raw','wood',(-.12,.03,-.08),(-.10,.21,-.055),.016),
 P(0,'raw','wood',(.12,.03,-.08),(.10,.21,-.055),.016),
 B(1,'accent','wood',0,.085,.025,.23,.026,.13),
 B(2,'light','wood',0,.198,-.05,.23,.027,.12)),
'hingedcasket':(
 B(0,'dark','wood',0,0,0,.30,.03,.20),
 B(0,'raw','wood',0,.03,-.09,.29,.085,.023),
 B(1,'accent','wood',0,.03,.09,.29,.085,.023),
 B(1,'accent','wood',-.136,.03,0,.023,.085,.16),
 B(1,'accent','wood',.136,.03,0,.023,.085,.16),
 P(2,'light','metal',(-.09,.115,-.08),(-.09,.115,-.02),.009),
 P(2,'light','metal',(.09,.115,-.08),(.09,.115,-.02),.009)),
'pedestalstool':(
 T(0,'raw','wood',((0,.091),(.025,.12),(.05,.075),(.135,.035),(.149,.061))),
 T(1,'accent','wood',((.148,.06),(.17,.138),(.19,.142),(.202,.13))),
 R(2,'light','wood',.188,.141,.129,.006)),
'lightcrane':(
 B(0,'raw','metal',0,0,0,.26,.026,.16,.006),
 P(0,'dark','metal',(-.075,.026,0),(-.075,.235,0),.013),
 P(1,'accent','metal',(-.075,.23,0),(.096,.23,0),.014),
 C(2,'light','metal',((.096,.23,0),(.098,.19,0),(.073,.166,0),(.052,.185,0)),.008)),
'cupcross':(
 T(0,'raw','metal',((0,.073),(.023,.10),(.036,.054),(.193,.026))),
 P(1,'accent','metal',(-.12,.105,0),(.12,.105,0),.009),
 P(2,'light','metal',(0,.156,-.113),(0,.156,.113),.009)),
'twistdish':(
 T(0,'raw','metal',((0,.078),(.021,.093),(.039,.042),(.14,.035),(.151,.05))),
 C(1,'accent','metal',tuple((.043*cos(i*pi/5),.041+.01*i,.043*sin(i*pi/5))for i in range(11)),.007),
 T(2,'light','metal',((.15,.05),(.167,.11),(.181,.129),(.188,.128),(.187,.115),(.17,.087)))),
'triplevase':(
 T(0,'raw','ceramic',((0,.069),(.024,.095),(.089,.12),(.15,.077),(.184,.057),(.194,.068),(.194,.054),(.175,.04),(.029,.059))),
 R(1,'accent','glaze',.065,.117,.103,.007),
 R(1,'light','glaze',.109,.113,.101,.006),
 R(2,'detail','glaze',.160,.075,.062,.007)),
'hightoptea':(
 T(0,'raw','ceramic',((0,.07),(.02,.10),(.078,.12),(.13,.087),(.139,.052),(.139,.041),(.123,.038),(.022,.06))),
 C(1,'accent','ceramic',((-.085,.105,0),(-.08,.185,0),(0,.221,0),(.08,.185,0),(.085,.105,0)),.012),
 P(2,'light','ceramic',(.077,.085,0),(.145,.141,0),.024)),
'tripot':(
 T(0,'raw','ceramic',((0,.067),(.025,.095),(.12,.11),(.17,.083),(.185,.066),(.185,.053),(.168,.046),(.026,.06))),
 *tuple(B(1,'accent','glaze',.077*cos(i*2*pi/3),.15,.077*sin(i*2*pi/3),.036,.025,.023,.005)for i in range(3)),
 R(2,'light','glaze',.182,.07,.057,.006)),
'pointbag':(
 B(0,'raw','cloth',0,0,0,.26,.096,.15,.018),
 C(1,'accent','cloth',((-.113,.092,-.041),(0,.136,.015),(.113,.092,-.041)),.011),
 C(2,'light','cloth',((-.105,.085,.052),(-.06,.21,.066),(.06,.21,.066),(.105,.085,.052)),.009)),
'doublefringe':(
 B(0,'raw','cloth',0,0,0,.28,.036,.16,.006),
 *tuple(P(1,'accent','cloth',(-.12+i*.04,.036,-.077),(-.12+i*.04,.036,-.115),.005)for i in range(7)),
 *tuple(P(2,'light','cloth',(-.12+i*.04,.036,.077),(-.12+i*.04,.036,.115),.005)for i in range(7))),
'weaveshuttle':(
 B(0,'dark','wood',0,0,0,.284,.028,.088,.012),
 F(1,'accent','wood',(-.10,.038,0),(.10,.038,0),.014,.016,16),
 F(2,'light','cloth',(-.060,.038,0),(.060,.038,0),.025,.024,16)),
'cordbook':(
 B(0,'raw','cloth',0,0,0,.25,.05,.176,.004),
 B(1,'dark','cloth',0,.05,0,.265,.012,.188,.004),
 C(2,'accent','cloth',((-.025,.063,0),(.034,.064,.045),(.10,.049,.097),(.127,.03,.12)),.005)),
'foldcardcase':(
 B(0,'raw','cloth',0,0,0,.26,.027,.18),
 B(1,'accent','cloth',0,.028,-.063,.258,.012,.049),
 B(2,'light','cloth',-.08,.041,0,.073,.012,.143,.003)),
'parchdisplays':(
 B(0,'dark','wood',0,0,0,.29,.026,.17),
 P(0,'raw','wood',(-.11,.026,0),(-.11,.16,-.042),.012),
 P(0,'raw','wood',(.11,.026,0),(.11,.16,-.042),.012),
 P(1,'accent','wood',(-.11,.155,-.042),(.11,.155,-.042),.012),
 B(2,'light','cloth',0,.167,-.04,.245,.023,.13,.004)),
'fanplant':(
 T(0,'raw','ceramic',((0,.07),(.018,.09),(.062,.11),(.074,.10),(.074,.085),(.020,.062))),
 P(1,'accent','wood',(0,.073,0),(-.085,.198,0),.008),
 P(2,'light','wood',(0,.073,0),(.07,.238,.035),.008),
 P(2,'detail','wood',(0,.073,0),(.106,.175,-.023),.007)),
'duoleafcup':(
 T(0,'raw','ceramic',((0,.061),(.022,.092),(.082,.107),(.11,.097),(.11,.084),(.024,.06))),
 P(1,'accent','wood',(0,.105,0),(-.033,.18,0),.009),
 S(1,'light','cloth',-.067,.179,.008,.072,.022,.035),
 P(2,'accent','wood',(0,.105,0),(.045,.191,0),.009),
 S(2,'detail','cloth',.078,.194,0,.061,.024,.038)),
'diamondtrellis':(
 B(0,'raw','wood',0,0,0,.286,.031,.18),
 P(0,'dark','wood',(-.105,.031,0),(-.105,.225,0),.012),
 P(0,'dark','wood',(.105,.031,0),(.105,.225,0),.012),
 C(1,'accent','wood',((-.105,.126,0),(0,.218,0),(.105,.126,0)),.009),
 C(2,'light','wood',((-.105,.126,0),(0,.042,0),(.105,.126,0)),.009)),
'spiralbun':(
 T(0,'raw','wood',((0,.09),(.024,.133),(.068,.135),(.101,.09),(.11,.024))),
 C(1,'accent','wood',tuple(((.095-.006*i)*cos(i*pi/5),.106,(.095-.006*i)*sin(i*pi/5))for i in range(12)),.008),
 S(2,'light','ceramic',0,.115,0,.027,.025,.027)),
'tripleberrycake':(
 T(0,'raw','wood',((0,.094),(.025,.13),(.092,.13),(.105,.113))),
 T(1,'light','cloth',((.104,.112),(.115,.12),(.12,.104))),
 *tuple(S(2,'accent','ceramic',.052*cos(i*2*pi/3),.128,.052*sin(i*2*pi/3),.022,.028,.021)for i in range(3))),
'quarteredpie':(
 T(0,'dark','ceramic',((0,.1),(.018,.15),(.028,.16),(.029,.146),(.017,.094))),
 T(1,'raw','wood',((.027,.1),(.048,.128),(.091,.118),(.102,.102))),
 P(2,'light','wood',(-.091,.102,0),(.091,.102,0),.004),
 P(2,'light','wood',(0,.106,-.091),(0,.106,.091),.004)),
'ovalclaspbag':(
 B(0,'raw','cloth',0,0,0,.264,.102,.164,.015),
 B(1,'accent','cloth',0,.101,0,.25,.025,.147,.009),
 C(2,'light','metal',tuple((.045*cos(i*pi/7),.134,.028*sin(i*pi/7)+.043)for i in range(15)),.005)),
'crosslidcase':(
 B(0,'raw','cloth',0,0,0,.286,.075,.142,.008),
 B(1,'dark','cloth',0,.076,0,.291,.018,.148,.005),
 B(2,'accent','cloth',0,.095,0,.035,.007,.151,.002)),
'roundedduck':(
 S(0,'raw','wood',0,.058,0,.112,.058,.065),
 S(1,'accent','wood',.071,.127,0,.053,.054,.047),
 S(2,'light','wood',.117,.12,0,.037,.021,.029)),
'threebeadpin':(
 B(0,'raw','metal',0,0,0,.225,.025,.091,.005),
 P(1,'accent','metal',(-.09,.025,0),(.09,.025,0),.007),
 *tuple(S(2,'light','glaze',x,.044,0,.022,.019,.022)for x in(-.065,0,.065))),
'fourblademill':(
 B(0,'dark','wood',0,0,0,.205,.03,.16),
 P(0,'raw','wood',(0,.03,0),(0,.19,0),.025),
 F(1,'accent','metal',(0,.16,.025),(0,.16,.052),.026,.025,16),
 *tuple(P(2,'light','wood',(0,.16,.054),(.098*cos(i*pi/2),.16+.098*sin(i*pi/2),.054),.013)for i in range(4))),
'needlecase':(
 B(0,'dark','wood',0,0,0,.291,.03,.175),
 B(0,'raw','wood',0,.03,-.075,.285,.063,.024),
 B(1,'accent','wood',0,.03,0,.023,.062,.145),
 B(2,'light','cloth',-.071,.031,0,.098,.047,.115,.008),
 P(2,'detail','metal',(.048,.045,-.045),(.111,.045,.045),.004)),
'linenframe':(
 B(0,'dark','wood',0,0,0,.29,.032,.17),
 P(0,'raw','wood',(-.121,.032,0),(-.121,.20,0),.011),
 P(0,'raw','wood',(.121,.032,0),(.121,.20,0),.011),
 P(1,'accent','wood',(-.121,.20,0),(.121,.20,0),.012),
 B(2,'light','cloth',0,.084,.013,.21,.11,.015,.006)),
'breadmilktray':(
 B(0,'dark','wood',0,0,0,.30,.034,.22,.006),
 rel(1,'accent','ceramic',-.07,.034,0,(T(0,'accent','ceramic',((0,.044),(.018,.054),(.086,.045),(.111,.034),(.111,.026),(.086,.023),(.020,.032))),)),
 S(2,'light','wood',.075,.064,.008,.058,.03,.052)),
'birdcagemodel':(
 T(0,'dark','wood',((0,.08),(.025,.12),(.039,.11))),
 *tuple(P(1,'accent','wood',(.104*cos(i*pi/4),.039,.104*sin(i*pi/4)),(.104*cos(i*pi/4),.173,.104*sin(i*pi/4)),.007)for i in range(8)),
 R(2,'light','wood',.174,.113,.095,.006),
 *tuple(P(2,'accent','wood',(.103*cos(i*pi/4),.174,.103*sin(i*pi/4)),(0,.224,0),.007)for i in range(4))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits escabeaux à marche étroite', 'narrowstep', ('59343c', 'bdba88', '997866', 'bda263', 'dab7b8', '7c9868'), 'fitting'),
 ('wood', 'Maison-atelier de montage de coffrets à charnières traversantes', 'hingedcasket', ('714848', 'cfc792', '8f9d9b', 'ceae6c', 'e9cdcf', '95af79'), 'sorting'),
 ('wood', 'Maison-atelier de fabrication des petits tabourets à pied central', 'pedestalstool', ('79545b', 'dbd4b4', 'c6a39c', 'd4c094', 'f8dcda', '9eba8b'), 'lathe'),
 ('metal', 'Maison-atelier de montage des petits porte-lanternes à potence', 'lightcrane', ('4a293e', 'b3b096', '997b67', 'b9a375', 'd9bebf', '749470'), 'anvil'),
 ('metal', 'Maison-atelier de montage des porte-tasses à branches croisées', 'cupcross', ('5c3c4e', 'c4c3a5', '899aa9', 'c9b27f', 'ecccd0', '90ac81'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petites coupelles à pied torsadé', 'twistdish', ('6a5065', 'd5d5bd', 'cb9789', 'd6bd9e', 'fbdce4', '93b792'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à trois ceintures', 'triplevase', ('623e42', 'c0c19b', '7e8c79', 'c1a578', 'dcc1c5', '829c6a'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petites théières à anse haute', 'hightoptea', ('6c4855', 'cec9ab', 'ac7f89', 'c8b58c', 'edd2d2', '94ae7b'), 'drying'),
 ('ceramic', 'Maison-atelier de préparation des pots à col triangulaire orné', 'tripot', ('845860', 'dcd6b1', '97b5ba', 'd9c48d', 'fde1de', '9eb688'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des sacoches à rabat en pointe', 'pointbag', ('5c2f51', 'bcb7a7', '8071a5', 'b8a195', 'e2bec7', '869971'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à double frange', 'doublefringe', ('693f5c', 'cec8ae', 'bb8386', 'ccaa97', 'f2ced5', '90a87d'), 'loom'),
 ('cloth', 'Maison-atelier de montage des petites navettes à fuseau', 'weaveshuttle', ('6f5b6d', 'dbe1c9', '97abc6', 'd6c3b0', 'fde4e6', 'a1be8e'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à cordon marque-page', 'cordbook', ('55353f', 'bebd9b', 'a47a75', 'b6a678', 'ddc2bf', '7d9a6a'), 'press'),
 ('paper', 'Maison-atelier de fabrication des petits étuis à cartes pliées', 'foldcardcase', ('6a404d', 'cfc499', '839aa9', 'cab076', 'efd1cc', '93a577'), 'sorting'),
 ('paper', 'Maison-atelier de montage de petits présentoirs à parchemins inclinés', 'parchdisplays', ('764e5f', 'dbd6b2', 'c0ad94', 'd7c087', 'fedbde', 'aabd8b'), 'fitting'),
 ('garden', 'Maison-atelier de montage des supports de trois tiges en éventail', 'fanplant', ('524d4f', 'bacd9a', '708f6c', 'b6ac6f', 'dbc7c7', '7a9968'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à deux grandes feuilles', 'duoleafcup', ('615c59', 'c9d9a8', '8b9aaa', 'c3ba84', 'e6d7d7', '8ba978'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages en losange', 'diamondtrellis', ('6d676a', 'd6e5bd', 'c2a999', 'cbcb9d', 'f7e8e3', '9db985'), 'sorting'),
 ('food', 'Maison-atelier de préparation des brioches à spirale de fruits', 'spiralbun', ('6c343a', 'cbb780', 'ba8b6f', 'cc9f58', 'e7c5bd', '8b9d68'), 'drying'),
 ('food', 'Maison-atelier de préparation des petits gâteaux aux trois baies', 'tripleberrycake', ('7d454b', 'd5c993', 'b18d86', 'dab36c', 'f7d0cf', '9cac7c'), 'sorting'),
 ('food', 'Maison-atelier de préparation des plats à quartiers de tarte', 'quarteredpie', ('81545d', 'e1dfac', 'c2868f', 'dfc28c', 'fededd', 'a6bc89'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites sacoches à fermoir oblong', 'ovalclaspbag', ('522f3b', 'b8b182', '9d706c', 'b99965', 'dbbfbf', '7e9867'), 'fitting'),
 ('leather', 'Maison-atelier de montage des étuis à couvercle traversant', 'crosslidcase', ('66404b', 'ccbd95', '939ca8', 'c4ad77', 'eecfca', '93aa78'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits canards à bec arrondi', 'roundedduck', ('724c5c', 'd9d0a9', 'cc9b8b', 'd2bd89', 'fbe0dc', '9cb489'), 'lathe'),
 ('metal', 'Maison-atelier de montage des petites broches à trois perles', 'threebeadpin', ('653d41', 'bebf90', '938271', 'bda766', 'e1c3c0', '879b67'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petits moulins à quatre pales', 'fourblademill', ('703f52', 'cdc49c', 'a9808f', 'cfad76', 'f2ced3', '90a87d'), 'assembly'),
 ('home', 'Maison-atelier de montage des cassettes à couture et deux compartiments', 'needlecase', ('6c626c', 'd5eac4', '98abb9', 'cdc9a3', 'f5e7ea', '9db98c'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits cadres à linge sur pieds', 'linenframe', ('5b3941', 'bdb992', '997b7a', 'b8a477', 'ddc3bf', '849f6b'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux à pain et pot à lait', 'breadmilktray', ('6a444e', 'c9c798', '8a9fb0', 'c6b072', 'ecd2ce', '8da679'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites cages à oiseau décoratives', 'birdcagemodel', ('7d535c', 'dad7a5', 'c89d8c', 'dbc284', 'fddcdb', 'a2b487'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v40:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
