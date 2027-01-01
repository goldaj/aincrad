"""Catalogue 51: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'foldtrestle':(B(0,'dark','wood',0,0,0,.276,.025,.157),P(0,'raw','wood',(-.11,.025,-.065),(.11,.18,.065),.012),P(1,'accent','wood',(.11,.025,-.065),(-.11,.18,.065),.012),B(2,'light','wood',0,.18,0,.25,.022,.13)),
'slantpenbox':(B(0,'raw','wood',0,0,0,.281,.026,.153),B(0,'dark','wood',0,.026,-.065,.281,.05,.022),P(1,'accent','wood',(-.12,.048,-.04),(.12,.048,.045),.009),P(2,'light','wood',(-.09,.043,.043),(.06,.043,.043),.006)),
'splayedstool':(T(0,'raw','wood',((0,.091),(.022,.071),(.066,.038),(.126,.059))),T(1,'accent','wood',((.126,.075),(.142,.116),(.161,.116))),R(2,'light','wood',.161,.111,.099,.009)),
'spirallampstand':(T(0,'raw','metal',((0,.087),(.024,.068),(.045,.018),(.208,.018))),C(1,'accent','metal',((0,.206,0),(.07,.22,0),(.105,.18,0),(.08,.15,0),(.048,.175,0)),.009),S(2,'light','metal',.076,.134,0,.014,.025,.015)),
'crossgridtrivet':(B(0,'dark','metal',0,0,0,.268,.024,.195),*tuple(P(1,'accent','metal',(-.111,.032,z),(.111,.032,z),.008)for z in(-.066,.066)),*tuple(P(2,'light','metal',(x,.032,-.082),(x,.032,.082),.008)for x in(-.072,.072))),
'domedcoinbox':(T(0,'raw','metal',((0,.084),(.021,.11),(.071,.11),(.071,.099),(.024,.081))),T(1,'accent','metal',((.071,.11),(.087,.087),(.111,.031),(.114,.012))),S(2,'light','metal',0,.126,0,.02,.014,.02)),
'wavecup':(T(0,'raw','ceramic',((0,.052),(.019,.074),(.111,.096),(.143,.086),(.143,.074),(.111,.082),(.025,.046))),R(1,'accent','glaze',.109,.098,.091,.007),C(2,'light','glaze',tuple((.09*cos(i*pi/6),.139+.004*sin(i*pi/2),.09*sin(i*pi/6))for i in range(13)),.004)),
'triangularlipjug':(T(0,'raw','ceramic',((0,.058),(.023,.1),(.083,.112),(.132,.066),(.154,.057),(.154,.043),(.126,.039),(.026,.05))),C(1,'accent','ceramic',((-.073,.115,0),(-.132,.139,0),(-.139,.063,0),(-.1,.051,0)),.01),C(2,'light','glaze',((.047,.149,-.027),(.098,.168,0),(.047,.149,.027)),.007)),
'doublegripterrine':(T(0,'raw','ceramic',((0,.081),(.024,.116),(.07,.129),(.081,.125),(.081,.11),(.031,.075))),P(1,'accent','ceramic',(-.14,.073,0),(-.111,.073,0),.014),P(2,'light','ceramic',(.111,.073,0),(.14,.073,0),.014)),
'sideknotpouch':(S(0,'raw','cloth',0,.071,0,.108,.071,.071),R(1,'accent','cloth',.119,.061,.048,.013),C(2,'light','cloth',((.053,.125,0),(.087,.15,0),(.105,.126,.021),(.076,.124,0)),.008)),
'fanloom':(B(0,'dark','wood',0,0,0,.269,.027,.16),*tuple(P(1,'accent','wood',(0,.027,0),(x,.207,0),.009)for x in(-.12,-.06,0,.06,.12)),C(2,'light','cloth',((-.12,.207,0),(-.08,.22,0),(0,.228,0),(.08,.22,0),(.12,.207,0)),.008)),
'pinnedbinding':(T(0,'raw','cloth',((0,.064),(.018,.083),(.111,.083))),R(1,'accent','cloth',.11,.084,.057,.011),P(2,'light','metal',(-.044,.126,0),(.044,.126,0),.005),P(2,'detail','metal',(0,.132,-.04),(0,.132,.04),.004)),
'crossclosingbook':(B(0,'raw','cloth',0,0,0,.262,.044,.176,.004),B(1,'dark','wood',0,.044,0,.275,.009,.182,.002),P(2,'accent','cloth',(-.13,.061,.01),(.13,.061,.01),.007)),
'tierletterrack':(B(0,'dark','wood',0,0,0,.28,.028,.181),B(1,'accent','wood',0,.028,-.057,.26,.061,.024),B(2,'light','cloth',0,.089,-.045,.23,.025,.101)),
'doublebracelectern':(B(0,'dark','wood',0,0,0,.245,.031,.173),P(0,'raw','wood',(-.072,.031,0),(-.072,.165,0),.013),P(1,'accent','wood',(.072,.031,0),(.072,.165,0),.013),B(2,'light','wood',0,.165,0,.237,.016,.149)),
'plantbasketarch':(T(0,'raw','wood',((0,.071),(.024,.099),(.095,.115),(.095,.102),(.026,.067))),C(1,'accent','wood',((-.109,.095,0),(-.087,.177,0),(0,.215,0),(.087,.177,0),(.109,.095,0)),.009),S(2,'light','cloth',0,.113,0,.059,.044,.038)),
'droopleafpot':(T(0,'raw','ceramic',((0,.055),(.024,.084),(.089,.107),(.098,.102),(.098,.089),(.026,.053))),C(1,'accent','wood',((0,.097,0),(-.02,.191,0),(-.087,.181,0),(-.107,.145,0)),.008),S(2,'light','cloth',-.108,.127,0,.025,.038,.019)),
'diamondseedtray':(B(0,'raw','wood',0,0,0,.29,.031,.191),P(1,'accent','wood',(-.11,.045,0),(0,.045,-.076),.009),P(1,'accent','wood',(0,.045,-.076),(.11,.045,0),.009),P(2,'light','wood',(.11,.045,0),(0,.045,.076),.009),P(2,'light','wood',(0,.045,.076),(-.11,.045,0),.009)),
'leafmarkedloaf':(S(0,'raw','wood',0,.057,0,.129,.057,.084),C(1,'accent','wood',((-.089,.09,0),(0,.117,0),(.089,.09,0)),.005),C(2,'light','wood',((-.056,.107,0),(-.034,.112,.04),(0,.117,0),(.034,.112,-.04),(.056,.107,0)),.004)),
'twowedgepastry':(T(0,'raw','wood',((0,.075),(.021,.118),(.056,.121),(.064,.112))),R(1,'accent','cloth',.064,.113,.101,.008),*tuple(P(2,'light','wood',(x,.08,-.046),(x,.08,.046),.014)for x in(-.035,.035))),
'diagonalmealtray':(B(0,'dark','wood',0,0,0,.292,.027,.218,.006),rel(1,'accent','ceramic',-.071,.027,-.015,(T(0,'accent','ceramic',((0,.034),(.019,.048),(.057,.053),(.057,.043),(.02,.031))),)),P(2,'light','wood',(.027,.051,-.047),(.115,.051,.041),.022)),
'diagonalsleeve':(B(0,'raw','cloth',0,0,0,.244,.079,.161,.014),P(1,'accent','cloth',(-.104,.087,-.064),(.104,.087,.064),.006),*tuple(S(2,'light','metal',x,.092,z,.009,.006,.009)for x,z in((-.091,.058),(.091,-.058)))),
'doublepocketrivets':(B(0,'raw','cloth',0,0,0,.267,.094,.164,.009),B(1,'accent','cloth',0,.094,.045,.211,.015,.072,.005),S(2,'light','metal',-.061,.115,.045,.014,.007,.012),S(2,'light','metal',.061,.115,.045,.014,.007,.012)),
'snailspiral':(S(0,'raw','wood',0,.034,0,.124,.034,.052),S(1,'accent','wood',-.033,.097,0,.067,.067,.048),C(2,'light','wood',tuple((-.033+(.008+.003*i)*cos(i*pi/4),.097+(.008+.003*i)*sin(i*pi/4),.04)for i in range(14)),.006)),
'almondbrooch':(B(0,'raw','metal',0,0,0,.224,.022,.147,.006),C(1,'accent','metal',((-.1,.029,0),(0,.029,.06),(.1,.029,0),(0,.029,-.06),(-.1,.029,0)),.008),*tuple(S(2,'light','glaze',x,.046,z,.014,.017,.014)for x,z in((-.053,0),(.053,0),(0,-.031),(0,.031)))),
'smallkiosk':(B(0,'dark','wood',0,0,0,.273,.026,.187),*tuple(P(1,'accent','wood',(x,.026,z),(x,.158,z),.01)for x in(-.108,.108)for z in(-.065,.065)),T(2,'light','wood',((.158,.136),(.224,.018),(.235,.012)),8)),
'buttonbowlbox':(B(0,'dark','wood',0,0,0,.281,.032,.181),rel(1,'accent','ceramic',-.069,.032,0,(T(0,'accent','ceramic',((0,.043),(.022,.057),(.036,.054),(.036,.045),(.018,.038))),)),rel(2,'light','ceramic',.069,.032,0,(T(0,'light','ceramic',((0,.034),(.017,.048),(.039,.046),(.039,.037),(.018,.029))),))),
'diagonalrack':(B(0,'dark','wood',0,0,0,.274,.026,.179),P(0,'raw','wood',(-.117,.026,0),(-.117,.219,0),.012),P(1,'accent','wood',(.117,.026,0),(.117,.219,0),.012),P(2,'light','wood',(-.117,.079,0),(.117,.219,0),.011)),
'fruitcuptray':(B(0,'dark','wood',0,0,0,.293,.029,.212,.005),rel(1,'accent','ceramic',.079,.029,0,(T(0,'accent','ceramic',((0,.038),(.018,.054),(.061,.053),(.061,.042),(.019,.033))),)),S(2,'light','wood',-.08,.066,-.045,.036,.037,.036),S(2,'detail','wood',-.076,.063,.045,.035,.034,.035)),
'archedfootbridge':(B(0,'dark','wood',0,0,0,.286,.031,.183),*tuple(C(1,'accent','wood',((-.12,.031,z),(-.072,.097,z),(0,.13,z),(.072,.097,z),(.12,.031,z)),.012)for z in(-.065,.065)),*tuple(P(2,'light','wood',(x,y,-.066),(x,y,.066),.009)for x,y in((-.075,.098),(0,.129),(.075,.098)))),
}
PROFILES=(
 ('wood', 'Maison-atelier à tréteaux pliants et goupilles décoratives', 'foldtrestle', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de plumier à compartiment oblique', 'slantpenbox', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de miniatures de tabourets à pied évasé', 'splayedstool', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes suspendues en spirale', 'spirallampstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de dessous de plat à quatre croisillons', 'crossgridtrivet', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de boîtes à monnaie à couvercle bombé', 'domedcoinbox', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de gobelets à bourrelet ondulé', 'wavecup', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de cruches à lèvre triangulaire et anse ronde', 'triangularlipjug', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de petites terrines à double prise', 'doublegripterrine', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon et nœud latéral', 'sideknotpouch', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tisser en éventail', 'fanloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de petits rouleaux de bordure à deux épingles', 'pinnedbinding', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de carnets de croquis à fermeture transversale', 'crossclosingbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de présentoirs à lettres en deux gradins', 'tierletterrack', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de miniatures de pupitres à double traverse', 'doublebracelectern', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de petits paniers à plantes à poignée haute', 'plantbasketarch', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à deux tiges pendantes', 'droopleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de cadres pour semis à casiers en losange', 'diamondseedtray', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à motif de feuille', 'leafmarkedloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de tartelettes à couronne et deux quartiers', 'twowedgepastry', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche oblique', 'diagonalmealtray', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petites housses à couture diagonale', 'diagonalsleeve', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double rivet central', 'doublepocketrivets', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines d’escargots à spirale sculptée', 'snailspiral', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches en amande à quatre reliefs', 'almondbrooch', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de kiosques à toit à quatre pentes', 'smallkiosk', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à boutons avec deux bols', 'buttonbowlbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de petits étendoirs à traverses en diagonale', 'diagonalrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation à coupe et fruits', 'fruitcuptray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles voûtées', 'archedfootbridge', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v51:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
