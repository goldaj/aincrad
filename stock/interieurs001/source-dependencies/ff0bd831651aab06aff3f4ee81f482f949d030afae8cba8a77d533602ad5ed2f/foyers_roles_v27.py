"""V27 practical daily objects, bounded V1–8 source closure; cool and warm neutrals."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('765e4c','d0c3b0','4a3e34','c3ad89','a99777','eee5d7'),('536c62','b7c8ba','364d43','b2a287','88ab98','e6e9de'),('825e53','cfb8aa','543e38','c4a280','b78d83','f1e4dc'),('625b70','c0bdcc','454050','bca98e','a28db4','ece8ed'),('746746','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison des brioches au plat émaillé','Famille de trois','Prépare brioches décoratives et vaisselle','briocheplate','mealboard',2),
('Foyer du support à paquets de linge','Couple de voisins','Range petits paquets de linge sur tablette','linenparcels','ribbonrack',1),
('Appartement du plateau à poinçons décoratifs','Jeune artisane','Organise outils de marquage de bois et carnet','markingkit','chalktray',0),
('Refuge des repères aux petits pontons','Quatre compagnons','Compose repères fictifs de pontons miniatures','dockmodels','routeposts',3),
('Maison de la petite tortue sculptée','Parents et enfant','Conserve figurine de tortue et jouet','turtlefigure','toycart',2),
('Foyer du plat de pommes taillées','Couple de jardiniers','Range pommes stylisées et portions du repas','appleplate','fruitboard',1),
('Refuge des étuis rigides de voyage','Trois marcheurs','Rassemble petits étuis avant départ','hardcases','travelpack',3),
('Appartement du plateau à écheveaux','Habitante qui aime repriser','Range écheveaux et tissus','skeintray','needlewheel',0),
('Maison du petit service de trois tasses','Famille et deux amis','Prépare service de tasses','threecups','handlepots',2),
('Foyer du jeu de quatre pyramides de bois','Couple et enfant','Trie pièces de jeu en bois','pyramids','gamecase',2),
('Maison des brioches de souvenir','Couple de retraités','Réunit brioches décoratives et souvenirs','briocheplate','keepsakerack',1),
('Appartement des paquets de toile du soir','Apprentie couturière','Range linge et carnet','linenparcels','ribbonbook',0),
('Maison des outils de marquage de famille','Famille et invité','Range accessoires de marquage et petit carnet','markingkit','folio',2),
('Refuge des pontons de repère de la carte','Guilde de jeunes voyageurs','Compose maquettes de pontons et notes','dockmodels','foldedmap',3),
('Foyer de la tortue et du chariot','Parents et deux enfants','Décore figurine et jouet','turtlefigure','toycart',2),
('Appartement des pommes sculptées du matin','Jeune habitant','Dispose pommes stylisées sur plat','appleplate','dishrack',0),
('Maison des étuis rigides anciens','Parents et grand-parent','Range étuis et notes privées','hardcases','folio',2),
('Foyer des écheveaux et du flacon','Couple de promeneurs','Dépose écheveaux et flacon','skeintray','perfumer',1),
('Maison des trois tasses des convives','Famille et deux visiteurs','Dispose tasses et vaisselle','threecups','teatray',2),
('Appartement des pyramides gravées','Apprenti artiste','Trie pièces en bois et carnet','pyramids','leafpress',0),
('Foyer des brioches du goûter','Famille de trois','Pose portions et panier','briocheplate','lunchbasket',2),
('Maison des paquets de linge de la veillée','Deux proches et ami','Dispose paquets et tissus repliés','linenparcels','stringframe',1),
('Refuge des outils de marquage de voyage','Trois compagnons','Trie accessoires et notes de route','markingkit','bootrack',3),
('Maison des pontons de souvenir','Couple de retraités','Conserve pontons miniatures et coupelle','dockmodels','pictureframe',1),
('Appartement de la tortue de poche','Jeune voyageuse','Conserve figurine et poupée','turtlefigure','clothdoll',0),
('Maison des pommes du repas partagé','Famille et un invité','Dispose pommes stylisées et panier','appleplate','fruitnet',2),
('Refuge des étuis rigides pour demain','Quatre compagnons','Rassemble étuis, sacs et rouleaux','hardcases','canteenrack',3),
('Maison des écheveaux des aïeux','Parents et grand-parent','Conserve écheveaux et souvenirs','skeintray','buttoncase',2),
('Foyer des tasses et des feuilles du seuil','Couple et visiteur','Dispose tasses et plante','threecups','flowerpress',1),
('Maison du jeu de pyramides de l’enfant','Parents et jeune enfant','Range pièces et jouets','pyramids','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+2)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def briocheplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(4):
  a=tau*i/4;xx=x+.062*cos(a);zz=z+.062*sin(a);m.boule((xx,.050,zz),(.041,.032,.038),'bc8a50',GRÈS,22,10);m.boule((xx,.077,zz),(.021,.016,.02),'c99a61',GRÈS,18,8)
def linenparcels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for i in range(3):
  xx=x+(i-1)*.086;m.boule((xx,.053,z),(.048,.03,.067),t if i%2 else c,ÉTOFFE,20,8)
  for s in (-1,1):m.courbe([(xx+.044*cos(a*tau/24),.053+.033*sin(a*tau/24),z+s*.022)for a in range(25)],.005,c,ÉTOFFE,7)
def markingkit(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(4):
  xx=x+(i-1.5)*.064;m.poutre((xx,.035,z-.072),(xx,.035,z+.042),.011,t,BOIS);m.poutre((xx,.035,z+.042),(xx,.035,z+.074),.005,c,FER)
def dockmodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.132
  for s in (-1,1):m.poutre((xx+s*.04,.024,z-.063),(xx+s*.04,.062,z-.063),.008,c,BOIS);m.poutre((xx+s*.04,.024,z+.063),(xx+s*.04,.062,z+.063),.008,c,BOIS)
  for j in range(6):box(m,(xx,.06,z+(j-2.5)*.023),(.106,.016,.021),t)
def turtlefigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.23,.022,.16),c);m.boule((x-.009,.057,z),(.078,.039,.061),t,BOIS,24,10);m.boule((x+.073,.049,z),(.027,.022,.024),c,BOIS,18,8)
 for s in (-1,1):
  for k in (-1,1):m.boule((x+s*.040,.031,z+k*.052),(.024,.014,.024),c,BOIS,16,6)
 for i in range(5):a=tau*i/5;m.boule((x+.037*cos(a),.089,z+.028*sin(a)),(.015,.006,.013),c,BOIS,14,6)
def appleplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(4):
  a=tau*i/4;xx=x+.058*cos(a);zz=z+.058*sin(a);m.boule((xx,.054,zz),(.037,.037,.036),t if i%2 else 'b96d50',BOIS,22,10);m.poutre((xx,.088,zz),(xx+.008,.105,zz),.004,c,BOIS)
def hardcases(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for i in range(2):
  xx=x+(i-.5)*.135;box(m,(xx,.061,z),(.107,.074,.13),t);box(m,(xx,.104,z),(.109,.015,.13),c)
  for s in (-1,1):m.poutre((xx+s*.038,.112,z-.055),(xx+s*.038,.112,z+.055),.005,c,BOIS)
def skeintray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for i in range(3):
  xx=x+(i-1)*.086
  for j in range(3):m.courbe([(xx+.033*cos(a*tau/24),.032+j*.009,z+.061*sin(a*tau/24))for a in range(25)],.006,t if i%2 else c,ÉTOFFE,7)
  m.poutre((xx-.036,.045,z),(xx+.036,.045,z),.008,c,ÉTOFFE)
def threecups(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.32,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.085;h=.055+i*.01;tour(m,(xx,.022,z),[(0,.025),(.007,.033),(h,.036),(h+.004,.031),(h+.004,.024),(.014,.019)],t if i%2 else c,ÉMAIL,20,boucher=False)
  m.courbe([(xx,.035,z+.026),(xx,.05,z+.054),(xx,.068,z+.048),(xx,.075,z+.03)],.006,c,LAITON,7)
def pyramids(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(4):
  xx=x+(i%2-.5)*.111;zz=z+(i//2-.5)*.085;h=.045+(i%3)*.008;tour(m,(xx,.024,zz),[(0,.033),(.008,.033),(h,.012),(h+.008,.008)],t if i%2 else c,BOIS,4)
F={f.__name__:f for f in (briocheplate,linenparcels,markingkit,dockmodels,turtlefigure,appleplate,hardcases,skeintray,threecups,pyramids)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('briocheplate','appleplate','threecups') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV27'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
