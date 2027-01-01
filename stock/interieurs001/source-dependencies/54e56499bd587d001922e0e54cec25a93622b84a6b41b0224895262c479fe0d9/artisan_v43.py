"""Catalogue 43: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'cookstand':(
 B(0,'dark','wood',0,0,0,.273,.026,.188),
 P(0,'raw','wood',(-.10,.026,-.058),(-.10,.173,.045),.012),
 P(0,'raw','wood',(.10,.026,-.058),(.10,.173,.045),.012),
 B(1,'accent','wood',0,.17,.047,.242,.029,.10,.005),
 P(2,'light','wood',(-.11,.083,-.045),(.11,.083,-.045),.011)),
'diagcaddy':(
 B(0,'dark','wood',0,0,0,.278,.031,.194),
 B(0,'raw','wood',0,.031,-.084,.278,.083,.024),
 B(1,'accent','wood',-.128,.031,0,.022,.083,.166),
 P(2,'light','wood',(-.109,.064,-.07),(.105,.064,.071),.012)),
'bowlrest':(
 B(0,'raw','wood',0,0,0,.267,.029,.176),
 C(1,'accent','wood',((-.119,.029,0),(-.076,.067,0),(-.045,.123,0)),.017),
 C(1,'accent','wood',((.119,.029,0),(.076,.067,0),(.045,.123,0)),.017),
 T(2,'light','ceramic',((.119,.051),(.14,.098),(.175,.118),(.18,.115),(.177,.102),(.14,.053)))),
'keyhook':(
 B(0,'dark','metal',0,0,0,.271,.025,.121,.005),
 P(0,'raw','metal',(-.104,.025,0),(-.104,.184,0),.011),
 P(1,'accent','metal',(-.104,.182,0),(.104,.182,0),.011),
 *tuple(C(2,'light','metal',((x,.181,0),(x,.145,.022),(x,.125,.043),(x,.144,.059)),.006)for x in(-.069,0,.069))),
'ringtrivet':(
 B(0,'dark','metal',0,0,0,.281,.022,.182,.005),
 rel(1,'accent','metal',-.083,.021,0,(R(0,'accent','metal',0,.047,.033,.011),)),
 rel(1,'accent','metal',.083,.021,0,(R(0,'accent','metal',0,.047,.033,.011),)),
 R(2,'light','metal',.021,.067,.053,.012)),
'flatcandle':(
 T(0,'raw','metal',((0,.061),(.022,.095),(.042,.065),(.12,.029),(.133,.047))),
 B(1,'accent','metal',.078,.025,0,.108,.022,.035,.005),
 F(2,'light','cloth',(0,.132,0),(0,.213,0),.026,.024,18)),
'flarelipvase':(
 T(0,'raw','ceramic',((0,.06),(.02,.086),(.075,.111),(.136,.07),(.178,.063),(.199,.09),(.201,.087),(.20,.072),(.177,.05),(.025,.056))),
 R(1,'accent','glaze',.133,.075,.066,.007),
 R(2,'light','glaze',.197,.09,.078,.004)),
'archjug':(
 T(0,'raw','ceramic',((0,.067),(.023,.096),(.098,.113),(.15,.077),(.169,.053),(.169,.04),(.149,.032),(.026,.06))),
 C(1,'accent','ceramic',((.08,.136,0),(.144,.17,0),(.16,.103,0),(.11,.05,0)),.01),
 R(2,'light','glaze',.104,.113,.105,.006)),
'tripledishdot':(
 T(0,'raw','ceramic',((0,.098),(.019,.142),(.046,.148),(.051,.146),(.051,.131),(.039,.12),(.018,.087))),
 R(1,'accent','glaze',.047,.149,.14,.006),
 *tuple(S(2,'light','glaze',.064*cos(i*2*pi/3),.028,.064*sin(i*2*pi/3),.015,.009,.017)for i in range(3))),
'cornerpad':(
 B(0,'raw','cloth',0,0,0,.26,.078,.186,.018),
 C(1,'accent','cloth',((-.105,.079,-.069),(-.076,.108,-.056),(-.051,.083,-.09)),.009),
 C(2,'light','cloth',((-.076,.108,-.056),(-.096,.125,-.10),(-.127,.106,-.083)),.006)),
'hangingbobbin':(
 B(0,'dark','wood',0,0,0,.276,.027,.175),
 P(0,'raw','wood',(-.111,.027,0),(-.111,.21,0),.014),
 P(0,'raw','wood',(.111,.027,0),(.111,.21,0),.014),
 P(1,'accent','wood',(-.111,.21,0),(.111,.21,0),.014),
 F(2,'light','cloth',(0,.108,0),(0,.192,0),.033,.033,16)),
'oppositeribbon':(
 B(0,'raw','cloth',0,0,0,.269,.026,.14,.005),
 C(1,'accent','cloth',((-.108,.026,0),(-.128,.074,.026),(-.077,.093,.044),(-.037,.044,0)),.008),
 C(2,'light','cloth',((.031,.026,0),(.087,.077,-.04),(.132,.066,-.02),(.11,.027,0)),.007)),
'loopbook':(
 B(0,'raw','cloth',0,0,0,.253,.049,.177,.004),
 B(1,'dark','wood',0,.049,0,.27,.013,.188,.003),
 C(2,'accent','cloth',((.115,.063,-.024),(.151,.062,-.01),(.154,.063,.029),(.117,.063,.039)),.005)),
'obliquefold':(
 B(0,'raw','cloth',0,0,0,.27,.023,.174),
 P(1,'accent','cloth',(-.101,.027,-.062),(.09,.027,.064),.009),
 F(2,'light','glaze',(.021,.031,.021),(.021,.043,.021),.018,.017,16)),
'noteclip':(
 B(0,'dark','wood',0,0,0,.24,.028,.159),
 P(0,'raw','wood',(0,.028,0),(0,.145,-.038),.014),
 B(1,'accent','cloth',0,.144,-.038,.232,.017,.127,.003),
 P(2,'light','metal',(-.044,.161,-.011),(.044,.161,-.011),.006)),
'lowplanterstand':(
 B(0,'dark','wood',0,0,0,.252,.024,.18),
 P(0,'raw','wood',(-.096,.024,0),(-.096,.128,0),.015),
 P(1,'accent','wood',(.096,.024,0),(.096,.128,0),.015),
 P(1,'accent','wood',(-.096,.063,0),(.096,.063,0),.012),
 T(2,'light','ceramic',((.127,.079),(.15,.102),(.205,.11),(.214,.1),(.214,.087),(.151,.07)))),
'narrowleafpot':(
 T(0,'raw','ceramic',((0,.06),(.021,.091),(.082,.104),(.10,.097),(.10,.085),(.024,.059))),
 P(1,'accent','wood',(0,.099,0),(-.018,.226,0),.008),
 S(1,'light','cloth',-.04,.177,.011,.021,.063,.015),
 S(2,'detail','cloth',.027,.202,-.01,.018,.055,.013)),
'crossplantframe':(
 B(0,'raw','wood',0,0,0,.285,.028,.18),
 P(0,'dark','wood',(-.118,.028,0),(-.118,.215,0),.014),
 P(0,'dark','wood',(.118,.028,0),(.118,.215,0),.014),
 P(1,'accent','wood',(-.118,.035,0),(.118,.21,0),.008),
 P(2,'light','wood',(.118,.035,0),(-.118,.21,0),.008)),
'ringloaf':(
 B(0,'dark','wood',0,0,0,.278,.026,.18,.006),
 R(1,'accent','wood',.025,.089,.04,.045),
 *tuple(S(2,'light','ceramic',.068*cos(i*pi/2),.079,.068*sin(i*pi/2),.01,.008,.01)for i in range(4))),
'triplestart':(
 T(0,'raw','wood',((0,.082),(.025,.126),(.058,.129),(.079,.111))),
 *tuple(P(1,'accent','wood',(0,.08,0),(.095*cos(i*2*pi/3),.08,.095*sin(i*2*pi/3)),.004)for i in range(3)),
 S(2,'light','ceramic',0,.092,0,.024,.014,.024)),
'twinbowlmeal':(
 B(0,'dark','wood',0,0,0,.29,.03,.21,.005),
 rel(1,'accent','ceramic',-.069,.029,-.035,(T(0,'accent','ceramic',((0,.032),(.013,.05),(.052,.055),(.052,.043),(.016,.029))),)),
 rel(1,'light','ceramic',.069,.029,-.035,(T(0,'light','ceramic',((0,.031),(.013,.052),(.056,.057),(.056,.045),(.017,.027))),)),
 S(2,'detail','ceramic',0,.055,.065,.028,.025,.027)),
'crossstrapcase':(
 B(0,'raw','cloth',0,0,0,.274,.083,.149,.009),
 P(1,'accent','cloth',(-.10,.09,-.057),(.1,.09,.057),.008),
 P(2,'light','cloth',(.10,.105,-.057),(-.1,.105,.057),.008)),
'twinpocketpurse':(
 B(0,'raw','cloth',0,0,0,.264,.098,.174,.015),
 B(1,'accent','cloth',-.065,.062,.073,.11,.057,.036,.006),
 B(2,'light','cloth',.065,.062,.073,.11,.057,.036,.006)),
'spreadbird':(
 S(0,'raw','wood',0,.055,0,.049,.055,.072),
 S(1,'accent','wood',0,.116,-.041,.034,.037,.036),
 S(2,'light','wood',-.075,.073,0,.075,.022,.038),
 S(2,'light','wood',.075,.073,0,.075,.022,.038)),
'starpin':(
 B(0,'raw','metal',0,0,0,.19,.026,.133,.005),
 R(1,'accent','metal',.026,.054,.04,.006),
 *tuple(P(2,'light','glaze',(.024*cos(i*2*pi/5),.042,.024*sin(i*2*pi/5)),(.069*cos(i*2*pi/5),.042,.069*sin(i*2*pi/5)),.006)for i in range(5))),
'gateornament':(
 B(0,'dark','wood',0,0,0,.29,.028,.175),
 P(0,'raw','wood',(-.116,.028,0),(-.116,.212,0),.014),
 P(0,'raw','wood',(.116,.028,0),(.116,.212,0),.014),
 P(1,'accent','wood',(-.116,.18,0),(.116,.18,0),.011),
 P(2,'light','wood',(-.102,.045,0),(.102,.166,0),.009)),
'woollidbox':(
 B(0,'dark','wood',0,0,0,.28,.031,.177),
 B(0,'raw','wood',0,.031,-.078,.28,.085,.023),
 S(1,'accent','cloth',0,.078,0,.05,.047,.048),
 B(2,'light','wood',0,.126,0,.282,.024,.18,.004)),
'curvedtowelladder':(
 B(0,'dark','wood',0,0,0,.28,.029,.181),
 P(0,'raw','wood',(-.111,.029,0),(-.111,.222,0),.012),
 P(0,'raw','wood',(.111,.029,0),(.111,.222,0),.012),
 C(1,'accent','wood',((-.111,.097,0),(0,.102,.017),(.111,.097,0)),.009),
 C(2,'light','wood',((-.111,.19,0),(0,.198,.02),(.111,.19,0)),.009)),
'duocupmeal':(
 B(0,'dark','wood',0,0,0,.293,.029,.213,.005),
 rel(1,'accent','ceramic',-.076,.029,-.035,(T(0,'accent','ceramic',((0,.028),(.014,.035),(.078,.042),(.079,.032),(.016,.021))),)),
 rel(2,'light','ceramic',.077,.029,-.035,(T(0,'light','ceramic',((0,.028),(.014,.034),(.068,.045),(.068,.033),(.017,.022))),)),
 B(2,'detail','wood',0,.029,.055,.093,.034,.06,.008)),
'railbenchmodel':(
 B(0,'dark','wood',0,0,0,.284,.029,.182),
 P(0,'raw','wood',(-.11,.028,-.057),(-.11,.14,-.057),.013),
 P(0,'raw','wood',(.11,.028,-.057),(.11,.14,-.057),.013),
 B(1,'accent','wood',0,.114,0,.28,.023,.174,.005),
 P(2,'light','wood',(-.11,.21,-.062),(.11,.21,-.062),.012),
 P(2,'dark','wood',(-.11,.137,-.062),(-.11,.21,-.062),.009),
 P(2,'dark','wood',(.11,.137,-.062),(.11,.21,-.062),.009)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits lutrins de cuisine à appui incliné', 'cookstand', ('533442', 'bdc086', '9f7663', 'bb9f66', 'd7baba', '7f9a62'), 'fitting'),
 ('wood', 'Maison-atelier de fabrication des petites caisses à séparation diagonale', 'diagcaddy', ('744a42', 'd1c192', '899da1', 'ceb46a', 'efcbcc', '93ac7c'), 'sorting'),
 ('wood', 'Maison-atelier de montage de petits porte-bols à deux pieds évasés', 'bowlrest', ('77515e', 'd8d7b6', 'c9a596', 'd6ba94', 'f2dce0', '9ec089'), 'lathe'),
 ('metal', 'Maison-atelier de montage de petits porte-clefs à patère triple', 'keyhook', ('4a2f3c', 'b9ae93', '97786a', 'b6a677', 'dcc0b9', '768e70'), 'anvil'),
 ('metal', 'Maison-atelier de montage de dessous-de-plat à trois anneaux', 'ringtrivet', ('5e364e', 'bec3ab', '89a0a7', 'cfb07c', 'eac9d3', '8daf83'), 'fitting'),
 ('metal', 'Maison-atelier de montage de bougeoirs à poignée plate', 'flatcandle', ('675367', 'd8d7b7', 'cd9189', 'd0bda4', 'fbe2e2', '99b58f'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à lèvres évasées', 'flarelipvase', ('683c3f', 'bebe9e', '7b8f7b', 'c4a772', 'debbc5', '7c9c70'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petits pots à poignée en arc', 'archjug', ('66485b', 'cecfa9', 'b27d86', 'c6b28f', 'ead5d4', '97b075'), 'drying'),
 ('ceramic', 'Maison-atelier de peinture de petites coupelles à trois motifs', 'tripledishdot', ('875a5a', 'ded0b1', '91b5c0', 'd9ca8b', 'ffdfdb', '9cb38b'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à nœud d’angle', 'cornerpad', ('5a2c54', 'b9baa9', '83739f', 'ba9b95', 'dcbecd', '869f6f'), 'fitting'),
 ('cloth', 'Maison-atelier de montage des petits cadres à bobine suspendue', 'hangingbobbin', ('69455a', 'd4c6ab', 'b98089', 'c9ad99', 'f5d0cf', '92a27d'), 'loom'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle opposée', 'oppositeribbon', ('71556d', 'd5e1cf', '97b1c4', 'dcc1ad', 'fae1e9', '9ec190'), 'drying'),
 ('paper', 'Maison-atelier de montage des carnets à boucle latérale', 'loopbook', ('523841', 'c1bf95', 'a67475', 'b0a67e', 'ddc8bd', '839867'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabats obliques', 'obliquefold', ('703e4a', 'cdc19c', '809dab', 'cdb270', 'f1cbcc', '8da57d'), 'sorting'),
 ('paper', 'Maison-atelier de montage des petits supports de notes sur pince', 'noteclip', ('704e65', 'dbdcb0', 'c6ab91', 'd5bd8a', 'fbdee0', 'adbf85'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de vases à entretoise basse', 'lowplanterstand', ('554f49', 'bcc79a', '6a8f72', 'b6b26d', 'e1c5c4', '78966b'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles étroites', 'narrowleafpot', ('5f595c', 'c6dcaa', '8e9ca4', 'c5b484', 'e0d7dd', '8baf76'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des petits treillages en croix', 'crossplantframe', ('6d6d68', 'dce3ba', 'c0a69c', 'c8ce9f', 'faeadd', '9fb385'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains en couronne', 'ringloaf', ('6e2e3a', 'c5b786', 'ba916d', 'd29d55', 'e5c2c0', '88a06a'), 'drying'),
 ('food', 'Maison-atelier de préparation des tartes à trois tranches', 'triplestart', ('7a484d', 'd8cb8d', 'b38786', 'd4b372', 'f7d6cd', 'a2aa79'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits plats à deux bols et fruits', 'twinbowlmeal', ('87525a', 'dfdcaf', 'bf8991', 'e2c486', 'fcd8dd', 'a0bc8f'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petits étuis à bride croisée', 'crossstrapcase', ('4c2f41', 'b8b780', 'a36e69', 'b79668', 'd8c2c1', '819a61'), 'fitting'),
 ('leather', 'Maison-atelier de montage des sacoches à double poche', 'twinpocketpurse', ('694245', 'ceb795', '8d9cae', 'c4b375', 'f4cdc7', '91a77b'), 'sorting'),
 ('decor', 'Maison-atelier de sculpture des petits oiseaux à ailes étendues', 'spreadbird', ('70495f', 'd6d3ab', 'cf9d85', 'd4b789', 'f5e0e2', '9cba87'), 'lathe'),
 ('decor', 'Maison-atelier de montage des broches à petit motif étoilé', 'starpin', ('65433f', 'c4bd8d', '917f74', 'baaa68', 'e4c5ba', '899567'), 'fitting'),
 ('decor', 'Maison-atelier de montage des petits modèles de barrières à croisillon', 'gateornament', ('723952', 'c7c4a2', 'a9868d', 'd5ab73', 'f0cbd6', '8dab7f'), 'assembly'),
 ('home', 'Maison-atelier de montage des petites boîtes à laine et couvercle', 'woollidbox', ('69656e', 'd8ecbe', '9aa5b9', 'c7c9a9', 'f5ede8', 'a3b789'), 'sorting'),
 ('home', 'Maison-atelier de montage des petits porte-serviettes à traverses courbes', 'curvedtowelladder', ('61373e', 'bbb695', '967e7c', 'bba671', 'dfbdbf', '7e9f71'), 'assembly'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec deux gobelets', 'duocupmeal', ('644454', 'c9cd96', '909dad', 'c4ad75', 'e9d5d0', '90a873'), 'assembly'),
 ('decor', 'Maison-atelier de fabrication des petites maquettes de banc à balustrade', 'railbenchmodel', ('805556', 'dcd1a5', 'c29d92', 'dbc882', 'ffdad8', 'a0b18a'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v43:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
