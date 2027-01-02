"""Catalogue 76: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'tripodfootstool76':(T(0,'raw','wood',((0,.026),(.018,.04),(.028,.039))),*tuple(P(1,'dark','wood',(0,.023,0),(x,.143,z),.014)for x,z in((-.093,-.055),(.093,-.055),(0,.105))),T(2,'light','wood',((.136,.119),(.16,.132),(.17,.123))),),
'twinrollerbox76':(B(0,'dark','wood',0,0,0,.285,.031,.188),*tuple(B(1,'raw','wood',x,.031,0,.036,.105,.165)for x in(-.116,.116)),*tuple(F(2,'accent','wood',(-.103,y,0),(.103,y,0),r,r)for y,r in((.065,.024),(.124,.019))),),
'waistedhandle76':(T(0,'raw','wood',((0,.067),(.017,.077),(.038,.044),(.07,.043),(.12,.026),(.158,.033),(.195,.072)),12),R(1,'accent','wood',.073,.045,.04,.011,12),R(2,'light','wood',.167,.052,.04,.01,12),),
'pendantloop76':(B(0,'dark','metal',0,0,0,.245,.023,.174),P(1,'raw','metal',(0,.023,0),(0,.174,0),.014),*tuple(P(2,'accent','metal',a,b,.006)for a,b in(((0,.092,.01),(-.062,.133,.01)),((-.062,.133,.01),(0,.19,.01)),((0,.19,.01),(.062,.133,.01)),((.062,.133,.01),(0,.092,.011)))),S(2,'light','metal',0,.085,.014,.013,.013,.013),),
'branchtrivet76':(T(0,'raw','metal',((0,.04),(.015,.056),(.024,.056))),*tuple(P(1,'accent','metal',(0,.027,0),(x,.027,z),.008)for x,z in((-.11,0),(.11,0),(0,-.076),(0,.076))),*tuple(S(2,'light','metal',x,.026,z,.019,.012,.019)for x,z in((-.11,0),(.11,0),(0,-.076),(0,.076))),),
'doublearchsconce76':(B(0,'dark','metal',0,0,0,.235,.026,.172),P(1,'raw','metal',(0,.026,0),(0,.15,0),.016),C(1,'accent','metal',((-.085,.117,0),(0,.15,0),(.074,.10,0)),.011),*tuple(rel(2,'light','metal',x,h,0,(R(0,'light','metal',0,.034,.022,.011),))for x,h in((-.085,.128),(.074,.111))),),
'flutedbottle76':(T(0,'raw','ceramic',((0,.052),(.017,.075),(.064,.102),(.103,.087),(.139,.031),(.164,.045),(.183,.031),(.184,.024),(.16,.019),(.028,.046)),16),R(1,'accent','glaze',.054,.102,.094,.007,16),R(2,'light','glaze',.143,.039,.028,.006,16),),
'ladlebowl76':(T(0,'raw','ceramic',((0,.046),(.025,.075),(.072,.11),(.092,.112),(.092,.1),(.068,.095),(.026,.05))),C(1,'accent','ceramic',((.107,.071,0),(.153,.092,0),(.165,.049,0),(.081,.036,0)),.009),R(2,'light','glaze',.088,.111,.1,.005),),
'triangularfootdish76':(T(0,'raw','ceramic',((0,.075),(.02,.102),(.035,.045),(.075,.04)),12),T(1,'accent','ceramic',((.075,.04),(.1,.125),(.127,.131),(.127,.118),(.107,.103),(.077,.037))),*tuple(S(2,'light','glaze',x,.128,z,.012,.008,.012)for x,z in((0,.118),(-.1,-.059),(.1,-.059))),),
'pocketflap76':(B(0,'raw','cloth',0,0,0,.237,.088,.155,.014),B(1,'accent','cloth',0,.088,-.036,.218,.019,.082,.009),*tuple(S(2,'light','metal',x,.108,z,.013,.01,.013)for x,z in((-.04,-.026),(.048,-.041))),),
'crossloom76':(B(0,'dark','wood',0,0,0,.287,.025,.165),*tuple(P(1,'raw','wood',(x,.025,0),(x,.219,0),.011)for x in(-.111,.111)),P(2,'accent','cloth',(-.111,.055,0),(.111,.179,0),.009),P(2,'light','cloth',(-.111,.179,.018),(.111,.055,.018),.009),),
'flaredspool76':(T(0,'raw','wood',((0,.058),(.02,.089),(.035,.04),(.142,.04),(.171,.072),(.187,.062))),R(1,'accent','cloth',.045,.062,.04,.085),C(2,'light','cloth',((-.048,.063,-.043),(-.063,.092,.005),(-.041,.123,.048)),.006),),
'notchedfolio76':(B(0,'raw','cloth',0,0,0,.258,.047,.171,.009),B(1,'dark','wood',0,.047,0,.268,.012,.179,.005),*tuple(P(2,'light','metal',(x,.063,.029),(x,.063,.083),.006)for x in(-.067,.067)),S(2,'accent','cloth',0,.064,-.037,.019,.009,.024),),
'diamondparcel76':(B(0,'raw','cloth',0,0,0,.268,.049,.189,.006),*tuple(P(1,'accent','cloth',a,b,.005)for a,b in(((-.103,.055,0),(0,.055,-.078)),((0,.055,-.078),(.103,.055,0)),((.103,.055,0),(0,.055,.078)),((0,.055,.078),(-.103,.055,0)))),S(2,'light','glaze',0,.061,0,.026,.008,.019),),
'angledreadingrest76':(B(0,'dark','wood',0,0,0,.265,.027,.175),P(1,'raw','wood',(0,.027,0),(0,.135,.026),.019),*tuple(P(2,'accent','wood',(-.105,.096,z),(.105,.156,z),.009)for z in(-.046,.046)),P(2,'light','wood',(-.105,.096,-.046),(-.105,.096,.046),.008),),
'windowherbbox76':(B(0,'dark','wood',0,0,0,.286,.031,.183),*tuple(B(1,'raw','wood',x,.031,z,.031,.063,.027)for x in(-.116,.116)for z in(-.066,.066)),*tuple(P(2,'accent','wood',(x,.094,-.067),(x,.094,.067),.008)for x in(-.087,0,.087)),),
'trileafpot76':(T(0,'raw','ceramic',((0,.058),(.018,.083),(.087,.103),(.1,.095),(.1,.079),(.023,.051))),*tuple(P(1,'accent','wood',(0,.098,0),(x,y,z),.006)for x,y,z in((-.054,.17,0),(.057,.186,.018),(0,.203,-.023))),*tuple(S(2,'light','cloth',x,y+.01,z,.026,.016,.018)for x,y,z in((-.054,.17,0),(.057,.186,.018),(0,.203,-.023))),),
'forktrellis76':(B(0,'dark','wood',0,0,0,.269,.027,.172),P(1,'raw','wood',(0,.027,0),(0,.177,0),.012),*tuple(P(2,'accent','wood',(0,.091,0),(x,.209,0),.009)for x in(-.1,.1)),P(2,'light','wood',(-.1,.154,.009),(.1,.154,.009),.007),),
'braidsquareloaf76':(B(0,'raw','wood',0,0,0,.233,.084,.173,.018),C(1,'accent','wood',((-.09,.09,-.054),(-.029,.099,-.005),(.029,.09,.005),(.09,.099,.054)),.007),C(2,'light','wood',((-.09,.1,.054),(-.029,.092,.005),(.029,.1,-.005),(.09,.092,-.054)),.006),),
'threefruitflan76':(T(0,'raw','wood',((0,.079),(.017,.11),(.052,.126),(.065,.119))),R(1,'accent','cloth',.064,.117,.102,.007),*tuple(S(2,'light','wood',x,.079,z,.023,.016,.014)for x,z in((-.055,-.02),(.055,-.02),(0,.057))),),
'twochoptray76':(B(0,'dark','wood',0,0,0,.295,.027,.206,.006),rel(1,'accent','ceramic',-.071,.027,0,(T(0,'accent','ceramic',((0,.039),(.017,.06),(.054,.064),(.054,.053),(.023,.036))),)),*tuple(B(2,'light','wood',.075,.027,z,.082,.041,.067,.009)for z in(-.047,.047)),),
'loopclaspwallet76':(B(0,'raw','cloth',0,0,0,.251,.078,.164,.012),*tuple(P(1,'accent','cloth',(x,.086,-.066),(x,.086,.066),.006)for x in(-.033,.033)),rel(2,'light','metal',0,.093,0,(R(0,'light','metal',0,.027,.016,.008),)),),
'diagonalpouch76':(B(0,'raw','cloth',0,0,0,.263,.093,.173,.013),P(1,'accent','cloth',(-.107,.101,-.064),(.107,.101,.024),.007),S(2,'light','metal',.046,.108,.024,.015,.008,.015),),
'tinyowl76':(S(0,'raw','wood',0,.063,0,.064,.063,.052),S(1,'accent','wood',0,.138,0,.057,.044,.048),*tuple(S(2,'light','wood',x,.178,0,.014,.023,.016)for x in(-.032,.032)),S(2,'detail','wood',0,.133,.048,.009,.012,.01),),
'tripleovalfibula76':(B(0,'raw','metal',0,0,0,.225,.025,.146,.005),P(1,'accent','metal',(-.081,.032,-.051),(.081,.032,.051),.006),*tuple(S(2,'light','glaze',x,.04,z,.019,.014,.025)for x,z in((-.06,-.035),(0,0),(.06,.035))),),
'doublegablemodel76':(B(0,'dark','wood',0,0,0,.287,.029,.181),*tuple(P(1,'raw','wood',(x,.029,z),(x,.127,z),.012)for x in(-.112,.112)for z in(-.061,.061)),*tuple(C(2,'accent','wood',((-.112,.127,z),(-.023,.203,z),(.05,.152,z),(.112,.127,z)),.009)for z in(-.061,.061)),),
'knittingtray76':(B(0,'dark','wood',0,0,0,.283,.031,.175),S(1,'accent','cloth',-.067,.079,0,.048,.048,.044),S(2,'light','cloth',.065,.067,0,.039,.036,.041),P(2,'raw','wood',(-.112,.032,.066),(.112,.032,.066),.007),),
'twinracktowel76':(B(0,'dark','wood',0,0,0,.28,.027,.173),*tuple(P(1,'raw','wood',(x,.027,0),(x,.204,0),.014)for x in(-.113,.113)),P(2,'light','wood',(-.113,.204,0),(.113,.204,0),.01),B(2,'accent','wood',0,.073,0,.201,.019,.105,.006),),
'twopeartray76':(B(0,'dark','wood',0,0,0,.298,.029,.207,.005),rel(1,'accent','ceramic',-.072,.029,0,(T(0,'accent','ceramic',((0,.038),(.018,.052),(.062,.058),(.062,.047),(.024,.031))),)),S(2,'light','wood',.069,.061,-.044,.031,.032,.028),S(2,'detail','wood',.073,.067,.047,.036,.038,.03),P(2,'raw','wood',(.073,.101,.047),(.081,.115,.047),.004),),
'archwalkmodel76':(B(0,'dark','wood',0,0,0,.287,.027,.181),*tuple(P(1,'raw','wood',(x,.027,z),(x,.109,z),.013)for x in(-.114,.114)for z in(-.061,.061)),*tuple(C(2,'light','wood',((-.127,.109,z),(-.066,.166,z),(.01,.121,z),(.067,.153,z),(.128,.109,z)),.009)for z in(-.061,.061)),),
}
PROFILES=(
 ('wood', 'Maison-atelier de tabourets bas à trois pieds divergents et assise ronde', 'tripodfootstool76', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à deux rouleaux et traverse creusée', 'twinrollerbox76', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées à gorge basse et pommeau polygonal', 'waistedhandle76', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de suspensions ornementales à losange et anneau inférieur', 'pendantloop76', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de dessous de plats à quatre branches courbes', 'branchtrivet76', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de appliques à colonnette et deux bras asymétriques', 'doublearchsconce76', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de cruchons à panse polygonale et col à deux renflements', 'flutedbottle76', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de bols à anse courte et ressaut intérieur', 'ladlebowl76', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de coupes à pied triangulaire et bordure basse', 'triangularfootdish76', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à rabat court et deux boutons décalés', 'pocketflap76', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres de tissage à deux bandes croisées', 'crossloom76', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à talon évasé et cordage incliné', 'flaredspool76', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à coins arrondis et deux fermoirs de chant', 'notchedfolio76', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à ficelage en losange et sceau ovale', 'diamondparcel76', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de pupitres à tablette penchée et jambage unique', 'angledreadingrest76', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à trois tringles transversales et pieds carrés', 'windowherbbox76', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à trois feuilles en éventail sur tiges basses', 'trileafpot76', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures bifurquées et traverse médiane', 'forktrellis76', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains carrés à deux tresses diagonales', 'braidsquareloaf76', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de flans ronds à trois fruits ovales sur pâte', 'threefruitflan76', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux à coupe basse et deux bouchées entaillées', 'twochoptray76', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de étuis à boucle ronde et passant double', 'loopclaspwallet76', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à couture en biais et seul rivet', 'diagonalpouch76', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de hiboux à deux oreilles courtes', 'tinyowl76', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles ovales en diagonale', 'tripleovalfibula76', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de maison à deux pignons ouverts distincts', 'doublegablemodel76', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à deux pelotes et tringle de rangement', 'knittingtray76', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges en H avec barre haute et tablette basse', 'twinracktowel76', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux à coupelle et deux poires de taille inégale', 'twopeartray76', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de passerelles à deux arches inégales', 'archwalkmodel76', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v76:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
