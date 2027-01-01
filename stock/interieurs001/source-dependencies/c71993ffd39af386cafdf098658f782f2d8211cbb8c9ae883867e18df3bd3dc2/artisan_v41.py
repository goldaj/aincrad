"""Catalogue 41: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'asymtrestle':(
 B(0,'dark','wood',0,0,0,.284,.026,.186),
 P(0,'raw','wood',(-.12,.025,-.075),(-.08,.136,0),.014),
 P(0,'raw','wood',(-.12,.025,.075),(-.08,.136,0),.014),
 P(1,'accent','wood',(.11,.025,-.07),(.08,.136,0),.014),
 P(1,'accent','wood',(.11,.025,.07),(.08,.136,0),.014),
 B(2,'light','wood',0,.138,0,.29,.027,.175,.006)),
'slantfilebox':(
 B(0,'dark','wood',0,0,0,.28,.032,.17),
 B(0,'raw','wood',0,.032,-.074,.28,.157,.021),
 P(1,'accent','wood',(-.12,.032,.07),(-.12,.189,-.062),.016),
 P(1,'accent','wood',(.12,.032,.07),(.12,.189,-.062),.016),
 B(2,'light','cloth',0,.063,-.015,.15,.105,.072,.005)),
'dishcradle':(
 B(0,'raw','wood',0,0,0,.283,.025,.198),
 C(1,'accent','wood',((-.106,.027,-.085),(-.106,.102,0),(-.106,.027,.085)),.021),
 C(1,'accent','wood',((.106,.027,-.085),(.106,.102,0),(.106,.027,.085)),.021),
 P(2,'light','wood',(-.107,.10,0),(.107,.10,0),.013)),
'ladlehook':(
 T(0,'raw','metal',((0,.06),(.021,.08),(.032,.042),(.201,.021))),
 C(1,'accent','metal',((0,.20,0),(0,.223,.029),(0,.21,.067),(0,.177,.067)),.008),
 T(2,'light','metal',((.03,.047),(.043,.061),(.049,.067),(.051,.055),(.038,.041)))),
'archdish':(
 T(0,'raw','metal',((0,.07),(.021,.095),(.034,.061))),
 *tuple(C(1,'accent','metal',((.065*cos(i*2*pi/3),.034,.065*sin(i*2*pi/3)),(.09*cos(i*2*pi/3),.073,.09*sin(i*2*pi/3)),(.035*cos(i*2*pi/3),.126,.035*sin(i*2*pi/3))),.012)for i in range(3)),
 T(2,'light','metal',((.123,.042),(.143,.103),(.16,.12),(.168,.116),(.164,.101),(.143,.057)))),
'ringlamp':(
 T(0,'raw','metal',((0,.061),(.02,.087),(.048,.09),(.092,.066),(.11,.041))),
 R(1,'accent','metal',.11,.062,.047,.01),
 C(2,'light','metal',((.05,.08,0),(.097,.109,0),(.113,.075,0),(.085,.045,0),(.057,.053,0)),.008)),
'flatvase':(
 T(0,'raw','ceramic',((0,.075),(.022,.104),(.064,.135),(.093,.14),(.122,.108),(.142,.069),(.151,.073),(.151,.059),(.13,.05),(.026,.066))),
 R(1,'accent','glaze',.092,.143,.134,.006),
 R(2,'light','glaze',.143,.073,.064,.006)),
'sidepourpot':(
 T(0,'raw','ceramic',((0,.065),(.024,.10),(.10,.113),(.14,.08),(.155,.071),(.155,.056),(.135,.047),(.026,.06))),
 C(1,'accent','ceramic',((-.105,.10,0),(-.15,.117,0),(-.15,.066,0),(-.1,.052,0)),.012),
 P(2,'light','ceramic',(.092,.102,0),(.148,.151,0),.025)),
'twoplatefeet':(
 B(0,'raw','ceramic',0,0,0,.18,.024,.10,.009),
 P(1,'accent','ceramic',(-.068,.022,0),(-.068,.072,0),.022),
 P(1,'accent','ceramic',(.068,.022,0),(.068,.072,0),.022),
 T(2,'light','glaze',((.07,.08),(.085,.12),(.101,.139),(.109,.137),(.108,.123),(.09,.08)))),
'twinflaps':(
 B(0,'raw','cloth',0,0,0,.27,.078,.157,.016),
 B(1,'accent','cloth',-.063,.079,0,.13,.025,.145,.009),
 B(2,'light','cloth',.063,.079,0,.13,.025,.145,.009)),
'spoolframe':(
 B(0,'dark','wood',0,0,0,.23,.027,.15),
 P(0,'raw','wood',(-.09,.027,0),(-.09,.105,0),.012),
 P(1,'accent','wood',(.09,.027,0),(.09,.105,0),.012),
 F(2,'light','cloth',(-.072,.102,0),(.072,.102,0),.036,.036,16)),
'closedloopribbon':(
 B(0,'raw','cloth',0,0,0,.277,.024,.122,.005),
 C(1,'accent','cloth',((-.091,.026,-.036),(-.136,.064,0),(-.091,.074,.036),(-.043,.044,0),(-.091,.026,-.036)),.007),
 C(2,'light','cloth',((.045,.027,-.03),(.114,.064,-.016),(.113,.068,.035),(.064,.04,.019)),.006)),
'stepbook':(
 B(0,'raw','cloth',0,0,0,.252,.029,.177,.004),
 B(1,'light','cloth',-.024,.029,0,.205,.038,.157,.003),
 B(2,'accent','wood',-.068,.067,0,.116,.01,.163,.003)),
'vertfold':(
 B(0,'raw','cloth',0,0,0,.27,.024,.18),
 B(1,'accent','cloth',0,.024,0,.055,.014,.18,.004),
 B(2,'light','cloth',0,.039,.045,.086,.01,.035,.003)),
'cardstand':(
 B(0,'dark','wood',0,0,0,.286,.024,.18),
 P(1,'accent','wood',(-.11,.024,-.075),(-.11,.152,-.024),.014),
 P(1,'accent','wood',(.11,.024,-.075),(.11,.152,-.024),.014),
 B(2,'light','cloth',0,.152,-.024,.25,.016,.138,.003)),
'cuttingframe':(
 B(0,'raw','wood',0,0,0,.286,.03,.18),
 P(0,'dark','wood',(-.12,.03,0),(-.12,.19,0),.012),
 P(1,'accent','wood',(.12,.03,0),(.12,.19,0),.012),
 P(2,'light','wood',(-.12,.19,0),(.12,.19,0),.015)),
'roundleafpot':(
 T(0,'raw','ceramic',((0,.063),(.02,.09),(.084,.109),(.102,.1),(.102,.088),(.023,.062))),
 P(1,'accent','wood',(0,.10,0),(0,.20,0),.009),
 *tuple(S(2,'light','cloth',.053*cos(i*2*pi/3),.178+.012*i,.053*sin(i*2*pi/3),.048,.022,.039)for i in range(3))),
'slantpotframe':(
 B(0,'raw','wood',0,0,0,.23,.03,.15),
 P(0,'dark','wood',(-.095,.03,0),(-.133,.148,0),.014),
 P(1,'accent','wood',(.095,.03,0),(.133,.148,0),.014),
 B(2,'light','wood',0,.148,0,.287,.021,.172,.003)),
'twistbread':(
 B(0,'dark','wood',0,0,0,.286,.026,.196,.006),
 C(1,'accent','wood',tuple((-.111+i*.022,.057+.008*sin(i*pi/2),.034*cos(i*pi/2))for i in range(11)),.027),
 C(2,'light','wood',tuple((-.113+i*.022,.058-.008*sin(i*pi/2),-.034*cos(i*pi/2))for i in range(11)),.024)),
'duofruittart':(
 T(0,'raw','wood',((0,.09),(.025,.132),(.05,.13),(.057,.127))),
 R(1,'light','wood',.056,.13,.105,.01),
 S(2,'accent','ceramic',-.049,.078,0,.035,.028,.034),
 S(2,'detail','ceramic',.049,.076,0,.032,.027,.03)),
'breadramekin':(
 B(0,'dark','wood',0,0,0,.29,.029,.21,.006),
 S(1,'accent','wood',-.068,.061,0,.06,.032,.048),
 rel(2,'light','ceramic',.066,.029,0,(T(0,'light','ceramic',((0,.039),(.016,.052),(.061,.056),(.062,.044),(.018,.029))),))),
'archstrapcase':(
 B(0,'raw','cloth',0,0,0,.285,.075,.142,.009),
 B(1,'dark','cloth',0,.075,0,.278,.023,.139,.005),
 C(2,'accent','cloth',((-.09,.099,0),(-.05,.132,0),(.05,.132,0),(.09,.099,0)),.012)),
'sidepocketpurse':(
 B(0,'raw','cloth',0,0,0,.249,.101,.179,.012),
 B(1,'accent','cloth',-.061,.08,.063,.12,.038,.047,.005),
 C(2,'light','cloth',((-.11,.103,-.026),(-.07,.175,-.026),(.07,.175,-.026),(.11,.103,-.026)),.009)),
'curvedcat':(
 S(0,'raw','wood',0,.062,0,.069,.062,.06),
 S(1,'accent','wood',.019,.143,0,.05,.052,.044),
 C(2,'light','wood',((-.06,.06,0),(-.11,.075,0),(-.128,.128,.004),(-.103,.155,.022)),.012)),
'duoleafpin':(
 B(0,'raw','metal',0,0,0,.22,.025,.12,.005),
 P(1,'accent','metal',(-.08,.03,0),(.08,.03,0),.006),
 S(2,'light','glaze',-.046,.043,-.021,.04,.014,.019),
 S(2,'detail','glaze',.041,.046,.021,.039,.017,.02)),
'bellarchmodel':(
 B(0,'dark','wood',0,0,0,.25,.029,.17),
 P(0,'raw','wood',(-.095,.028,0),(-.095,.205,0),.014),
 P(0,'raw','wood',(.095,.028,0),(.095,.205,0),.014),
 P(1,'accent','wood',(-.095,.205,0),(.095,.205,0),.015),
 T(2,'light','metal',((.089,.065),(.102,.063),(.151,.035),(.186,.021),(.198,.019)))),
'woolcaddy':(
 B(0,'dark','wood',0,0,0,.285,.03,.18),
 B(0,'raw','wood',0,.03,-.078,.28,.05,.023),
 S(1,'accent','cloth',-.067,.077,0,.048,.048,.045),
 S(2,'light','cloth',.051,.075,0,.045,.045,.046),
 P(2,'detail','wood',(-.04,.113,-.02),(.088,.13,.05),.005)),
'doubletowelrack':(
 B(0,'dark','wood',0,0,0,.285,.03,.18),
 P(0,'raw','wood',(-.12,.03,0),(-.12,.22,0),.012),
 P(0,'raw','wood',(.12,.03,0),(.12,.22,0),.012),
 P(1,'accent','wood',(-.12,.14,0),(.12,.14,0),.01),
 P(2,'light','wood',(-.12,.22,0),(.12,.22,0),.01)),
'mealpieces':(
 B(0,'dark','wood',0,0,0,.30,.03,.21,.007),
 rel(1,'accent','ceramic',-.071,.03,0,(T(0,'accent','ceramic',((0,.035),(.017,.048),(.067,.058),(.067,.046),(.019,.03))),)),
 B(2,'light','wood',.069,.03,-.044,.092,.032,.051,.009),
 B(2,'detail','wood',.077,.03,.042,.084,.026,.05,.006)),
'wellmodel':(
 T(0,'raw','ceramic',((0,.069),(.021,.12),(.099,.12),(.108,.113),(.108,.085),(.03,.065))),
 P(1,'accent','wood',(-.105,.10,0),(-.105,.235,0),.012),
 P(1,'accent','wood',(.105,.10,0),(.105,.235,0),.012),
 B(2,'light','wood',0,.236,0,.263,.025,.185,.006)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à tréteaux asymétriques', 'asymtrestle', ('56333d', 'bcbb8b', '9a7b64', 'c0a063', 'd8b7ba', '7c9a65'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petits casiers à dossiers obliques', 'slantfilebox', ('714a45', 'd1c491', '8c9c9c', 'cdaf6f', 'ead0cd', '98ad79'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits berceaux de vaisselle', 'dishcradle', ('7c525b', 'd9d4b6', 'c6a599', 'd6bd93', 'f5dbdb', '9dbb8e'), 'lathe'),
 ('metal', 'Maison-atelier de montage des petits supports de louche à crochet', 'ladlehook', ('492a41', 'b4b394', '9c7967', 'b7a377', 'd9c0bc', '76916f'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits pieds de coupe à trois arches', 'archdish', ('5e394d', 'c1c2a6', '889bac', 'cab57d', 'efcad0', '8eac83'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petites lampes à poignée d’anneau', 'ringlamp', ('685067', 'd5d7ba', 'cd9488', 'd3bc9f', 'fadde7', '94ba90'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à panse aplatie', 'flatvase', ('634140', 'c3bf9b', '7c8c7b', 'c1a775', 'debec4', '7f9b6b'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petits pots verseurs à bec latéral', 'sidepourpot', ('694756', 'cdcaae', 'ad8287', 'cbb38c', 'ebd2d4', '94b078'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petites coupelles à deux pieds', 'twoplatefeet', ('845a5d', 'ded3b0', '94b4bb', 'd8c590', 'fee4dc', 'a1b488'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à double rabat', 'twinflaps', ('5f2d51', 'bab7a9', '8073a2', 'ba9e94', 'dfbdc8', '859a74'), 'fitting'),
 ('cloth', 'Maison-atelier de confection des bobines à joue percée', 'spoolframe', ('68405f', 'cfcbac', 'be8186', 'caaa99', 'f2d0d2', '92a57c'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle fermée', 'closedloopribbon', ('71586c', 'd8e0ca', '96acc9', 'd7c6ae', 'ffe2e6', '9fbe90'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à page étagée', 'stepbook', ('533541', 'bebf98', 'a67774', 'b3a579', 'dcc3c2', '7e9d68'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à bande verticale', 'vertfold', ('6b434b', 'd2c299', '819aab', 'cab273', 'f1cecb', '90a478'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petites tablettes à carte pliée', 'cardstand', ('734d60', 'dad7b5', 'c1b092', 'dabe87', 'fcdbe0', 'aabf88'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de boutures à traverse', 'cuttingframe', ('524f4c', 'bcca99', '6d8e6d', 'b5ad72', 'dccac5', '7d9768'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à trois feuilles rondes', 'roundleafpot', ('645a59', 'c7d9aa', '8b9ca7', 'c5b783', 'e3d6d8', '8aaa7b'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petites jardinières à côtés inclinés', 'slantpotframe', ('6c686d', 'd7e8bb', 'c5a799', 'c9cb9f', 'f7eae0', '9fb684'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains tressés à deux cordons', 'twistbread', ('6e3139', 'c8b681', 'b98c72', 'cda256', 'eac3bd', '899d6a'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites tartelettes à deux fruits', 'duofruittart', ('7b454d', 'd5cb90', 'b38a85', 'd7b26d', 'f6d1d2', '9daf7a'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plateaux à pain et ramequin', 'breadramekin', ('82575b', 'e4ddac', 'c08691', 'dfc489', 'ffdbdc', 'a3bb8a'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à languette arquée', 'archstrapcase', ('4f2e3c', 'b7b285', '9e736a', 'bc9765', 'd9bfc1', '7e9a64'), 'fitting'),
 ('leather', 'Maison-atelier de montage des petites sacoches à poche sur côté', 'sidepocketpurse', ('664248', 'ceba94', '909ba9', 'c3ae7a', 'efd2c8', '96a878'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits chats à queue recourbée', 'curvedcat', ('754a5c', 'd7d0ab', 'cc9d88', 'd4ba88', 'f8dfdd', '9bb58c'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à deux feuilles', 'duoleafpin', ('643e44', 'bfc28e', '968071', 'bba768', 'e1c5bd', '899866'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petits modèles de cloches sur portique', 'bellarchmodel', ('723c51', 'cac39d', 'a88192', 'd0b074', 'f5ccd3', '8ea87f'), 'assembly'),
 ('home', 'Maison-atelier de montage des boîtes à laine et aiguilles', 'woolcaddy', ('6a626e', 'd5ecc1', '9aa8b8', 'cac8a4', 'f4e8ed', '9ebc8a'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges à deux entretoises', 'doubletowelrack', ('5c3c3f', 'c0b792', '977b7c', 'b8a674', 'dfc0be', '819e6c'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec coupe et deux morceaux', 'mealpieces', ('67434f', 'c8c89b', '8ba2ae', 'c9ae72', 'ead2d0', '8da876'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de puits à toit', 'wellmodel', ('7d5559', 'dcd4a4', 'c59c8d', 'dac387', 'fedfd9', 'a5b287'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v41:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
