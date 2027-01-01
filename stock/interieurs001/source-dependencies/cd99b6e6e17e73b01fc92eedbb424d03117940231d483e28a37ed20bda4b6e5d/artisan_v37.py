"""Catalogue 37: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'curvebackbench':(
 B(0,'dark','wood',0,0,0,.285,.034,.18),
 B(0,'raw','wood',-.11,.033,0,.037,.095,.15),
 B(0,'raw','wood',.11,.033,0,.037,.095,.15),
 B(1,'accent','wood',0,.128,0,.28,.029,.16),
 C(2,'light','wood',((-.11,.156,-.06),(-.11,.222,-.06),(0,.247,-.06),(.11,.222,-.06),(.11,.156,-.06)),.013)),
'tierbowlbase':(
 T(0,'raw','wood',((0,.073),(.023,.096),(.044,.045),(.10,.033),(.13,.058))),
 R(1,'accent','wood',.129,.072,.054,.009),
 rel(2,'light','ceramic',0,.138,0,(T(0,'light','ceramic',((0,.042),(.019,.065),(.046,.075),(.046,.063),(.02,.034))),))),
'slantdivider':(
 B(0,'dark','wood',0,0,0,.28,.034,.195),
 B(0,'raw','wood',-.125,.033,0,.026,.097,.19),
 B(0,'raw','wood',.125,.033,0,.026,.097,.19),
 B(1,'accent','wood',0,.033,-.082,.25,.097,.025),
 P(2,'light','wood',(-.08,.085,-.055),(.062,.085,.065),.016)),
'ringcrosspull':(
 B(0,'raw','metal',0,0,0,.19,.023,.12,.007),
 P(1,'accent','metal',(-.067,.035,0),(.067,.035,0),.011),
 R(2,'light','metal',.045,.042,.03,.008)),
'roundfeetstand':(
 F(0,'raw','metal',(-.065,0,-.041),(-.065,.08,-.041),.016,.016,16),
 F(0,'raw','metal',(.065,0,-.041),(.065,.08,-.041),.016,.016,16),
 F(1,'accent','metal',(0,0,.065),(0,.08,.065),.016,.016,16),
 R(2,'light','metal',.078,.097,.076,.012)),
'crosscagelantern':(
 B(0,'raw','metal',0,0,0,.137,.025,.13,.006),
 P(0,'raw','metal',(-.053,.024,-.051),(-.053,.151,-.051),.007),
 P(0,'raw','metal',(.053,.024,.051),(.053,.151,.051),.007),
 P(1,'accent','metal',(-.053,.024,.051),(-.053,.151,.051),.007),
 P(1,'accent','metal',(.053,.024,-.051),(.053,.151,-.051),.007),
 P(2,'light','metal',(-.053,.094,-.051),(.053,.094,-.051),.007),
 P(2,'light','metal',(-.053,.094,.051),(.053,.094,.051),.007),
 B(2,'detail','metal',0,.151,0,.139,.022,.132,.007)),
'moldedlipvase':(
 T(0,'raw','ceramic',((0,.066),(.023,.094),(.096,.117),(.143,.071),(.174,.044),(.184,.063),(.191,.06),(.191,.046),(.17,.033),(.024,.055))),
 R(1,'accent','glaze',.096,.118,.108,.008),
 R(2,'light','glaze',.185,.063,.052,.008)),
'archcup':(
 T(0,'raw','ceramic',((0,.067),(.023,.097),(.081,.109),(.098,.108),(.098,.096),(.081,.095),(.024,.058))),
 C(1,'accent','ceramic',((.106,.084,0),(.145,.116,0),(.167,.081,0),(.106,.04,0)),.009),
 R(2,'light','glaze',.09,.109,.099,.007)),
'groovedpot':(
 T(0,'raw','ceramic',((0,.076),(.023,.10),(.061,.116),(.081,.099),(.102,.117),(.128,.098),(.153,.084),(.174,.082),(.174,.069),(.151,.073),(.026,.062))),
 R(1,'accent','glaze',.061,.117,.107,.008),
 R(2,'light','glaze',.103,.118,.107,.008)),
'slantseampad':(
 B(0,'raw','cloth',0,0,0,.281,.038,.20,.012),
 S(1,'accent','cloth',0,.048,0,.122,.021,.085,22,10),
 C(2,'light','cloth',((-.096,.057,-.062),(-.035,.069,-.005),(.038,.061,.061)),.004),
 C(2,'light','cloth',((-.038,.061,-.062),(.036,.073,.006),(.096,.057,.061)),.004)),
'knotweave':(
 B(0,'raw','cloth',0,0,0,.285,.023,.16,.008),
 C(1,'accent','cloth',((-.114,.027,-.036),(-.055,.042,.022),(0,.027,-.036),(.055,.042,.022),(.114,.027,-.036)),.005),
 S(2,'light','cloth',-.055,.043,.022,.015,.013,.012),
 S(2,'light','cloth',.055,.043,.022,.015,.013,.012)),
'slantedspool':(
 B(0,'dark','wood',0,0,0,.28,.034,.18),
 P(0,'raw','wood',(-.11,.033,-.061),(-.11,.159,.036),.014),
 P(0,'raw','wood',(.11,.033,-.061),(.11,.159,.036),.014),
 P(1,'accent','wood',(-.11,.159,.036),(.11,.159,.036),.01),
 F(2,'light','cloth',(-.069,.159,.036),(.069,.159,.036),.042,.042,22)),
'threebookmarkjournal':(
 B(0,'dark','cloth',0,0,0,.279,.017,.19,.004),
 B(0,'raw','cloth',0,.017,0,.25,.044,.171,.004),
 B(1,'accent','cloth',0,.061,0,.279,.015,.19,.004),
 P(2,'light','cloth',(-.068,.06,.076),(-.068,.06,.12),.004),
 P(2,'detail','cloth',(0,.06,.076),(0,.06,.109),.004),
 P(2,'light','cloth',(.068,.06,.076),(.068,.06,.116),.004)),
'diamondseal':(
 B(0,'raw','cloth',0,0,0,.266,.017,.183,.004),
 B(1,'accent','cloth',0,.017,-.035,.246,.01,.093,.003),
 F(2,'light','ceramic',(0,.027,.025),(0,.04,.025),.023,.022,8)),
'uprightnotes':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 P(0,'raw','wood',(-.108,.033,-.062),(-.108,.18,.043),.016),
 P(0,'raw','wood',(.108,.033,-.062),(.108,.18,.043),.016),
 B(1,'accent','wood',0,.072,.052,.24,.055,.025),
 B(2,'light','cloth',-.066,.123,.068,.054,.05,.008,.002),
 B(2,'detail','cloth',0,.132,.068,.054,.05,.008,.002),
 B(2,'light','cloth',.066,.118,.068,.054,.05,.008,.002)),
'crossplant':(
 B(0,'dark','wood',0,0,0,.274,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.219,0),.012),
 P(0,'raw','wood',(.11,.033,0),(.11,.219,0),.012),
 P(1,'accent','wood',(-.11,.09,0),(.11,.09,0),.009),
 P(1,'accent','wood',(-.11,.153,0),(.11,.153,0),.009),
 P(2,'light','wood',(-.11,.217,0),(.11,.217,0),.009)),
'sideflowercup':(
 T(0,'raw','ceramic',((0,.065),(.022,.09),(.107,.102),(.122,.101),(.122,.088),(.106,.088),(.023,.055))),
 P(1,'accent','wood',(0,.053,0),(0,.196,0),.005),
 S(2,'light','cloth',-.03,.158,0,.029,.015,.021),
 S(2,'light','cloth',.03,.158,0,.029,.015,.021),
 S(2,'detail','cloth',0,.196,0,.022,.017,.022)),
'rowseedtray':(
 B(0,'dark','wood',0,0,0,.29,.034,.208),
 B(0,'raw','wood',-.13,.033,0,.026,.074,.20),
 B(0,'raw','wood',.13,.033,0,.026,.074,.20),
 B(1,'accent','wood',0,.033,-.044,.25,.065,.022),
 B(2,'light','wood',0,.033,.044,.25,.065,.022)),
'shortbraidloaf':(
 S(0,'raw','ceramic',0,.053,0,.114,.053,.074,24,12),
 C(1,'accent','ceramic',((-.093,.065,-.028),(-.05,.098,.025),(0,.108,-.028),(.05,.098,.025),(.093,.065,-.028)),.009),
 C(2,'light','ceramic',((-.093,.068,.028),(-.05,.104,-.025),(0,.114,.028),(.05,.104,-.025),(.093,.068,.028)),.009)),
'berryringtart':(
 T(0,'raw','ceramic',((0,.078),(.019,.105),(.038,.11),(.044,.093),(.036,.078),(.018,.069))),
 R(1,'accent','ceramic',.041,.092,.081,.008),
 S(2,'light','ceramic',-.046,.043,0,.023,.014,.022),
 S(2,'detail','ceramic',.046,.043,0,.023,.014,.022)),
'fruitduobowl':(
 T(0,'raw','ceramic',((0,.074),(.02,.107),(.06,.133),(.075,.132),(.075,.119),(.058,.109),(.021,.062))),
 S(1,'accent','ceramic',-.046,.067,0,.037,.029,.031),
 S(2,'light','ceramic',.046,.063,0,.035,.025,.03)),
'sidestitchcase':(
 B(0,'raw','cloth',0,0,0,.276,.047,.193,.012),
 B(1,'accent','cloth',0,.047,-.044,.254,.022,.10,.007),
 P(2,'light','cloth',(.118,.07,-.074),(.118,.07,.074),.004)),
'buttonpouch':(
 B(0,'raw','cloth',0,0,0,.269,.046,.202,.012),
 B(1,'accent','cloth',0,.046,.042,.25,.022,.104,.007),
 S(2,'light','metal',0,.074,.061,.017,.008,.017)),
'upperstraps':(
 B(0,'dark','cloth',0,0,0,.266,.046,.194,.012),
 B(1,'accent','cloth',0,.046,0,.247,.033,.174,.011),
 P(2,'light','cloth',(-.074,.08,-.085),(-.074,.08,.085),.005),
 P(2,'light','cloth',(.074,.08,-.085),(.074,.08,.085),.005)),
'slantearrabbit':(
 S(0,'raw','wood',0,.066,0,.084,.066,.059,22,12),
 S(1,'accent','wood',.039,.14,0,.051,.044,.043),
 P(2,'light','wood',(.027,.174,-.019),(-.02,.224,-.025),.013),
 P(2,'light','wood',(.04,.174,.02),(.072,.234,.025),.013)),
'leafbudbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.103,.103,24),
 R(1,'accent','metal',.027,.085,.078,.006),
 S(2,'light','glaze',-.039,.038,0,.026,.012,.02),
 S(2,'detail','glaze',.039,.038,0,.026,.012,.02),
 S(2,'light','glaze',0,.041,.045,.02,.014,.02)),
'dockornament':(
 B(0,'dark','wood',0,0,0,.29,.034,.165),
 B(1,'accent','wood',0,.033,0,.26,.026,.13),
 P(2,'light','wood',(-.105,.058,-.05),(-.105,.163,-.05),.012),
 P(2,'light','wood',(.105,.058,-.05),(.105,.163,-.05),.012),
 P(2,'light','wood',(-.105,.152,-.05),(.105,.152,-.05),.008)),
'brushdrawer':(
 B(0,'dark','wood',0,0,0,.28,.035,.2),
 B(0,'raw','wood',-.125,.034,0,.026,.105,.19),
 B(0,'raw','wood',.125,.034,0,.026,.105,.19),
 B(1,'accent','wood',0,.055,.081,.24,.074,.025),
 S(2,'light','wood',0,.09,.102,.017,.012,.015)),
'basinlinenshelf':(
 B(0,'dark','wood',0,0,0,.276,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.094,0),.016),
 P(0,'raw','wood',(.11,.033,0),(.11,.094,0),.016),
 B(1,'accent','wood',0,.094,0,.242,.025,.136),
 B(2,'light','cloth',-.06,.119,0,.09,.037,.095,.011),
 rel(2,'detail','ceramic',.06,.119,0,(T(0,'detail','ceramic',((0,.037),(.018,.05),(.041,.055),(.041,.045),(.02,.028))),))),
'fruitcuptray':(
 B(0,'dark','wood',0,0,0,.30,.034,.218,.009),
 rel(1,'accent','ceramic',-.076,.034,0,(T(0,'accent','ceramic',((0,.04),(.017,.051),(.066,.06),(.066,.049),(.018,.032))),)),
 S(2,'light','ceramic',.075,.064,0,.045,.03,.041)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites maquettes de banc à dossier courbe', 'curvebackbench', ('59393a', 'beb88a', '997864', 'bca564', 'd9bbb8', '839367'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petits bols à deux niveaux', 'tierbowlbase', ('6e4a48', 'cdc291', '8c9f96', 'caae6a', 'eacecc', '99a77a'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petites boîtes à séparation oblique', 'slantdivider', ('735358', 'd6d1b0', 'c0a294', 'd2bd8f', 'f6dad9', '9faf89'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits tirants à anneau et traverse', 'ringcrosspull', ('47303e', 'b1b095', '9b7d62', 'baa378', 'dabfc1', '789171'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits supports de vaisselle à patin rond', 'roundfeetstand', ('56404b', 'c4c0a1', '8899a6', 'c7af7f', 'eacfcf', '91a67f'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petites lanternes à cage à deux traverses', 'crosscagelantern', ('66515f', 'd2cfbb', 'c79383', 'd1bc9b', 'f6dce0', '96ae8d'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à lèvres moulurées', 'moldedlipvase', ('614244', 'c0be9c', '7d9076', 'bfa778', 'dfc4c4', '88966d'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petites tasses à hanse en arc', 'archcup', ('684954', 'cbc8a9', 'a88083', 'c8b489', 'edd2d3', '97a57b'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à cannelures prononcées', 'groovedpot', ('7d5b5c', 'd6d2ac', '95b3b1', 'd6c08c', 'fadedc', '9eaf85'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à double couture oblique', 'slantseampad', ('583550', 'beb6a5', '8172a4', 'b8a097', 'e2c3c8', '899571'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à deux nœuds', 'knotweave', ('674258', 'cdc4ae', 'b98182', 'c9ab96', 'efd0d3', '95a17a'), 'loom'),
 ('cloth', 'Maison-atelier de montage des bobines de laine dans un cadre incliné', 'slantedspool', ('6a5b6b', 'd7dac6', '92abbf', 'd0c1ac', 'fce3e1', 'a3b48d'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à trois marques de page', 'threebookmarkjournal', ('533840', 'bdbe9b', 'a27d71', 'b8a777', 'dfc4c2', '82936c'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à tampon de cire en losange', 'diamondseal', ('65454b', 'cbc296', '839aa2', 'c9ae77', 'eed0cc', '95a076'), 'sorting'),
 ('paper', 'Maison-atelier de montage des supports de trois billets verticaux', 'uprightnotes', ('6e505a', 'd9d1ac', 'bdaa8f', 'd3bb85', 'fadcdb', 'a9b587'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de plantes à trois croisillons', 'crossplant', ('52524d', 'bbcb9c', '708f6a', 'b5af70', 'dacbc7', '819467'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots de fleurs à deux feuilles latérales', 'sideflowercup', ('5e5e59', 'c7d4a7', '889ca5', 'bfba82', 'e7d8d4', '8fa179'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à rangées séparées', 'rowseedtray', ('676667', 'd1e2b9', 'bca891', 'c9c898', 'f5e6e2', '9eae83'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains tressés courts', 'shortbraidloaf', ('693b3a', 'c9b77f', 'bc8d6a', 'cd9f5b', 'e8c6bf', '8f9a69'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites galettes à cercle de baies', 'berryringtart', ('774948', 'd5c68f', 'b08c83', 'd8b06c', 'f5d3ce', '9da67a'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de deux fruits', 'fruitduobowl', ('7d5557', 'ded9aa', 'be8289', 'dac189', 'f9ded9', 'a9b384'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites housses à couture latérale', 'sidestitchcase', ('51333d', 'b8ae83', '9c7469', 'b79b65', 'dec2be', '84926a'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à fermeture à bouton décoratif', 'buttonpouch', ('62414a', 'c9bc93', '8f9da2', 'c4ac74', 'eecfcb', '96a178'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites boîtes de cuir à deux sangles hautes', 'upperstraps', ('6b4f58', 'd3cca4', 'ca9982', 'cfb988', 'f8ddda', '9cad86'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits lapins aux oreilles inclinées', 'slantearrabbit', ('614340', 'c0be8e', '948370', 'bda668', 'e1c8c1', '8a9767'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à deux feuilles et un bourgeon', 'leafbudbadge', ('6e424e', 'ccc09c', 'a77e8b', 'ccae75', 'efd0d1', '95a17a'), 'wheel'),
 ('decor', 'Maison-atelier de montage de petites maquettes de pontons à deux poteaux', 'dockornament', ('67626a', 'd1e3c1', '93abb2', 'c7c79f', 'f4e6e5', '9faf8b'), 'drying'),
 ('home', 'Maison-atelier de montage de petites boîtes de brosses avec tiroir', 'brushdrawer', ('593c42', 'bcba92', '977e76', 'baa576', 'dfc5c2', '89986d'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de linge et petite vasque', 'basinlinenshelf', ('65494c', 'c5c595', '8a9fa9', 'c5ae73', 'ebd1ce', '8fa178'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec coupe et fruit', 'fruitcuptray', ('755557', 'd8d29f', 'c59a87', 'd7bd82', 'f9ddd8', 'a1ac83'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v37:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
