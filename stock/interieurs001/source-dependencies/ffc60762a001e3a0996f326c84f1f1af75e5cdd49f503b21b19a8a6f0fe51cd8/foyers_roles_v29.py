"""V29 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('765e4c','d0c3b0','4a3e34','c3ad89','a99777','eee5d7'),('536c62','b7c8ba','364d43','b2a287','88ab98','e6e9de'),('825e53','cfb8aa','543e38','c4a280','b78d83','f1e4dc'),('625b70','c0bdcc','454050','bca98e','a28db4','ece8ed'),('746746','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison de la corbeille à grande anse','Famille de trois','Prépare corbeille du repas et vaisselle','handbasket','mealboard',2),
('Foyer du support à ceintures de toile','Couple de voisins','Range ceintures et linge','beltboard','ribbonrack',1),
('Appartement du plateau à pinceaux inclinés','Jeune artisane','Organise accessoires de dessin et carnet','brushrest','chalktray',0),
('Refuge des repères aux petits escaliers','Quatre compagnons','Compose repères fictifs d’escaliers miniatures','stepmodels','routeposts',3),
('Maison de la petite loutre sculptée','Parents et enfant','Conserve figurine de loutre et jouet','otterfigure','toycart',2),
('Foyer du plat de grappes de bois','Couple de jardiniers','Range grappes stylisées et portions du repas','grapeplate','fruitboard',1),
('Refuge des gourdes dans étuis de corde','Trois marcheurs','Rassemble petits étuis et gourdes','ropeflasks','travelpack',3),
('Appartement de la coupelle à savon rond','Habitante qui aime repriser','Range accessoires de toilette','soapdishround','needlewheel',0),
('Maison du service de trois assiettes','Famille et deux amis','Prépare assiettes et vaisselle','threeplates','handlepots',2),
('Foyer du jeu de quatre chevilles peintes','Couple et enfant','Trie pièces de jeu en bois','peggame','gamecase',2),
('Maison de la corbeille des aïeux','Couple de retraités','Réunit corbeille et souvenirs','handbasket','keepsakerack',1),
('Appartement des ceintures de couture','Apprentie couturière','Range ceintures et carnet','beltboard','ribbonbook',0),
('Maison des pinceaux sur berceau','Famille et invité','Range accessoires de dessin et carnet','brushrest','folio',2),
('Refuge des marches de repère de la carte','Guilde de jeunes voyageurs','Compose maquettes de marches et notes','stepmodels','foldedmap',3),
('Foyer de la loutre et du chariot','Parents et deux enfants','Décore figurine et jouet','otterfigure','toycart',2),
('Appartement des grappes sculptées','Jeune habitant','Dispose grappes stylisées sur plat','grapeplate','dishrack',0),
('Maison des gourdes gainées anciennes','Parents et grand-parent','Range gourdes et notes privées','ropeflasks','folio',2),
('Foyer de la coupelle à savon et du flacon','Couple de promeneurs','Dépose accessoires de toilette','soapdishround','perfumer',1),
('Maison des trois assiettes des convives','Famille et deux visiteurs','Dispose assiettes et tasses','threeplates','teatray',2),
('Appartement des chevilles de jeu rangées','Apprenti artiste','Trie pièces en bois et carnet','peggame','leafpress',0),
('Foyer de la corbeille du goûter','Famille de trois','Pose corbeille et portions','handbasket','lunchbasket',2),
('Maison des ceintures de la veillée','Deux proches et ami','Dispose ceintures et tissus repliés','beltboard','stringframe',1),
('Refuge des pinceaux du carnet de route','Trois compagnons','Trie accessoires et notes de route','brushrest','bootrack',3),
('Maison des petits escaliers de souvenir','Couple de retraités','Conserve maquettes et coupelle','stepmodels','pictureframe',1),
('Appartement de la loutre de poche','Jeune voyageuse','Conserve figurine et poupée','otterfigure','clothdoll',0),
('Maison des grappes du repas partagé','Famille et un invité','Dispose grappes stylisées et panier','grapeplate','fruitnet',2),
('Refuge des gourdes gainées pour demain','Quatre compagnons','Rassemble gourdes, sacs et rouleaux','ropeflasks','canteenrack',3),
('Maison de la coupelle à savon des aïeux','Parents et grand-parent','Conserve coupelle et souvenirs','soapdishround','buttoncase',2),
('Foyer des assiettes et des feuilles du seuil','Couple et visiteur','Dispose assiettes et plante','threeplates','flowerpress',1),
('Maison des chevilles du jeu d’enfant','Parents et jeune enfant','Range pièces et jouets','peggame','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+2)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def handbasket(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.073),(.015,.092),(.09,.124),(.096,.114),(.028,.075)],c,BOIS,24,boucher=False)
 for i in range(5):
  a=tau*i/5;m.boule((x+.056*cos(a),.044,z+.056*sin(a)),(.027,.028,.026),t,BOIS,18,8)
 m.courbe([(x+.118*cos(a*pi/20),.094+.11*sin(a*pi/20),z)for a in range(21)],.011,t,BOIS,8)
def beltboard(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(3):
  xx=x+(i-1)*.086;m.courbe([(xx+.03*cos(a*tau/24),.036,z+.067*sin(a*tau/24))for a in range(25)],.008,t if i%2 else c,ÉTOFFE,8)
  for s in (-1,1):m.poutre((xx+s*.022,.043,z-.017),(xx+s*.022,.043,z+.017),.004,c,LAITON)
def brushrest(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c);box(m,(x,.034,z+.043),(.275,.044,.035),t)
 for i in range(4):
  xx=x+(i-1.5)*.064;m.poutre((xx,.029,z-.074),(xx,.061,z+.055),.006,c,BOIS);m.boule((xx,.065,z+.065),(.011,.013,.024),t,ÉTOFFE,14,7)
def stepmodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(3):h=.025+j*.020;box(m,(xx,.024+h/2,z+(j-1)*.044),(.10,h,.043),t if i%2 else c)
def otterfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.15),c);m.boule((x-.013,.054,z),(.078,.034,.031),t,BOIS,24,10);m.boule((x+.067,.07,z),(.028,.025,.026),c,BOIS,18,8)
 m.courbe([(x-.075,.047,z),(x-.10,.075,z+.022),(x-.09,.105,z+.033)],.015,t,BOIS,8)
 for s in (-1,1):m.boule((x+.034,.032,z+s*.026),(.024,.014,.017),c,BOIS,16,6)
def grapeplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(8):
  a=tau*i/8;xx=x+.064*cos(a);zz=z+.055*sin(a);m.boule((xx,.045,zz),(.022,.022,.022),t if i%2 else '62506b',BOIS,18,8)
 m.poutre((x-.03,.055,z),(x+.043,.059,z+.018),.005,c,BOIS)
def ropeflasks(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.32,.026,.19),c)
 for i in range(2):
  xx=x+(i-.5)*.145;m.boule((xx,.086,z),(.055,.059,.047),t,ÉTOFFE,24,10);tour(m,(xx,.14,z),[(0,.021),(.024,.022),(.028,.016)],c,BOIS,16)
  for h in (.065,.095):m.courbe([(xx+.053*cos(a*tau/24),h,z+.044*sin(a*tau/24))for a in range(25)],.005,c,ÉTOFFE,7)
def soapdishround(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.067),(.012,.088),(.028,.095),(.032,.086),(.016,.06)],c,ÉMAIL,24,boucher=False)
 m.boule((x,.045,z),(.053,.028,.048),t,GRÈS,22,10)
 for i in range(3):m.courbe([(x+.051*cos(a*pi/12),.048+.025*sin(a*pi/12),z+(i-1)*.019)for a in range(13)],.0025,c,GRÈS,6)
def threeplates(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.103;zz=z+(i%2-.5)*.03;tour(m,(xx,0,zz),[(0,.043),(.008,.047),(.017,.051),(.019,.046),(.008,.036)],t if i%2 else c,ÉMAIL,20,boucher=False)
def peggame(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.075;h=.041+(i%3)*.008;tour(m,(xx,.024,zz),[(0,.024),(.005,.025),(.011,.017),(h,.014),(h+.007,.011)],t if i%2 else c,BOIS,16)
F={f.__name__:f for f in (handbasket,beltboard,brushrest,stepmodels,otterfigure,grapeplate,ropeflasks,soapdishround,threeplates,peggame)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('handbasket','grapeplate','threeplates') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV29'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
