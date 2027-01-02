"""Catalogue 75: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'openarchbench75':(B(0,'dark','wood',0,0,0,.273,.026,.186),*tuple(C(1,'raw','wood',((-.106,.026,z),(0,.148,z),(.106,.026,z)),.014)for z in(-.057,.057)),B(2,'light','wood',0,.148,0,.272,.024,.169),P(2,'accent','wood',(0,.126,-.057),(0,.126,.057),.01)),
'archbadgecase75':(B(0,'dark','wood',0,0,0,.267,.083,.176,.005),B(1,'raw','wood',0,.083,0,.283,.021,.185,.004),*tuple(C(2,'accent','wood',((x-.033,.024,.091),(x,.069,.091),(x+.033,.024,.091)),.005)for x in(-.069,.069)),S(2,'light','wood',0,.05,.093,.017,.017,.008)),
'offsetcollargrip75':(T(0,'raw','wood',((0,.062),(.018,.083),(.04,.044),(.082,.064),(.133,.051),(.171,.043),(.197,.069))),R(1,'accent','wood',.056,.063,.053,.008),R(2,'light','wood',.13,.061,.05,.012)),
'ringcrosslamp75':(T(0,'raw','metal',((0,.075),(.019,.094),(.039,.024),(.151,.024))),P(1,'accent','metal',(-.086,.149,0),(.086,.149,0),.011),rel(2,'light','metal',-.083,.149,0,(R(0,'light','metal',0,.044,.032,.014),)),rel(2,'detail','metal',.083,.149,0,(R(0,'detail','metal',0,.037,.026,.014),))),
'fourleafbranchplate75':(B(0,'raw','metal',0,0,0,.27,.024,.185,.004),P(1,'accent','metal',(-.108,.032,0),(.108,.032,0),.007),*tuple(S(2,'light','metal',x,.04,z,.028,.014,.021)for x in(-.06,.06)for z in(-.046,.046))),
'curvedbeamcandlestick75':(B(0,'dark','metal',0,0,0,.273,.026,.154),P(1,'accent','metal',(0,.026,0),(0,.145,0),.018),C(1,'accent','metal',((-.087,.112,0),(0,.145,0),(.087,.112,0)),.012),*tuple(rel(2,'light','metal',x,h,0,(R(0,'light','metal',0,.038,.025,.013),))for x,h in((-.087,.124),(0,.157),(.087,.124)))),
'triplelipjar75':(T(0,'raw','ceramic',((0,.064),(.02,.09),(.071,.117),(.111,.092),(.151,.049),(.177,.055),(.184,.057),(.184,.044),(.163,.041),(.027,.052))),R(1,'accent','glaze',.074,.12,.108,.007),R(2,'light','glaze',.108,.096,.088,.006),R(2,'detail','glaze',.177,.059,.046,.006)),
'flowercuprib75':(T(0,'raw','ceramic',((0,.048),(.02,.072),(.084,.093),(.123,.085),(.123,.072),(.082,.08),(.022,.048))),C(1,'accent','ceramic',((.083,.112,0),(.137,.135,0),(.147,.079,0),(.083,.055,0)),.01),*tuple(S(2,'light','glaze',-.083,.084+y,z,.009,.012,.012)for y,z in((.02,0),(0,-.02),(0,.02),(-.02,0)))),
'twinbeadcompote75':(T(0,'raw','ceramic',((0,.081),(.017,.095),(.045,.044),(.081,.039),(.11,.124),(.132,.137),(.132,.124),(.107,.105),(.081,.045))),R(1,'accent','glaze',.127,.138,.125,.006),*tuple(S(2,'light','glaze',x,.14,0,.015,.011,.015)for x in(-.121,.121))),
'diagmedallionpurse75':(B(0,'raw','cloth',0,0,0,.253,.088,.168,.014),P(1,'accent','cloth',(-.104,.097,-.061),(.104,.097,.061),.006),*tuple(S(2,'light','metal',x,.105,z,.019,.009,.019)for x,z in((-.052,.034),(.052,-.034)))),
'stepweaveframe75':(B(0,'dark','wood',0,0,0,.279,.027,.175),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(C(2,'light','cloth',((-.115,y,0),(-.03,y,0),(.03,y+.034,0),(.115,y+.034,0)),.009)for y in(.071,.151))),
'twinrimspool75':(T(0,'raw','wood',((0,.063),(.02,.081),(.035,.035),(.149,.035),(.168,.078),(.186,.078))),R(1,'accent','cloth',.048,.065,.035,.084),R(2,'light','cloth',.055,.067,.057,.006),R(2,'detail','cloth',.118,.067,.057,.006)),
'threebarledger75':(B(0,'raw','cloth',0,0,0,.258,.047,.177,.005),B(1,'dark','wood',0,.047,0,.262,.011,.18,.004),P(2,'accent','cloth',(-.108,.063,-.045),(.108,.063,-.045),.006),*tuple(P(2,'light','metal',(x,.065,.016),(x,.065,.068),.005)for x in(-.045,0,.045))),
'twinsquareseal75':(B(0,'raw','cloth',0,0,0,.267,.031,.18,.004),P(1,'accent','cloth',(-.087,.038,-.079),(-.087,.038,.079),.006),*tuple(B(2,'light','glaze',.045,.036,z,.037,.012,.037,.003)for z in(-.041,.041))),
'forkregisterstand75':(B(0,'dark','wood',0,0,0,.271,.027,.174),P(1,'accent','wood',(0,.027,0),(0,.102,0),.018),*tuple(P(1,'accent','wood',(0,.102,0),(x,.149,0),.014)for x in(-.076,.076)),B(2,'light','cloth',0,.149,0,.226,.025,.145,.004)),
'sixbayplanter75':(B(0,'dark','wood',0,0,0,.286,.031,.181),*tuple(P(1,'accent','wood',(x,.043,-.063),(x,.043,.063),.008)for x in(-.045,.045)),P(2,'light','wood',(-.138,.046,0),(.138,.046,0),.007),P(2,'detail','wood',(-.138,.046,.066),(.138,.046,.066),.007)),
'twincurvedleafpot75':(T(0,'raw','ceramic',((0,.063),(.021,.087),(.091,.109),(.1,.101),(.1,.085),(.023,.055))),C(1,'accent','wood',((0,.098,0),(-.025,.155,0),(-.058,.201,0)),.008),C(2,'light','wood',((0,.098,0),(.02,.161,0),(.059,.214,0)),.008),*tuple(S(2,'detail','cloth',x,y,0,.029,.021,.028)for x,y in((-.058,.208),(.059,.222)))),
'nrailtrellis75':(B(0,'dark','wood',0,0,0,.278,.027,.174),P(0,'raw','wood',(-.115,.027,0),(-.115,.218,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.218,0),.012),*tuple(P(2,'light','wood',(-.115,y,0),(.115,y+.05,0),.007)for y in(.067,.147)),P(2,'detail','wood',(-.115,.218,.008),(.115,.218,.008),.007)),
'obliquegrainloaf75':(S(0,'raw','wood',0,.055,0,.128,.055,.083),P(1,'accent','wood',(-.065,.108,-.027),(.065,.108,.027),.004),*tuple(S(2,'light','wood',x,.111,z,.012,.008,.01)for x,z in((-.035,.027),(.035,-.027)))),
'varnutcake75':(T(0,'raw','wood',((0,.079),(.02,.113),(.063,.124),(.07,.113))),R(1,'accent','cloth',.07,.116,.099,.009),*tuple(S(2,'light','wood',x,.087,z,r,.02,r)for x,z,r in((-.052,-.031,.02),(0,.049,.026),(.052,-.031,.022)))),
'cupdiagslice75':(B(0,'dark','wood',0,0,0,.295,.032,.21,.005),rel(1,'accent','ceramic',-.074,.032,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.064,.057),(.064,.043),(.022,.031))),)),B(2,'light','wood',.075,.032,0,.105,.032,.115,.006),P(2,'detail','wood',(.038,.068,-.042),(.112,.068,.042),.005)),
'waveclasp75':(B(0,'raw','cloth',0,0,0,.252,.083,.162,.012),C(1,'accent','cloth',((-.104,.091,-.04),(-.035,.091,.04),(.035,.091,-.04),(.104,.091,.04)),.007),rel(2,'detail','metal',0,.096,0,(R(0,'detail','metal',0,.024,.015,.009),))),
'arctwinbarpurse75':(B(0,'raw','cloth',0,0,0,.265,.092,.17,.013),C(1,'accent','cloth',((-.104,.102,0),(0,.124,.047),(.104,.102,0)),.007),*tuple(P(2,'light','metal',(-.04,.115,z),(.04,.115,z),.006)for z in(.016,.052))),
'restingrabbit75':(S(0,'raw','wood',0,.049,0,.096,.049,.054),S(1,'accent','wood',-.083,.087,0,.046,.041,.039),*tuple(S(2,'light','wood',-.083,.142,z,.017,.04,.014)for z in(-.022,.022)),S(2,'detail','wood',.097,.045,0,.021,.021,.021)),
'traversingleafpin75':(B(0,'raw','metal',0,0,0,.223,.025,.15,.005),*tuple(S(1,'accent','metal',x,.038,0,.022,.015,.022)for x in(-.064,.064)),S(2,'light','glaze',0,.047,0,.027,.018,.027),P(2,'detail','metal',(-.055,.036,-.042),(.055,.036,-.042),.007)),
'triangleporticoridge75':(B(0,'dark','wood',0,0,0,.282,.028,.182),*tuple(P(1,'accent','wood',(x,.028,z),(x,.144,z),.012)for x in(-.115,.115)for z in(-.062,.062)),*tuple(P(2,'light','wood',(-.115,.144,z),(0,.209,z),.01)for z in(-.062,.062)),*tuple(P(2,'detail','wood',(0,.209,z),(.115,.144,z),.01)for z in(-.062,.062)),P(2,'light','wood',(0,.209,-.073),(0,.209,.073),.009)),
'twobandcasebox75':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),B(2,'light','wood',.067,.031,0,.104,.04,.091,.005),*tuple(P(2,'detail','wood',(x,.075,-.033),(x,.075,.033),.005)for x in(.045,.089))),
'shelftwoarchline75':(B(0,'dark','wood',0,0,0,.277,.028,.175),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),B(2,'light','wood',0,.055,0,.229,.018,.144),*tuple(C(2,'detail','wood',((-.115,y,.012),(0,y+.031,.012),(.115,y,.012)),.009)for y in(.116,.178))),
'cupovalfruittray75':(B(0,'dark','wood',0,0,0,.295,.033,.209,.005),rel(1,'accent','ceramic',-.074,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.052),(.063,.058),(.063,.044),(.022,.032))),)),*tuple(S(2,'light','wood',.074,.057,z,.039,.024,.028)for z in(-.047,.047))),
'twinarchjetty75':(B(0,'dark','wood',0,0,0,.288,.029,.182),*tuple(P(1,'accent','wood',(x,.029,z),(x,.112,z),.014)for x in(-.113,.113)for z in(-.062,.062)),*tuple(C(2,'light','wood',((-.133,.112,z),(-.065,.153,z),(0,.112,z),(.065,.153,z),(.133,.112,z)),.01)for z in(-.062,.062))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux arcades ouvertes', 'openarchbench75', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à devanture à deux arcs et pastille', 'archbadgecase75', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à deux collerettes décalées', 'offsetcollargrip75', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à anneau et traverse', 'ringcrosslamp75', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à branches et quatre feuilles', 'fourleafbranchplate75', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles sur arc oblong', 'curvedbeamcandlestick75', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à col fermé et trois liserés', 'triplelipjar75', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse haute et fleur latérale', 'flowercuprib75', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de compotiers à pied large et deux grains opposés', 'twinbeadcompote75', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon oblique et deux médaillons', 'diagmedallionpurse75', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à deux bandes en escalier', 'stepweaveframe75', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à fil rond et deux liserés étroits', 'twinrimspool75', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture barrée et insigne en trois traits', 'threebarledger75', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde latérale et cachet carré double', 'twinsquareseal75', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux jambes en Y', 'forkregisterstand75', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en grille de six cases', 'sixbayplanter75', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à deux tiges en arc et feuilles hautes', 'twincurvedleafpot75', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux bandes en N', 'nrailtrellis75', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux grains sur deux lignes obliques', 'obliquegrainloaf75', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à trois noix de tailles différentes', 'varnutcake75', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et tranche à rainure oblique', 'cupdiagslice75', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir et bride ondulée', 'waveclasp75', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en arc et double barrette', 'arctwinbarpurse75', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits lapins couchés', 'restingrabbit75', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles et feuille en travers', 'traversingleafpin75', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à niches triangulaires et faîte', 'triangleporticoridge75', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et petit étui à deux bandes', 'twobandcasebox75', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à tablette et deux arceaux', 'shelftwoarchline75', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et deux fruits ovales', 'cupovalfruittray75', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et rampe en deux arches', 'twinarchjetty75', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v75:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
