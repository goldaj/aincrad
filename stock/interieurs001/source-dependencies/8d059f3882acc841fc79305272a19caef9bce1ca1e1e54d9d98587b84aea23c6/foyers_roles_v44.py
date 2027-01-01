"""V44 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('72513f', 'd6c6ab', '483227', 'b9a78b', 'b68664', 'f1e4d3'), ('4b6a61', 'c9d4c7', '2b3d35', 'a4b7a4', '729984', 'e9f0e7'), ('805344', 'd8bfb0', '4c3029', 'bea28e', 'c77c60', 'f3e5d8'), ('52566c', 'c9cbd8', '343549', 'acaab9', '8d92af', 'ecedf4'), ('71663e', 'd4cda9', '483e29', 'b5aa7d', 'b19e58', 'eee8d0'), ('385b68', 'c4d2d7', '263c47', 'a3b2b9', '78a4b9', 'e9f0f3'), ('7a533a', 'dbc39d', '50341f', 'c8ac75', 'c2995e', 'f4e7d0'), ('576e52', 'cad7c1', '35482f', 'acbe9f', '92aa7d', 'eaf0e3'), ('715468', 'd5c2d0', '482f42', 'b8a4b9', 'ba88a3', 'f1e7ee'), ('4d645b', 'c8d1c4', '303d35', 'afbaa7', '8ca88b', 'e9efe6'))
DATA=(
('Logis des moules à cierges de veillée', 'Famille de trois', 'Trie cierges domestiques et portions', 'candlemolds', 'mealboard', 2),
('Foyer des petits pots de cuisine étiquetés', 'Couple de voisins', 'Range aromates et accessoires', 'spicejars', 'ribbonrack', 1),
('Appartement des louches de bois sculptées', 'Jeune artisane', 'Entretient vaisselle et carnet', 'woodenscoops', 'chalktray', 0),
('Refuge des repères aux poissons gravés', 'Quatre compagnons', 'Compose repères fictifs de passage', 'fishmarkers', 'routeposts', 3),
('Maison du cadre aux feuilles séchées', 'Parents et enfant', 'Conserve plantes et jouet', 'sprigframes', 'toycart', 2),
('Foyer des anses de panier à réparer', 'Couple de jardiniers', 'Prépare panier de récolte', 'basketrepairs', 'fruitboard', 1),
('Refuge des paquets de linge attachés', 'Trois marcheurs', 'Rassemble objets de route et notes', 'linenbundles', 'travelpack', 3),
('Appartement des étuis d’aiguilles cousus', 'Habitante qui aime repriser', 'Range accessoires de couture', 'needlecases', 'needlewheel', 0),
('Maison des clochettes décoratives du seuil', 'Famille et deux amis', 'Prépare petits décors et repas', 'doorbells', 'handlepots', 2),
('Foyer du compteur à galets de bois', 'Couple et enfant', 'Trie pièces de jeu en bois', 'countingboards', 'gamecase', 2),
('Maison des cierges des anciens compagnons', 'Couple de retraités', 'Réunit cierges et souvenirs', 'candlemolds', 'keepsakerack', 1),
('Appartement des pots d’aromates et du linge', 'Apprentie couturière', 'Range tissus et carnet', 'spicejars', 'ribbonbook', 0),
('Maison des louches et recettes de famille', 'Famille et invité', 'Range accessoires de cuisine', 'woodenscoops', 'folio', 2),
('Refuge des marques-poissons sur la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'fishmarkers', 'foldedmap', 3),
('Foyer des feuilles encadrées et du jouet', 'Parents et deux enfants', 'Décore plantes et jouet', 'sprigframes', 'toycart', 2),
('Appartement des anses tressées de panier', 'Jeune habitant', 'Répare son panier de récolte', 'basketrepairs', 'dishrack', 0),
('Maison des paquets de linge de voyage', 'Parents et grand-parent', 'Range linge et notes privées', 'linenbundles', 'folio', 2),
('Foyer des étuis cousus des promeneurs', 'Couple de promeneurs', 'Dépose accessoires de couture', 'needlecases', 'perfumer', 1),
('Maison des clochettes des convives', 'Famille et deux visiteurs', 'Dispose décors et coupelles', 'doorbells', 'teatray', 2),
('Appartement du compteur et carnet de dessin', 'Apprenti artiste', 'Trie jetons et carnet', 'countingboards', 'leafpress', 0),
('Foyer des cierges de l’anniversaire', 'Famille de trois', 'Pose cierges et portions', 'candlemolds', 'lunchbasket', 2),
('Maison des pots de cuisine de veillée', 'Deux proches et ami', 'Dispose aromates et tissus', 'spicejars', 'stringframe', 1),
('Refuge des louches du bivouac en partance', 'Trois compagnons', 'Trie accessoires et notes de route', 'woodenscoops', 'bootrack', 3),
('Maison des poissons gravés de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'fishmarkers', 'pictureframe', 1),
('Appartement des feuilles séchées de voyage', 'Jeune voyageuse', 'Conserve cadre et poupée', 'sprigframes', 'clothdoll', 0),
('Maison du panier réparé pour les cousins', 'Famille et un invité', 'Dispose panier et portions', 'basketrepairs', 'fruitnet', 2),
('Refuge des paquets du retour de piste', 'Quatre compagnons', 'Rassemble linge, sacs et rouleaux', 'linenbundles', 'canteenrack', 3),
('Maison des étuis d’aiguilles des anciens', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'needlecases', 'buttoncase', 2),
('Foyer des petites cloches de la journée', 'Couple et visiteur', 'Dispose cloches et plante', 'doorbells', 'flowerpress', 1),
('Maison du compteur de l’enfant', 'Parents et jeune enfant', 'Range objets et jouets', 'countingboards', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+6)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+2)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def candlemolds(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083;h=.073+i*.015
  tour(m,(xx,.022,z),[(0,.023),(.004,.028),(h,.020),(h+.006,.018),(.010,.015)],t,BOIS,24,boucher=False)
  tour(m,(xx,.022+h,z),[(0,.011),(.005,.013),(.021,.012)],'d8c6a1',PLEIN,22)
  m.poutre((xx,.043+h,z),(xx+.003,.053+h,z),.0014,c,BOIS)
def spicejars(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;h=.057+.017*i
  tour(m,(xx,.022,z),[(0,.024),(.009,.034),(.028,.036),(h-.006,.028),(h,.025)],t if i%2 else c,ÉMAIL,26)
  tour(m,(xx,.022+h,z),[(0,.030),(.008,.028),(.014,.019)],c,BOIS,22)
  box(m,(xx,.044,z+.037),(.038,.025,.004),'d1bea0')
  for j in range(2):m.poutre((xx-.011,.041+.008*j,z+.040),(xx+.012,.041+.008*j,z+.040),.0012,t,BOIS)
def woodenscoops(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.087
  tour(m,(xx,.022,z-.025),[(0,.018),(.007,.027),(.021,.031),(.026,.028),(.009,.019)],t if i%2 else c,BOIS,26,boucher=False)
  m.poutre((xx,.038,z+.002),(xx,.050,z+.065),.006,c,BOIS)
  m.boule((xx,.050,z+.065),(.009,.006,.012),c,BOIS,14,7)
def fishmarkers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.090
  m.boule((xx,.038,z),(.030,.016,.018),t if i%2 else c,BOIS,24,10)
  m.face([(xx-.026,.037,z),(xx-.043,.039,z-.019),(xx-.041,.039,z+.019)],c,BOIS)
  m.boule((xx+.019,.047,z-.010),(.004,.004,.004),c,BOIS,12,6)
  for j in range(3):m.courbe([(xx-.012+j*.011,.049,z-.014),(xx-.018+j*.011,.054,z),(xx-.012+j*.011,.049,z+.014)],.0015,c,BOIS,6)
def sprigframes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  box(m,(xx,.030,z),(.111,.016,.126),t)
  for s in(-1,1):
   m.poutre((xx+s*.055,.045,z-.063),(xx+s*.055,.045,z+.063),.005,c,BOIS)
   m.poutre((xx-.055,.045,z+s*.063),(xx+.055,.045,z+s*.063),.005,c,BOIS)
  m.poutre((xx,.041,z-.042),(xx,.041,z+.042),.002,'758859',BOIS)
  for j in range(4):
   zz=z-.030+j*.021;s=(-1)**j;m.boule((xx+s*.016,.042,zz),(.018,.004,.008),'879762',BOIS,16,6)
def basketrepairs(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.062),(.010,.077),(.050,.106),(.056,.102),(.021,.066)],c,BOIS,28,boucher=False)
 for j in range(24):
  a=j*tau/24;m.poutre((x+.073*cos(a),.012,z+.073*sin(a)),(x+.103*cos(a),.052,z+.103*sin(a)),.0025,t,BOIS)
 for s in (-1,1):m.courbe([(x+.103*cos(a*pi/24),.054+.075*sin(a*pi/24),z+s*.009)for a in range(25)],.005,'bba07b',BOIS,8)
def linenbundles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(3):m.boule((xx,.032+j*.019,z),(.054-j*.003,.012,.056-j*.004),t if j%2 else c,ÉTOFFE,24,10)
  for s in (-1,1):m.courbe([(xx+s*.026,.022,z-.052),(xx+s*.026,.075,z-.047),(xx+s*.026,.089,z),(xx+s*.026,.075,z+.047),(xx+s*.026,.022,z+.052)],.0025,c,ÉTOFFE,7)
def needlecases(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.087
  m.boule((xx,.040,z),(.026,.018,.062),t if i%2 else c,ÉTOFFE,24,10)
  for s in(-1,1):m.poutre((xx+s*.017,.050,z-.043),(xx+s*.017,.050,z+.043),.0016,'d1bda0',ÉTOFFE)
  m.courbe([(xx+.012*cos(a*tau/24),.059,z-.043+.012*sin(a*tau/24))for a in range(25)],.0025,c,ÉTOFFE,7)
def doorbells(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.087
  tour(m,(xx,.022,z),[(0,.031),(.008,.037),(.023,.026),(.050,.014),(.055,.014),(.052,.009),(.017,.020)],'bda579',LAITON,28,boucher=False)
  m.boule((xx,.027,z),(.008,.011,.008),t,BOIS,16,8)
  m.courbe([(xx+.011*cos(a*pi/16),.079+.014*sin(a*pi/16),z)for a in range(17)],.003,c,BOIS,8)
def countingboards(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for j in range(3):
  zz=z+(j-1)*.050
  m.poutre((x-.133,.034,zz),(x+.133,.034,zz),.004,t,BOIS)
  for i in range(5+j):
   xx=x-.11+i*.031;m.boule((xx,.035,zz),(.010,.016,.015),t if (i+j)%2 else c,BOIS,20,8)
F={f.__name__:f for f in (candlemolds,spicejars,woodenscoops,fishmarkers,sprigframes,basketrepairs,linenbundles,needlecases,doorbells,countingboards)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('spicejars','woodenscoops','basketrepairs') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV44'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
