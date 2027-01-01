"""V34 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b5b4b', 'd0c0ab', '49392d', 'c1ad8e', 'a38f77', 'eee5d9'), ('536c65', 'bfcabc', '374a44', 'b4a58c', '879d90', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646578', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746951', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f4a', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis des semences dans coupelles de terre', 'Famille de trois', 'Trie semences et prépare les repas', 'seedbowls', 'mealboard', 2),
('Foyer du porte-ciseaux de reprise', 'Couple de voisins', 'Range accessoires de couture', 'sewingcase', 'ribbonrack', 1),
('Appartement du plateau à pastilles pigmentées', 'Jeune artisane', 'Organise pigments et dessins', 'pigmentcups', 'chalktray', 0),
('Refuge des repères aux ponts miniatures', 'Quatre compagnons', 'Compose repères fictifs de passage', 'bridgepair', 'routeposts', 3),
('Maison de la petite salamandre sculptée', 'Parents et enfant', 'Conserve figurine et jouet', 'salamanderfigure', 'toycart', 2),
('Foyer du plat aux nèfles de bois', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'medlarplate', 'fruitboard', 1),
('Refuge des flacons dans paniers portatifs', 'Trois marcheurs', 'Rassemble petits flacons et notes', 'basketflasks', 'travelpack', 3),
('Appartement de la coupelle à brosses', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'brushdish', 'needlewheel', 0),
('Maison des bols empilés sur support', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'bowlholder', 'handlepots', 2),
('Foyer du jeu de pions en forme de cloche', 'Couple et enfant', 'Trie pièces de jeu en bois', 'bellpawns', 'gamecase', 2),
('Maison des semences dans les coupes des aïeux', 'Couple de retraités', 'Réunit semences et souvenirs', 'seedbowls', 'keepsakerack', 1),
('Appartement du porte-ciseaux des tissus', 'Apprentie couturière', 'Range ciseaux et carnet', 'sewingcase', 'ribbonbook', 0),
('Maison des pigments sur coupelles d’atelier', 'Famille et invité', 'Range accessoires de dessin et carnet', 'pigmentcups', 'folio', 2),
('Refuge des miniatures de pont et carnet', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'bridgepair', 'foldedmap', 3),
('Foyer de la salamandre et du petit chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'salamanderfigure', 'toycart', 2),
('Appartement des nèfles sur plat en grès', 'Jeune habitant', 'Dispose fruits stylisés sur plat', 'medlarplate', 'dishrack', 0),
('Maison des flacons gainés de panier', 'Parents et grand-parent', 'Range flacons et notes privées', 'basketflasks', 'folio', 2),
('Foyer des brosses de toilette et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'brushdish', 'perfumer', 1),
('Maison du support à bols des convives', 'Famille et deux visiteurs', 'Dispose bols et tasses', 'bowlholder', 'teatray', 2),
('Appartement des pions cloche et carnet', 'Apprenti artiste', 'Trie pions et carnet', 'bellpawns', 'leafpress', 0),
('Foyer des semences du jardin et goûter', 'Famille de trois', 'Pose semences et portions', 'seedbowls', 'lunchbasket', 2),
('Maison des ciseaux de couture du soir', 'Deux proches et ami', 'Dispose tissus repliés', 'sewingcase', 'stringframe', 1),
('Refuge des pigments du carnet de route', 'Trois compagnons', 'Trie accessoires et notes de route', 'pigmentcups', 'bootrack', 3),
('Maison des ponts miniatures de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'bridgepair', 'pictureframe', 1),
('Appartement de la salamandre de poche', 'Jeune voyageuse', 'Conserve figurine et poupée', 'salamanderfigure', 'clothdoll', 0),
('Maison des nèfles du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'medlarplate', 'fruitnet', 2),
('Refuge des flacons tressés du départ', 'Quatre compagnons', 'Rassemble flacons, sacs et rouleaux', 'basketflasks', 'canteenrack', 3),
('Maison de la coupelle aux brosses anciennes', 'Parents et grand-parent', 'Conserve coupelle et souvenirs', 'brushdish', 'buttoncase', 2),
('Foyer du support à bols et feuilles', 'Couple et visiteur', 'Dispose bols et plante', 'bowlholder', 'flowerpress', 1),
('Maison des pions cloches de l’enfant', 'Parents et jeune enfant', 'Range pions et jouets', 'bellpawns', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+9)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))





def seedbowls(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.095;zz=z+(i%2-.5)*.032
  tour(m,(xx,0,zz),[(0,.033),(.008,.04),(.028,.046),(.032,.042),(.009,.029)],c if i%2 else t,GRÈS,22,boucher=False)
  for j in range(7):
   a=tau*j/7;m.boule((xx+.019*cos(a),.018,zz+.019*sin(a)),(.009,.008,.006),'857354',BOIS,14,6)
def sewingcase(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.32,.022,.18),c)
 for side in (-1,1):
  box(m,(x+side*.145,.03,z),(.019,.032,.18),t);box(m,(x,.03,z+side*.081),(.29,.032,.018),t)
 for side in (-1,1):
  m.courbe([(x-.065+.025*cos(a*tau/24),.036,z+side*.024+.020*sin(a*tau/24))for a in range(25)],.005,t,FER,8)
  m.poutre((x-.035,.039,z+side*.018),(x+.095,.042,z+side*.008),.004,c,FER)
 m.boule((x-.008,.044,z),(.008,.007,.008),t,LAITON,14,6)
def pigmentcups(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.20),c)
 for j in range(2):
  for i in range(3):
   xx=x+(i-1)*.084;zz=z+(j-.5)*.073;col=('9d795c','877d99','a4a181','97806b','76908b','ac826f')[j*3+i]
   tour(m,(xx,.024,zz),[(0,.026),(.008,.031),(.027,.036),(.031,.032),(.010,.022)],t if i%2 else c,ÉMAIL,16,boucher=False);m.boule((xx,.041,zz),(.021,.009,.021),col,GRÈS,16,6)
def bridgepair(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.14;h=.072+i*.012
  for s in (-1,1):box(m,(xx+s*.048,.045,z),(.027,.042,.08),t)
  for j in range(7):
   u=-.057+j*.019;dy=h-.85*u*u/h;box(m,(xx+u,dy,z),(.020,.017,.087),c)
  for s in (-1,1):m.courbe([(xx+u,h-.85*u*u/h+.025,z+s*.038)for u in (-.057,-.038,-.019,0.,.019,.038,.057)],.004,t,BOIS,7)
def salamanderfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.245,.022,.15),c)
 m.boule((x+.005,.040,z),(.061,.018,.024),t,BOIS,24,10);m.boule((x+.072,.045,z),(.029,.020,.025),c,BOIS,18,8)
 m.courbe([(x-.04,.035,z),(x-.080,.039,z+.021),(x-.094,.048,z+.050),(x-.066,.053,z+.066)],.010,t,BOIS,8)
 for side in (-1,1):
  for u in (-.023,.035):
   m.courbe([(x+u,.034,z+side*.014),(x+u-.012,.028,z+side*.034),(x+u+.005,.027,z+side*.048)],.006,c,BOIS,7)
 for j in range(5):m.boule((x-.027+j*.015,.056,z+(j%2-.5)*.021),(.005,.003,.006),c,BOIS,12,6)
def medlarplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.077),(.013,.113),(.035,.13),(.039,.12),(.018,.083)],c,ÉMAIL,26,boucher=False)
 for i in range(5):
  a=tau*i/5;xx=x+.058*cos(a);zz=z+.051*sin(a);m.boule((xx,.043,zz),(.026,.026,.024),t if i%2 else 'a18c61',BOIS,20,10)
  for j in range(5):
   k=tau*j/5;m.poutre((xx,.069,zz),(xx+.008*cos(k),.073,zz+.008*sin(k)),.002,c,BOIS)
def basketflasks(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.139
  tour(m,(xx,.024,z),[(0,.037),(.016,.046),(.080,.047),(.089,.043),(.022,.038)],c,BOIS,24,boucher=False)
  m.boule((xx,.083,z),(.039,.053,.039),t,GRÈS,20,10);tour(m,(xx,.13,z),[(0,.02),(.026,.022),(.03,.017)],c,BOIS,18)
  for j in range(4):m.courbe([(xx+.047*cos(a*tau/24),.044+j*.013,z+.047*sin(a*tau/24))for a in range(25)],.003,t,ÉTOFFE,7)
def brushdish(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.28,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.107;box(m,(xx,.047,z-.029),(.068,.028,.075),t)
  for j in range(4):
   for k in range(3):m.poutre((xx+(j-1.5)*.014,.060,z-.051+k*.020),(xx+(j-1.5)*.014,.082,z-.051+k*.020),.0025,c,ÉTOFFE)
  m.poutre((xx,.047,z+.012),(xx,.048,z+.068),.008,c,BOIS)
def bowlholder(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for s in (-1,1):box(m,(xx+s*.043,.043,z),(.018,.038,.106),t)
  tour(m,(xx,.024,z),[(0,.033),(.008,.041),(.046,.060),(.050,.054),(.016,.032)],c if i else t,ÉMAIL,26,boucher=False)
def bellpawns(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.075;h=.050+(i%3)*.008
  tour(m,(xx,.024,zz),[(0,.027),(.006,.026),(.015,.020),(h-.010,.015),(h,.020),(h+.006,.009)],t if i%2 else c,BOIS,20)
F={f.__name__:f for f in (seedbowls,sewingcase,pigmentcups,bridgepair,salamanderfigure,medlarplate,basketflasks,brushdish,bowlholder,bellpawns)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('seedbowls','medlarplate','bowlholder') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV34'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
