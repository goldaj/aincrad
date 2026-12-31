"""Catalogue complémentaire artisanal : nouveaux objets et postes spécifiques.
Réutilise le moteur de placement et les primitives v1, sans recopier la recette.
Pas de données/adresses réservées. Les profils sont inventés, non canoniques.
"""
import artisan_v1 as a
from math import sin,cos,pi
from random import Random
# family, role, variant, stock product, palette. Distinct by geometry and process.
PROFILES=(
 ('wax','Cierges du soir',0,'pillar',('5e4336','d2b798','a88048','efcb82','e6d9bd','af9a83')),
 ('wax','Cachets du messager',1,'seal',('493d38','ac8d60','a45f52','ad7252','dad4c9','989081')),
 ('fiber','Filatures des vallons',0,'spindle',('62533c','c4b393','857e63','bd9d7d','ded7c7','a6a18b')),
 ('fiber','Laine peignée du Levant',1,'skein',('585446','d0c3a9','788572','b9a2a3','deddd3','a4a295')),
 ('leather','Tannerie des sentiers',0,'hide',('50392b','b89766','756447','b08a5a','d9ceb7','a49783')),
 ('leather','Ceintures du voyageur',1,'belt',('453634','ad9065','77685a','946745','cbbfb1','968c7e')),
 ('stone','Tailleur de carreaux',0,'tile',('47494b','b6b7a9','6b8290','9a9c92','d6d5ce','928d81')),
 ('stone','Sculptures de jardin',1,'relief',('59594c','b9bda2','738264','b6a58c','d7dec9','9da18c')),
 ('lamp','Lanternes des guetteurs',0,'lantern',('443e3d','bc9e70','8b643f','e6c46c','d7ccbd','969082')),
 ('lamp','Veilleuses du foyer',1,'oilcup',('624936','d2b69a','82927d','e5c27f','e9ddc9','b5a28d')),
 ('grain','Graineterie des moissons',0,'grain',('65503b','ceb48e','8b865d','d1af6d','e3dac6','b19d82')),
 ('grain','Farines du matin',1,'flour',('6e5845','dfccb1','a58c66','e5d6bf','ece1ce','b7a78e')),
 ('loom2','Tapis des étoiles',0,'carpet',('49394d','d0b894','9f8061','9c6579','ded2dc','aa9ba7')),
 ('loom2','Nattes de chaume',1,'mat',('625841','c9b17f','788564','c4ad6f','e0dcc9','a8a18e')),
 ('paper2','Pages du levant',0,'leaf',('544639','d4c3a6','77846e','dbc9a6','e6e2d3','afaa96')),
 ('paper2','Enveloppes de guilde',1,'envelope',('4b4338','b3a17d','657b6a','bb8e70','dfdacf','a59d89')),
 ('handle','Ébénisterie des poignées',0,'handle',('4b372a','b58d57','7d6248','ad7951','d9cdb5','a38e74')),
 ('handle','Boîtes à bijoux du passage',1,'casket',('503a40','cba480','7d5970','b38b62','ded0cb','a4948c')),
 ('market','Paniers du marché',0,'tray',('6c5539','c6b28a','72816a','bba06e','e0dac5','ac9f85')),
 ('market','Étal de fruits confits',1,'candied',('674735','c9a175','966b52','d5a666','ebd7b6','b6a187')),
 ('metal2','Boucles et petits fermoirs',0,'buckle',('413e36','ae9169','6d7565','c29e63','d3cbbd','96917f')),
 ('metal2','Clochettes des comptoirs',1,'bell',('45433b','c1a477','81795a','c8a572','ded9cb','a49c81')),
 ('ceramic2','Pichets à becs des campagnes',0,'ewer',('624331','c3a58a','688b83','b58a65','e1d7c6','9c9788')),
 ('ceramic2','Jarres de provision',1,'crock',('604935','bb9a6d','7e8864','b58d5b','dfd6bc','a79d83')),
 ('optics','Loupes de l’herboriste',0,'lens',('3f4a45','bead86','798b7a','a7bdac','dce1d7','949d95')),
 ('optics','Montures et lorgnettes',1,'spectacles',('48413f','b4a078','76757c','929c99','d9d4cd','98958d')),
 ('weave2','Rideaux des logis',0,'curtain',('654a40','cdb49f','ad7b66','c19b9b','e9ded7','b6a39b')),
 ('weave2','Coussins des voyageurs',1,'cushion',('4c4055','c6ac8b','657a91','a18da8','dbd4df','a29ba9')),
 ('wood2','Ustensiles du foyer',0,'spoon',('624631','c5a474','717a53','bf9768','dfd7bf','a69c84')),
 ('wood2','Porte-manteaux et patères',1,'peg',('59402e','b89a6b','736b5b','a37e57','d4ccba','9d907c')),
 ('oven2','Bretzels du matin',0,'pretzel',('6a4834','d8b27f','9a6947','c78d4f','e6d9bb','b5a084')),
 ('oven2','Brioches des haltes',1,'brioche',('70503a','ddbb8a','a67c58','deab63','ebd9c4','b49b81')),
 ('clock2','Cadrans solaires des jardins',0,'sundial',('4b5348','b4bf97','8a936d','bfc39a','dbe0c9','a0a38c')),
 ('clock2','Sabliers des ateliers',1,'hourglass',('494445','c0a789','867b66','d0c293','ded4c6','a19987')),
 ('spice2','Mélanges de cuisine des voyageurs',0,'mortar',('624835','c2a277','827554','b9885b','e3d8c0','a29e83')),
 ('metal2','Petite vaisselle des campements',2,'ladle',('414546','b2b1a3','7d928a','b9a883','d2dbd2','969e93')),

)
CATALOGUE=tuple((name,f'v2:{family}:{variant}',product,palette) for family,name,variant,product,palette in PROFILES)
_OLD_STOCK=a.ouvrage
_OLD_HERO=a.heroes
_OLD_CATALOGUE=a.CATALOGUE

def box(m,x,y,z,w,h,d,c,mat=None,bevel=.014):
 return a.boite(m,x,y,z,w,h,d,c,a.BOIS if mat is None else mat,bevel)
def turned(m,profile,col,mat=None,n=24):
 a.tour(m,(0,0,0),profile,col,a.BOIS if mat is None else mat,n,boucher=True)
def ring(m,y,ro,ri,h,col,mat=None,n=24):
 a.local_anneau(m,y,ro,ri,h,col,a.LAITON if mat is None else mat,n)
def item(m,kind,i=0,mode=0):
 t=(i+mode)%5;c=(a.ACC,a.MAT,a.CL)[(i+mode)%3];w=.18+.015*t;h=.19+.025*t
 if kind=='pillar':
  m.fut((0,0,0),(0,h,0),w*.4,w*.35,c,a.ÉTOFFE,20)
  m.fut((0,h,0),(0,h+.025,0),.006,.004,a.DK,a.ÉTOFFE,8)
 elif kind=='seal':
  m.fut((0,0,0),(0,.035,0),w*.55,w*.55,c,a.LAITON,18);m.fut((0,.034,0),(0,h,0),.026,.047,a.DK,a.BOIS,14)
  m.boule((0,h,0),(.058,.034,.058),a.CL,a.BOIS,18,10)
 elif kind=='spindle':
  m.fut((0,0,0),(0,.036,0),w*.46,w*.46,a.DK,a.BOIS,16);m.fut((0,.035,0),(0,h+.08,0),.018,.012,a.CL,a.BOIS,12)
  turned(m,[(.036,.025),(.06,.085),(h,.070),(h+.015,.025)],c,a.ÉTOFFE)
 elif kind=='skein':
  for ang in range(8):
   x=(ang-3.5)*.021;m.courbe([(x+.008,.026,-.12),(x,.078,-.16),(x,.106,0),(x,.078,.16),(x+.008,.026,.12),(x+.008,.026,-.12)],.015,c,a.ÉTOFFE,7)
  box(m,0,.098,0,.19,.014,.045,a.CL,a.ÉTOFFE)
 elif kind=='hide':
  for j in range(3):box(m,(j-1)*.025,j*.023,0,.32+.025*j,.024,.33-.035*j,c,a.ÉTOFFE,.009)
  for j in range(3):m.courbe([(-.135+j*.1,.073,-.1),(-.143+j*.10,.079,0),(-.135+j*.10,.073,.10)],.003,a.DK,a.ÉTOFFE,6)
 elif kind=='belt':
  ring(m,.0,.13+.005*t,.095+.005*t,.027,c,a.ÉTOFFE);box(m,0,.026,.13,.073,.032,.035,a.CL,a.LAITON,.005)
 elif kind=='tile':
  box(m,0,0,0,.32,.045,.30,c,a.GRÈS,.01)
  for xx in (-.105,0,.105):box(m,xx,.044,0,.081,.013,.21,a.CL,a.GRÈS,.005)
 elif kind=='relief':
  box(m,0,0,0,.30,.042,.28,c,a.GRÈS,.016)
  for j in range(5):
   x=(j-2)*.049;m.boule((x,.065,sin(j)*.04),(.036,.024,.071),a.CL,a.GRÈS,14,8)
 elif kind=='lantern':
  m.fut((0,0,0),(0,.047,0),w*.59,w*.59,a.DK,a.FER,20);ring(m,.20,w*.59,w*.48,.022,a.CL,a.LAITON)
  for ang in range(4):
   x,z=cos(ang*pi/2)*w*.50,sin(ang*pi/2)*w*.50;m.poutre((x,.035,z),(x,.212,z),.014,a.DK,a.FER)
  m.fut((0,.219,0),(0,.278,0),w*.59,.030,c,a.FER,18);m.courbe([(-.034,.27,0),(-.033,.315,0),(0,.332,0),(.034,.315,0),(.034,.27,0)],.008,a.CL,a.LAITON,6)
 elif kind=='oilcup':
  turned(m,[(0,.095),(.015,.13),(.057,.14),(.081,.11),(.081,.095),(.045,.09),(.02,.07)],c,a.GRÈS);m.courbe([(.065,.065,0),(.09,.08,0),(.123,.076,0)],.006,a.DK,a.ÉTOFFE,6)
 elif kind in ('grain','flour'):
  turned(m,[(0,.105),(.05,.14),(.19,.132),(.23,.095),(.23,.078),(.19,.082),(.05,.09)],c,a.ÉTOFFE)
  if kind=='grain':
   rng=Random(i*17+mode);[(m.boule((rng.uniform(-.041,.041),.199+rng.uniform(0,.01),rng.uniform(-.041,.041)),(.016,.011,.008),a.CL,a.GRÈS,10,6))for _ in range(12)]
  else:m.boule((0,.198,0),(.081,.032,.081),a.CL,a.GRÈS,18,10)
 elif kind in ('carpet','mat'):
  rr=.083+.006*t;m.fut((-.18,rr,0),(.18,rr,0),rr,rr,c,a.ÉTOFFE if kind=='carpet' else a.BOIS,24)
  for j in range(3):
   with m.repere(-.14+j*.14,rr,0,pi/2):ring(m,-.009,rr+.001,rr-.004,.018,a.CL,a.ÉTOFFE)
 elif kind=='leaf':
  for j in range(8):box(m,j*.005,j*.006,0,.26,.006,.32,a.CL,a.ÉTOFFE,.002)
  for j in range(6):box(m,-.01,.050,-.105+j*.04,.17,.002,.003,a.DK,a.ÉTOFFE,.0007)
 elif kind=='envelope':
  box(m,0,0,0,.30,.03,.20,a.CL,a.ÉTOFFE,.007)
  m.courbe([(-.13,.031,.08),(0,.032,-.045),(.13,.031,.08)],.002,a.DK,a.ÉTOFFE,5);m.fut((0,.03,-.04),(0,.039,-.04),.024,.027,c,a.GRÈS,18)
 elif kind=='handle':
  box(m,-.10,0,0,.06,.05,.11,a.CL,a.BOIS);box(m,.10,0,0,.06,.05,.11,a.CL,a.BOIS)
  m.courbe([(-.10,.049,0),(-.085,.102,0),(0,.139,0),(.085,.102,0),(.10,.049,0)],.017,c,a.BOIS,9)
 elif kind=='casket':
  box(m,0,0,0,.31,.16,.23,c,a.BOIS,.027);box(m,0,.158,0,.32,.045,.24,a.DK,a.BOIS,.016);box(m,0,.106,.114,.05,.045,.018,a.CL,a.LAITON,.005)
  for k in range(3):box(m,-.105+k*.105,.202,0,.012,.008,.18,a.CL,a.BOIS,.003)
 elif kind=='tray':
  box(m,0,0,0,.34,.036,.25,c,a.BOIS,.02)
  for x in (-.16,.16):box(m,x,.035,0,.027,.052,.25,a.CL,a.BOIS,.008)
  for z in (-.113,.113):box(m,0,.035,z,.29,.052,.027,a.CL,a.BOIS,.008)
 elif kind=='candied':
  turned(m,[(0,.10),(.019,.14),(.05,.17),(.073,.15),(.073,.13),(.037,.12),(.02,.10)],a.CL,a.GRÈS)
  for j in range(5):
   x,z=cos(j*2*pi/5)*.07,sin(j*2*pi/5)*.07;m.boule((x,.068,z),(.032,.030,.025),c,a.GRÈS,12,8)
 elif kind=='buckle':
  for x in (-.09,.09):box(m,x,0,0,.025,.02,.15,c,a.LAITON,.004)
  for z in (-.063,.063):box(m,0,0,z,.155,.02,.024,c,a.LAITON,.004)
  m.poutre((0,.01,-.065),(0,.035,.057),.013,a.DK,a.FER)
 elif kind=='bell':
  turned(m,[(0,.098),(.03,.085),(.1,.055),(.16,.042),(.18,.018),(.16,.009),(.14,.03),(.1,.045),(.033,.073),(0,.086)],c,a.LAITON)
  m.courbe([(-.02,.16,0),(-.024,.205,0),(0,.22,0),(.024,.205,0),(.02,.16,0)],.008,a.DK,a.FER,6)
 elif kind=='ewer':
  a.shell_vase(m,.13,.28+t*.018,c,a.GRÈS,1);m.courbe([(.065,.258,0),(.13,.27,0),(.18,.293,0)],.022,c,a.GRÈS,8)
 elif kind=='crock':
  a.shell_vase(m,.14,.23+t*.018,c,a.GRÈS,0);m.fut((0,.23+t*.018,0),(0,.252+t*.018,0),.085,.081,a.CL,a.BOIS,20)
 elif kind=='lens':
  ring(m,0,.105,.086,.025,c,a.LAITON);m.poutre((0,.013,.09),(0,.013,.22),.035,a.DK)
 elif kind=='spectacles':
  for x in (-.065,.065):
   with m.repere(x,0,0):ring(m,0,.056,.046,.017,c,a.LAITON,20)
  m.courbe([(-.012,.009,0),(0,.018,-.015),(.012,.009,0)],.005,c,a.LAITON,6)
 elif kind=='curtain':
  for j in range(5):box(m,0,j*.023,0,.27+.005*j,.022,.28,c,a.ÉTOFFE,.01)
  box(m,0,.113,.11,.25,.012,.026,a.CL,a.ÉTOFFE,.005)
 elif kind=='cushion':
  m.boule((0,.06,0),(.16,.06,.13),c,a.ÉTOFFE,22,12)
  m.courbe([(cos(j*pi/8)*.16,.059,sin(j*pi/8)*.13)for j in range(17)],.004,a.CL,a.ÉTOFFE,6)
 elif kind=='spoon':
  m.boule((0,.019,-.075),(.047,.019,.062),c,a.BOIS,18,10);m.poutre((0,.018,-.03),(0,.028,.14),.025,c)
 elif kind=='pretzel':
  # continuous twisted rope, ring open, both ends joined to opposite side.
  pts=[(-.11,.032,.04),(0,.032,.12),(.12,.032,.06),(.12,.032,-.052),(.045,.044,-.08),(-.04,.061,.018),(-.12,.052,-.06),(-.12,.032,-.09),(-.02,.032,-.11),(.10,.032,-.04),(.11,.032,.04)]
  m.courbe(pts,.030,c,a.GRÈS,10)
 elif kind=='brioche':
  m.boule((0,.084,0),(.14,.084,.14),c,a.GRÈS,22,12);m.boule((0,.17,0),(.06,.046,.06),a.CL,a.GRÈS,18,10)
 elif kind=='sundial':
  m.fut((0,0,0),(0,.07,0),.15,.15,c,a.GRÈS,24)
  for j in range(12):
   ang=j*2*pi/12;m.poutre((cos(ang)*.11,.071,sin(ang)*.11),(cos(ang)*.14,.071,sin(ang)*.14),.005,a.DK)
  m.poutre((0,.07,-.09),(0,.20,.05),.026,a.CL)
 elif kind=='hourglass':
  for yy in (0,.26):m.fut((0,yy,0),(0,yy+.035,0),.088,.088,a.DK,a.BOIS,18)
  for j in range(3):
   x,z=cos(j*2*pi/3)*.07,sin(j*2*pi/3)*.07;m.poutre((x,.035,z),(x,.26,z),.015,a.CL)
  turned(m,[(.035,.059),(.074,.064),(.137,.015),(.155,.015),(.21,.064),(.26,.061)],c,a.GRÈS)
 elif kind=='mortar':
  turned(m,[(0,.08),(.045,.12),(.12,.14),(.16,.14),(.16,.12),(.102,.10),(.045,.07)],c,a.GRÈS)
  m.poutre((0,.105,0),(.12,.23,0),.046,a.DK);m.boule((.12,.23,0),(.035,.035,.035),a.CL,a.BOIS,14,8)
 elif kind=='ladle':
  turned(m,[(0,.055),(.018,.083),(.052,.105),(.065,.098),(.065,.089),(.032,.067),(.012,.046)],c,a.LAITON)
  m.poutre((.092,.039,0),(.21,.042,0),.03,a.DK)
 elif kind=='peg':
  box(m,0,0,0,.29,.033,.08,a.DK,a.BOIS)
  for x in (-.095,0,.095):m.fut((x,.032,0),(x,.095,0),.022,.032,c,a.BOIS,12)
 else:return _OLD_STOCK(m,kind,i,mode)

def hero(m):
 family,var=a.ROLE[1].split(':')[1:];v=int(var);k=a.ART_SEED;prod=a.ROLE[2]
 w=1.65+.08*(k%3);p=.86+.06*(k%2);h=.91
 if family=='fiber' and v==0:
  # Spinning wheel: timber axle and radial spokes, mounted base.
  for x in (-.48,.48):box(m,x,0,0,.15,.13,.73,a.DK);m.poutre((x,.10,0),(x,1.25,0),.12,a.DK)
  for j in range(12):
   r=.51;ang=j*2*pi/12;m.poutre((0,1.04,0),(cos(ang)*r,1.04+sin(ang)*r,0),.037,a.CL)
  m.courbe([(cos(j*pi/16)*.51,1.04+sin(j*pi/16)*.51,0)for j in range(33)],.042,a.DK,a.BOIS,8)
  m.poutre((0,1.04,-.2),(0,1.04,.2),.08,a.CL);box(m,.75,0,0,.39,.51,.43,a.DK)
  return
 if family=='grain' and v==1:
  # Hand mill on supported trestle, flour trough next to stone.
  a.table_support(m,w,p,h,k);m.fut((-.36,h,0),(-.36,h+.23,0),.31,.31,a.MAT,a.GRÈS,32)
  m.fut((-.36,h+.23,0),(-.36,h+.41,0),.12,.09,a.DK,a.BOIS,16);m.poutre((-.36,h+.38,0),(.0,h+.38,0),.065,a.CL)
  with m.repere(.46,h,0):item(m,prod,2,k)
  return
 a.table_support(m,w,p,h,k)
 # Deliberate WIP geometry, distinct family and variant, no unrelated props.
 if family=='wax':
  if v==0:
   for x in (-.65,.65):m.poutre((x,h, -.29),(x,1.86,-.29),.075,a.DK)
   m.poutre((-.65,1.86,-.29),(.65,1.86,-.29),.075,a.DK)
   for i in range(7):m.fut((-.49+i*.16,1.85,-.29),(-.49+i*.16,1.35+(i%3)*.07,-.29),.021,.038,a.MAT,a.ÉTOFFE,14)
  else:
   box(m,-.45,h,0,.49,.075,.49,a.DK);m.fut((-.45,h+.075,0),(-.45,h+.44,0),.12,.065,a.CL,a.LAITON,18)
   m.poutre((-.45,h+.39,0),(-.05,h+.39,0),.055,a.DK)
 elif family=='fiber':
  box(m,-.35,h,0,.56,.08,.42,a.DK)
  for j in range(12):m.poutre((-.57+j*.039,h+.08,0),(-.57+j*.039,h+.19,.08),.018,a.CL)
 elif family=='leather':
  if not v:
   for x in (-.57,.57):m.poutre((x,h,-.33),(x,1.83,-.33),.08,a.DK)
   m.poutre((-.57,1.83,-.33),(.57,1.83,-.33),.09,a.CL)
   for j in range(11):
    xx=-.5+j*.10;low=1.12+.053*sin(j*.8);box(m,xx,low,-.33,.102,1.78-low,.025,a.MAT,a.ÉTOFFE,.007)
  else:
   box(m,-.36,h,0,.52,.06,.48,a.DK);m.poutre((-.48,h+.06,0),(-.48,h+.37,0),.055,a.DK)
   m.poutre((-.48,h+.36,0),(-.15,h+.30,0),.055,a.CL)
 elif family=='stone':
  box(m,-.32,h,0,.56,.055,.52,a.DK);box(m,-.32,h+.054,0,.45,.16,.41,a.MAT,a.GRÈS,.016)
  m.poutre((-.63,h+.12,.30),(-.25,h+.11,.07),.035,a.DK);m.poutre((-.36,h+.14,.29),(-.12,h+.14,.29),.075,a.CL)
 elif family=='lamp':
  for x in (-.52,.52):m.poutre((x,h,-.29),(x,1.86,-.29),.07,a.DK)
  m.poutre((-.52,1.86,-.29),(.52,1.86,-.29),.075,a.CL)
  for x in (-.33,.33):m.courbe([(x,1.86,-.29),(x,1.73,-.29),(x+.035,1.68,-.29)],.014,a.DK,a.FER,6)
 elif family=='grain':
  box(m,-.42,h,0,.55,.08,.46,a.DK);box(m,-.42,h+.08,0,.53,.27,.43,a.CL)
  for j in range(4):box(m,-.60+j*.12,h+.35,0,.09,.04,.32,a.MAT,a.GRÈS)
 elif family=='loom2':
  for x in (-.61,.61):m.poutre((x,h,-.31),(x,1.77,-.31),.092,a.DK)
  for y in (h+.08,1.75):m.poutre((-.61,y,-.31),(.61,y,-.31),.08,a.CL)
  for j in range(16):m.poutre((-.51+j*.068,h+.10,-.31),(-.51+j*.068,1.72,-.31),.011,a.MAT)
  for j in range(12):box(m,0,h+.13+j*.028,-.31,1.02,.027,.035,(a.ACC,a.MAT)[(j//3+v)%2],a.ÉTOFFE,.004)
 elif family=='paper2':
  box(m,-.34,h,0,.58,.045,.50,a.DK);box(m,-.34,h+.045,0,.50,.023,.41,a.CL,a.ÉTOFFE)
  if v: m.poutre((-.57,h+.07,-.18),(-.12,h+.07,.04),.025,a.DK)
  else:
   for j in range(8):box(m,-.34,h+.07,-.17+j*.044,.39,.005,.006,a.DK,a.ÉTOFFE,.002)
 elif family=='handle':
  box(m,-.40,h,0,.60,.075,.49,a.DK)
  for x in (-.57,-.23):box(m,x,h+.075,0,.085,.17,.36,a.CL)
  m.poutre((-.62,h+.17,.20),(-.18,h+.17,.20),.034,a.DK)
 elif family=='market':
  box(m,-.35,h,0,.60,.08,.49,a.DK)
  for zz in (-.21,.21):box(m,-.35,h+.08,zz,.58,.14,.03,a.CL)
  for x in (-.63,-.07):box(m,x,h+.08,0,.03,.14,.41,a.CL)
  for j in range(3):box(m,-.35,h+.08,-.13+j*.13,.47,.03,.025,a.MAT)
 elif family=='metal2':
  box(m,-.4,h,0,.38,.16,.36,a.DK);box(m,-.4,h+.16,0,.48,.085,.29,a.MAT,a.FER,.022)
  m.poutre((.10,h+.02,.25),(-.05,h+.15,.02),.044,a.CL);box(m,-.08,h+.125,.015,.11,.07,.092,a.DK,a.FER)
 elif family=='ceramic2':
  box(m,-.38,h,0,.52,.06,.49,a.DK)
  with m.repere(-.38,h+.06,0):item(m,prod,4,k)
  m.courbe([(-.62,h+.06,.20),(-.3,h+.16,.20),(-.14,h+.08,.20)],.025,a.CL,a.GRÈS,7)
 elif family=='optics':
  box(m,-.38,h,0,.50,.10,.48,a.DK);m.fut((-.38,h+.10,0),(-.38,h+.45,0),.075,.064,a.CL,a.BOIS,18)
  with m.repere(-.38,h+.45,0):ring(m,0,.17,.147,.05,a.MAT,a.LAITON)
 elif family=='weave2':
  box(m,-.36,h,0,.55,.03,.51,a.DK)
  if not v:
   for j in range(12):box(m,-.61+j*.046,h+.03,-.08,.044,.035,.41,(a.ACC,a.MAT)[(j//3)%2],a.ÉTOFFE,.013)
  else:
   m.boule((-.36,h+.10,0),(.24,.10,.22),a.MAT,a.ÉTOFFE,26,14)
 elif family=='oven2':
  # Separate worktable, low dough board and slatted cooling rack.
  box(m,-.37,h,0,.62,.045,.58,a.DK)
  for j in range(5):box(m,-.60+j*.113,h+.045,0,.07,.065,.37,a.CL)
  with m.repere(-.36,h+.11,0):item(m,prod,1,k)
 elif family=='clock2':
  box(m,-.40,h,0,.53,.065,.48,a.DK)
  with m.repere(-.40,h+.065,0):item(m,prod,3,k)
  for j in range(3):box(m,-.59+j*.19,h+.065,.19,.075,.025,.077,a.CL,a.LAITON)
 elif family=='spice2':
  box(m,-.36,h,0,.54,.04,.48,a.DK)
  with m.repere(-.37,h+.04,0):item(m,prod,2,k)
  for j in range(3):
   with m.repere(-.58+j*.18,h+.04,-.18):a.shell_vase(m,.058,.11,a.MAT,a.GRÈS,j)
 elif family=='wood2':
  box(m,-.36,h,0,.56,.06,.47,a.DK);m.poutre((-.58,h+.07,-.17),(-.12,h+.07,-.17),.095,a.CL)
  m.poutre((-.28,h+.09,.12),(-.55,h+.14,.20),.03,a.DK)
 with m.repere(.42,h,0):item(m,prod,3,k)

def construire_candidat(row,role_index,seed):
 # Scoped injection only for this one build. Restore v1 functions, as developer tools may import both recipes.
 prev=(a.CATALOGUE,a.ouvrage,a.heroes)
 a.CATALOGUE=CATALOGUE;a.ouvrage=item;a.heroes=hero
 try:return a.construire_candidat(row,role_index,seed)
 finally:a.CATALOGUE,a.ouvrage,a.heroes=prev

def run(row,role_index,seed):
 prev=(a.CATALOGUE,a.ouvrage,a.heroes)
 a.CATALOGUE=CATALOGUE;a.ouvrage=item;a.heroes=hero
 try:return a.run(row,role_index,seed)
 finally:a.CATALOGUE,a.ouvrage,a.heroes=prev
