"""Catalogue 42: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'footrest':(
 B(0,'dark','wood',0,0,0,.27,.028,.19),
 *tuple(P(0,'raw','wood',(x,.028,z),(x*.95,.122,z*.9),.012)for x in(-.1,.1)for z in(-.067,.067)),
 B(1,'accent','wood',0,.122,0,.27,.026,.186,.004),
 P(2,'light','wood',(-.099,.074,-.07),(.099,.074,-.07),.01)),
'spooncaddy':(
 B(0,'raw','wood',0,0,0,.28,.033,.18),
 B(0,'dark','wood',0,.033,-.079,.28,.065,.022),
 B(1,'accent','wood',-.128,.033,0,.024,.065,.154),
 P(2,'light','wood',(-.09,.043,-.055),(.1,.043,.055),.009),
 P(2,'light','wood',(.09,.058,-.055),(-.1,.058,.055),.009)),
'highbench':(
 B(0,'raw','wood',0,0,0,.285,.032,.17),
 P(0,'dark','wood',(-.108,.031,0),(-.108,.154,0),.018),
 P(0,'dark','wood',(.108,.031,0),(.108,.154,0),.018),
 P(1,'accent','wood',(-.108,.107,0),(.108,.107,0),.013),
 B(2,'light','wood',0,.155,0,.29,.029,.168,.006)),
'hookrack':(
 B(0,'raw','metal',0,0,0,.275,.023,.118,.004),
 P(0,'dark','metal',(-.09,.023,0),(-.09,.181,0),.011),
 P(1,'accent','metal',(-.09,.18,0),(.09,.18,0),.011),
 C(2,'light','metal',((.044,.18,0),(.044,.144,.012),(.044,.122,.035),(.044,.141,.054)),.006),
 C(2,'light','metal',((-.055,.18,0),(-.055,.141,.01),(-.055,.122,.033),(-.055,.14,.051)),.006)),
'curvedfeetdish':(
 B(0,'raw','metal',0,0,0,.218,.019,.142,.004),
 C(1,'accent','metal',((-.088,.018,0),(-.06,.055,0),(-.03,.099,0)),.013),
 C(1,'accent','metal',((.088,.018,0),(.06,.055,0),(.03,.099,0)),.013),
 T(2,'light','metal',((.097,.05),(.116,.097),(.139,.134),(.146,.13),(.145,.116),(.12,.066)))),
'squarecandle':(
 B(0,'raw','metal',0,0,0,.20,.026,.20,.006),
 T(1,'accent','metal',((.025,.053),(.049,.073),(.065,.039),(.12,.03),(.134,.041))),
 F(2,'light','cloth',(0,.134,0),(0,.224,0),.023,.022,18)),
'ribvase':(
 T(0,'raw','ceramic',((0,.07),(.022,.095),(.08,.121),(.135,.108),(.18,.062),(.194,.068),(.194,.054),(.176,.046),(.025,.062))),
 *tuple(C(1,'accent','glaze',((.095*cos(i*pi/4),.045,.095*sin(i*pi/4)),(.121*cos(i*pi/4),.081,.121*sin(i*pi/4)),(.108*cos(i*pi/4),.133,.108*sin(i*pi/4))),.005)for i in range(8)),
 R(2,'light','glaze',.19,.069,.056,.005)),
'diagonaljug':(
 T(0,'raw','ceramic',((0,.063),(.023,.10),(.096,.117),(.148,.084),(.163,.051),(.163,.04),(.146,.035),(.025,.062))),
 C(1,'accent','ceramic',((-.08,.122,-.02),(-.146,.146,.013),(-.15,.079,.04),(-.105,.056,.028)),.009),
 R(2,'light','glaze',.148,.084,.074,.006)),
'centerlineplate':(
 T(0,'raw','ceramic',((0,.102),(.018,.138),(.045,.15),(.049,.15),(.049,.137),(.04,.121),(.018,.091))),
 R(1,'accent','glaze',.044,.151,.142,.004),
 R(2,'light','glaze',.022,.088,.08,.005)),
'roundflap':(
 B(0,'raw','cloth',0,0,0,.252,.081,.171,.016),
 S(1,'accent','cloth',0,.086,.036,.098,.018,.062),
 F(2,'light','metal',(0,.104,.051),(0,.113,.051),.015,.014,16)),
'doublecombloom':(
 B(0,'raw','wood',0,0,0,.29,.028,.178),
 P(0,'dark','wood',(-.11,.028,-.066),(-.11,.124,-.066),.012),
 P(0,'dark','wood',(.11,.028,-.066),(.11,.124,-.066),.012),
 B(1,'accent','wood',0,.124,-.065,.233,.026,.034),
 *tuple(P(2,'light','wood',(x,.126,-.06),(x,.126,.055),.004)for x in(-.09,-.06,-.03,0,.03,.06,.09))),
'triribbon':(
 B(0,'raw','cloth',0,0,0,.283,.026,.12,.005),
 C(1,'accent','cloth',((-.115,.026,0),(-.061,.082,-.043),(-.01,.026,0),(-.061,.033,.042),(-.115,.026,0)),.008),
 C(2,'light','cloth',((.015,.027,0),(.072,.081,.043),(.12,.028,0)),.007)),
'boundbook':(
 B(0,'raw','cloth',0,0,0,.262,.048,.181,.004),
 B(1,'dark','wood',0,.048,0,.273,.012,.188,.003),
 B(2,'accent','cloth',.069,.061,0,.024,.007,.19,.002)),
'sidefoldletter':(
 B(0,'raw','cloth',0,0,0,.268,.024,.186,.004),
 B(1,'accent','cloth',-.092,.024,0,.073,.012,.182,.003),
 F(2,'light','glaze',(-.041,.033,.027),(-.041,.045,.027),.018,.017,16)),
'dualcardstand':(
 B(0,'dark','wood',0,0,0,.282,.027,.176),
 P(0,'raw','wood',(-.112,.027,-.06),(-.112,.14,0),.013),
 P(0,'raw','wood',(.112,.027,-.06),(.112,.14,0),.013),
 B(1,'accent','wood',-.06,.14,0,.11,.015,.136,.003),
 B(2,'light','cloth',.064,.14,0,.116,.017,.127,.003)),
'potlegs':(
 T(0,'raw','wood',((0,.072),(.018,.09),(.035,.06))),
 *tuple(P(1,'accent','wood',(.08*cos(i*2*pi/3),.028,.08*sin(i*2*pi/3)),(.06*cos(i*2*pi/3),.146,.06*sin(i*2*pi/3)),.013)for i in range(3)),
 T(2,'light','ceramic',((.145,.066),(.165,.102),(.203,.11),(.212,.104),(.212,.09),(.164,.065)))),
'stepleafpot':(
 T(0,'raw','ceramic',((0,.057),(.02,.087),(.085,.109),(.103,.10),(.103,.086),(.023,.054))),
 P(1,'accent','wood',(0,.102,0),(0,.24,0),.009),
 S(1,'light','cloth',-.053,.15,0,.049,.02,.031),
 S(2,'detail','cloth',.051,.193,.022,.046,.023,.035)),
'slooptrellis':(
 B(0,'raw','wood',0,0,0,.285,.028,.177),
 P(0,'dark','wood',(-.12,.028,0),(-.12,.232,0),.012),
 P(1,'accent','wood',(.12,.028,0),(.12,.232,0),.012),
 P(2,'light','wood',(-.12,.206,0),(.12,.054,0),.01)),
'tripleloaf':(
 B(0,'dark','wood',0,0,0,.28,.027,.18,.005),
 S(1,'accent','wood',-.079,.058,0,.045,.031,.064),
 S(2,'light','wood',0,.064,0,.039,.037,.067),
 S(2,'detail','wood',.079,.057,0,.039,.03,.06)),
'creamringtart':(
 T(0,'raw','wood',((0,.082),(.025,.126),(.056,.129),(.064,.12))),
 R(1,'light','cloth',.064,.12,.093,.017),
 S(2,'accent','ceramic',0,.089,0,.039,.025,.039)),
'threepiecesmeal':(
 T(0,'dark','ceramic',((0,.092),(.019,.14),(.033,.15),(.034,.134),(.02,.087))),
 B(1,'accent','wood',-.05,.035,-.029,.064,.03,.058,.008),
 B(2,'light','wood',.044,.035,-.031,.076,.031,.052,.007),
 B(2,'detail','wood',0,.035,.057,.091,.028,.044,.006)),
'doublebandcase':(
 B(0,'raw','cloth',0,0,0,.284,.083,.15,.01),
 B(1,'accent','cloth',-.074,.083,0,.028,.012,.151,.003),
 B(2,'light','cloth',.074,.083,0,.028,.012,.151,.003)),
'stiffpurse':(
 B(0,'dark','wood',0,0,0,.257,.027,.177,.006),
 B(1,'raw','cloth',0,.027,0,.245,.097,.167,.015),
 C(2,'light','cloth',((-.10,.124,0),(-.071,.184,0),(.071,.184,0),(.10,.124,0)),.009)),
'squirrel':(
 S(0,'raw','wood',0,.069,0,.066,.069,.054),
 S(1,'accent','wood',.025,.154,0,.048,.046,.042),
 C(2,'light','wood',((-.06,.045,0),(-.11,.084,0),(-.142,.148,0),(-.105,.212,0)),.022)),
'fivepetalpin':(
 B(0,'raw','metal',0,0,0,.205,.026,.154,.006),
 R(1,'accent','metal',.026,.061,.041,.009),
 *tuple(S(2,'light','glaze',.058*cos(i*2*pi/5),.047,.058*sin(i*2*pi/5),.019,.018,.019)for i in range(5))),
'swingmodel':(
 B(0,'dark','wood',0,0,0,.285,.03,.188),
 P(0,'raw','wood',(-.11,.03,0),(-.11,.22,0),.013),
 P(0,'raw','wood',(.11,.03,0),(.11,.22,0),.013),
 P(1,'accent','wood',(-.11,.22,0),(.11,.22,0),.015),
 P(2,'light','wood',(-.05,.22,0),(-.045,.125,.01),.006),
 P(2,'light','wood',(.05,.22,0),(.045,.125,.01),.006),
 B(2,'accent','wood',0,.113,.01,.111,.013,.064,.003)),
'buttontray':(
 B(0,'dark','wood',0,0,0,.283,.028,.18,.005),
 B(1,'accent','wood',0,.028,0,.018,.041,.16),
 *tuple(F(2,'light','glaze',(x,.028,z),(x,.035,z),.018,.017,16)for x,z in((-.073,-.04),(-.06,.041),(.071,.015),(.113,-.03)))),
'towelring':(
 B(0,'dark','wood',0,0,0,.21,.03,.18),
 P(1,'accent','wood',(0,.03,0),(0,.211,0),.014),
 C(2,'light','metal',tuple((.063*cos(i*pi/7),.15+.063*sin(i*pi/7),.012)for i in range(15)),.007)),
'smallfruitmeal':(
 B(0,'dark','wood',0,0,0,.298,.029,.218,.006),
 S(1,'accent','wood',-.07,.06,0,.058,.031,.051),
 S(2,'light','ceramic',.06,.058,-.041,.030,.029,.031),
 S(2,'detail','ceramic',.098,.051,.035,.025,.022,.025)),
'minischelf':(
 B(0,'dark','wood',0,0,0,.29,.03,.174),
 P(0,'raw','wood',(-.125,.03,0),(-.125,.24,0),.012),
 P(0,'raw','wood',(.125,.03,0),(.125,.24,0),.012),
 B(1,'accent','wood',0,.115,0,.282,.024,.169),
 B(2,'light','wood',0,.228,0,.285,.024,.172,.003)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits repose-pieds à quatre montants', 'footrest', ('54333f', 'bcbd88', '9c7863', 'bd9f64', 'd7b8bd', '7d9d63'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à cuillères croisées', 'spooncaddy', ('724d43', 'd4c291', '8a9c9e', 'cdb16c', 'eccdcc', '95ac7a'), 'sorting'),
 ('wood', 'Maison-atelier de montage de petits bancs à traverse haute', 'highbench', ('79515c', 'd8d5b9', 'c7a897', 'd9bb93', 'f3dbdd', '9dbd8b'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits supports à deux crochets', 'hookrack', ('492c3e', 'b6b093', '997868', 'b6a47a', 'dac3ba', '798f6f'), 'anvil'),
 ('metal', 'Maison-atelier de montage de coupelles à double pied incurvé', 'curvedfeetdish', ('61374d', 'bfc2a8', '889da9', 'ccb27c', 'ecc9d1', '8dad86'), 'fitting'),
 ('metal', 'Maison-atelier de montage de bougeoirs à plateau carré', 'squarecandle', ('67516a', 'd6dab8', 'd09288', 'd1bca1', 'fadfe4', '96b78f'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à panse côtelée', 'ribvase', ('653e3f', 'c0be9c', '7b8d7e', 'c2aa73', 'e1bcc4', '7d9b6d'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petits pots à anse diagonale', 'diagonaljug', ('674758', 'cdccab', 'af7f86', 'c8b28d', 'ead3d7', '95b376'), 'drying'),
 ('ceramic', 'Maison-atelier de peinture de petites coupelles à liséré central', 'centerlineplate', ('855d5b', 'e1d1b0', '92b4bd', 'd8c78d', 'ffe1db', '9eb389'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à rabat arrondi', 'roundflap', ('5c2c52', 'b9b8ac', '8176a0', 'bd9c94', 'ddbdca', '859c71'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des petits métiers à deux peignes', 'doublecombloom', ('68425c', 'd1c8ab', 'bb8087', 'c9ab9c', 'f3d3d0', '95a37c'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à nœud triangulaire', 'triribbon', ('74566c', 'd6e0cc', '96aec6', 'd9c3ad', 'fce1e7', '9ebf93'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à élastique décoratif', 'boundbook', ('523644', 'bfc296', 'a97574', 'b1a57b', 'dcc5bf', '809a67'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabat latéral', 'sidefoldletter', ('6d404a', 'cfc19a', '809bae', 'cbb571', 'f4cccb', '8ea47a'), 'sorting'),
 ('paper', 'Maison-atelier de montage des modèles de présentoir double carte', 'dualcardstand', ('714d62', 'dad9b2', 'c3ad91', 'd7bd88', 'fbdce3', 'abc286'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de jardinière à pieds évasés', 'potlegs', ('53524a', 'bfc899', '6b8e6f', 'b5af6f', 'dec7c4', '7a9669'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles en étages', 'stepleafpot', ('61595a', 'c6daad', '8c9fa5', 'c8b583', 'e1d6da', '8aac78'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages à diagonale', 'slooptrellis', ('6c6a6a', 'd9e5ba', 'c2a69a', 'c8cca2', 'f8edde', 'a2b484'), 'sorting'),
 ('food', 'Maison-atelier de préparation des pains en trois tronçons', 'tripleloaf', ('712f39', 'c6b683', 'b98e6f', 'cf9f55', 'e7c2be', '889e6d'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartelettes à couronne de crème', 'creamringtart', ('7a4650', 'd6ce8e', 'b68885', 'd5b26f', 'f6d3cf', '9fac79'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à trois morceaux cuits', 'threepiecesmeal', ('84545a', 'e1dcad', 'bf8794', 'e0c787', 'ffd9dc', 'a1bb8c'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petits étuis à sangle double', 'doublebandcase', ('4d2e3e', 'b7b482', 'a07069', 'b99666', 'd8c0c4', '7f9d62'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à semelle rigide', 'stiffpurse', ('674546', 'd1b894', '8e9bab', 'c3b077', 'f1cfc7', '93a779'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits écureuils à queue dressée', 'squirrel', ('72495d', 'd6d1ae', 'cda086', 'd7b888', 'f6dfdf', '9bb789'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à rosette en cinq lobes', 'fivepetalpin', ('644041', 'c1bf8d', '937f72', 'baa86b', 'e2c8bb', '8c9666'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petits modèles de portiques à balancier', 'swingmodel', ('753a51', 'c8c39f', 'a8838f', 'd2ad73', 'f2cbd4', '8da982'), 'assembly'),
 ('home', 'Maison-atelier de montage des petites boîtes à boutons sur plateau', 'buttontray', ('696371', 'd6efbf', '9da6b8', 'c8c8a6', 'f4eaea', 'a0b989'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits supports de serviettes à anneau', 'towelring', ('5e393e', 'bdb693', '967c7f', 'b9a972', 'e2bebe', '7f9e6e'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec pain et petits fruits', 'smallfruitmeal', ('654351', 'c8ca98', '8d9fad', 'c6ad73', 'e9d3d3', '8eab74'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes d’étagère à deux niveaux', 'minischelf', ('7e5857', 'dfd2a4', 'c39c8f', 'dac584', 'ffdcd8', 'a2b188'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v42:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
