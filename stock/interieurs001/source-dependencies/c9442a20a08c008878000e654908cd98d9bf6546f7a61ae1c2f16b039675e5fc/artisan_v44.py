"""Catalogue 44: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'offsetstair':(
 B(0,'dark','wood',0,0,0,.283,.031,.196),
 P(0,'raw','wood',(-.12,.031,-.078),(-.096,.223,-.045),.014),P(0,'raw','wood',(.12,.031,-.078),(.096,.223,-.045),.014),
 B(1,'accent','wood',0,.073,.049,.239,.026,.097,.004),
 B(2,'light','wood',0,.218,-.044,.24,.026,.107,.005)),
'archdivider':(
 B(0,'raw','wood',0,0,0,.279,.032,.188),
 B(0,'dark','wood',0,.032,-.082,.275,.076,.022),
 C(1,'accent','wood',((-.119,.034,0),(-.074,.119,0),(0,.14,0),(.074,.119,0),(.119,.034,0)),.01),
 B(2,'light','wood',0,.032,.071,.247,.043,.022)),
'archedrest':(
 B(0,'raw','wood',0,0,0,.271,.027,.181),
 C(1,'accent','wood',((-.11,.027,-.068),(-.11,.105,0),(-.11,.027,.068)),.017),
 C(2,'light','wood',((.11,.027,-.068),(.11,.105,0),(.11,.027,.068)),.017)),
'slightcandle':(
 T(0,'raw','metal',((0,.062),(.025,.094),(.042,.069),(.101,.032))),
 P(1,'accent','metal',(0,.10,0),(.064,.153,0),.014),
 F(2,'light','cloth',(.064,.152,0),(.064,.235,0),.023,.022,18)),
'tripodtrivet':(
 B(0,'dark','metal',0,0,0,.247,.02,.172,.004),
 *tuple(P(1,'accent','metal',(0,.021,0),(.086*cos(i*2*pi/3),.038,.086*sin(i*2*pi/3)),.008)for i in range(3)),
 R(2,'light','metal',.039,.111,.096,.008)),
'twistedlamp':(
 T(0,'raw','metal',((0,.064),(.022,.089),(.067,.093),(.114,.069),(.142,.046))),
 R(1,'accent','metal',.141,.053,.039,.008),
 C(2,'light','metal',tuple((.10+.014*cos(i*pi/4),.065+.01*i,.014*sin(i*pi/4))for i in range(10)),.007)),
'shouldervase':(
 T(0,'raw','ceramic',((0,.065),(.021,.097),(.09,.112),(.13,.083),(.143,.065),(.171,.068),(.19,.084),(.191,.069),(.168,.052),(.024,.061))),
 R(1,'accent','glaze',.141,.071,.061,.006),
 R(2,'light','glaze',.186,.084,.074,.005)),
'duostepjug':(
 T(0,'raw','ceramic',((0,.061),(.021,.099),(.084,.113),(.139,.086),(.161,.052),(.163,.041),(.142,.035),(.024,.06))),
 C(1,'accent','ceramic',((-.089,.09,0),(-.144,.116,0),(-.146,.078,0),(-.1,.046,0)),.01),
 C(2,'light','ceramic',((.073,.139,0),(.129,.161,0),(.133,.118,0),(.104,.095,0)),.009)),
'dottedplate':(
 T(0,'raw','ceramic',((0,.094),(.019,.139),(.048,.15),(.053,.15),(.053,.137),(.041,.122),(.018,.087))),
 R(1,'accent','glaze',.051,.15,.142,.004),
 *tuple(S(2,'light','glaze',.112*cos(i*pi/5),.041,.112*sin(i*pi/5),.008,.005,.008)for i in range(10))),
'cordpouch':(
 B(0,'raw','cloth',0,0,0,.248,.082,.177,.015),
 B(1,'accent','cloth',0,.083,0,.24,.021,.168,.006),
 C(2,'light','cloth',((-.067,.107,.035),(-.028,.137,.04),(0,.115,.065),(.035,.136,.04),(.069,.107,.035)),.007)),
'slantloom':(
 B(0,'dark','wood',0,0,0,.279,.026,.172),
 P(0,'raw','wood',(-.11,.026,-.058),(-.07,.19,-.02),.013),P(0,'raw','wood',(.11,.026,-.058),(.07,.19,-.02),.013),
 P(1,'accent','wood',(-.07,.19,-.02),(.07,.19,-.02),.012),
 *tuple(P(2,'light','cloth',(x,.034,.06),(x*.6,.186,-.014),.0035)for x in(-.075,-.04,0,.04,.075))),
'twogathercloth':(
 B(0,'raw','cloth',0,0,0,.279,.026,.145,.005),
 C(1,'accent','cloth',((-.119,.027,-.039),(-.076,.071,-.011),(-.029,.028,.039)),.01),
 C(2,'light','cloth',((.029,.027,.039),(.076,.073,0),(.119,.027,-.039)),.01)),
'tritabbook':(
 B(0,'raw','cloth',0,0,0,.255,.045,.18,.004),
 B(1,'dark','wood',0,.045,0,.27,.013,.189,.003),
 *tuple(B(2,'accent','cloth',.139,.035,z,.024,.009,.021,.002)for z in(-.054,0,.054))),
'mirrorletter':(
 B(0,'raw','cloth',0,0,0,.268,.024,.18),
 B(1,'accent','cloth',-.092,.024,0,.075,.013,.171,.003),
 B(2,'light','cloth',.092,.024,0,.075,.013,.171,.003)),
'stirrupnote':(
 B(0,'dark','wood',0,0,0,.239,.027,.166),
 C(1,'accent','metal',((-.083,.027,0),(-.083,.16,0),(0,.205,0),(.083,.16,0),(.083,.027,0)),.009),
 B(2,'light','cloth',0,.141,.009,.161,.014,.112,.003)),
'crossbraceplanter':(
 B(0,'dark','wood',0,0,0,.266,.028,.176),
 P(0,'raw','wood',(-.11,.028,0),(-.11,.158,0),.012),
 P(0,'raw','wood',(.11,.028,0),(.11,.158,0),.012),
 P(1,'accent','wood',(-.11,.031,0),(.11,.154,0),.008),
 T(2,'light','ceramic',((.157,.068),(.179,.1),(.217,.107),(.224,.10),(.224,.086),(.181,.064)))),
'droopleafpot':(
 T(0,'raw','ceramic',((0,.061),(.021,.092),(.084,.106),(.101,.1),(.101,.087),(.025,.059))),
 C(1,'accent','wood',((0,.1,0),(-.035,.199,0),(-.091,.191,.02),(-.115,.157,.03)),.007),
 S(2,'light','cloth',-.113,.153,.03,.021,.046,.017)),
'uprighttrellis':(
 B(0,'raw','wood',0,0,0,.28,.027,.175),
 P(0,'dark','wood',(-.12,.027,0),(-.12,.23,0),.012),P(0,'dark','wood',(.12,.027,0),(.12,.23,0),.012),
 P(1,'accent','wood',(-.12,.23,0),(.12,.23,0),.01),
 P(2,'light','wood',(0,.027,0),(0,.23,0),.01)),
'pleatedbun':(
 T(0,'raw','wood',((0,.08),(.024,.116),(.068,.13),(.104,.09),(.114,.034))),
 *tuple(C(1,'accent','wood',((.1*cos(i*pi/2),.069,.1*sin(i*pi/2)),(.061*cos(i*pi/2),.103,.061*sin(i*pi/2)),(0,.117,0)),.006)for i in range(4)),
 S(2,'light','ceramic',0,.126,0,.024,.012,.024)),
'seedtart':(
 T(0,'raw','wood',((0,.09),(.026,.13),(.057,.133),(.068,.122))),
 R(1,'light','cloth',.067,.123,.099,.009),
 *tuple(S(2,'accent','ceramic',.081*cos(i*pi/6),.079,.081*sin(i*pi/6),.006,.005,.008)for i in range(12))),
'breadcheese':(
 B(0,'dark','wood',0,0,0,.291,.029,.208,.006),
 S(1,'accent','wood',-.068,.06,0,.053,.031,.052),
 B(2,'light','ceramic',.071,.029,0,.092,.032,.082,.007)),
'slantstrapcase':(
 B(0,'raw','cloth',0,0,0,.274,.087,.151,.009),
 B(1,'accent','cloth',0,.087,0,.268,.02,.142,.004),
 P(2,'light','cloth',(-.101,.113,-.052),(.1,.113,.052),.009)),
'twoflapbag':(
 B(0,'raw','cloth',0,0,0,.25,.102,.168,.015),
 B(1,'accent','cloth',-.063,.102,0,.111,.029,.154,.006),
 B(2,'light','cloth',.065,.102,0,.109,.029,.154,.006)),
'rabbit':(
 S(0,'raw','wood',0,.063,0,.069,.063,.052),
 S(1,'accent','wood',.025,.146,0,.048,.045,.041),
 C(2,'light','wood',((.007,.178,-.02),(-.005,.228,-.028),(-.023,.263,-.028)),.013),
 C(2,'light','wood',((.039,.178,.02),(.056,.23,.025),(.077,.25,.03)),.013)),
'trileafpin':(
 B(0,'raw','metal',0,0,0,.189,.026,.137,.005),
 R(1,'accent','metal',.026,.041,.03,.006),
 *tuple(S(2,'light','glaze',.049*cos(i*2*pi/3),.045,.049*sin(i*2*pi/3),.032,.013,.018)for i in range(3))),
'bridgeornament':(
 B(0,'dark','wood',0,0,0,.29,.027,.182),
 P(0,'raw','wood',(-.11,.027,-.052),(-.11,.104,-.052),.013),P(0,'raw','wood',(.11,.027,.052),(.11,.104,.052),.013),
 C(1,'accent','wood',((-.132,.103,0),(0,.146,0),(.132,.103,0)),.018),
 P(2,'light','wood',(-.112,.166,-.05),(.112,.166,-.05),.009)),
'threadbox':(
 B(0,'dark','wood',0,0,0,.286,.03,.176),
 B(1,'accent','wood',0,.03,0,.022,.069,.155),
 S(2,'light','cloth',-.071,.072,0,.043,.042,.044),
 F(2,'detail','cloth',(.07,.031,0),(.07,.101,0),.031,.029,16)),
'angledlinen':(
 B(0,'dark','wood',0,0,0,.283,.028,.179),
 P(0,'raw','wood',(-.12,.028,0),(-.08,.22,0),.013),
 P(1,'accent','wood',(.12,.028,0),(.08,.22,0),.013),
 P(2,'light','wood',(-.08,.22,0),(.08,.22,0),.012)),
'dishjugmeal':(
 B(0,'dark','wood',0,0,0,.295,.029,.21,.006),
 rel(1,'accent','ceramic',-.069,.029,0,(T(0,'accent','ceramic',((0,.041),(.015,.056),(.043,.061),(.044,.048),(.016,.03))),)),
 rel(2,'light','ceramic',.07,.029,0,(T(0,'light','ceramic',((0,.035),(.019,.049),(.081,.042),(.102,.033),(.102,.024),(.02,.026))),))),
'arborornament':(
 B(0,'dark','wood',0,0,0,.28,.027,.176),
 *tuple(P(0,'raw','wood',(x,.027,z),(x,.19,z),.01)for x in(-.11,.11)for z in(-.065,.065)),
 P(1,'accent','wood',(-.11,.19,-.065),(.11,.19,-.065),.012),
 P(2,'light','wood',(-.11,.19,.065),(.11,.19,.065),.012),
 *tuple(P(2,'light','wood',(x,.206,-.065),(x,.206,.065),.008)for x in(-.09,-.03,.03,.09))),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits escabeaux à étage décalé', 'offsetstair', ('53363f', 'bfbd85', '9c7564', 'baa069', 'd8bdb8', '829862'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites boîtes à séparation arquée', 'archdivider', ('774842', 'cfc194', '899f9e', 'd0b169', 'eccacd', '92ad7f'), 'sorting'),
 ('wood', 'Maison-atelier de montage des petits repose-plats à deux arches', 'archedrest', ('765261', 'd9dab4', 'cca396', 'd4ba96', 'f2dedd', 'a0bd88'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits chandeliers à branche oblique', 'slightcandle', ('4c2c3b', 'b6ad94', '96796d', 'b7a975', 'dfbeb9', '748e72'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à trois tiges', 'tripodtrivet', ('5c3650', 'bec5a8', '8b9da6', 'ccaf7d', 'e9cad6', '8eb281'), 'fitting'),
 ('metal', 'Maison-atelier de montage de lampes à poignée torsadée', 'twistedlamp', ('685665', 'dbd5b7', 'cb918b', 'd0bfa1', 'fddfe1', '96b490'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à épaule creusée', 'shouldervase', ('653b40', 'bdbfa1', '7c9279', 'c7a572', 'dcbbc7', '7c9e6d'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage de pots à deux anses étagées', 'duostepjug', ('664a58', 'd0cca8', 'af7c87', 'c5b392', 'ebd8d2', '9aae75'), 'drying'),
 ('ceramic', 'Maison-atelier de peinture de petites coupelles à liseré en pointillés', 'dottedplate', ('8a585a', 'dcd0b3', '91b7bd', 'dbc78a', 'fcdedc', '9bb48e'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des pochettes à boucle de cordon', 'cordpouch', ('592d57', 'babda7', '86719f', 'b89b97', 'dcc0ca', '889c6e'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des petits métiers à cadre oblique', 'slantloom', ('6b4259', 'd1c5ac', 'b8818c', 'cab097', 'f8cecf', '90a27f'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à double fronce', 'twogathercloth', ('6f556f', 'd5e3cc', '99aec3', 'd9c0ae', 'f9e2ec', '9fc48e'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à trois onglets', 'tritabbook', ('533b3f', 'c4bd95', 'a47477', 'b0a87b', 'dfc5bc', '809768'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats en miroir', 'mirrorletter', ('6d3d4b', 'ccc29f', '81a0a9', 'd0b070', 'efcbce', '8da77a'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur étrier', 'stirrupnote', ('705062', 'ddd9af', 'c3aa92', 'd4be8d', 'fce1de', 'b0bd85'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vases à traverses croisées', 'crossbraceplanter', ('584d49', 'bac79c', '6a916f', 'b8af6c', 'dec4c5', '77976e'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles retombantes', 'droopleafpot', ('5e5a5f', 'c7dfa8', '919aa4', 'c3b486', 'e0d9da', '8dac75'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages à branche centrale', 'uprighttrellis', ('6f6a67', 'd9e2bb', 'bfa79f', 'c9d19d', 'fde8dd', '9db387'), 'sorting'),
 ('food', 'Maison-atelier de préparation des brioches à quatre plis', 'pleatedbun', ('6c2e3c', 'c5b983', 'bc8e6c', 'cf9c56', 'e4c3c3', '89a368'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à liseré de graines', 'seedtart', ('7b4b4b', 'dbc98d', 'b18788', 'd4b56f', 'f9d3cc', '9fa97a'), 'sorting'),
 ('food', 'Maison-atelier de présentation des plats à pain et tranche de fromage', 'breadcheese', ('84515b', 'deddb2', 'c08c8f', 'e5c286', 'fad8df', 'a0be8c'), 'assembly'),
 ('leather', 'Maison-atelier de montage des étuis à bride oblique', 'slantstrapcase', ('4c313e', 'bab47f', 'a06d6a', 'b6976b', 'd9c5bf', '849861'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à rabat en lanières', 'twoflapbag', ('6c4045', 'ccb797', '8d9eab', 'c6b074', 'f1ccc8', '90a87e'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits lapins à deux oreilles courbes', 'rabbit', ('6f4a62', 'd7d6a9', 'd29b85', 'd2b78b', 'f5e2df', '9eb786'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à trois feuilles fines', 'trileafpin', ('67403e', 'c1bc8e', '908077', 'bbad66', 'e7c3ba', '879569'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petites maquettes de pont à poutres', 'bridgeornament', ('703954', 'c7c69f', 'ab838c', 'd2aa74', 'efccd9', '8eae7d'), 'assembly'),
 ('home', 'Maison-atelier de montage des boîtes à fil et pelotes compartimentées', 'threadbox', ('6a686c', 'dbeabe', '98a5bb', 'c7cba6', 'f7eae7', 'a0b68a'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-linges en aisselle', 'angledlinen', ('5e363f', 'bab798', '97817a', 'bea471', 'ddbdc1', '7ea16e'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec coupelle et cruche', 'dishjugmeal', ('644651', 'cbca95', '8d9cae', 'c3ae78', 'ead8ce', '93a673'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de tonnelle', 'arborornament', ('835356', 'dad1a7', 'c29f8f', 'ddc581', 'fcd9d9', '9fb28d'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v44:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
