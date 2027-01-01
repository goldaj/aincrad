"""Catalogue 39: distinct authored recipe data using V23 geometry grammar.
Three actual assembly stages per role, V18 scene foundation frozen.
"""
import artisan_v1 as a
import artisan_v18 as foundation
from artisan_v23 import B,T,R,P,S,C,F,rel,build_recipe,_validate
from math import sin,cos,pi
_previous_item=foundation.item
RECIPES={
'slantarmbench':(
 B(0,'dark','wood',0,0,0,.285,.034,.18),
 B(0,'raw','wood',-.11,.033,0,.037,.092,.146),
 B(0,'raw','wood',.11,.033,0,.037,.092,.146),
 B(1,'accent','wood',0,.125,0,.28,.029,.16),
 P(2,'light','wood',(-.11,.154,-.06),(-.11,.228,.045),.016),
 P(2,'light','wood',(.11,.154,-.06),(.11,.228,.045),.016)),
'inktrayturn':(
 T(0,'raw','wood',((0,.068),(.023,.096),(.041,.045),(.10,.033),(.13,.058),(.135,.057))),
 R(1,'accent','wood',.134,.071,.053,.009),
 rel(2,'light','ceramic',0,.143,0,(T(0,'light','ceramic',((0,.04),(.016,.052),(.056,.059),(.056,.048),(.018,.031))),))),
'crosscaddy':(
 B(0,'dark','wood',0,0,0,.287,.035,.198),
 B(0,'raw','wood',-.13,.034,0,.026,.097,.19),
 B(0,'raw','wood',.13,.034,0,.026,.097,.19),
 B(1,'accent','wood',0,.034,-.082,.25,.097,.025),
 B(2,'light','wood',0,.034,.028,.25,.085,.025)),
'nailpull':(
 B(0,'raw','metal',0,0,0,.221,.024,.095,.006),
 F(1,'accent','metal',(-.068,.024,0),(-.068,.045,0),.026,.026,16),
 F(1,'accent','metal',(.068,.024,0),(.068,.045,0),.026,.026,16),
 P(2,'light','metal',(-.068,.052,0),(.068,.052,0),.011)),
'crossfoottray':(
 B(0,'dark','metal',0,0,0,.214,.025,.146,.006),
 P(1,'accent','metal',(-.081,.025,-.054),(.081,.091,.054),.013),
 P(1,'accent','metal',(.081,.025,-.054),(-.081,.091,.054),.013),
 B(2,'light','metal',0,.089,0,.23,.019,.164,.006)),
'steppedcandle':(
 T(0,'raw','metal',((0,.075),(.024,.095),(.043,.047),(.091,.035),(.106,.06))),
 T(1,'accent','metal',((.105,.057),(.129,.05),(.15,.024),(.158,.04))),
 F(2,'light','ceramic',(0,.158,0),(0,.242,0),.024,.022,20)),
'twotonelip':(
 T(0,'raw','ceramic',((0,.069),(.024,.099),(.102,.117),(.143,.071),(.174,.05),(.188,.062),(.188,.048),(.171,.039),(.026,.058))),
 R(1,'accent','glaze',.157,.068,.058,.008),
 R(2,'light','glaze',.183,.063,.051,.008)),
'ringhandlebowl':(
 T(0,'raw','ceramic',((0,.073),(.023,.109),(.068,.13),(.082,.13),(.082,.118),(.068,.112),(.024,.064))),
 rel(1,'accent','ceramic',-.133,.052,0,(R(0,'accent','ceramic',0,.026,.017,.007),)),
 rel(2,'light','ceramic',.133,.052,0,(R(0,'light','ceramic',0,.026,.017,.007),))),
'midridgepot':(
 T(0,'raw','ceramic',((0,.075),(.022,.101),(.098,.118),(.119,.112),(.15,.084),(.174,.078),(.174,.065),(.148,.072),(.025,.064))),
 R(1,'accent','glaze',.098,.119,.109,.009),
 R(2,'light','glaze',.121,.111,.103,.007)),
'threebuttonpad':(
 B(0,'raw','cloth',0,0,0,.282,.038,.20,.012),
 S(1,'accent','cloth',0,.047,0,.12,.021,.085,22,10),
 S(2,'light','cloth',-.06,.064,0,.012,.007,.012),
 S(2,'light','cloth',0,.069,0,.012,.007,.012),
 S(2,'light','cloth',.06,.064,0,.012,.007,.012)),
'sideloopweave':(
 B(0,'raw','cloth',0,0,0,.288,.024,.166,.008),
 C(1,'accent','cloth',((-.113,.028,-.047),(-.071,.041,-.015),(-.04,.028,-.047),(.04,.028,-.047),(.071,.041,-.015),(.113,.028,-.047)),.005),
 C(2,'light','cloth',((-.113,.028,.047),(-.071,.041,.015),(-.04,.028,.047),(.04,.028,.047),(.071,.041,.015),(.113,.028,.047)),.005)),
'twindiskspool':(
 F(0,'raw','wood',(0,0,0),(0,.027,0),.087,.087,24),
 F(1,'accent','cloth',(0,.027,0),(0,.133,0),.045,.045,24),
 F(2,'light','wood',(0,.133,0),(0,.16,0),.085,.085,24)),
'hangingtabbook':(
 B(0,'dark','cloth',0,0,0,.278,.017,.195,.004),
 B(0,'raw','cloth',0,.017,0,.25,.043,.175,.004),
 B(1,'accent','cloth',0,.06,0,.278,.016,.195,.004),
 P(2,'light','cloth',(.064,.061,.084),(.064,.042,.125),.004)),
'doublecrossletter':(
 B(0,'raw','cloth',0,0,0,.268,.017,.184,.004),
 B(1,'accent','cloth',-.061,.017,-.02,.12,.012,.14,.003),
 B(2,'light','cloth',.061,.017,-.02,.12,.012,.14,.003),
 P(2,'detail','cloth',(-.105,.033,-.065),(.105,.033,.065),.0035)),
'laddercards':(
 B(0,'dark','wood',0,0,0,.28,.034,.19),
 P(0,'raw','wood',(-.108,.033,-.063),(-.108,.18,.045),.017),
 P(0,'raw','wood',(.108,.033,-.063),(.108,.18,.045),.017),
 P(1,'accent','wood',(-.108,.09,-.02),(.108,.09,-.02),.011),
 P(2,'light','wood',(-.108,.14,.02),(.108,.14,.02),.011),
 B(2,'light','cloth',0,.142,.037,.16,.043,.008,.002)),
'doublearchplant':(
 B(0,'dark','wood',0,0,0,.278,.034,.18),
 C(1,'accent','wood',((-.108,.033,-.045),(-.079,.17,-.045),(0,.213,-.045),(.079,.17,-.045),(.108,.033,-.045)),.009),
 C(2,'light','wood',((-.108,.033,.045),(-.079,.17,.045),(0,.213,.045),(.079,.17,.045),(.108,.033,.045)),.009)),
'asymleafcup':(
 T(0,'raw','ceramic',((0,.065),(.022,.091),(.108,.102),(.122,.101),(.122,.088),(.106,.089),(.023,.055))),
 P(1,'accent','wood',(0,.054,0),(-.026,.187,0),.005),
 S(2,'light','cloth',-.051,.167,0,.028,.016,.02),
 S(2,'detail','cloth',-.006,.184,.015,.025,.014,.02)),
'threepostplanter':(
 B(0,'dark','wood',0,0,0,.288,.034,.20),
 B(0,'raw','wood',-.13,.033,0,.026,.074,.19),
 B(0,'raw','wood',.13,.033,0,.026,.074,.19),
 P(1,'accent','wood',(-.08,.106,-.035),(-.08,.182,-.035),.008),
 P(1,'accent','wood',(.08,.106,-.035),(.08,.182,-.035),.008),
 P(2,'light','wood',(0,.034,.05),(0,.213,.05),.008)),
'quadbun':(
 S(0,'raw','ceramic',-.063,.041,-.035,.059,.041,.043,22,10),
 S(0,'raw','ceramic',.063,.041,-.035,.059,.041,.043,22,10),
 S(1,'accent','ceramic',-.063,.041,.035,.059,.041,.043,22,10),
 S(2,'light','ceramic',.063,.041,.035,.059,.041,.043,22,10)),
'fruittrimcake':(
 F(0,'raw','ceramic',(0,0,0),(0,.031,0),.105,.107,26),
 R(1,'accent','ceramic',.03,.099,.085,.009),
 S(2,'light','ceramic',-.066,.041,0,.021,.012,.02),
 S(2,'detail','ceramic',.066,.041,0,.021,.012,.02),
 S(2,'light','ceramic',0,.041,.066,.02,.012,.021)),
'berryshavebowl':(
 T(0,'raw','ceramic',((0,.072),(.02,.104),(.058,.132),(.068,.13),(.068,.119),(.056,.108),(.02,.062))),
 S(1,'accent','ceramic',-.045,.059,0,.029,.025,.028),
 S(1,'accent','ceramic',.045,.059,0,.029,.025,.028),
 P(2,'light','ceramic',(-.027,.058,.043),(.027,.058,.043),.008)),
'sidefoldcase':(
 B(0,'raw','cloth',0,0,0,.276,.047,.193,.012),
 B(1,'accent','cloth',-.067,.047,.033,.12,.022,.104,.007),
 B(2,'light','cloth',.067,.047,.033,.12,.022,.104,.007)),
'stitchbandcase':(
 B(0,'raw','cloth',0,0,0,.269,.046,.202,.012),
 B(1,'accent','cloth',0,.046,-.042,.25,.022,.104,.007),
 P(2,'light','cloth',(-.11,.073,-.073),(.11,.073,-.073),.004),
 P(2,'light','cloth',(-.11,.073,-.031),(.11,.073,-.031),.004)),
'slanthandlebox':(
 B(0,'dark','cloth',0,0,0,.266,.046,.194,.012),
 B(1,'accent','cloth',0,.046,0,.247,.033,.174,.011),
 C(2,'light','cloth',((-.071,.079,-.04),(-.035,.115,-.019),(.035,.115,.019),(.071,.079,.04)),.007)),
'forktailfish':(
 S(0,'raw','wood',0,.052,0,.104,.052,.049,22,12),
 P(1,'accent','wood',(-.095,.055,0),(-.14,.083,-.028),.012),
 P(2,'light','wood',(-.095,.055,0),(-.14,.083,.028),.012)),
'beadringbadge':(
 F(0,'raw','ceramic',(0,0,0),(0,.027,0),.104,.104,26),
 R(1,'accent','metal',.027,.085,.078,.006),
 S(2,'light','glaze',-.045,.037,0,.021,.012,.021),
 S(2,'light','glaze',.045,.037,0,.021,.012,.021),
 S(2,'detail','glaze',0,.037,-.045,.021,.012,.021),
 S(2,'detail','glaze',0,.037,.045,.021,.012,.021)),
'ladderornament':(
 B(0,'dark','wood',0,0,0,.26,.034,.17),
 P(0,'raw','wood',(-.087,.033,-.043),(-.087,.225,.043),.014),
 P(0,'raw','wood',(.087,.033,-.043),(.087,.225,.043),.014),
 P(1,'accent','wood',(-.087,.111,-.008),(.087,.111,-.008),.012),
 P(2,'light','wood',(-.087,.184,.025),(.087,.184,.025),.012)),
'twinlinenhandle':(
 B(0,'dark','wood',0,0,0,.278,.035,.20),
 B(0,'raw','wood',-.125,.034,0,.025,.08,.19),
 B(0,'raw','wood',.125,.034,0,.025,.08,.19),
 B(1,'accent','wood',0,.034,-.083,.25,.08,.025),
 C(2,'light','wood',((-.125,.114,-.065),(-.125,.15,0),(-.125,.114,.065)),.008),
 C(2,'light','wood',((.125,.114,-.065),(.125,.15,0),(.125,.114,.065)),.008)),
'glasslinenshelf':(
 B(0,'dark','wood',0,0,0,.277,.034,.18),
 P(0,'raw','wood',(-.11,.033,0),(-.11,.102,0),.016),
 P(0,'raw','wood',(.11,.033,0),(.11,.102,0),.016),
 B(1,'accent','wood',0,.102,0,.242,.025,.135),
 B(2,'light','cloth',-.06,.127,0,.092,.036,.095,.011),
 rel(2,'detail','glaze',.06,.127,0,(T(0,'detail','glaze',((0,.029),(.016,.042),(.085,.044),(.085,.035),(.017,.024))),))),
'fruitmealtray':(
 B(0,'dark','wood',0,0,0,.30,.034,.219,.009),
 rel(1,'accent','ceramic',-.076,.034,0,(T(0,'accent','ceramic',((0,.04),(.017,.051),(.076,.061),(.076,.049),(.018,.032))),)),
 S(2,'light','ceramic',.075,.061,-.044,.036,.027,.03),
 S(2,'detail','ceramic',.075,.061,.044,.036,.027,.03)),
}
PROFILES=(
 ('wood', 'Maison-atelier de montage de petits bancs à deux accoudoirs inclinés', 'slantarmbench', ('5b343a', 'beb98a', '997667', 'bca463', 'd8b8b7', '7e9866'), 'fitting'),
 ('wood', 'Maison-atelier de tournage de supports de petits godets d’encre', 'inktrayturn', ('72474a', 'cfc593', '8e9f9b', 'ccaf6b', 'ebcdcd', '96ae7b'), 'lathe'),
 ('wood', 'Maison-atelier de montage de petites boîtes à séparation transversale', 'crosscaddy', ('79525c', 'dad6b4', 'c4a49b', 'd6c092', 'f9dbdc', '9eb88c'), 'sorting'),
 ('metal', 'Maison-atelier de montage des petits tirants à deux supports de clous', 'nailpull', ('492b3e', 'b1b195', '9b7b65', 'baa277', 'd9bcc0', '739670'), 'anvil'),
 ('metal', 'Maison-atelier de montage des petits supports de vaisselle à base en X', 'crossfoottray', ('5a3d4d', 'c6c3a3', '8a99ab', 'c9b080', 'ebced0', '8ead80'), 'fitting'),
 ('metal', 'Maison-atelier de montage des petits porte-bougies à trois étages', 'steppedcandle', ('6c5063', 'd6d4bf', 'cb958a', 'd5bf9e', 'f9dde3', '95b790'), 'anvil'),
 ('ceramic', 'Maison-atelier de glaçage de vases à lèvres de deux couleurs', 'twotonelip', ('633d44', 'c0bf9c', '7d8e79', 'bfa677', 'dec1c3', '839b6c'), 'wheel'),
 ('ceramic', 'Maison-atelier de montage des petites coupelles à anse circulaire', 'ringhandlebowl', ('6c4656', 'cdcbab', 'aa8088', 'cab58a', 'eed1d4', '94ac7c'), 'drying'),
 ('ceramic', 'Maison-atelier de décoration des petits pots à bourrelet au milieu', 'midridgepot', ('835a60', 'dad7b0', '99b5b8', 'dac38f', 'fddfdf', '9db888'), 'wheel'),
 ('cloth', 'Maison-atelier de couture des petits coussins à trois boutons', 'threebuttonpad', ('5a3050', 'beb7a5', '8170a7', 'b89f96', 'e1c0c7', '849a70'), 'fitting'),
 ('cloth', 'Maison-atelier de tressage des rubans à boucle latérale', 'sideloopweave', ('6b3f5a', 'cfc7b0', 'bb8187', 'cbac97', 'f0cfd4', '92a87b'), 'loom'),
 ('cloth', 'Maison-atelier de montage des petites bobines à double socle', 'twindiskspool', ('705a6f', 'dbdfca', '96adc6', 'd4c4af', 'ffe4e4', 'a2bd90'), 'drying'),
 ('paper', 'Maison-atelier de montage des petits carnets à page pendante', 'hangingtabbook', ('553340', 'bdbf9b', 'a27b74', 'b8a676', 'dec1c1', '7d986b'), 'press'),
 ('paper', 'Maison-atelier de préparation des plis à rabat double croisé', 'doublecrossletter', ('69424d', 'cdc598', '859aa7', 'cbaf78', 'efcfcd', '92a777'), 'sorting'),
 ('paper', 'Maison-atelier de montage des supports de trois petites cartes à échelle', 'laddercards', ('744f5e', 'ddd6b0', 'c1ac96', 'd7be88', 'fdddde', 'a8be8a'), 'fitting'),
 ('garden', 'Maison-atelier de montage des petits supports de plantes à double arceau', 'doublearchplant', ('544d4d', 'bbcc9c', '708d6d', 'b5ae6f', 'd9c8c6', '7c9966'), 'rack'),
 ('garden', 'Maison-atelier de préparation des pots à feuilles asymétriques', 'asymleafcup', ('625b5b', 'c9d7a9', '8a9caa', 'c1bb83', 'e8d7d5', '8ca87a'), 'drying'),
 ('garden', 'Maison-atelier de fabrication des jardinières à trois montants', 'threepostplanter', ('6d656b', 'd5e7bd', 'c0aa98', 'cdcb9b', 'f8e7e5', '9db786'), 'sorting'),
 ('food', 'Maison-atelier de préparation des petits pains à quatre bosses', 'quadbun', ('6b363a', 'c9b87f', 'bc8b6d', 'cd9e5a', 'e7c3be', '8a9f68'), 'drying'),
 ('food', 'Maison-atelier de préparation des petites galettes à lisière de fruits', 'fruittrimcake', ('7b464a', 'd7c991', 'b28c88', 'dab16d', 'f6d2cf', '9aad7b'), 'sorting'),
 ('food', 'Maison-atelier de présentation des petits bols de baies et copeaux', 'berryshavebowl', ('83545b', 'e2deae', 'c28490', 'dec48c', 'fcdfdc', 'a8bc87'), 'wheel'),
 ('leather', 'Maison-atelier de montage des petites housses à double pli latéral', 'sidefoldcase', ('532e3d', 'b8af83', '9c726c', 'b79a64', 'ddbfbd', '7f9769'), 'fitting'),
 ('leather', 'Maison-atelier de finition des étuis à deux bandes cousues', 'stitchbandcase', ('663e4c', 'cbbf95', '919da7', 'c6ad75', 'efcecc', '93a879'), 'assembly'),
 ('leather', 'Maison-atelier de montage des petites boîtes de cuir à poignée oblique', 'slanthandlebox', ('714e5c', 'd7d1a8', 'ce9b89', 'd3bc8b', 'fbdedd', '9bb689'), 'fitting'),
 ('decor', 'Maison-atelier de sculpture de petits poissons à queue fourchue', 'forktailfish', ('633e40', 'c0bf8e', '948173', 'bda567', 'e0c5c0', '859c66'), 'lathe'),
 ('decor', 'Maison-atelier de montage des petites broches à cercle de perles', 'beadringbadge', ('723f50', 'cec39e', 'a97e90', 'ceaf76', 'f0cfd2', '92a87b'), 'wheel'),
 ('decor', 'Maison-atelier de montage des petites maquettes d’échelle de bois', 'ladderornament', ('6d616e', 'd5e8c5', '97adb9', 'cbcaa2', 'f7e7e8', '9eb88e'), 'drying'),
 ('home', 'Maison-atelier de montage des boîtes à linge à deux poignées', 'twinlinenhandle', ('5b3742', 'bcbb92', '977c79', 'baa475', 'dec2c1', '849d6c'), 'lathe'),
 ('home', 'Maison-atelier de montage des petits supports de linge et verre', 'glasslinenshelf', ('69464e', 'c7c897', '8c9fae', 'c7af74', 'ecd0cf', '8ca879'), 'sorting'),
 ('home', 'Maison-atelier de montage des plateaux de repas avec deux fruits et coupe', 'fruitmealtray', ('7b545b', 'dcd7a3', 'c99c8e', 'dbc085', 'fcdedb', 'a0b586'), 'assembly'),
)
assert len(PROFILES)==len(RECIPES)==30 and {p[2]for p in PROFILES}==set(RECIPES)
for ops in RECIPES.values():
 assert {op[0]for op in ops}=={0,1,2}
 for op in ops:_validate(op)
CATALOGUE=tuple((name,f'v39:{fam}:{idx}',kind,pal) for idx,(fam,name,kind,pal,_) in enumerate(PROFILES))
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
