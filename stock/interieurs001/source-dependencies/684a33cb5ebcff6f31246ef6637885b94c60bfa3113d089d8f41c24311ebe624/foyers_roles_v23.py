"""V23 bounded source closure: baseline role V1-8 + original domestic object sets.
No reliance on intervening role catalogues. Varied structural furniture families."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('79684e','cec7b6','493d2d','c1a47a','ae936c','ede6d7'),('51675f','b8c5bd','364b42','b6a48b','8eaa9b','e4e9e3'),('805d53','d0b8ae','513d39','c0a184','b88f83','f1e4dc'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du plat à petites cuillères croisées','Famille de trois','Prépare cuillères et coupelle pour le repas','crossspoons','mealboard',2),
('Foyer du petit sachet de lavande','Couple de voisins','Range petits sachets de toile parfumés fictifs','lavendersachet','ribbonrack',1),
('Appartement du plateau à traits de mesure','Jeune artisane','Organise petites règles en bois et carnet','markingrulers','chalktray',0),
('Refuge des repères aux pierres debout','Quatre compagnons','Compose repères fictifs de pierres verticales et carnet','standingmarkers','routeposts',3),
('Maison du lièvre sculpté en bois','Parents et enfant','Conserve figurine de lièvre et jouet','harefigure','toycart',2),
('Foyer de la coupelle aux noisettes','Couple de jardiniers','Range noisettes stylisées et portions du repas','hazelnutdish','fruitboard',1),
('Refuge des cordons de cartes enroulées','Trois marcheurs','Rassemble petits rouleaux de carte avant départ','mapcords','travelpack',3),
('Appartement du petit porte-aiguilles textile','Habitante qui aime repriser','Range accessoires factices et tissus','needleholder','needlewheel',0),
('Maison du petit pot à bec pincé','Famille et deux amis','Prépare vaisselle et pichet miniature','pinchjug','handlepots',2),
('Foyer des jouets en blocs empilés','Couple et enfant','Trie blocs décoratifs de bois','blockstack','gamecase',2),
('Maison des cuillères de cuisine anciennes','Couple de retraités','Réunit cuillères et pièces de mémoire','crossspoons','keepsakerack',1),
('Appartement des sachets brodés','Apprentie couturière','Range sachets et carnet de couture','lavendersachet','ribbonbook',0),
('Maison des règles des aïeux','Famille et invité','Range règles à marques et petit carnet fictif','markingrulers','folio',2),
('Refuge des pierres debout de la carte','Guilde de jeunes voyageurs','Compose repères de pierre et notes','standingmarkers','foldedmap',3),
('Foyer du lièvre et du chariot','Parents et deux enfants','Décore figurine de lièvre et jouet','harefigure','toycart',2),
('Appartement des noisettes de bois','Jeune habitant','Dispose noisettes stylisées sur plat','hazelnutdish','dishrack',0),
('Maison des cartes à lien ancien','Parents et grand-parent','Range rouleaux et notes privées','mapcords','folio',2),
('Foyer du porte-aiguilles et des rubans','Couple de promeneurs','Dépose accessoires factices et ruban','needleholder','perfumer',1),
('Maison du pichet à bec des invités','Famille et deux visiteurs','Dispose pichet et tasses','pinchjug','teatray',2),
('Appartement des cubes à motifs gravés','Apprenti artiste','Trie blocs en bois et carnet','blockstack','leafpress',0),
('Foyer des cuillères et du panier du soir','Famille de trois','Pose cuillères et panier','crossspoons','lunchbasket',2),
('Maison des sachets de la veillée','Deux proches et ami','Dispose sachets et tissus repliés','lavendersachet','stringframe',1),
('Refuge des règles de préparation de route','Trois compagnons','Trie règles décoratives et notes de route','markingrulers','bootrack',3),
('Maison des pierres levées de souvenir','Couple de retraités','Compose pierres miniatures et coupelle','standingmarkers','pictureframe',1),
('Appartement du lièvre aux oreilles dressées','Jeune voyageuse','Conserve figurine et poupée textile','harefigure','clothdoll',0),
('Maison des noisettes du goûter','Famille et un invité','Dispose noisettes stylisées et panier','hazelnutdish','fruitnet',2),
('Refuge des cartes nouées pour demain','Quatre compagnons','Rassemble cartes, sacs et rouleaux','mapcords','canteenrack',3),
('Maison du coussinet de couture des aïeux','Parents et grand-parent','Conserve coussinet et petites pièces de mémoire','needleholder','buttoncase',2),
('Foyer du pot à bec et des feuilles du seuil','Couple et visiteur','Dispose pichet et plante au seuil','pinchjug','flowerpress',1),
('Maison des cubes de l’enfant','Parents et jeune enfant','Range cubes décoratifs et jouets','blockstack','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+1)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def crossspoons(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.23,.022,.15),c)
 for i in range(2):
  xx=x+(i-.5)*.09;m.boule((xx,.034,z-.033),(.027,.012,.02),t,BOIS,18,8);m.poutre((xx,.034,z-.018),(xx+.024*(1-2*i),.034,z+.063),.008,c,BOIS)
def lavendersachet(m,x,z,c,t,seed):
 box(m,(x,.01,z),(.24,.02,.15),c,ÉTOFFE)
 for i in range(2):
  xx=x+(i-.5)*.108;m.boule((xx,.043,z),(.044,.026,.046),t,ÉTOFFE,20,10);m.poutre((xx-.029,.065,z),(xx+.029,.065,z),.004,c,ÉTOFFE);m.courbe([(xx-.008,.066,z),(xx-.018,.07,z+.017),(xx-.003,.069,z+.014)],.003,c,ÉTOFFE,6)
def markingrulers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.17),c)
 for i in range(2):
  zz=z+(i-.5)*.055;box(m,(x,.031,zz),(.20,.018,.036),t)
  for j in range(9):xx=x+(j-4)*.02;m.poutre((xx,.041,zz-.013),(xx,.041,zz-.002+(j%2)*.004),.0015,c,BOIS)
def standingmarkers(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(3):
  xx=x+(i-1)*.067;h=.041+i*.012;m.boule((xx,.026+h*.54,z),(.025,h*.56,.021),t if i%2 else c,GRÈS,16,8)
def harefigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.19,.022,.12),c);m.boule((x-.015,.058,z),(.053,.038,.036),t,BOIS,20,10);m.boule((x+.036,.085,z),(.029,.031,.026),c,BOIS,18,8)
 for s in (-1,1):m.poutre((x+.04,.105,z+s*.01),(x+.029,.158,z+s*.012),.009,t,BOIS)
 m.boule((x-.066,.054,z),(.023,.021,.021),c,BOIS,16,8)
def hazelnutdish(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.059),(.013,.083),(.034,.091),(.035,.081),(.016,.064)],c,ÉMAIL,22,boucher=False)
 for i in range(6):
  a=tau*i/6;xx=x+.039*cos(a);zz=z+.039*sin(a);m.boule((xx,.038,zz),(.019,.023,.019),t,BOIS,18,8);m.boule((xx,.057,zz),(.015,.006,.015),c,BOIS,14,6)
def mapcords(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.1;m.poutre((xx,.044,z-.06),(xx,.044,z+.06),.022,t,ÉTOFFE)
  for s in (-1,1):m.courbe([(xx+.024*cos(a*tau/20),.044+.024*sin(a*tau/20),z+s*.016)for a in range(21)],.004,c,ÉTOFFE,7)
def needleholder(m,x,z,c,t,seed):
 box(m,(x,.01,z),(.24,.02,.15),c);m.boule((x,.035,z),(.087,.016,.045),t,ÉTOFFE,22,8)
 for i in range(5):
  xx=x+(i-2)*.025;m.poutre((xx,.047,z-.025),(xx+.009,.05,z+.031),.0025,c,FER);m.boule((xx+.009,.05,z+.031),(.005,.004,.004),c,BOIS,12,5)
def pinchjug(m,x,z,c,t,seed):
 tour(m,(x-.014,0,z),[(0,.038),(.018,.051),(.070,.046),(.095,.032),(.108,.038),(.108,.029),(.022,.025)],t,ÉMAIL,24,boucher=False)
 m.courbe([(x+.028,.03,z),(x+.056,.046,z),(x+.056,.075,z),(x+.024,.092,z)],.007,c,LAITON,8)
def blockstack(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(3):
  xx=x+(i-1)*.072;box(m,(xx,.053,z),(.054,.054,.054),t if i%2 else c)
  if i%2==0:box(m,(xx,.101,z),(.039,.042,.039),c if i%2 else t)
F={f.__name__:f for f in (crossspoons,lavendersachet,markingrulers,standingmarkers,harefigure,hazelnutdish,mapcords,needleholder,pinchjug,blockstack)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('crossspoons','hazelnutdish','pinchjug') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV23'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
