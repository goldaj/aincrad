"""Catalogue 46: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'bindingpressmodel':(
 B(0,'dark','wood',0,0,0,.29,.031,.18),
 P(0,'raw','wood',(-.12,.031,0),(-.12,.22,0),.014),P(0,'raw','wood',(.12,.031,0),(.12,.22,0),.014),
 B(1,'accent','wood',0,.094,0,.27,.025,.165),
 B(2,'light','wood',0,.198,0,.272,.026,.162),
 *tuple(F(2,'dark','metal',(x,.224,0),(x,.249,0),.012,.011,14)for x in(-.089,.089))),
'seedcaddy':(
 B(0,'dark','wood',0,0,0,.278,.032,.18),
 B(0,'raw','wood',0,.032,-.078,.278,.105,.023),
 B(1,'accent','wood',-.066,.032,0,.127,.07,.155,.004),
 B(2,'light','wood',.066,.032,0,.127,.092,.155,.004)),
'miniaturevise':(
 B(0,'raw','wood',0,0,0,.28,.028,.179),
 B(0,'dark','wood',-.09,.028,0,.075,.106,.157),
 B(1,'accent','wood',.08,.028,0,.062,.1,.153),
 P(2,'light','metal',(-.086,.072,0),(.139,.072,0),.01)),
'ladlebracket':(
 B(0,'dark','metal',0,0,0,.256,.025,.18,.005),
 P(0,'raw','metal',(0,.025,0),(0,.22,0),.013),
 C(1,'accent','metal',((0,.176,0),(-.071,.2,0),(-.104,.154,0)),.009),
 C(2,'light','metal',((0,.139,0),(.076,.159,0),(.11,.111,0)),.009)),
'diamondtrivet':(
 B(0,'dark','metal',0,0,0,.267,.021,.185,.004),
 C(1,'accent','metal',((-.119,.035,0),(0,.035,-.08),(.119,.035,0)),.009),
 C(2,'light','metal',((.119,.035,0),(0,.035,.08),(-.119,.035,0)),.009)),
'threelegcandle':(
 T(0,'raw','metal',((0,.05),(.022,.069),(.039,.042),(.137,.027),(.147,.044))),
 *tuple(P(1,'accent','metal',(.08*cos(i*2*pi/3),.007,.08*sin(i*2*pi/3)),(.037*cos(i*2*pi/3),.05,.037*sin(i*2*pi/3)),.008)for i in range(3)),
 F(2,'light','cloth',(0,.147,0),(0,.228,0),.022,.021,18)),
'steppedvase':(
 T(0,'raw','ceramic',((0,.063),(.02,.092),(.042,.073),(.055,.108),(.098,.118),(.148,.079),(.19,.064),(.192,.049),(.17,.04),(.026,.06))),
 R(1,'accent','glaze',.055,.109,.098,.006),
 R(2,'light','glaze',.188,.064,.053,.005)),
'offsetjug':(
 T(0,'raw','ceramic',((0,.061),(.021,.099),(.084,.114),(.142,.08),(.16,.052),(.16,.04),(.144,.034),(.025,.058))),
 C(1,'accent','ceramic',((-.079,.138,.016),(-.136,.174,.02),(-.153,.11,.041),(-.106,.054,.04)),.01),
 R(2,'light','glaze',.14,.083,.073,.006)),
'duopearldish':(
 T(0,'raw','ceramic',((0,.097),(.019,.14),(.046,.15),(.052,.15),(.052,.136),(.041,.122),(.018,.087))),
 R(1,'accent','glaze',.05,.151,.142,.004),
 S(2,'light','glaze',-.057,.033,0,.018,.012,.018),
 S(2,'detail','glaze',.057,.033,0,.018,.012,.018)),
'thinstrapbag':(
 B(0,'raw','cloth',0,0,0,.27,.085,.168,.013),
 P(1,'accent','cloth',(-.08,.093,-.064),(-.08,.093,.064),.006),
 P(2,'light','cloth',(.08,.093,-.064),(.08,.093,.064),.006)),
'embroideryholder':(
 B(0,'dark','wood',0,0,0,.26,.026,.179),
 P(0,'raw','wood',(-.11,.026,0),(.067,.115,0),.013),
 P(1,'accent','wood',(.11,.026,0),(-.067,.115,0),.013),
 R(2,'light','wood',.12,.11,.095,.013)),
'figure8ribbon':(
 B(0,'raw','cloth',0,0,0,.28,.024,.145,.004),
 C(1,'accent','cloth',tuple((-.058+.058*cos(i*pi/7),.048,.038*sin(i*pi/7))for i in range(15)),.007),
 C(2,'light','cloth',tuple((.058+.058*cos(i*pi/7),.057,.036*sin(i*pi/7))for i in range(15)),.006)),
'threebookmark':(
 B(0,'raw','cloth',0,0,0,.256,.048,.18,.004),
 B(1,'dark','wood',0,.048,0,.271,.012,.188,.003),
 *tuple(B(2,'accent','cloth',x,.043,.099,.016,.005,.033,.001)for x in(-.065,0,.065))),
'stepfold':(
 B(0,'raw','cloth',0,0,0,.267,.023,.176),
 B(1,'accent','cloth',-.049,.023,0,.139,.014,.171,.003),
 B(2,'light','cloth',-.076,.037,0,.09,.013,.162,.003)),
'twinpivotcard':(
 B(0,'dark','wood',0,0,0,.265,.027,.169),
 P(0,'raw','wood',(-.065,.027,0),(-.065,.151,0),.012),
 P(1,'accent','wood',(.065,.027,0),(.065,.151,0),.012),
 B(2,'light','cloth',0,.15,0,.224,.018,.13,.004)),
'plantbrace':(
 B(0,'raw','wood',0,0,0,.279,.027,.18),
 P(0,'dark','wood',(-.117,.027,0),(-.117,.212,0),.012),P(0,'dark','wood',(.117,.027,0),(.117,.212,0),.012),
 P(1,'accent','wood',(-.117,.043,0),(.117,.173,0),.008),
 P(2,'light','wood',(-.117,.088,.016),(.117,.218,.016),.008)),
'serratepot':(
 T(0,'raw','ceramic',((0,.061),(.021,.093),(.084,.107),(.102,.1),(.102,.087),(.025,.06))),
 C(1,'accent','wood',((0,.101,0),(-.027,.179,0),(-.073,.228,0)),.008),
 *tuple(S(2,'light','cloth',-.029-i*.015,.174+i*.013,.023,.019,.016,.02)for i in range(4))),
'twinarchtrellis':(
 B(0,'raw','wood',0,0,0,.279,.027,.177),
 P(0,'dark','wood',(-.12,.027,0),(-.12,.175,0),.012),P(0,'dark','wood',(.12,.027,0),(.12,.175,0),.012),
 C(1,'accent','wood',((-.12,.175,0),(-.06,.228,0),(0,.175,0)),.01),
 C(2,'light','wood',((0,.175,0),(.06,.228,0),(.12,.175,0)),.01)),
'fourseedbun':(
 T(0,'raw','wood',((0,.083),(.021,.117),(.068,.13),(.103,.087),(.115,.031))),
 R(1,'accent','wood',.103,.091,.077,.006),
 *tuple(S(2,'light','ceramic',x,.118,z,.009,.006,.009)for x,z in((-.028,-.028),(-.028,.028),(.028,-.028),(.028,.028)))),
'berryquarter':(
 T(0,'raw','wood',((0,.087),(.023,.128),(.06,.133),(.068,.12))),
 P(1,'accent','wood',(-.091,.074,0),(.091,.074,0),.004),
 *tuple(S(2,'light','ceramic',x,.093,z,.023,.023,.022)for x,z in((-.048,-.048),(-.048,.048),(.048,-.048),(.048,.048)))),
'rollcupplate':(
 B(0,'dark','wood',0,0,0,.29,.029,.21,.005),
 F(1,'accent','wood',(-.084,.055,-.05),(-.084,.055,.05),.026,.026,18),
 rel(2,'light','ceramic',.068,.029,0,(T(0,'light','ceramic',((0,.032),(.014,.042),(.073,.051),(.073,.04),(.018,.025))),))),
'offsetbuttoncase':(
 B(0,'raw','cloth',0,0,0,.271,.085,.151,.009),
 B(1,'accent','cloth',-.05,.085,0,.041,.016,.151,.003),
 F(2,'light','metal',(-.05,.101,.038),(-.05,.111,.038),.017,.016,16)),
'looptoppurse':(
 B(0,'raw','cloth',0,0,0,.252,.102,.172,.015),
 B(1,'accent','cloth',0,.102,0,.24,.024,.162,.006),
 C(2,'light','cloth',((-.031,.126,0),(-.039,.176,0),(.038,.176,0),(.031,.126,0)),.009)),
'sittingcat':(
 S(0,'raw','wood',0,.072,0,.055,.072,.054),
 S(1,'accent','wood',.008,.161,0,.049,.043,.042),
 P(2,'light','wood',(-.021,.187,-.019),(-.026,.23,-.025),.012),
 P(2,'light','wood',(.036,.187,.019),(.041,.231,.026),.012)),
'stepbeadpin':(
 B(0,'raw','metal',0,0,0,.213,.025,.132,.005),
 P(1,'accent','metal',(-.074,.039,-.026),(.074,.05,.024),.007),
 S(2,'light','glaze',-.062,.06,-.024,.018,.02,.018),
 S(2,'detail','glaze',0,.068,0,.019,.021,.019),
 S(2,'light','glaze',.062,.076,.024,.018,.02,.018)),
'archedrailingmodel':(
 B(0,'dark','wood',0,0,0,.285,.027,.18),
 C(1,'accent','wood',((-.13,.028,0),(-.085,.134,0),(0,.164,0),(.085,.134,0),(.13,.028,0)),.018),
 P(2,'light','wood',(-.11,.177,-.06),(.11,.177,-.06),.01),
 P(2,'dark','wood',(-.085,.135,-.06),(-.085,.177,-.06),.009)),
'twoyarncaddy':(
 B(0,'dark','wood',0,0,0,.28,.031,.177),
 B(1,'accent','wood',0,.031,0,.021,.054,.154),
 S(2,'light','cloth',-.069,.074,0,.043,.043,.045),
 S(2,'detail','cloth',.069,.074,0,.042,.043,.043)),
'threelinenbar':(
 B(0,'dark','wood',0,0,0,.279,.027,.177),
 P(0,'raw','wood',(-.119,.027,0),(-.119,.235,0),.012),
 P(0,'raw','wood',(.119,.027,0),(.119,.235,0),.012),
 P(1,'accent','wood',(-.119,.093,0),(.119,.093,0),.01),
 P(2,'light','wood',(-.119,.163,0),(.119,.163,0),.01),P(2,'light','wood',(-.119,.232,0),(.119,.232,0),.01)),
'duobowltray':(
 B(0,'dark','wood',0,0,0,.29,.03,.21,.006),
 rel(1,'accent','ceramic',-.071,.03,0,(T(0,'accent','ceramic',((0,.042),(.016,.054),(.059,.064),(.059,.051),(.018,.032))),)),
 rel(2,'light','ceramic',.074,.03,0,(T(0,'light','ceramic',((0,.031),(.013,.041),(.046,.049),(.046,.038),(.016,.023))),))),
'porchmodel':(
 B(0,'dark','wood',0,0,0,.285,.027,.179),
 P(0,'raw','wood',(-.117,.027,0),(-.117,.229,0),.014),P(0,'raw','wood',(.117,.027,0),(.117,.229,0),.014),
 B(1,'accent','wood',0,.19,0,.272,.025,.083,.004),
 B(2,'light','wood',0,.229,0,.29,.022,.1,.004)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits métiers de reliure à deux vis', 'bindingpressmodel', ('56363c', 'bfba86', '997669', 'bba564', 'ddb8b7', '7d9765'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à graines à deux tiroirs', 'seedcaddy', ('724745', 'cec494', '8c9f9b', 'd0ae6a', 'e9cbd2', '93b27a'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits étaux à traverse coulissante', 'miniaturevise', ('77575c', 'ded5b3', 'c7a299', 'd3bd96', 'f5deda', 'a0ba89'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits supports de louche à deux bras', 'ladlebracket', ('4c293c', 'b3ae99', '977e68', 'bca474', 'dabdbc', '739172'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à cadre losange', 'diamondtrivet', ('5b3950', 'c1c5a5', '8b9aa7', 'c9b082', 'eacfd1', '93ad80'), 'fitting'),
 ('metal', 'Maison-atelier de montage de bougeoirs à piètement à trois doigts', 'threelegcandle', ('6d5164', 'd6d4ba', 'ca948b', 'd3bf9e', 'fcdce2', '93b595'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à base en gradin', 'steppedvase', ('623c45', 'bec49c', '818d78', 'c2a475', 'dbbec7', '7f9e6a'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de petits pots à anse haute décalée', 'offsetjug', ('694a55', 'd0c9a9', 'ac7d8c', 'c6b88d', 'f0d3d1', '95ad78'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration de petites coupelles à double perle', 'duopearldish', ('85575d', 'dbd3b3', '94b7ba', 'dbc48b', 'f9dfe1', '9cb989'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à double sangle fine', 'thinstrapbag', ('5a3252', 'bfb8a6', '8170a2', 'b79e97', 'dfc0c7', '88996f'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des cadres de broderie à pied croisé', 'embroideryholder', ('6b3f5a', 'cec6b1', 'b98687', 'cfab96', 'f3cdd2', '8fa57f'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle en huit', 'figure8ribbon', ('6e586f', 'd8e3c9', '99abc4', 'd6c1b3', 'fae7e7', 'a4bf8d'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à trois marques de page', 'threebookmark', ('58363e', 'bfbc98', 'a37777', 'b3a878', 'dfc2bd', '7d986d'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats en gradins', 'stepfold', ('6a3e50', 'cdc79a', '869ba8', 'cbaf73', 'eecece', '90a777'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de cartes à double pivot', 'twinpivotcard', ('73505f', 'ddd6b0', 'c0ab97', 'd5c388', 'ffdcdd', 'abbc88'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de végétaux à treillis oblique', 'plantbrace', ('534c4c', 'b9ca9c', '6d916c', 'b8ac6d', 'dbc5ca', '789c69'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles dentelées', 'serratepot', ('5f5f5a', 'ccdaa7', '8c99a7', 'c2b786', 'e3d9d7', '8da976'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des treillages à deux arches', 'twinarchtrellis', ('6f6768', 'd6e3c0', 'c0ac9a', 'cecc9c', 'f8e7e0', '9cb687'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à quatre graines', 'fourseedbun', ('6b313c', 'c8b980', 'bc8b6d', 'cc9d5b', 'e5c8be', '8e9e67'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à quartiers de baies', 'berryquarter', ('80464a', 'd6c890', 'b08a88', 'd7b56c', 'f9d0cd', '9caa7f'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à roulés et coupe', 'rollcupplate', ('815260', 'dfe2ad', 'c5878e', 'e0c189', 'f9dbdf', 'a3be89'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride et bouton déporté', 'offsetbuttoncase', ('4f313b', 'bab180', '9d6e6f', 'b79c66', 'dec0be', '7f9764'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à petit passant haut', 'looptoppurse', ('673f48', 'cbba97', '909ea8', 'c6ad75', 'eecdcd', '91ad79'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits chats assis à oreilles dressées', 'sittingcat', ('704f5d', 'dcd1a8', 'cd9a88', 'd1ba8b', 'f8e2dc', '9eb487'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à trois perles étagées', 'stepbeadpin', ('673d3f', 'bebd93', '918572', 'c0a865', 'e2c2bd', '869869'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes d’arche à garde-corps', 'archedrailingmodel', ('6f3c54', 'cac69c', 'ab808d', 'cfab79', 'f0d1d4', '93a97c'), 'assembly'),
 ('home', 'Maison-atelier de montage des petites boîtes à tricot et deux pelotes', 'twoyarncaddy', ('6f636b', 'd6e9c1', '97a8bb', 'cacba3', 'f7e7e8', '9db78f'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges en échelle à trois barres', 'threelinenbar', ('5b3744', 'bbbc93', '9c7c79', 'b9a374', 'dcc0c1', '81a16b'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec petits bols à deux tailles', 'duobowltray', ('67464e', 'cbc796', '8a9db3', 'c4b373', 'efd3cd', '8ea576'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de porche à double linteau', 'porchmodel', ('7e5259', 'd9d4a7', 'c59f8c', 'ddc282', 'f9dade', 'a0b788'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v46:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
