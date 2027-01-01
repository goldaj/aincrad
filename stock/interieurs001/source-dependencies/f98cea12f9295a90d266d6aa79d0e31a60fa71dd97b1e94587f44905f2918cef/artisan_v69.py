"""Catalogue 69: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'vlegtable69':(B(0,'dark','wood',0,0,0,.273,.026,.186),*tuple(P(1,'raw','wood',(x,.026,z),(0,.161,z),.015)for x in(-.108,.108)for z in(-.055,.055)),B(2,'light','wood',0,.161,0,.27,.024,.168)),
'archedlidcase69':(B(0,'dark','wood',0,0,0,.268,.084,.173,.005),B(1,'raw','wood',0,.084,0,.28,.021,.185,.004),*tuple(C(2,'accent','wood',((-.106,.108,z),(0,.132,z),(.106,.108,z)),.008)for z in(-.053,.053))),
'threefiletgrip69':(T(0,'raw','wood',((0,.064),(.019,.087),(.041,.045),(.073,.064),(.139,.052),(.165,.042),(.197,.068))),R(1,'accent','wood',.056,.059,.053,.008),R(2,'light','wood',.119,.061,.055,.007),R(2,'detail','wood',.163,.057,.044,.008)),
'twinringlampstand69':(T(0,'raw','metal',((0,.073),(.018,.096),(.037,.024),(.192,.024))),P(1,'accent','metal',(0,.191,0),(.085,.191,0),.01),*tuple(rel(2,'light','metal',x,.191,0,(R(0,'light','metal',0,.036,.025,.013),))for x in(.105,-.043))),
'tripleveeplate69':(B(0,'raw','metal',0,0,0,.269,.024,.186,.004),C(1,'accent','metal',((-.108,.032,-.062),(0,.032,-.02),(.108,.032,-.062)),.006),*tuple(C(2,'light','metal',((-.108,.032,z),(0,.032,z+.042),(.108,.032,z)),.006)for z in(-.012,.037))),
'slantedrowcandlestick69':(B(0,'dark','metal',0,0,0,.273,.026,.154),*tuple(P(1,'accent','metal',(x,.026,0),(x,h,0),.014)for x,h in((-.085,.105),(0,.139),(.085,.171))),*tuple(rel(2,'light','metal',x,h,0,(R(0,'light','metal',0,.038,.025,.012),))for x,h in((-.085,.105),(0,.139),(.085,.171)))),
'flareneckjar69':(T(0,'raw','ceramic',((0,.063),(.02,.088),(.071,.114),(.111,.097),(.151,.05),(.18,.077),(.18,.065),(.151,.042),(.025,.051))),R(1,'accent','glaze',.076,.115,.106,.007),R(2,'light','glaze',.174,.079,.065,.006)),
'angularcuprib69':(T(0,'raw','ceramic',((0,.049),(.018,.072),(.085,.095),(.122,.083),(.122,.071),(.084,.082),(.022,.048))),C(1,'accent','ceramic',((.084,.111,0),(.138,.111,0),(.138,.064,0),(.086,.064,0)),.01),*tuple(P(2,'light','glaze',(-.068,.033,z),(-.082,.098,z),.006)for z in(-.03,.03))),
'fourbeadplate69':(T(0,'raw','ceramic',((0,.083),(.018,.085),(.043,.047),(.065,.107),(.084,.14),(.084,.127),(.067,.111),(.045,.054))),R(1,'accent','glaze',.081,.142,.129,.006),*tuple(S(2,'light','glaze',.128*cos(i),.094,.128*sin(i),.013,.011,.013)for i in(0,1.5708,3.1416,4.7124))),
'triplepatchpurse69':(B(0,'raw','cloth',0,0,0,.253,.088,.167,.014),P(1,'accent','cloth',(-.104,.097,0),(.104,.097,0),.008),*tuple(S(2,'light','cloth',x,.097,-.04,.02,.008,.02)for x in(-.065,0,.065))),
'zigweave69':(B(0,'dark','wood',0,0,0,.277,.028,.173),P(0,'raw','wood',(-.115,.028,0),(-.115,.217,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.217,0),.012),*tuple(C(2,'light','cloth',((-.115,y,0),(-.04,y+.026,0),(.04,y-.026,0),(.115,y,0)),.009)for y in(.078,.158))),
'twinthreadspool69':(T(0,'raw','wood',((0,.063),(.019,.08),(.034,.033),(.151,.033),(.168,.078),(.186,.078))),R(1,'accent','cloth',.048,.064,.033,.081),*tuple(P(2,'light','cloth',(-.055,y,.032),(.055,y+.043,.032),.005)for y in(.055,.105))),
'ridgedsquarebook69':(B(0,'raw','cloth',0,0,0,.258,.047,.175,.005),B(1,'dark','wood',0,.047,0,.261,.012,.178,.003),*tuple(P(2,'accent','cloth',(x,.064,-.074),(x,.064,.074),.005)for x in(-.088,.088)),B(2,'light','metal',0,.059,0,.06,.008,.06,.003)),
'tcordwax69':(B(0,'raw','cloth',0,0,0,.268,.032,.18,.004),P(1,'accent','cloth',(-.104,.039,0),(.104,.039,0),.006),P(2,'light','cloth',(0,.042,-.075),(0,.042,0),.005),S(2,'detail','glaze',0,.048,0,.024,.01,.024)),
'slantedregisterstand69':(B(0,'dark','wood',0,0,0,.271,.027,.175),*tuple(P(1,'accent','wood',(x,.027,0),(x*.55,.157,0),.014)for x in(-.109,.109)),B(2,'light','cloth',0,.157,0,.226,.025,.145,.004)),
'doublechevronplanter69':(B(0,'dark','wood',0,0,0,.286,.031,.18),*tuple(C(1,'accent','wood',((x-.058,.041,-.064),(x,.041,.064),(x+.058,.041,-.064)),.008)for x in(-.064,.064)),P(2,'light','wood',(-.138,.044,-.072),(.138,.044,-.072),.008)),
'roundleaftripot69':(T(0,'raw','ceramic',((0,.063),(.021,.088),(.091,.11),(.099,.1),(.099,.085),(.023,.055))),P(1,'accent','wood',(0,.1,0),(0,.21,0),.007),*tuple(P(2,'light','wood',(0,.1,0),(x,.179,0),.007)for x in(-.061,.061)),*tuple(S(2,'detail','cloth',x,y,0,.028,.022,.028)for x,y in((-.061,.188),(0,.218),(.061,.188)))),
'twinlozengetrellis69':(B(0,'dark','wood',0,0,0,.278,.027,.176),P(0,'raw','wood',(-.115,.027,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.027,0),(.115,.219,0),.012),*tuple(P(2,'light','wood',(-.115,y,0),(0,y+.045,0),.007)for y in(.06,.143)),*tuple(P(2,'detail','wood',(0,y+.045,.003),(.115,y,.003),.007)for y in(.06,.143)),*tuple(P(2,'accent','wood',(-.115,y,0),(0,y-.031,0),.007)for y in(.06,.143))),
'centralcutgrainloaf69':(S(0,'raw','wood',0,.055,0,.128,.055,.082),C(1,'accent','wood',((-.09,.092,0),(0,.117,0),(.09,.092,0)),.005),*tuple(S(2,'light','wood',x,.105,.032,.014,.009,.009)for x in(-.044,.044))),
'squarenutcake69':(T(0,'raw','wood',((0,.08),(.019,.114),(.063,.125),(.07,.114))),R(1,'accent','cloth',.07,.116,.099,.009),*tuple(S(2,'light','wood',x,.088,z,.022,.02,.022)for x in(-.042,.042)for z in(-.04,.04))),
'cuptwofruittray69':(B(0,'dark','wood',0,0,0,.295,.032,.209,.005),rel(1,'accent','ceramic',-.077,.032,0,(T(0,'accent','ceramic',((0,.038),(.018,.05),(.066,.058),(.066,.045),(.023,.031))),)),*tuple(S(2,'light','wood',.075,.063,z,.031,.031,.031)for z in(-.044,.044))),
'oblongtabclasp69':(B(0,'raw','cloth',0,0,0,.252,.081,.163,.012),*tuple(P(1,'accent','cloth',(-.104,.089,z),(.104,.089,z),.007)for z in(-.045,.045)),B(2,'light','metal',.034,.095,0,.056,.009,.034,.003)),
'semicirclepurse69':(B(0,'raw','cloth',0,0,0,.265,.093,.167,.013),C(1,'accent','cloth',((-.09,.102,0),(-.05,.112,.054),(.05,.112,.054),(.09,.102,0)),.006),S(2,'light','metal',0,.113,.044,.02,.01,.018)),
'restingfox69':(S(0,'raw','wood',0,.046,0,.101,.046,.054),S(1,'accent','wood',-.094,.067,0,.043,.041,.038),*tuple(S(2,'light','wood',-.095,.111,z,.014,.024,.014)for z in(-.024,.024)),C(2,'detail','wood',((.068,.04,0),(.114,.042,.035),(.149,.051,.035)),.016)),
'rowbeadpin69':(B(0,'raw','metal',0,0,0,.222,.024,.151,.005),S(1,'accent','metal',0,.036,0,.026,.017,.024),*tuple(S(2,'light','glaze',x,.041,0,.023,.019,.023)for x in(-.061,.061))),
'twinarchportico69':(B(0,'dark','wood',0,0,0,.28,.028,.182),*tuple(P(1,'accent','wood',(x,.028,z),(x,.144,z),.012)for x in(-.115,.115)for z in(-.062,.062)),*tuple(C(2,'light','wood',((-.115,.144,z),(0,.212,z),(.115,.144,z)),.01)for z in(-.062,.062)),P(2,'detail','wood',(0,.212,-.062),(0,.212,.062),.01)),
'yarnshuttlebox69':(B(0,'dark','wood',0,0,0,.282,.031,.174),S(1,'accent','cloth',-.071,.077,0,.046,.046,.044),*tuple(S(2,'light','wood',.066,.045,z,.05,.014,.02)for z in(-.042,.042))),
'diaglinenstand69':(B(0,'dark','wood',0,0,0,.277,.028,.176),P(0,'raw','wood',(-.115,.028,0),(-.115,.219,0),.012),P(1,'accent','wood',(.115,.028,0),(.115,.219,0),.012),P(2,'light','wood',(-.115,.085,0),(.115,.191,0),.011),P(2,'detail','wood',(-.115,.219,.006),(.115,.219,.006),.008)),
'cuptwobread69':(B(0,'dark','wood',0,0,0,.294,.033,.209,.005),rel(1,'accent','ceramic',-.074,.033,0,(T(0,'accent','ceramic',((0,.039),(.018,.052),(.063,.058),(.063,.045),(.022,.031))),)),*tuple(S(2,'light','wood',.074,.058,z,.05,.025,.034)for z in(-.048,.048))),
'fourbeamjetty69':(B(0,'dark','wood',0,0,0,.288,.029,.181),*tuple(P(1,'accent','wood',(x,.029,z),(x,.131,z),.013)for x in(-.112,.112)for z in(-.06,.06)),*tuple(P(2,'light','wood',(-.133,.131,z),(.133,.131,z),.012)for z in(-.065,-.022,.022,.065))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petites tables à pied en V', 'vlegtable69', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de coffrets à couvercle à deux arches', 'archedlidcase69', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de poignées tournées à trois filets de bois', 'threefiletgrip69', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de supports pour lampes à double anneau', 'twinringlampstand69', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de plaques en relief à trois bandes en V', 'tripleveeplate69', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de chandeliers à trois coupelles sur un axe incliné', 'slantedrowcandlestick69', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fae2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de pots à col évasé et deux filets ondulés', 'flareneckjar69', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de tasses à anse angulaire et double nervure', 'angularcuprib69', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de plats à pied conique et quatre grains de bord', 'fourbeadplate69', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de bourses à cordon central et trois pièces', 'triplepatchpurse69', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de cadres à tissage à lignes en zigzag', 'zigweave69', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de bobines à double bague et deux brins', 'twinthreadspool69', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de cahiers à couverture nervurée et insigne carré', 'ridgedsquarebook69', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de paquets à corde en T et cachet rond', 'tcordwax69', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de porte-registres à deux jambes obliques', 'slantedregisterstand69', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'f9dee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de jardinières à casiers en deux chevrons', 'doublechevronplanter69', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de pots à feuilles rondes et trois tiges', 'roundleaftripot69', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de treillis à nervures en deux losanges', 'twinlozengetrellis69', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de pains ovales à deux grains et entaille centrale', 'centralcutgrainloaf69', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de petits gâteaux à quatre noix en carré', 'squarenutcake69', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de plateaux avec coupe et deux fruits ronds', 'cuptwofruittray69', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de petits étuis à fermoir oblong et deux brides', 'oblongtabclasp69', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de pochettes à insert en demi-cercle et grain', 'semicirclepurse69', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de figurines de petits renards couchés', 'restingfox69', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de broches à trois perles en rangée', 'rowbeadpin69', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de maquettes de porches à deux cintres et linteau', 'twinarchportico69', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de boîtes à laine et paire de navettes', 'yarnshuttlebox69', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de porte-linges à deux montants et barre oblique', 'diaglinenstand69', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de plateaux de collation avec coupe et deux pains', 'cuptwobread69', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de maquettes de pontons à deux piliers et quatre traverses', 'fourbeamjetty69', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v69:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
