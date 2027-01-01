"""Catalogue 48: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'spindlemodel':(
 B(0,'dark','wood',0,0,0,.281,.029,.18),
 P(0,'raw','wood',(-.10,.029,0),(-.10,.205,0),.014),
 P(1,'accent','wood',(-.1,.199,0),(.09,.199,0),.011),
 F(2,'light','wood',(.066,.198,-.029),(.066,.198,.029),.053,.052,20)),
'jewelcasket':(
 B(0,'dark','wood',0,0,0,.282,.031,.18),
 B(0,'raw','wood',0,.031,-.078,.28,.078,.024),
 B(1,'accent','wood',0,.031,0,.023,.078,.151),
 *tuple(S(2,'light','glaze',x,.048,z,.016,.017,.017)for x,z in((-.063,-.036),(-.068,.038),(.066,0)))),
'calligraphyrest':(
 B(0,'dark','wood',0,0,0,.274,.026,.172),
 C(1,'accent','wood',((-.119,.026,0),(-.072,.081,0),(.073,.081,0),(.119,.026,0)),.014),
 P(2,'light','wood',(-.101,.103,-.022),(.097,.103,.022),.008)),
'jugrackhook':(
 B(0,'dark','metal',0,0,0,.248,.024,.14,.005),
 P(0,'raw','metal',(0,.024,0),(0,.211,0),.012),
 C(1,'accent','metal',((0,.21,0),(-.065,.218,.019),(-.099,.175,.038)),.008),
 C(2,'light','metal',((0,.15,0),(.065,.17,.019),(.09,.124,.038)),.008)),
'alignedrings':(
 B(0,'dark','metal',0,0,0,.282,.021,.157,.005),
 rel(1,'accent','metal',-.083,.021,0,(R(0,'accent','metal',0,.046,.032,.009),)),
 rel(1,'accent','metal',.083,.021,0,(R(0,'accent','metal',0,.046,.032,.009),)),
 R(2,'light','metal',.022,.052,.041,.009)),
'bellcandle':(
 T(0,'raw','metal',((0,.057),(.021,.086),(.044,.045),(.126,.027))),
 T(1,'accent','metal',((.125,.035),(.154,.061),(.19,.035),(.20,.027))),
 F(2,'light','cloth',(0,.20,0),(0,.263,0),.021,.02,16)),
'triadornvase':(
 T(0,'raw','ceramic',((0,.062),(.02,.094),(.086,.116),(.132,.082),(.17,.05),(.19,.062),(.19,.048),(.17,.038),(.024,.06))),
 *tuple(C(1,'accent','glaze',((.1*cos(i*2*pi/3),.06,.1*sin(i*2*pi/3)),(.11*cos(i*2*pi/3),.104,.11*sin(i*2*pi/3)),(.08*cos(i*2*pi/3),.13,.08*sin(i*2*pi/3))),.005)for i in range(3)),
 R(2,'light','glaze',.186,.064,.053,.005)),
'divergejug':(
 T(0,'raw','ceramic',((0,.063),(.021,.097),(.086,.114),(.141,.08),(.16,.05),(.16,.038),(.142,.032),(.025,.058))),
 C(1,'accent','ceramic',((-.083,.132,-.016),(-.144,.147,-.046),(-.148,.073,-.03),(-.105,.056,0)),.009),
 C(2,'light','ceramic',((.083,.132,.016),(.144,.147,.046),(.148,.073,.03),(.105,.056,0)),.009)),
'inlaydish':(
 T(0,'raw','ceramic',((0,.096),(.019,.14),(.045,.15),(.052,.15),(.052,.136),(.041,.122),(.018,.087))),
 R(1,'accent','glaze',.049,.151,.142,.004),
 R(2,'light','glaze',.025,.068,.058,.004)),
'twinloopcase':(
 B(0,'raw','cloth',0,0,0,.265,.085,.173,.015),
 C(1,'accent','cloth',((-.093,.088,.045),(-.063,.138,.047),(-.029,.087,.045)),.006),
 C(2,'light','cloth',((.029,.088,.045),(.063,.138,.047),(.093,.087,.045)),.006)),
'embroideryloop':(
 B(0,'dark','wood',0,0,0,.28,.025,.173),
 P(0,'raw','wood',(-.105,.025,0),(-.08,.14,-.024),.012),
 P(1,'accent','wood',(.105,.025,0),(.08,.14,-.024),.012),
 R(2,'light','wood',.142,.112,.099,.009)),
'diagloopribbon':(
 B(0,'raw','cloth',0,0,0,.275,.024,.144,.005),
 C(1,'accent','cloth',((-.112,.028,-.045),(-.091,.081,.013),(-.039,.094,.035),(-.02,.043,-.022),(-.112,.028,-.045)),.007),
 C(2,'light','cloth',((.017,.027,.039),(.051,.086,-.013),(.113,.071,-.034),(.13,.027,0)),.006)),
'sealbook':(
 B(0,'raw','cloth',0,0,0,.25,.046,.18,.004),
 B(1,'dark','wood',0,.046,0,.269,.012,.188,.003),
 *tuple(F(2,'accent','glaze',(x,.058,.035),(x,.069,.035),.012,.011,14)for x in(-.066,0,.066))),
'cordletter':(
 B(0,'raw','cloth',0,0,0,.269,.024,.179),
 B(1,'accent','cloth',0,.024,0,.035,.01,.18,.002),
 C(2,'light','cloth',((-.098,.037,-.063),(0,.037,.006),(.098,.037,.063)),.005)),
'slantnotestand':(
 B(0,'dark','wood',0,0,0,.261,.027,.179),
 P(0,'raw','wood',(-.09,.027,-.06),(-.067,.157,.025),.012),
 P(1,'accent','wood',(.09,.027,-.06),(.067,.157,.025),.012),
 B(2,'light','cloth',0,.158,.025,.228,.018,.128,.004)),
'triplepotbrace':(
 B(0,'dark','wood',0,0,0,.259,.027,.181),
 *tuple(C(1,'accent','wood',((.081*cos(i*2*pi/3),.027,.081*sin(i*2*pi/3)),(.052*cos(i*2*pi/3),.075,.052*sin(i*2*pi/3)),(.067*cos(i*2*pi/3),.137,.067*sin(i*2*pi/3))),.011)for i in range(3)),
 T(2,'light','ceramic',((.137,.071),(.156,.1),(.198,.108),(.211,.1),(.211,.084),(.158,.065)))),
'ovalleafpot':(
 T(0,'raw','ceramic',((0,.061),(.021,.093),(.084,.108),(.102,.1),(.102,.087),(.025,.059))),
 P(1,'accent','wood',(0,.102,0),(0,.24,0),.008),
 S(1,'light','cloth',-.048,.167,.017,.047,.021,.026),
 S(2,'detail','cloth',.048,.202,-.017,.049,.021,.027)),
'tritreillage':(
 B(0,'raw','wood',0,0,0,.28,.028,.177),
 P(0,'dark','wood',(-.119,.028,0),(-.119,.212,0),.012),P(0,'dark','wood',(.119,.028,0),(.119,.212,0),.012),
 C(1,'accent','wood',((-.119,.211,0),(0,.107,0),(.119,.211,0)),.009),
 P(2,'light','wood',(-.119,.211,0),(.119,.211,0),.009)),
'triscoredloaf':(
 T(0,'raw','wood',((0,.082),(.022,.116),(.066,.13),(.104,.09),(.114,.032))),
 C(1,'accent','wood',((-.06,.108,-.052),(-.041,.118,0),(-.06,.108,.052)),.005),
 C(2,'light','wood',((.014,.115,-.047),(.031,.123,0),(.014,.115,.047)),.005),
 C(2,'light','wood',((.064,.105,-.039),(.077,.109,0),(.064,.105,.039)),.005)),
'creampearltart':(
 T(0,'raw','wood',((0,.086),(.024,.129),(.058,.132),(.068,.123))),
 R(1,'light','cloth',.07,.124,.101,.01),
 *tuple(S(2,'light','cloth',.041*cos(i*2*pi/3),.09,.041*sin(i*2*pi/3),.023,.022,.023)for i in range(3))),
'cutfruitcup':(
 B(0,'dark','wood',0,0,0,.292,.029,.211,.005),
 rel(1,'accent','ceramic',-.072,.029,0,(T(0,'accent','ceramic',((0,.032),(.014,.044),(.07,.049),(.07,.038),(.018,.024))),)),
 B(2,'light','ceramic',.068,.029,0,.092,.032,.084,.007)),
'bucklecrosscase':(
 B(0,'raw','cloth',0,0,0,.27,.084,.153,.009),
 P(1,'accent','cloth',(-.102,.093,-.059),(.102,.093,.059),.008),
 R(2,'light','metal',.105,.031,.02,.006)),
'diagonalpurse':(
 B(0,'raw','cloth',0,0,0,.26,.098,.172,.015),
 P(1,'accent','cloth',(-.10,.104,-.055),(.1,.104,.055),.012),
 B(2,'light','cloth',.061,.062,.071,.11,.053,.038,.006)),
'foxornament':(
 S(0,'raw','wood',-.012,.063,0,.082,.063,.05),
 S(1,'accent','wood',.06,.121,0,.048,.048,.04),
 P(2,'light','wood',(.038,.152,-.019),(.031,.2,-.024),.012),
 P(2,'light','wood',(.078,.152,.019),(.085,.20,.024),.012)),
'leafbeadpin':(
 B(0,'raw','metal',0,0,0,.219,.025,.139,.005),
 P(1,'accent','metal',(-.075,.034,0),(.075,.034,0),.007),
 S(2,'light','glaze',-.05,.055,0,.018,.017,.018),
 S(2,'detail','glaze',0,.054,0,.02,.019,.02),
 S(2,'light','glaze',.051,.055,.022,.028,.018,.016)),
'jettymodel':(
 B(0,'dark','wood',0,0,0,.285,.027,.178),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.112,z),.012)for x in(-.11,.11)for z in(-.065,.065)),
 B(1,'accent','wood',0,.112,0,.28,.022,.175),
 P(2,'light','wood',(-.124,.142,-.065),(.124,.142,-.065),.01)),
'spindleyarncaddy':(
 B(0,'dark','wood',0,0,0,.282,.029,.177),
 S(1,'accent','cloth',-.067,.073,0,.044,.044,.045),
 F(2,'light','wood',(.077,.029,0),(.077,.146,0),.02,.012,16)),
'slantlinenshelf':(
 B(0,'dark','wood',0,0,0,.278,.027,.178),
 P(0,'raw','wood',(-.121,.027,0),(-.095,.233,0),.012),P(0,'raw','wood',(.121,.027,0),(.095,.233,0),.012),
 P(1,'accent','wood',(-.109,.121,0),(.109,.121,0),.01),
 P(2,'light','wood',(-.095,.23,0),(.095,.23,0),.012)),
'platemilkmeal':(
 B(0,'dark','wood',0,0,0,.294,.033,.216,.006),
 rel(1,'accent','ceramic',-.076,.033,0,(T(0,'accent','ceramic',((0,.041),(.014,.062),(.038,.07),(.038,.058),(.017,.039))),)),
 rel(2,'light','ceramic',.077,.033,0,(T(0,'light','ceramic',((0,.035),(.018,.05),(.083,.042),(.104,.032),(.104,.024),(.02,.026))),))),
'archedkiosk':(
 B(0,'dark','wood',0,0,0,.283,.027,.181),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.181,z),.011)for x in(-.11,.11)for z in(-.065,.065)),
 C(1,'accent','wood',((-.11,.181,-.065),(0,.238,-.065),(.11,.181,-.065)),.011),
 C(2,'light','wood',((-.11,.181,.065),(0,.238,.065),(.11,.181,.065)),.011)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits métiers à filer à volant', 'spindlemodel', ('56333d', 'bcbb8b', '9a7b64', 'c0a063', 'd8b7ba', '7c9a65'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petits coffrets à compartiments pour bijoux', 'jewelcasket', ('714a45', 'd1c491', '8c9c9c', 'cdaf6f', 'ead0cd', '98ad79'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits repose-mains de calligraphe', 'calligraphyrest', ('7c525b', 'd9d4b6', 'c6a599', 'd6bd93', 'f5dbdb', '9dbb8e'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits porte-cruches à crochet courbé', 'jugrackhook', ('492a41', 'b4b394', '9c7967', 'b7a377', 'd9c0bc', '76916f'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à trois anneaux alignés', 'alignedrings', ('5e394d', 'c1c2a6', '889bac', 'cab57d', 'efcad0', '8eac83'), 'fitting'),
 ('metal', 'Maison-atelier de montage de petits bougeoirs à cloche décorative', 'bellcandle', ('685067', 'd5d7ba', 'cd9488', 'd3bc9f', 'f9dde7', '94ba90'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à panse triangulée', 'triadornvase', ('634140', 'c3bf9b', '7c8c7b', 'c1a775', 'debec4', '7f9b6b'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de pots à deux anses divergentes', 'divergejug', ('694756', 'cdcaae', 'ad8287', 'cbb38c', 'ebd2d4', '94b078'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de petites coupelles à double incrustation', 'inlaydish', ('845a5d', 'ded3b0', '94b4bb', 'd8c590', 'fae4dc', 'a1b488'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à boucle de cordon double', 'twinloopcase', ('5f2d51', 'bab7a9', '8073a2', 'ba9e94', 'dfbdc8', '859a74'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des cadres de broderie à anneau incliné', 'embroideryloop', ('68405f', 'cfcbac', 'be8186', 'caaa99', 'f2d0d2', '92a57c'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle diagonale', 'diagloopribbon', ('71586c', 'd8e0ca', '96acc9', 'd7c6ae', 'ffe2e6', '9fbe90'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à trois marques de sceau', 'sealbook', ('533541', 'bebf98', 'a67774', 'b3a579', 'dcc3c2', '7e9d68'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats et ficelle', 'cordletter', ('6b434b', 'd2c299', '819aab', 'cab273', 'f1cecb', '90a478'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur pupitre incliné', 'slantnotestand', ('734d60', 'dad7b5', 'c1b092', 'dabe87', 'fadbe0', 'aabf88'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vases à trois consoles', 'triplepotbrace', ('524f4c', 'bcca99', '6d8e6d', 'b5ad72', 'dccac5', '7d9768'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles ovales étagées', 'ovalleafpot', ('645a59', 'c7d9aa', '8b9ca7', 'c5b783', 'e3d6d8', '8aaa7b'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des treillages décoratifs à triangle', 'tritreillage', ('6c686d', 'd7e8bb', 'c5a799', 'c9cb9f', 'f7eae0', '9fb684'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains ronds à trois entailles', 'triscoredloaf', ('6e3139', 'c8b681', 'b98c72', 'cda256', 'eac3bd', '899d6a'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à trois perles de crème', 'creampearltart', ('7b454d', 'd5cb90', 'b38a85', 'd7b26d', 'f6d1d2', '9daf7a'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à coupe et tranche', 'cutfruitcup', ('82575b', 'e4ddac', 'c08691', 'dfc489', 'fcdbdc', 'a3bb8a'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride croisée sous boucle', 'bucklecrosscase', ('4f2e3c', 'b7b285', '9e736a', 'bc9765', 'd9bfc1', '7e9a64'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à pochette oblique', 'diagonalpurse', ('664248', 'ceba94', '909ba9', 'c3ae7a', 'efd2c8', '96a878'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits animaux à tête de renard', 'foxornament', ('754a5c', 'd7d0ab', 'cc9d88', 'd4ba88', 'f8dfdd', '9bb58c'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à trois perles et feuille', 'leafbeadpin', ('643e44', 'bfc28e', '968071', 'bba768', 'e1c5bd', '899866'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes de ponton en bois', 'jettymodel', ('723c51', 'cac39d', 'a88192', 'd0b074', 'f5ccd3', '8ea87f'), 'assembly'),
 ('home', 'Maison-atelier de montage des boîtes à laine et fuseau sur socle', 'spindleyarncaddy', ('6a626e', 'd5ecc1', '9aa8b8', 'cac8a4', 'f4e8ed', '9ebc8a'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges en échelle à côté évasé', 'slantlinenshelf', ('5c3c3f', 'c0b792', '977b7c', 'b8a674', 'dfc0be', '819e6c'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec assiette et pot à lait', 'platemilkmeal', ('67434f', 'c8c89b', '8ba2ae', 'c9ae72', 'ead2d0', '8da876'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de kiosque à deux arches', 'archedkiosk', ('7d5559', 'dcd4a4', 'c59c8d', 'dac387', 'fadfd9', 'a5b287'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v48:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
