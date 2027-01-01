"""Catalogue 49: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'twinreelstand':(
 B(0,'dark','wood',0,0,0,.282,.028,.176),
 P(0,'raw','wood',(-.118,.028,0),(-.118,.218,0),.012),P(0,'raw','wood',(.118,.028,0),(.118,.218,0),.012),
 P(1,'accent','wood',(-.118,.214,0),(.118,.214,0),.012),
 F(2,'light','cloth',(-.081,.178,0),(-.024,.178,0),.032,.032,16),
 F(2,'detail','cloth',(.024,.178,0),(.081,.178,0),.028,.028,16)),
'tokenbox':(
 B(0,'dark','wood',0,0,0,.279,.032,.18),
 B(0,'raw','wood',0,.032,-.078,.279,.081,.024),
 *tuple(P(1,'accent','wood',(x,.034,-.064),(x,.034,.064),.006)for x in(-.067,0,.067)),
 *tuple(F(2,'light','glaze',(x,.042,0),(x,.053,0),.017,.017,16)for x in(-.099,-.033,.033,.099))),
'draweaselmini':(
 B(0,'dark','wood',0,0,0,.277,.027,.175),
 P(0,'raw','wood',(-.11,.027,.061),(-.067,.222,-.025),.012),
 P(1,'accent','wood',(.11,.027,.061),(.067,.222,-.025),.012),
 B(2,'light','cloth',0,.156,-.02,.216,.018,.118,.004)),
'bentladlepost':(
 B(0,'dark','metal',0,0,0,.248,.024,.138,.005),
 C(1,'accent','metal',((-.059,.024,0),(-.059,.164,0),(.012,.205,0),(.065,.205,0)),.011),
 C(2,'light','metal',((.065,.205,0),(.089,.173,.018),(.064,.153,.036)),.007)),
'angledringtrivet':(
 B(0,'dark','metal',0,0,0,.27,.021,.181,.004),
 P(1,'accent','metal',(-.109,.035,-.061),(.071,.035,.064),.009),
 P(1,'accent','metal',(.109,.035,-.061),(-.071,.035,.064),.009),
 R(2,'light','metal',.039,.102,.087,.009)),
'doublestandcandle':(
 T(0,'raw','metal',((0,.062),(.021,.09),(.038,.062),(.068,.045),(.086,.042))),
 R(1,'accent','metal',.086,.072,.054,.014),
 F(2,'light','cloth',(0,.10,0),(0,.223,0),.023,.022,18)),
'swellingvase':(
 T(0,'raw','ceramic',((0,.063),(.02,.097),(.071,.126),(.112,.129),(.148,.065),(.177,.055),(.195,.072),(.195,.058),(.176,.042),(.024,.06))),
 R(1,'accent','glaze',.111,.131,.121,.006),
 R(2,'light','glaze',.19,.073,.064,.005)),
'shortspoutjug':(
 T(0,'raw','ceramic',((0,.064),(.021,.098),(.084,.114),(.141,.08),(.16,.05),(.16,.038),(.142,.032),(.025,.058))),
 C(1,'accent','ceramic',((-.087,.123,0),(-.125,.132,0),(-.128,.076,0),(-.105,.056,0)),.009),
 P(2,'light','ceramic',(.081,.127,0),(.14,.164,0),.015)),
'alternateplate':(
 T(0,'raw','ceramic',((0,.096),(.019,.14),(.045,.15),(.052,.15),(.052,.136),(.041,.122),(.018,.087))),
 *tuple(S(1,'accent','glaze',.121*cos(i*pi/2),.052,.121*sin(i*pi/2),.009,.006,.009)for i in range(4)),
 *tuple(S(2,'light','glaze',.121*cos((i+.5)*pi/2),.052,.121*sin((i+.5)*pi/2),.008,.005,.008)for i in range(4))),
'threadloopbag':(
 B(0,'raw','cloth',0,0,0,.265,.085,.173,.015),
 C(1,'accent','cloth',((-.1,.09,.04),(-.075,.14,.05),(-.038,.091,.04)),.007),
 C(2,'light','cloth',((.038,.09,-.04),(.075,.14,-.05),(.1,.091,-.04)),.007)),
'doubleframereel':(
 B(0,'dark','wood',0,0,0,.28,.026,.172),
 P(0,'raw','wood',(-.112,.026,-.058),(-.112,.20,-.058),.012),P(0,'raw','wood',(.112,.026,-.058),(.112,.20,-.058),.012),
 P(1,'accent','wood',(-.112,.20,-.058),(.112,.20,-.058),.012),
 F(2,'light','cloth',(-.063,.151,-.058),(.062,.151,-.058),.025,.025,16)),
'longloopribbon':(
 B(0,'raw','cloth',0,0,0,.279,.024,.141,.005),
 C(1,'accent','cloth',((-.119,.026,0),(-.131,.065,.025),(-.076,.103,.025),(-.039,.049,0)),.007),
 C(2,'light','cloth',((-.039,.049,0),(.034,.083,-.03),(.12,.07,-.03),(.133,.026,0)),.007)),
'slantbook':(
 B(0,'raw','cloth',0,0,0,.257,.046,.179,.004),
 B(1,'dark','wood',0,.046,0,.269,.012,.188,.003),
 P(2,'light','cloth',(-.1,.063,-.052),(.103,.063,.052),.005)),
'crossfoldcard':(
 B(0,'raw','cloth',0,0,0,.267,.023,.176),
 P(1,'accent','cloth',(-.101,.031,-.055),(.101,.031,.055),.007),
 P(2,'light','cloth',(.101,.047,-.055),(-.101,.047,.055),.007)),
'diamondnotestand':(
 B(0,'dark','wood',0,0,0,.264,.028,.178),
 C(1,'accent','wood',((-.108,.028,0),(0,.152,0),(.108,.028,0)),.014),
 B(2,'light','cloth',0,.151,0,.231,.016,.129,.004)),
'archplantstand':(
 B(0,'dark','wood',0,0,0,.266,.027,.18),
 C(1,'accent','wood',((-.113,.027,0),(-.061,.12,0),(0,.145,0)),.012),
 C(1,'accent','wood',((.113,.027,0),(.061,.12,0),(0,.145,0)),.012),
 T(2,'light','ceramic',((.145,.068),(.163,.1),(.2,.107),(.213,.1),(.213,.084),(.163,.063)))),
'tallslantpot':(
 T(0,'raw','ceramic',((0,.061),(.021,.092),(.084,.107),(.102,.1),(.102,.087),(.025,.059))),
 P(1,'accent','wood',(0,.102,0),(-.042,.239,0),.008),
 S(1,'light','cloth',-.054,.202,.013,.028,.051,.021),
 S(2,'detail','cloth',.028,.18,-.021,.027,.048,.021)),
'trapeziumtrellis':(
 B(0,'raw','wood',0,0,0,.28,.028,.177),
 P(0,'dark','wood',(-.119,.028,0),(-.08,.225,0),.012),
 P(1,'accent','wood',(.119,.028,0),(.08,.225,0),.012),
 P(2,'light','wood',(-.08,.225,0),(.08,.225,0),.009)),
'flatbraidbread':(
 B(0,'dark','wood',0,0,0,.279,.027,.181,.005),
 C(1,'accent','wood',tuple((-.111+i*.022,.055,.025*cos(i*pi/2))for i in range(11)),.021),
 C(2,'light','wood',tuple((-.111+i*.022,.07,-.025*cos(i*pi/2))for i in range(11)),.018)),
'doublecreampie':(
 T(0,'raw','wood',((0,.086),(.023,.128),(.06,.131),(.069,.122))),
 R(1,'light','cloth',.07,.124,.103,.008),
 R(2,'light','cloth',.079,.077,.059,.009)),
'fruitcheeseplate':(
 B(0,'dark','wood',0,0,0,.286,.03,.21,.005),
 S(1,'accent','ceramic',-.069,.06,0,.032,.03,.031),
 B(2,'light','ceramic',.064,.03,-.04,.092,.028,.051,.006),
 B(2,'detail','ceramic',.068,.03,.042,.09,.023,.05,.006)),
'strapclaspbox':(
 B(0,'raw','cloth',0,0,0,.274,.087,.151,.009),
 B(1,'accent','cloth',0,.087,0,.036,.014,.15,.003),
 F(2,'light','metal',(0,.101,.047),(0,.111,.047),.017,.016,16)),
'twobandpouch':(
 B(0,'raw','cloth',0,0,0,.252,.10,.176,.015),
 B(1,'accent','cloth',-.056,.10,0,.024,.021,.164,.004),
 B(2,'light','cloth',.056,.10,0,.024,.021,.164,.004)),
'roundtailcat':(
 S(0,'raw','wood',0,.063,0,.067,.063,.05),
 S(1,'accent','wood',.041,.133,0,.049,.043,.04),
 C(2,'light','wood',((-.06,.04,0),(-.12,.071,0),(-.124,.113,.015),(-.08,.143,.024)),.015)),
'fanleafpin':(
 B(0,'raw','metal',0,0,0,.212,.025,.137,.005),
 P(1,'accent','metal',(0,.036,-.052),(0,.036,.056),.007),
 S(2,'light','glaze',-.041,.051,0,.042,.016,.02),
 S(2,'detail','glaze',.041,.051,0,.041,.016,.02)),
'ladderamodel':(
 B(0,'dark','wood',0,0,0,.283,.027,.181),
 P(0,'raw','wood',(-.11,.027,-.058),(-.03,.236,0),.012),
 P(0,'raw','wood',(.11,.027,-.058),(.03,.236,0),.012),
 P(1,'accent','wood',(-.088,.083,-.042),(.088,.083,-.042),.011),
 P(2,'light','wood',(-.057,.162,-.021),(.057,.162,-.021),.011)),
'yarnspoolbox':(
 B(0,'dark','wood',0,0,0,.283,.03,.176),
 B(1,'accent','wood',0,.03,0,.022,.065,.159),
 S(2,'light','cloth',-.068,.072,0,.042,.042,.045),
 F(2,'detail','cloth',(.069,.03,0),(.069,.111,0),.028,.026,16)),
'crosslinenstand':(
 B(0,'dark','wood',0,0,0,.278,.027,.178),
 P(0,'raw','wood',(-.117,.027,0),(.106,.22,0),.012),
 P(1,'accent','wood',(.117,.027,.023),(-.106,.22,.023),.012),
 P(2,'light','wood',(-.106,.22,0),(.106,.22,0),.012)),
'fruitpotmeal':(
 B(0,'dark','wood',0,0,0,.295,.033,.216,.006),
 S(1,'accent','ceramic',-.071,.062,-.037,.031,.029,.03),
 S(1,'detail','ceramic',-.066,.058,.044,.026,.025,.026),
 rel(2,'light','ceramic',.077,.033,0,(T(0,'light','ceramic',((0,.035),(.018,.05),(.083,.042),(.104,.032),(.104,.024),(.02,.026))),))),
'pergolamodel':(
 B(0,'dark','wood',0,0,0,.283,.027,.181),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.192,z),.011)for x in(-.11,.11)for z in(-.065,.065)),
 P(1,'accent','wood',(-.112,.192,-.068),(.112,.192,-.068),.012),
 P(1,'accent','wood',(-.112,.192,.068),(.112,.192,.068),.012),
 *tuple(P(2,'light','wood',(x,.21,-.073),(x,.21,.073),.008)for x in(-.08,0,.08))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits cadres de tissage à deux bobines', 'twinreelstand', ('54333f', 'bcbd88', '9c7863', 'bd9f64', 'd7b8bd', '7d9d63'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à pièces de jeu à rainures', 'tokenbox', ('724d43', 'd4c291', '8a9c9e', 'cdb16c', 'eccdcc', '95ac7a'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits chevalets de dessin à deux pieds', 'draweaselmini', ('79515c', 'd8d5b9', 'c7a897', 'd9bb93', 'f3dbdd', '9dbd8b'), 'lathe'),
 ('metal', 'Maison-atelier de montage de supports de louche à tige coudée', 'bentladlepost', ('492c3e', 'b6b093', '997868', 'b6a47a', 'dac3ba', '798f6f'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à anneau et branches obliques', 'angledringtrivet', ('61374d', 'bfc2a8', '889da9', 'ccb27c', 'ecc9d1', '8dad86'), 'fitting'),
 ('metal', 'Maison-atelier de montage de bougeoirs à double socle perforé', 'doublestandcandle', ('67516a', 'd6dab8', 'd09288', 'd1bca1', 'f9dfe4', '96b78f'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à panse et col évasé', 'swellingvase', ('653e3f', 'c0be9c', '7b8d7e', 'c2aa73', 'e1bcc4', '7d9b6d'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de pots à anse courte et bec fin', 'shortspoutjug', ('674758', 'cdccab', 'af7f86', 'c8b28d', 'ead3d7', '95b376'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de petites coupelles à motifs alternés', 'alternateplate', ('855d5b', 'e1d1b0', '92b4bd', 'd8c78d', 'fce1db', '9eb389'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à double boucle de fil', 'threadloopbag', ('5c2c52', 'b9b8ac', '8176a0', 'bd9c94', 'ddbdca', '859c71'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des dévidoirs à cadre de bois double', 'doubleframereel', ('68425c', 'd1c8ab', 'bb8087', 'c9ab9c', 'f3d3d0', '95a37c'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle latérale allongée', 'longloopribbon', ('74566c', 'd6e0cc', '96aec6', 'd9c3ad', 'fce1e7', '9ebf93'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à page mise en biais', 'slantbook', ('523644', 'bfc296', 'a97574', 'b1a57b', 'dcc5bf', '809a67'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats en croix', 'crossfoldcard', ('6d404a', 'cfc19a', '809bae', 'cbb571', 'f4cccb', '8ea47a'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur piétement losange', 'diamondnotestand', ('714d62', 'dad9b2', 'c3ad91', 'd7bd88', 'f9dce3', 'abc286'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vases à deux arcades', 'archplantstand', ('53524a', 'bfc899', '6b8e6f', 'b5af6f', 'dec7c4', '7a9669'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles longues inclinées', 'tallslantpot', ('61595a', 'c6daad', '8c9fa5', 'c8b583', 'e1d6da', '8aac78'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des treillages décoratifs à forme trapèze', 'trapeziumtrellis', ('6c6a6a', 'd9e5ba', 'c2a69a', 'c8cca2', 'f8edde', 'a2b484'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains tressés à deux cordons plats', 'flatbraidbread', ('712f39', 'c6b683', 'b98e6f', 'cf9f55', 'e7c2be', '889e6d'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à crème en double couronne', 'doublecreampie', ('7a4650', 'd6ce8e', 'b68885', 'd5b26f', 'f6d3cf', '9fac79'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à fruit et fromage en deux tranches', 'fruitcheeseplate', ('84545a', 'e1dcad', 'bf8794', 'e0c787', 'ffd9dc', 'a1bb8c'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride plate sous fermoir', 'strapclaspbox', ('4d2e3e', 'b7b482', 'a07069', 'b99666', 'd8c0c4', '7f9d62'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à rabat en double bande', 'twobandpouch', ('674546', 'd1b894', '8e9bab', 'c3b077', 'f1cfc7', '93a779'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits chats à museau et queue ronde', 'roundtailcat', ('72495d', 'd6d1ae', 'cda086', 'd7b888', 'f6dfdf', '9bb789'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à deux feuilles en éventail', 'fanleafpin', ('644041', 'c1bf8d', '937f72', 'baa86b', 'e2c8bb', '8c9666'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes d’échelle en A', 'ladderamodel', ('753a51', 'c8c39f', 'a8838f', 'd2ad73', 'f2cbd4', '8da982'), 'assembly'),
 ('home', 'Maison-atelier de montage des boîtes à laine et fil en compartiment', 'yarnspoolbox', ('696371', 'd6efbf', '9da6b8', 'c8c8a6', 'f4eaea', 'a0b989'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges en X', 'crosslinenstand', ('5e393e', 'bdb693', '967c7f', 'b9a972', 'e2bebe', '7f9e6e'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec deux fruits et petit pot', 'fruitpotmeal', ('654351', 'c8ca98', '8d9fad', 'c6ad73', 'e9d3d3', '8eab74'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de pergola à trois poutres', 'pergolamodel', ('7e5857', 'dfd2a4', 'c39c8f', 'dac584', 'fcdcd8', 'a2b188'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v49:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
