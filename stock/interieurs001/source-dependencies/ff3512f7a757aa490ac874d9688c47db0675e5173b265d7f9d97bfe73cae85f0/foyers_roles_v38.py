"""V38 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b5c4c', 'd0c0ab', '49392d', 'c1ad8e', 'a38f77', 'eee5d9'), ('536c65', 'bfcabc', '374a44', 'b4a58c', '879d90', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646578', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746951', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f4a', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis des coupelles aux noisettes', 'Famille de trois', 'Trie fruits secs décoratifs et prépare repas', 'nutbowls', 'mealboard', 2),
('Foyer du cadre à broderie ronde', 'Couple de voisins', 'Range tissu et accessoires', 'hoopframe', 'ribbonrack', 1),
('Appartement du plateau à calames de roseau', 'Jeune artisane', 'Organise calames et dessins', 'reedpens', 'chalktray', 0),
('Refuge des repères aux petites bornes gravées', 'Quatre compagnons', 'Compose repères fictifs de passage', 'standingmarkers', 'routeposts', 3),
('Maison de l’ourson sculpté assis', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'bearfigure', 'toycart', 2),
('Foyer du panier aux pommes de pin', 'Couple de jardiniers', 'Pose pommes de pin décoratives et portions du repas', 'pinecones', 'fruitboard', 1),
('Refuge des étuis de corde et gourdes', 'Trois marcheurs', 'Rassemble objets de route et notes', 'cordcases', 'travelpack', 3),
('Appartement des coupelles aux éponges rondes', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'spongecups', 'needlewheel', 0),
('Maison de la lampe de table à deux mèches inertes', 'Famille et deux amis', 'Prépare éclairage décoratif et vaisselle', 'oilbowls', 'handlepots', 2),
('Foyer des jetons en forme de rosace', 'Couple et enfant', 'Trie pièces de jeu en bois', 'rosettetokens', 'gamecase', 2),
('Maison des noisettes dans les coupes d’hiver', 'Couple de retraités', 'Réunit noisettes et souvenirs', 'nutbowls', 'keepsakerack', 1),
('Appartement du cadre de broderie en bois', 'Apprentie couturière', 'Range tissus et carnet', 'hoopframe', 'ribbonbook', 0),
('Maison des calames sur plateau de dessin', 'Famille et invité', 'Range accessoires de dessin et carnet', 'reedpens', 'folio', 2),
('Refuge des bornes gravées sur la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'standingmarkers', 'foldedmap', 3),
('Foyer de l’ourson de bois et chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'bearfigure', 'toycart', 2),
('Appartement des pommes de pin en corbeille', 'Jeune habitant', 'Dispose cônes sur panier', 'pinecones', 'dishrack', 0),
('Maison des étuis de corde des voyageurs', 'Parents et grand-parent', 'Range étuis et notes privées', 'cordcases', 'folio', 2),
('Foyer des éponges rondes et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'spongecups', 'perfumer', 1),
('Maison des lampes à huile décoratives des convives', 'Famille et deux visiteurs', 'Dispose lampes et coupelles', 'oilbowls', 'teatray', 2),
('Appartement des jetons rosaces et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'rosettetokens', 'leafpress', 0),
('Foyer des noisettes du goûter automnal', 'Famille de trois', 'Pose noisettes et portions', 'nutbowls', 'lunchbasket', 2),
('Maison de la broderie ronde des veillées', 'Deux proches et ami', 'Dispose tissus repliés', 'hoopframe', 'stringframe', 1),
('Refuge des calames du journal de route', 'Trois compagnons', 'Trie accessoires et notes de route', 'reedpens', 'bootrack', 3),
('Maison des petites bornes de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'standingmarkers', 'pictureframe', 1),
('Appartement de l’ourson miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'bearfigure', 'clothdoll', 0),
('Maison des pommes de pin du repas partagé', 'Famille et un invité', 'Dispose cônes de bois et panier', 'pinecones', 'fruitnet', 2),
('Refuge des étuis tressés pour demain', 'Quatre compagnons', 'Rassemble étuis, sacs et rouleaux', 'cordcases', 'canteenrack', 3),
('Maison des coupelles à éponges anciennes', 'Parents et grand-parent', 'Conserve coupelles et souvenirs', 'spongecups', 'buttoncase', 2),
('Foyer des lampes à huile et feuilles du seuil', 'Couple et visiteur', 'Dispose coupelles et plante', 'oilbowls', 'flowerpress', 1),
('Maison des jetons rosaces de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'rosettetokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+8)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))









def nutbowls(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.090;zz=z+(i%2-.5)*.032
  tour(m,(xx,0,zz),[(0,.032),(.010,.039),(.034,.045),(.037,.041),(.012,.029)],t if i%2 else c,ÉMAIL,22,boucher=False)
  for j in range(5):
   a=tau*j/5;m.boule((xx+.019*cos(a),.024,zz+.019*sin(a)),(.012,.015,.011),'a38a65',BOIS,16,8);m.boule((xx+.019*cos(a),.037,zz+.019*sin(a)),(.007,.005,.007),'826b50',BOIS,12,6)
def hoopframe(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.27,.022,.18),c)
 m.courbe([(x+.083*cos(a*tau/32),.036,z+.067*sin(a*tau/32))for a in range(33)],.005,c,BOIS,8)
 for j in range(32):
  a=tau*j/32;b=tau*(j+1)/32;m.face([(x,.033,z),(x+.078*cos(a),.033,z+.062*sin(a)),(x+.078*cos(b),.033,z+.062*sin(b))],t,ÉTOFFE)
 for j in range(9):
  a=tau*j/9;m.poutre((x+.021*cos(a),.036,z+.021*sin(a)),(x+.050*cos(a),.036,z+.041*sin(a)),.0016,c,ÉTOFFE)
 box(m,(x+.087,.037,z),(.025,.013,.024),t)
def reedpens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.19),c);box(m,(x,.041,z-.054),(.26,.036,.027),t)
 for j in range(5):
  xx=x+(j-2)*.041;m.poutre((xx,.039,z-.063),(xx+.008,.043,z+.064),.0044,'b0a177' if j%2 else c,BOIS);m.poutre((xx+.008,.043,z+.064),(xx+.008,.042,z+.077),.0025,t,BOIS)
  for yy in (.0,.023,.047):m.poutre((xx-.004,.044,z-.039+yy),(xx+.004,.044,z-.039+yy),.0014,c,BOIS)
def standingmarkers(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.092;h=.072+.02*i
  box(m,(xx,.024+h/2,z),(.053,h,.047),t if i%2 else c)
  for s in (-1,1):
   m.poutre((xx-.017,.043,z+s*.024),(xx+.017,.065,z+s*.024),.0021,c,GRÈS);m.poutre((xx-.017,.065,z+s*.024),(xx+.017,.043,z+s*.024),.0021,c,GRÈS)
def bearfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.245,.022,.15),c);m.boule((x,.065,z),(.045,.044,.035),t,BOIS,26,10);m.boule((x,.123,z),(.034,.031,.028),c,BOIS,24,10)
 for s in (-1,1):
  m.boule((x+s*.024,.145,z),(.014,.014,.011),t,BOIS,16,8);m.boule((x+s*.041,.076,z+.016),(.017,.027,.017),t,BOIS,18,8);m.boule((x+s*.026,.035,z+.026),(.024,.012,.021),c,BOIS,16,8)
 m.boule((x,.117,z+.026),(.014,.011,.010),t,BOIS,18,8);m.boule((x,.121,z+.034),(.007,.005,.004),c,BOIS,14,6)
def pinecones(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.075),(.013,.094),(.070,.12),(.076,.113),(.028,.075)],c,BOIS,24,boucher=False)
 for i in range(4):
  a=tau*i/4;xx=x+.054*cos(a);zz=z+.048*sin(a)
  m.boule((xx,.059,zz),(.025,.038,.023),t,BOIS,20,10)
  for j in range(3):
   for k in range(5):
    ang=tau*k/5+j*.35;rad=.023-.004*j;m.boule((xx+rad*cos(ang),.044+j*.016,zz+rad*sin(ang)),(.009,.010,.008),c,BOIS,12,6)
def cordcases(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13;h=.064+.020*i
  tour(m,(xx,.024,z),[(0,.039),(.008,.045),(h,.043),(h+.007,.039),(h-.009,.034)],t if i else c,BOIS,24,boucher=False)
  for j in range(5):m.courbe([(xx+(.043+.001*sin(a*tau/24*4))*cos(a*tau/24),.040+j*.010,z+.043*sin(a*tau/24))for a in range(25)],.003,c,ÉTOFFE,7)
def spongecups(m,x,z,c,t,seed):
 tour(m,(x-.045,0,z),[(0,.056),(.011,.075),(.038,.085),(.043,.079),(.015,.051)],t,ÉMAIL,24,boucher=False)
 m.boule((x-.045,.044,z),(.047,.031,.036),'b9a28a',GRÈS,24,10)
 for j in range(3):
  for i in range(3):m.boule((x-.045+(i-1)*.018,.066-abs(j-1)*.004,z+(j-1)*.016),(.008,.004,.006),c,GRÈS,12,6)
 box(m,(x+.080,.014,z+.010),(.065,.028,.070),c)
def oilbowls(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.132
  tour(m,(xx,.024,z),[(0,.039),(.010,.049),(.030,.055),(.035,.050),(.018,.035)],t if i%2 else c,GRÈS,26,boucher=False)
  m.boule((xx+.052,.055,z),(.022,.009,.014),t,GRÈS,18,8);m.poutre((xx+.050,.061,z),(xx+.070,.061,z),.0026,c,ÉTOFFE)
def rosettetokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.073
  tour(m,(xx,.024,zz),[(0,.028),(.009,.030),(.014,.025)],t if i%2 else c,BOIS,24)
  for j in range(5):
   a=tau*j/5;m.boule((xx+.012*cos(a),.040,zz+.012*sin(a)),(.007,.003,.006),c,BOIS,14,6)
F={f.__name__:f for f in (nutbowls,hoopframe,reedpens,standingmarkers,bearfigure,pinecones,cordcases,spongecups,oilbowls,rosettetokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('nutbowls','pinecones','oilbowls') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV38'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
