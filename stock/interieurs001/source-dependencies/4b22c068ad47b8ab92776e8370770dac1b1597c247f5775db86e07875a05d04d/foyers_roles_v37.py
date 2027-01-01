"""V37 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b5c4c', 'd0c0ab', '49392d', 'c1ad8e', 'a38f77', 'eee5d9'), ('536c65', 'bfcabc', '374a44', 'b4a58c', '879d90', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646578', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746951', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f4a', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis des coupelles aux herbes séchées', 'Famille de trois', 'Trie herbes et prépare repas', 'dryherbcups', 'mealboard', 2),
('Foyer du support aux nœuds de tissu', 'Couple de voisins', 'Range tissu et accessoires', 'knotboard', 'ribbonrack', 1),
('Appartement des tablettes de cire pour notes', 'Jeune artisane', 'Organise tablettes et dessins', 'waxslates', 'chalktray', 0),
('Refuge des maquettes d’abris de chemin', 'Quatre compagnons', 'Compose repères fictifs de passage', 'sheltermodels', 'routeposts', 3),
('Maison du petit dragon de bois assis', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'dragonfigure', 'toycart', 2),
('Foyer du panier aux châtaignes sculptées', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'chestnutbasket', 'fruitboard', 1),
('Refuge des gourdes à bouchon de bois', 'Trois marcheurs', 'Rassemble gourdes et notes', 'stoppercanteens', 'travelpack', 3),
('Appartement du plateau à brosses rondes', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'roundbrushes', 'needlewheel', 0),
('Maison des salières à petites coupelles', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'saltcellars', 'handlepots', 2),
('Foyer des jetons en forme de feuille', 'Couple et enfant', 'Trie pièces de jeu en bois', 'leaftokens', 'gamecase', 2),
('Maison des herbes séchées des aînés', 'Couple de retraités', 'Réunit herbes et souvenirs', 'dryherbcups', 'keepsakerack', 1),
('Appartement des nœuds de ruban et linge', 'Apprentie couturière', 'Range tissus et carnet', 'knotboard', 'ribbonbook', 0),
('Maison des tablettes à notes gravées', 'Famille et invité', 'Range accessoires de dessin et carnet', 'waxslates', 'folio', 2),
('Refuge des petits abris de la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'sheltermodels', 'foldedmap', 3),
('Foyer du dragon assis et du chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'dragonfigure', 'toycart', 2),
('Appartement des châtaignes en panier', 'Jeune habitant', 'Dispose fruits stylisés sur panier', 'chestnutbasket', 'dishrack', 0),
('Maison des gourdes aux bouchons taillés', 'Parents et grand-parent', 'Range gourdes et notes privées', 'stoppercanteens', 'folio', 2),
('Foyer des brosses rondes et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'roundbrushes', 'perfumer', 1),
('Maison des salières des convives', 'Famille et deux visiteurs', 'Dispose assiettes et coupelles', 'saltcellars', 'teatray', 2),
('Appartement des jetons feuilles et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'leaftokens', 'leafpress', 0),
('Foyer des herbes du repas de midi', 'Famille de trois', 'Pose herbes et portions', 'dryherbcups', 'lunchbasket', 2),
('Maison des nœuds de tissu de veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'knotboard', 'stringframe', 1),
('Refuge des tablettes de cire du journal', 'Trois compagnons', 'Trie accessoires et notes de route', 'waxslates', 'bootrack', 3),
('Maison des abris miniatures de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'sheltermodels', 'pictureframe', 1),
('Appartement du dragon miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'dragonfigure', 'clothdoll', 0),
('Maison des châtaignes du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'chestnutbasket', 'fruitnet', 2),
('Refuge des gourdes à bouchon du matin', 'Quatre compagnons', 'Rassemble gourdes, sacs et rouleaux', 'stoppercanteens', 'canteenrack', 3),
('Maison des brosses rondes anciennes', 'Parents et grand-parent', 'Conserve brosses et souvenirs', 'roundbrushes', 'buttoncase', 2),
('Foyer des salières et feuilles du seuil', 'Couple et visiteur', 'Dispose coupelles et plante', 'saltcellars', 'flowerpress', 1),
('Maison des jetons feuilles de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'leaftokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+6)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))








def dryherbcups(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.090;zz=z+(i%2-.5)*.032
  tour(m,(xx,0,zz),[(0,.032),(.010,.039),(.034,.045),(.037,.041),(.012,.029)],t if i%2 else c,ÉMAIL,22,boucher=False)
  for j in range(7):
   a=tau*j/7;m.poutre((xx,.014,zz),(xx+.026*cos(a),.030,zz+.026*sin(a)),.0025,'758052',BOIS);m.boule((xx+.025*cos(a),.030,zz+.025*sin(a)),(.009,.004,.006),'a3a477' if j%2 else '839071',BOIS,14,6)
def knotboard(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.32,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.085
  for s in (-1,1):
   m.courbe([(xx+s*.028*(1-cos(a*tau/24)),.035+.006*sin(a*tau/24),z+.025*sin(a*tau/24))for a in range(25)],.005,t if i%2 else c,ÉTOFFE,8)
   m.courbe([(xx,.038,z),(xx+s*.031,.035,z-.033),(xx+s*.043,.029,z-.064)],.005,t,ÉTOFFE,7)
  m.boule((xx,.037,z),(.013,.009,.012),c,ÉTOFFE,16,8)
def waxslates(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.137;zz=z+(i-.5)*.035
  box(m,(xx,.012,zz),(.116,.024,.15),c);box(m,(xx,.026,zz),(.094,.004,.124),'826b57')
  for j in range(4):m.poutre((xx-.036,.029,zz+(j-1.5)*.024),(xx+.027,.029,zz+(j-1.5)*.024),.0014,t,BOIS)
  m.poutre((xx+.048,.033,zz-.054),(xx+.048,.039,zz+.061),.0035,c,BOIS)
def sheltermodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for i in range(2):
  xx=x+(i-.5)*.144;h=.080+.008*i
  for su in (-1,1):
   for sv in (-1,1):box(m,(xx+su*.045,.024+h*.4,z+sv*.037),(.012,h*.8,.012),t)
  # two roof panels, nonzero thickness with edge beams
  for side in (-1,1):
   m.face([(xx,.024+h,z-.051),(xx+side*.060,.024+h*.60,z-.051),(xx+side*.060,.024+h*.60,z+.051),(xx,.024+h,z+.051)],c,BOIS)
   m.poutre((xx,.024+h,z-.051),(xx+side*.060,.024+h*.60,z-.051),.004,t,BOIS)
  m.poutre((xx,.024+h,z-.053),(xx,.024+h,z+.053),.004,t,BOIS)
def dragonfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.245,.022,.15),c);m.boule((x-.009,.061,z),(.040,.042,.030),t,BOIS,24,10);m.boule((x+.036,.110,z),(.032,.025,.024),c,BOIS,18,8)
 m.courbe([(x-.039,.041,z),(x-.075,.047,z+.022),(x-.085,.064,z+.048),(x-.064,.086,z+.050)],.011,t,BOIS,8)
 for s in (-1,1):
  m.face([(x-.02,.063,z+s*.023),(x-.047,.126,z+s*.056),(x+.017,.104,z+s*.044)],c,BOIS);m.poutre((x-.02,.063,z+s*.023),(x-.047,.126,z+s*.056),.004,t,BOIS);m.boule((x+.012,.032,z+s*.029),(.022,.012,.014),t,BOIS,14,7)
  m.poutre((x+.014,.119,z+s*.012),(x+.008,.142,z+s*.017),.004,c,BOIS)
def chestnutbasket(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.073),(.015,.092),(.070,.12),(.076,.113),(.028,.075)],c,BOIS,24,boucher=False)
 for i in range(8):
  a=tau*i/8;xx=x+.058*cos(a);zz=z+.052*sin(a);m.boule((xx,.040,zz),(.022,.019,.018),'8e6951',BOIS,20,8);m.boule((xx,.055,zz+.009),(.012,.006,.008),t,BOIS,14,6)
 for j in range(3):m.courbe([(x+(.100+j*.005)*cos(a*tau/24),.040+j*.012,z+(.100+j*.005)*sin(a*tau/24))for a in range(25)],.003,t,BOIS,6)
def stoppercanteens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135;h=.056+i*.011
  m.boule((xx,.024+h*.88,z),(.046,h,.034),t if i else c,ÉMAIL,24,10)
  tour(m,(xx,.024+h*1.72,z),[(0,.018),(.016,.017),(.021,.014)],c,BOIS,18)
  m.courbe([(xx+.040*cos(a*tau/24),.024+h*.77,z+.034*sin(a*tau/24))for a in range(25)],.004,c,ÉTOFFE,8)
def roundbrushes(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.28,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.116;zz=z+.025
  tour(m,(xx,.024,zz),[(0,.035),(.014,.041),(.021,.038)],t,BOIS,24)
  for j in range(12):
   a=tau*j/12;m.poutre((xx+.026*cos(a),.045,zz+.026*sin(a)),(xx+.028*cos(a),.063,zz+.028*sin(a)),.0024,c,ÉTOFFE)
  m.poutre((xx,.042,zz-.033),(xx,.044,zz-.083),.008,c,BOIS)
def saltcellars(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.14;h=.041+.025*i
  tour(m,(xx,.024,z),[(0,.031),(.009,.037),(.017,.020),(h-.010,.024),(h,.049),(h+.015,.055),(h+.02,.048),(h+.005,.037)],t if i else c,ÉMAIL,26,boucher=False)
  m.boule((xx,.024+h+.013,z),(.025,.013,.024),'e4d7b8',GRÈS,20,8)
def leaftokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.073
  m.boule((xx,.032,zz),(.018,.008,.031),t if i%2 else c,BOIS,20,8)
  m.poutre((xx,.041,zz-.022),(xx,.041,zz+.022),.0016,c,BOIS)
  for s in (-1,1):
   for j in (-1,1):m.poutre((xx,.041,zz+j*.008),(xx+s*.011,.040,zz+j*.008+.008),.0013,c,BOIS)
F={f.__name__:f for f in (dryherbcups,knotboard,waxslates,sheltermodels,dragonfigure,chestnutbasket,stoppercanteens,roundbrushes,saltcellars,leaftokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('dryherbcups','chestnutbasket','saltcellars') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV37'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
