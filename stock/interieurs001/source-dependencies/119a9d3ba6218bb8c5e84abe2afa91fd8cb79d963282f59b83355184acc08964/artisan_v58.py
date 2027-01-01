"""Catalogue 58: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'tripodseatbench':(B(0,'dark','wood',0,0,0,.284,.026,.173),*tuple(P(0,'raw','wood',(x,.026,z),(x*.78,.136,z*.78),.015)for x,z in((-.118,-.06),(.118,-.06),(0,.074))),B(1,'accent','wood',0,.136,0,.265,.022,.158),P(2,'light','wood',(-.105,.09,-.047),(.105,.09,-.047),.01)),
'twinhingepullbox':(B(0,'dark','wood',0,0,0,.272,.08,.165,.005),B(1,'accent','wood',0,.08,0,.283,.017,.178,.003),*tuple(P(2,'light','metal',(x,.086,-.091),(x,.105,-.091),.006)for x in(-.089,.089)),C(2,'light','metal',((-.041,.099,.085),(0,.121,.085),(.041,.099,.085)),.006)),
'midgroovehandle':(T(0,'raw','wood',((0,.062),(.022,.082),(.05,.058),(.086,.042),(.137,.042),(.173,.061),(.203,.079),(.219,.062))),R(1,'accent','wood',.066,.054,.041,.009),R(2,'light','wood',.151,.053,.041,.008)),
'hangingcupstand':(T(0,'raw','metal',((0,.075),(.023,.096),(.041,.022),(.196,.022))),P(1,'accent','metal',(0,.19,0),(.111,.19,0),.009),rel(2,'light','metal',.1,.103,0,(T(0,'light','metal',((0,.027),(.021,.038),(.034,.042),(.034,.032),(.019,.023))),)),P(2,'light','metal',(.1,.138,0),(.1,.19,0),.006)),
'crossrayplate':(B(0,'raw','metal',0,0,0,.264,.023,.174,.005),*tuple(P(1,'accent','metal',(-.109,.031,z),(.109,.031,-z),.006)for z in(-.053,.053)),P(2,'light','metal',(-.109,.035,0),(.109,.035,0),.005)),
'doubleedgedcandle':(T(0,'raw','metal',((0,.071),(.024,.096),(.042,.023),(.132,.023))),R(1,'accent','metal',.132,.073,.059,.011),R(2,'light','metal',.143,.053,.04,.012)),
'twinroundshoulderjar':(T(0,'raw','ceramic',((0,.061),(.02,.096),(.067,.119),(.09,.097),(.125,.111),(.155,.061),(.17,.067),(.17,.052),(.146,.04),(.028,.052))),R(1,'accent','glaze',.09,.1,.091,.007),R(2,'light','glaze',.127,.112,.103,.007)),
'angledhandlepitcher':(T(0,'raw','ceramic',((0,.057),(.022,.097),(.086,.115),(.142,.055),(.16,.06),(.16,.046),(.136,.04),(.027,.051))),C(1,'accent','ceramic',((-.073,.128,0),(-.132,.149,.02),(-.145,.093,.02),(-.105,.057,0)),.01),C(2,'light','glaze',((.045,.158,-.028),(.092,.169,0),(.045,.158,.028)),.005)),
'doublewavebowl':(T(0,'raw','ceramic',((0,.074),(.02,.103),(.058,.136),(.078,.142),(.078,.13),(.057,.118),(.022,.067))),R(1,'accent','glaze',.07,.143,.129,.006),C(2,'light','glaze',tuple((.136*cos(i*pi/8),.079+.003*cos(i*pi/2),.136*sin(i*pi/8))for i in range(16)),.004)),
'sidecordbuttonbag':(B(0,'raw','cloth',0,0,0,.256,.09,.165,.014),C(1,'accent','cloth',((-.1,.097,.045),(-.075,.129,.046),(0,.105,.046)),.007),C(2,'light','cloth',((.1,.097,.045),(.075,.129,.046),(0,.106,.046)),.007),S(2,'detail','metal',0,.116,.048,.014,.007,.013)),
'twindiamondloom':(B(0,'dark','wood',0,0,0,.278,.029,.168),P(0,'raw','wood',(-.116,.029,0),(-.116,.219,0),.012),P(1,'accent','wood',(.116,.029,0),(.116,.219,0),.012),*tuple(P(2,'light','cloth',(x,.061,0),(x+.052,.122,0),.005)for x in(-.113,.004)),*tuple(P(2,'detail','cloth',(x+.052,.122,.004),(x,.183,.004),.005)for x in(-.113,.004))),
'endcapthreadroll':(T(0,'raw','cloth',((0,.071),(.021,.083),(.143,.083))),R(1,'accent','cloth',.142,.085,.057,.014),P(2,'light','wood',(-.043,.164,0),(.043,.164,0),.007)),
'doubleclaspbook':(B(0,'raw','cloth',0,0,0,.251,.049,.177,.004),P(1,'dark','wood',(-.117,.027,-.083),(-.117,.027,.083),.023),*tuple(B(2,'accent','metal',.093,.049,z,.049,.011,.029,.002)for z in(-.053,.053))),
'threefoldletter':(B(0,'raw','cloth',0,0,0,.265,.03,.175,.004),P(1,'accent','cloth',(-.109,.035,-.071),(0,.035,.071),.005),P(2,'light','cloth',(0,.036,.071),(.109,.036,-.071),.005),P(2,'detail','cloth',(-.109,.036,-.071),(.109,.036,-.071),.004)),
'tabletmountframe':(B(0,'dark','wood',0,0,0,.261,.027,.168),P(1,'accent','wood',(-.103,.027,0),(-.103,.193,0),.011),P(1,'accent','wood',(.103,.027,0),(.103,.193,0),.011),*tuple(P(2,'light','wood',(-.103,y,0),(.103,y,0),.009)for y in(.093,.193))),
'twinarchplanter':(B(0,'dark','wood',0,0,0,.286,.031,.18),*tuple(C(1,'accent','wood',((-.109,.031,z),(0,.163,z),(.109,.031,z)),.009)for z in(-.06,.06)),*tuple(S(2,'light','cloth',x,.058,0,.035,.027,.035)for x in(-.072,.072))),
'sideflowerpot':(T(0,'raw','ceramic',((0,.062),(.02,.088),(.088,.108),(.098,.1),(.098,.085),(.023,.056))),P(1,'accent','wood',(0,.098,0),(-.05,.2,0),.007),P(2,'accent','wood',(0,.098,0),(.052,.185,0),.007),S(2,'light','cloth',-.05,.211,0,.033,.021,.033),S(2,'detail','cloth',.052,.196,0,.033,.021,.033)),
'threecrossbarlattice':(B(0,'dark','wood',0,0,0,.273,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.217,0),.011),P(1,'accent','wood',(.115,.027,0),(.115,.217,0),.011),*tuple(P(2,'light','wood',(-.115,y,0),(.115,y+.027,0),.008)for y in(.048,.1,.152))),
'shortspiralloaf':(S(0,'raw','wood',0,.058,0,.126,.058,.078),C(1,'accent','wood',((-.078,.098,0),(-.02,.113,.044),(.058,.108,.023)),.005),C(2,'light','wood',((.058,.108,.023),(.048,.113,-.03),(0,.12,-.027),(-.015,.116,.015)),.005)),
'twinrownutcake':(T(0,'raw','wood',((0,.08),(.022,.118),(.06,.124),(.069,.116))),R(1,'accent','cloth',.069,.117,.099,.008),*tuple(S(2,'light','wood',x,.09,z,.016,.02,.014)for x in(-.054,0,.054)for z in(-.028,.028))),
'cupovalfruittray':(B(0,'dark','wood',0,0,0,.293,.032,.215,.006),rel(1,'accent','ceramic',-.071,.032,0,(T(0,'accent','ceramic',((0,.04),(.02,.051),(.063,.056),(.063,.044),(.022,.033))),)),*tuple(S(2,'light','wood',.072,.066,z,.037,.034,.027)for z in(-.05,.05))),
'diamondpatchcase':(B(0,'raw','cloth',0,0,0,.255,.083,.162,.012),P(1,'accent','cloth',(-.08,.091,0),(0,.091,.057),.006),P(1,'accent','cloth',(0,.094,.057),(.08,.094,0),.006),P(2,'light','cloth',(.08,.091,0),(0,.091,-.057),.006),P(2,'light','cloth',(0,.094,-.057),(-.08,.094,0),.006)),
'raisedflapwallet':(B(0,'raw','cloth',0,0,0,.264,.085,.167,.011),B(1,'accent','cloth',-.063,.085,0,.109,.024,.135,.006),B(2,'light','cloth',.063,.085,0,.109,.024,.135,.006)),
'seatedbear':(S(0,'raw','wood',0,.067,0,.072,.067,.058),S(1,'accent','wood',-.01,.143,0,.056,.053,.047),*tuple(S(2,'light','wood',x,.188,0,.021,.023,.022)for x in(-.045,.024))),
'leafdoublepin':(B(0,'raw','metal',0,0,0,.222,.022,.147,.005),C(1,'accent','metal',((-.092,.031,-.04),(0,.032,.04),(.092,.031,-.04)),.007),*tuple(S(2,'light','glaze',x,.047,z,.031,.014,.018)for x,z in((-.047,.005),(.047,.005)))),
'doublearchgallery':(B(0,'dark','wood',0,0,0,.283,.028,.181),*tuple(P(1,'accent','wood',(x,.028,z),(x,.161,z),.01)for x in(-.119,0,.119)for z in(-.061,.061)),*tuple(C(2,'light','wood',((x-.059,.161,z),(x,.218,z),(x+.059,.161,z)),.01)for x in(-.059,.059)for z in(-.061,.061))),
'yarnshortpinbox':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.073,.074,0,.043,.043,.04),*tuple(P(2,'light','wood',(x,.04,-.061),(x,.04,.061),.005)for x in(.049,.091))),
'sideuprightlinenrack':(B(0,'dark','wood',0,0,0,.277,.028,.174),P(0,'raw','wood',(-.114,.028,0),(-.114,.198,0),.012),P(1,'accent','wood',(.114,.028,0),(.114,.198,0),.012),P(2,'light','wood',(-.13,.198,0),(.13,.198,0),.011),B(2,'detail','cloth',0,.121,0,.135,.076,.02,.005)),
'cuprollnapkintray':(B(0,'dark','wood',0,0,0,.294,.033,.211,.005),rel(1,'accent','ceramic',-.071,.033,0,(T(0,'accent','ceramic',((0,.036),(.018,.049),(.067,.051),(.067,.04),(.02,.031))),)),P(2,'light','cloth',(.039,.065,-.061),(.104,.065,.061),.032)),
'triplebeamportico':(B(0,'dark','wood',0,0,0,.285,.029,.184),*tuple(P(1,'accent','wood',(x,.029,z),(x,.203,z),.012)for x in(-.115,.115)for z in(-.066,.066)),*tuple(P(2,'light','wood',(-.13,.203,z),(.13,.203,z),.01)for z in(-.066,0,.066))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à trois pieds', 'tripodseatbench', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à charnières et petite poignée', 'twinhingepullbox', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de tournage de poignées à gorge centrale', 'midgroovehandle', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour coupelles suspendues', 'hangingcupstand', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques à relief en rayons croisés', 'crossrayplate', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de bougeoirs à plateau double rebord', 'doubleedgedcandle', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à deux épaulements arrondis', 'twinroundshoulderjar', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de cruches à bouche avec bec et anse oblique', 'angledhandlepitcher', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de bols à lèvre à double courbe', 'doublewavebowl', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à bouton et cordons latéraux', 'sidecordbuttonbag', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux losanges', 'twindiamondloom', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de rouleaux à deux embouts et fil traversant', 'endcapthreadroll', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à double fermoir et dos arrondi', 'doubleclaspbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à fermeture en trois plis', 'threefoldletter', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de supports pour tablettes à deux traverses', 'tabletmountframe', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à deux petites arches', 'twinarchplanter', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à fleurs à corolles latérales', 'sideflowerpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de petits treillis à trois barres croisées', 'threecrossbarlattice', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à spirale courte', 'shortspiralloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de gâteaux à deux rangées de noix', 'twinrownutcake', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et deux fruits ovales', 'cupovalfruittray', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petites gaines à insert géométrique', 'diamondpatchcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à double rabat haut', 'raisedflapwallet', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines d’ours assis stylisés', 'seatedbear', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à deux feuilles en arc', 'leafdoublepin', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de galeries à double arche', 'doublearchgallery', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et deux aiguilles courtes', 'yarnshortpinbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de petits porte-linges à deux supports latéraux', 'sideuprightlinenrack', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation à coupe et serviette roulée', 'cuprollnapkintray', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de porches à trois traverses', 'triplebeamportico', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v58:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
