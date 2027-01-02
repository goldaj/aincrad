"""Catalogue 77: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'turnedstool77':(T(0,'raw','wood',((0,.086),(.023,.102),(.044,.045),(.086,.042),(.119,.06))),R(1,'dark','wood',.104,.065,.051,.011),T(2,'light','wood',((.118,.076),(.124,.118),(.151,.128),(.16,.118))),),
'compartmentcase77':(B(0,'dark','wood',0,0,0,.286,.031,.18),*tuple(B(1,'raw','wood',x,.031,0,.024,.077,.162)for x in(-.124,.124)),P(2,'accent','wood',(0,.048,-.073),(0,.048,.073),.009),B(2,'light','wood',0,.031,.075,.239,.045,.02,.004),),
'octareededpeg77':(T(0,'raw','wood',((0,.07),(.017,.082),(.037,.045),(.083,.041),(.13,.044),(.184,.067)),8),R(1,'accent','wood',.045,.051,.043,.01,8),R(2,'light','wood',.103,.052,.044,.008,8),R(2,'detail','wood',.151,.06,.052,.008,8),),
'tripleloopornament77':(B(0,'dark','metal',0,0,0,.266,.027,.175),P(1,'raw','metal',(0,.027,0),(0,.169,0),.014),P(1,'accent','metal',(-.085,.137,0),(.085,.137,0),.009),*tuple(rel(2,'light','metal',x,y,0,(R(0,'light','metal',0,r,r-.009,.01),))for x,y,r in((-.085,.137,.03),(0,.169,.034),(.085,.137,.03))),),
'threegroovetrivet77':(T(0,'raw','metal',((0,.064),(.018,.083),(.027,.085))),*tuple(P(1,'accent','metal',(0,.029,0),(x,.029,z),.008)for x,z in((-.103,-.058),(.103,-.058),(0,.116))),*tuple(P(2,'light','metal',a,b,.005)for a,b in(((-.103,.042,-.058),(.103,.042,-.058)),((.103,.042,-.058),(0,.042,.116)),((0,.042,.116),(-.103,.042,-.058)))),),
'singleleafcandle77':(T(0,'raw','metal',((0,.091),(.017,.11),(.035,.044),(.111,.029))),P(1,'accent','metal',(0,.077,0),(.076,.124,0),.009),S(1,'light','metal',.072,.125,0,.025,.014,.015),T(2,'detail','metal',((.111,.03),(.13,.054),(.15,.063),(.15,.05),(.132,.043),(.118,.027))),),
'ribpitcher77':(T(0,'raw','ceramic',((0,.06),(.02,.079),(.068,.103),(.12,.076),(.165,.06),(.178,.068),(.178,.055),(.15,.047),(.028,.052))),C(1,'accent','ceramic',((.071,.146,0),(.13,.171,0),(.146,.094,0),(.099,.073,0)),.01),*tuple(P(2,'light','glaze',(-.06,.044,z),(-.071,.12,z),.005)for z in(-.041,0,.041)),S(2,'detail','ceramic',-.071,.176,0,.029,.012,.02),),
'lowringcup77':(T(0,'raw','ceramic',((0,.052),(.017,.073),(.041,.052),(.086,.088),(.126,.089),(.126,.076),(.088,.075),(.043,.047))),C(1,'accent','ceramic',((.085,.11,0),(.133,.118,0),(.145,.065,0),(.07,.05,0)),.009),R(2,'light','glaze',.02,.067,.057,.006),R(2,'detail','glaze',.118,.09,.078,.006),),
'threepetalcompote77':(T(0,'raw','ceramic',((0,.076),(.019,.091),(.042,.038),(.091,.034))),T(1,'accent','ceramic',((.091,.034),(.118,.116),(.144,.127),(.144,.115),(.124,.104),(.094,.036))),*tuple(S(2,'light','glaze',x,.145,z,.016,.009,.017)for x,z in((-.105,-.051),(.105,-.051),(0,.119))),),
'twoclothroll77':(F(0,'raw','cloth',(-.103,.047,0),(.103,.047,0),.047,.047,20),*tuple(rel(1,'accent','cloth',x,.047,0,(R(0,'accent','cloth',0,.055,.047,.009),))for x in(-.055,.055)),P(2,'light','cloth',(-.093,.092,0),(.093,.092,0),.005),),
'steploom77':(B(0,'dark','wood',0,0,0,.282,.027,.173),*tuple(P(1,'raw','wood',(x,.027,0),(x,.222,0),.011)for x in(-.112,.112)),*tuple(P(2,'accent','cloth',(-.112,y,0),(.112,y,0),.009)for y in(.081,.16)),*tuple(P(2,'light','cloth',(x,.081,.01),(x,.042,.01),.003)for x in(-.078,-.026,.026,.078)),),
'spooltrio77':(T(0,'raw','wood',((0,.066),(.02,.084),(.036,.038),(.154,.038),(.177,.079))),R(1,'accent','cloth',.043,.063,.038,.03),R(2,'light','cloth',.082,.064,.038,.027),R(2,'detail','cloth',.118,.06,.038,.03),),
'ledgerrail77':(B(0,'raw','cloth',0,0,0,.267,.043,.171,.006),B(1,'dark','wood',0,.043,0,.275,.013,.179,.005),P(2,'accent','cloth',(-.107,.063,-.068),(-.107,.063,.068),.006),*tuple(B(2,'light','metal',.102,.056,z,.027,.01,.027,.004)for z in(-.064,.064)),),
'foldsealpack77':(B(0,'raw','cloth',0,0,0,.263,.048,.177,.006),P(1,'accent','cloth',(-.117,.054,0),(.117,.054,0),.005),*tuple(S(2,'light','glaze',x,.06,0,.022,.008,.02)for x in(-.054,.054)),),
'twopillarregister77':(B(0,'dark','wood',0,0,0,.273,.026,.178),*tuple(P(1,'raw','wood',(x,.026,0),(x,.137,.025),.012)for x in(-.082,.082)),*tuple(P(2,'light','wood',(-.104,.09,z),(.104,.154,z),.009)for z in(-.048,.048)),P(2,'accent','wood',(.104,.154,-.048),(.104,.154,.048),.008),),
'threecellwindowbox77':(B(0,'dark','wood',0,0,0,.287,.031,.183),*tuple(B(1,'raw','wood',x,.031,0,.021,.067,.166)for x in(-.046,.046)),*tuple(P(2,'accent','wood',(-.135,.098,z),(.135,.098,z),.008)for z in(-.074,.074)),),
'twostemfern77':(T(0,'raw','ceramic',((0,.059),(.019,.083),(.079,.101),(.102,.095),(.102,.078),(.023,.053))),*tuple(P(1,'accent','wood',(0,.101,0),(x,.205,0),.006)for x in(-.042,.042)),*tuple(S(2,'light','cloth',x,y,z,.023,.013,.019)for x,y,z in((-.038,.165,-.027),(.035,.166,.027),(-.048,.207,.018),(.048,.205,-.018))),),
'scoredringloaf77':(S(0,'raw','wood',0,.055,0,.114,.055,.106),*tuple(P(1,'accent','wood',(-.064,.108,z),(.064,.108,z),.004)for z in(-.023,.023)),*tuple(S(2,'light','wood',x,.112,z,.012,.007,.011)for x,z in((-.046,0),(0,0),(.046,0))),),
'restingfox77':(S(0,'raw','wood',0,.046,0,.099,.046,.054),S(1,'accent','wood',-.084,.079,0,.048,.036,.041),*tuple(S(2,'light','wood',-.092,.119,z,.015,.025,.013)for z in(-.024,.024)),C(2,'detail','wood',((.07,.043,0),(.123,.045,.027),(.102,.055,.06)),.02),),
'triplearchbridge77':(B(0,'dark','wood',0,0,0,.296,.027,.186),*tuple(P(1,'raw','wood',(x,.027,z),(x,.108,z),.012)for x in(-.126,0,.126)for z in(-.062,.062)),*tuple(C(2,'light','wood',((-.139,.108,z),(-.09,.157,z),(-.042,.114,z),(0,.152,z),(.042,.114,z),(.09,.157,z),(.139,.108,z)),.009)for z in(-.062,.062)),),
}
PROFILES=(
 ('wood', 'Maison-atelier de tabourets bas à pied tourné et couronne de siège', 'turnedstool77', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de boîtes de rangement à deux compartiments à fond et tringle', 'compartmentcase77', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées octogonales à trois bagues dégradées', 'octareededpeg77', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de ornements métalliques à trois anneaux sur pied haut', 'tripleloopornament77', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de dessous de plats à trois appuis et décor triangulaire', 'threegroovetrivet77', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à feuille latérale et coupelle évasée', 'singleleafcandle77', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pichets à nervures hautes et bec décentré', 'ribpitcher77', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à doubles pieds annulaires et anse oblongue', 'lowringcup77', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de compotiers à trois pétales rapportés et pied étroit', 'threepetalcompote77', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de rouleaux de toile à deux liens de tension', 'twoclothroll77', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres de tissage à deux points horizontaux et frange', 'steploom77', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à fil en trois bagues disjointes', 'spooltrio77', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de registres à deux coins de protection et reliure à rail', 'ledgerrail77', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à pli central et deux caches circulaires', 'foldsealpack77', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux pieds et tablette inclinée à tringle', 'twopillarregister77', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à trois casiers et traverse supérieure', 'threecellwindowbox77', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à deux frondes ramifiées et feuilles alternées', 'twostemfern77', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('food', 'Maison-atelier de pains ronds à deux incisions et trois grains', 'scoredringloaf77', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('decor', 'Maison-atelier de figurines de renards couchés à queue arrondie', 'restingfox77', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de maquettes de ponts piétons à trois arches et bordure basse', 'triplearchbridge77', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==20 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v77:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
