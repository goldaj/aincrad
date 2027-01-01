"""Catalogue 73: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'tallbracebench73':(B(0,'dark','wood',0,0,0,.273,.026,.186),*tuple(P(1,'raw','wood',(x,.026,z),(x*.7,.147,z),.014)for x in(-.104,.104)for z in(-.061,.061)),B(2,'light','wood',0,.147,0,.272,.024,.169),P(2,'accent','wood',(-.08,.104,-.061),(.08,.104,-.061),.01)),
'triplecurvecase73':(B(0,'dark','wood',0,0,0,.267,.083,.176,.005),B(1,'raw','wood',0,.083,0,.283,.021,.185,.004),*tuple(C(2,'accent','wood',((x-.027,.022,.091),(x,.044,.091),(x+.027,.067,.091)),.005)for x in(-.076,0,.076))),
'tworingknobgrip73':(T(0,'raw','wood',((0,.062),(.018,.083),(.04,.044),(.082,.064),(.133,.051),(.171,.043),(.197,.069))),R(1,'accent','wood',.066,.071,.053,.008),R(2,'light','wood',.159,.057,.043,.012),S(2,'detail','wood',0,.208,0,.028,.014,.028)),
'swanlampstand73':(T(0,'raw','metal',((0,.075),(.019,.094),(.039,.024),(.116,.024))),C(1,'accent','metal',((0,.116,0),(.049,.175,0),(-.025,.218,0)),.011),C(2,'light','metal',((-.025,.218,0),(.05,.241,0),(.102,.194,0)),.009)),
'fanleafplate73':(B(0,'raw','metal',0,0,0,.27,.024,.185,.004),P(1,'accent','metal',(0,.03,-.065),(0,.03,.044),.006),*tuple(S(2,'light','metal',x,.04,z,.028,.014,.021)for x,z in((-.064,.027),(0,.065),(.064,.027)))),
'oblongbeamcandlestick73':(B(0,'dark','metal',0,0,0,.273,.026,.154),P(1,'accent','metal',(0,.026,0),(0,.127,0),.018),P(1,'accent','metal',(-.087,.127,0),(.087,.127,0),.012),*tuple(rel(2,'light','metal',x,.139,0,(R(0,'light','metal',0,.038,.025,.013),))for x in(-.087,0,.087))),
'squarelipjar73':(T(0,'raw','ceramic',((0,.064),(.02,.09),(.071,.117),(.111,.092),(.151,.049),(.177,.055),(.184,.057),(.184,.044),(.163,.041),(.027,.052)),12),R(1,'accent','glaze',.074,.12,.108,.007,12),R(2,'light','glaze',.177,.059,.046,.006,12)),
'threeribcup73':(T(0,'raw','ceramic',((0,.048),(.02,.072),(.084,.093),(.123,.085),(.123,.072),(.082,.08),(.022,.048))),C(1,'accent','ceramic',((.083,.112,0),(.137,.135,0),(.147,.079,0),(.083,.055,0)),.01),*tuple(P(2,'light','glaze',(-.075,.035,z),(-.082,.102,z),.006)for z in(-.04,0,.04))),
'tallfootcompote73':(T(0,'raw','ceramic',((0,.081),(.017,.095),(.045,.044),(.102,.039),(.131,.124),(.152,.137),(.152,.124),(.127,.105),(.102,.045))),R(1,'accent','glaze',.147,.138,.125,.006),R(2,'light','metal',.12,.107,.099,.006)),
'twinzigpurse73':(B(0,'raw','cloth',0,0,0,.253,.088,.168,.014),C(1,'accent','cloth',((-.105,.097,-.04),(-.035,.112,-.018),(.035,.098,-.04),(.105,.112,-.018)),.007),C(2,'light','cloth',((-.105,.097,.04),(-.035,.112,.018),(.035,.098,.04),(.105,.112,.018)),.006)),
'opposedchevronweave73':(B(0,'dark','wood',0,0,0,.279,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),C(2,'light','cloth',((-.115,.071,0),(0,.116,0),(.115,.071,0)),.009),C(2,'detail','cloth',((-.115,.188,.014),(0,.143,.014),(.115,.188,.014)),.009)),
'fourcornerknobspool73':(T(0,'raw','wood',((0,.063),(.02,.081),(.035,.035),(.149,.035),(.168,.078),(.186,.078))),R(1,'accent','cloth',.048,.065,.035,.084),*tuple(S(2,'light','wood',x,.196,z,.015,.01,.015)for x in(-.034,.034)for z in(-.034,.034))),
'crossbadgeledger73':(B(0,'raw','cloth',0,0,0,.258,.047,.177,.005),B(1,'dark','wood',0,.047,0,.262,.011,.18,.004),P(2,'accent','cloth',(-.108,.063,-.045),(.108,.063,-.045),.006),P(2,'light','metal',(-.042,.065,.042),(.042,.065,.042),.006),P(2,'detail','metal',(0,.067,.014),(0,.067,.066),.006)),
'triplewaxpack73':(B(0,'raw','cloth',0,0,0,.267,.031,.18,.004),P(1,'accent','cloth',(-.087,.038,-.079),(-.087,.038,.079),.006),*tuple(S(2,'light','glaze',.045,.043,z,.018,.011,.018)for z in(-.048,0,.048))),
'invertedvregister73':(B(0,'dark','wood',0,0,0,.271,.027,.174),*tuple(P(1,'accent','wood',(x,.027,z),(0,.149,z),.014)for x in(-.104,.104)for z in(-.051,.051)),B(2,'light','cloth',0,.149,0,.226,.025,.145,.004)),
'obliquebayplanter73':(B(0,'dark','wood',0,0,0,.286,.031,.181),*tuple(P(1,'accent','wood',(x-.026,.043,-.063),(x+.026,.043,.063),.008)for x in(-.063,.063)),P(2,'light','wood',(-.138,.046,.064),(.138,.046,.064),.007),P(2,'detail','wood',(-.138,.046,-.064),(.138,.046,-.064),.007)),
'tripletwoleafpot73':(T(0,'raw','ceramic',((0,.063),(.021,.087),(.091,.109),(.1,.101),(.1,.085),(.023,.055))),P(1,'accent','wood',(0,.098,0),(-.047,.195,0),.008),P(2,'light','wood',(0,.098,0),(.057,.215,0),.008),*tuple(S(2,'detail','cloth',x,y,0,.029,.021,.028)for x,y in((-.047,.203),(.057,.223),(.018,.168)))),
'twinwavytrellis73':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(C(2,'light','wood',((-.115,y,0),(-.04,y+.027,0),(.04,y-.027,0),(.115,y,0)),.007)for y in(.071,.158))),
'shortcutgrainloaf73':(S(0,'raw','wood',0,.055,0,.128,.055,.083),C(1,'accent','wood',((-.065,.104,0),(0,.118,0),(.065,.104,0)),.004),*tuple(S(2,'light','wood',x,.111,0,.012,.008,.01)for x in(-.035,.035))),
'notchednutcake73':(T(0,'raw','wood',((0,.079),(.02,.113),(.063,.124),(.07,.113)),12),R(1,'accent','cloth',.07,.116,.099,.009,12),*tuple(S(2,'light','wood',.045*cos(i),.087,.045*sin(i),.023,.02,.023)for i in(0,2.0944,4.1888))),
'cuptwogrooveslice73':(B(0,'dark','wood',0,0,0,.295,.032,.21,.005),rel(1,'accent','ceramic',-.074,.032,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.064,.057),(.064,.043),(.022,.031))),)),B(2,'light','wood',.075,.032,0,.105,.032,.115,.006),*tuple(P(2,'detail','wood',(.04,.068,z),(.11,.068,z),.004)for z in(-.028,.028))),
'veeclasp73':(B(0,'raw','cloth',0,0,0,.252,.083,.162,.012),P(1,'accent','cloth',(-.104,.091,-.05),(0,.091,.05),.007),P(2,'light','cloth',(0,.093,.05),(.104,.093,-.05),.007),rel(2,'detail','metal',0,.099,.05,(R(0,'detail','metal',0,.024,.015,.009),))),
'arcbarrpurse73':(B(0,'raw','cloth',0,0,0,.265,.092,.17,.013),C(1,'accent','cloth',((-.104,.102,0),(0,.124,.047),(.104,.102,0)),.007),P(2,'light','metal',(-.043,.114,.032),(.043,.114,.032),.007)),
'restingdog73':(S(0,'raw','wood',0,.049,0,.096,.049,.054),S(1,'accent','wood',-.083,.087,0,.046,.041,.039),*tuple(S(2,'light','wood',-.083,.102,z,.023,.021,.018)for z in(-.035,.035)),P(2,'detail','wood',(.075,.04,0),(.124,.07,0),.014)),
'tripleleafpin73':(B(0,'raw','metal',0,0,0,.223,.025,.15,.005),*tuple(S(1,'accent','metal',x,.038,0,.022,.015,.022)for x in(-.064,.064)),S(2,'light','glaze',0,.047,0,.027,.018,.027),P(2,'detail','metal',(0,.036,-.055),(0,.036,-.019),.007)),
'triangleportico73':(B(0,'dark','wood',0,0,0,.282,.028,.182),*tuple(P(1,'accent','wood',(x,.028,z),(x,.144,z),.012)for x in(-.115,.115)for z in(-.062,.062)),*tuple(P(2,'light','wood',(-.115,.144,z),(0,.209,z),.01)for z in(-.062,.062)),*tuple(P(2,'detail','wood',(0,.209,z),(.115,.144,z),.01)for z in(-.062,.062))),
'yarnhookbox73':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),C(2,'light','wood',((.067,.041,-.066),(.067,.041,.035),(.094,.041,.065),(.116,.041,.036)),.007)),
'shelfveeline73':(B(0,'dark','wood',0,0,0,.277,.028,.175),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),B(2,'light','wood',0,.055,0,.229,.018,.144),P(2,'detail','wood',(-.115,.12,.015),(0,.195,.015),.009),P(2,'detail','wood',(0,.195,.015),(.115,.12,.015),.009)),
'cuphoneytray73':(B(0,'dark','wood',0,0,0,.295,.033,.209,.005),rel(1,'accent','ceramic',-.074,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.052),(.063,.058),(.063,.044),(.022,.032))),)),rel(2,'light','ceramic',.073,.033,0,(T(0,'light','ceramic',((0,.032),(.025,.049),(.058,.034),(.064,.04),(.073,.038))),)),P(2,'detail','wood',(.073,.106,0),(.076,.119,0),.008)),
'archpierjetty73':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,.128,z),.014)for x in(-.113,.113)for z in(-.062,.062)),*tuple(C(2,'light','wood',((-.133,.128,z),(0,.165,z),(.133,.128,z)),.016)for z in(-.062,.062))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à traverse haute', 'tallbracebench73', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à devanture à trois barres courbes', 'triplecurvecase73', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à deux anneaux et pommeau', 'tworingknobgrip73', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à tige courbe double', 'swanlampstand73', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à trois feuilles en éventail', 'fanleafplate73', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles et barre oblongue', 'oblongbeamcandlestick73', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à lèvre carrée et deux filets de glaçure', 'squarelipjar73', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse haute et trois nervures', 'threeribcup73', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de compotiers à pied haut et bande bronze', 'tallfootcompote73', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon en deux zigzags', 'twinzigpurse73', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en chevrons opposés', 'opposedchevronweave73', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à fil rond et quatre boutons opposés', 'fourcornerknobspool73', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture barrée et insigne en croix', 'crossbadgeledger73', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et trois petits cachets', 'triplewaxpack73', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux jambes en V inversé', 'invertedvregister73', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en trois bandes obliques', 'obliquebayplanter73', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à deux tiges et trois feuilles rondes', 'tripletwoleafpot73', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux bandes ondulées', 'twinwavytrellis73', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux grains sur une entaille courte', 'shortcutgrainloaf73', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois noix et bord cranté', 'notchednutcake73', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche à deux rainures', 'cuptwogrooveslice73', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir et deux brides en V', 'veeclasp73', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en arc et barrette', 'arcbarrpurse73', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits chiens couchés', 'restingdog73', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles et feuille centrale', 'tripleleafpin73', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à niches triangulaires', 'triangleportico73', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit crochet de bois', 'yarnhookbox73', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette et barre en V', 'shelfveeline73', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et petit pot de miel', 'cuphoneytray73', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et rampe en arc', 'archpierjetty73', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v73:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
