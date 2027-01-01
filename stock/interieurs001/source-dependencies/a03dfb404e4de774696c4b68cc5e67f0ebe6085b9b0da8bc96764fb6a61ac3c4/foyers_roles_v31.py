"""V31 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('78604f', 'cdc1ad', '4b3932', 'bda58e', 'a38c75', 'efe5d8'), ('567068', 'bdc7be', '374e48', 'b2a28c', '879c95', 'e4ede8'), ('815e50', 'cfbdaa', '543e36', 'c29f82', 'b5947b', 'f1e4dc'), ('65647a', 'c5c6cf', '414350', 'b9aa96', '9e9faf', 'eae9ee'), ('756b4c', 'c8bc9c', '504738', 'c2af83', 'b2a36d', 'ede4d0'), ('596a73', 'b5c5c8', '3e4c57', 'afaa96', '909eaa', 'e6eced'), ('875f48', 'cebf9e', '5b402e', 'c9a877', 'b9a170', 'f0e2d0'), ('686d57', 'c5c9b5', '454a3d', 'b8ab92', 'a2a984', 'eaebdf'), ('785a66', 'c6b6c1', '503b48', 'b8a198', 'b18b9e', 'efe3e4'), ('5e6057', 'c1c1af', '3e4339', 'b8a98c', 'a49b88', 'e9e7da'))
DATA=(
('Logis des louches de cuisine en bois', 'Famille de trois', 'Trie louches et vaisselle après repas', 'ladlerack', 'mealboard', 2),
('Foyer du rouleau de rubans suspendus', 'Couple de voisins', 'Range rubans et tissu', 'ribbonroller', 'ribbonrack', 1),
('Appartement du plateau à cuillers gravées', 'Jeune artisane', 'Organise cuillers et dessins', 'spoontray', 'chalktray', 0),
('Refuge des repères aux pierres empilées', 'Quatre compagnons', 'Compose repères fictifs de voyage', 'cairnmodels', 'routeposts', 3),
('Maison du hérisson portant une pomme', 'Parents et enfant', 'Conserve figurine et jouet', 'hedgehogfigure', 'toycart', 2),
('Foyer du plat aux poires sculptées', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'pearplate', 'fruitboard', 1),
('Refuge des timbales emboîtées', 'Trois marcheurs', 'Rassemble tasses et notes', 'nestedcups', 'travelpack', 3),
('Appartement de la pierre à poncer dans son bol', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'pumicebowl', 'needlewheel', 0),
('Maison du plat à quatre compartiments', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'dividedplatter', 'handlepots', 2),
('Foyer du jeu de billes dans la rigole', 'Couple et enfant', 'Trie pièces de jeu en bois', 'marbletrack', 'gamecase', 2),
('Maison des louches du festin ancien', 'Couple de retraités', 'Réunit louches et souvenirs', 'ladlerack', 'keepsakerack', 1),
('Appartement des rubans roulés sur axe', 'Apprentie couturière', 'Range rubans et carnet', 'ribbonroller', 'ribbonbook', 0),
('Maison des cuillers au plateau incrusté', 'Famille et invité', 'Range accessoires de cuisine et carnet', 'spoontray', 'folio', 2),
('Refuge des cairns de la carte familiale', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'cairnmodels', 'foldedmap', 3),
('Foyer du hérisson et chariot à pomme', 'Parents et deux enfants', 'Décore figurine et jouet', 'hedgehogfigure', 'toycart', 2),
('Appartement des poires de bois sur plat', 'Jeune habitant', 'Dispose fruits stylisés sur plat', 'pearplate', 'dishrack', 0),
('Maison des timbales à bord roulé', 'Parents et grand-parent', 'Range timbales et notes privées', 'nestedcups', 'folio', 2),
('Foyer de la pierre ponce et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'pumicebowl', 'perfumer', 1),
('Maison du plat compartimenté des convives', 'Famille et deux visiteurs', 'Dispose plats et tasses', 'dividedplatter', 'teatray', 2),
('Appartement des billes et du carnet', 'Apprenti artiste', 'Trie billes et carnet', 'marbletrack', 'leafpress', 0),
('Foyer des louches du repas de midi', 'Famille de trois', 'Pose louches et portions', 'ladlerack', 'lunchbasket', 2),
('Maison des rubans sur dévidoir de veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'ribbonroller', 'stringframe', 1),
('Refuge des cuillers du voyage', 'Trois compagnons', 'Trie accessoires et notes de route', 'spoontray', 'bootrack', 3),
('Maison des cairns miniatures des aïeux', 'Couple de retraités', 'Conserve pierres et coupelle', 'cairnmodels', 'pictureframe', 1),
('Appartement du hérisson de poche', 'Jeune voyageuse', 'Conserve figurine et poupée', 'hedgehogfigure', 'clothdoll', 0),
('Maison des poires du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'pearplate', 'fruitnet', 2),
('Refuge des timbales du départ matinal', 'Quatre compagnons', 'Rassemble tasses, sacs et rouleaux', 'nestedcups', 'canteenrack', 3),
('Maison du bol de pierre et souvenirs', 'Parents et grand-parent', 'Conserve bol et souvenirs', 'pumicebowl', 'buttoncase', 2),
('Foyer du plat cloisonné et feuilles', 'Couple et visiteur', 'Dispose plats et plante', 'dividedplatter', 'flowerpress', 1),
('Maison des billes du jeu d’enfant', 'Parents et jeune enfant', 'Range billes et jouets', 'marbletrack', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))


def ladlerack(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c);box(m,(x,.042,z+.048),(.28,.036,.034),t)
 for i in range(3):
  xx=x+(i-1)*.091
  m.poutre((xx,.034,z-.055),(xx,.061,z+.062),.007,c,BOIS);tour(m,(xx,.026,z-.055),[(0,.017),(.006,.026),(.018,.035),(.021,.031),(.009,.019)],t,BOIS,20,boucher=False)
def ribbonroller(m,x,z,c,t,seed):
 box(m,(x,.01,z),(.32,.02,.18),c)
 for side in (-1,1):
  box(m,(x+side*.126,.066,z),(.025,.092,.10),t)
 m.poutre((x-.133,.1,z),(x+.133,.1,z),.012,c,BOIS)
 for i in range(3):
  xx=x+(i-1)*.078
  # revolved rings around axis x, independently sliced surfaces
  for a in range(24):
   k0=a*tau/24;k1=(a+1)*tau/24;rad=.042+i*.003
   m.face([(xx-.028,.1+rad*cos(k0),z+rad*sin(k0)),(xx+.028,.1+rad*cos(k0),z+rad*sin(k0)),(xx+.028,.1+rad*cos(k1),z+rad*sin(k1)),(xx-.028,.1+rad*cos(k1),z+rad*sin(k1))],t if i%2 else c,ÉTOFFE)
  for side in (-1,1):
   for a in range(24):
    k0=a*tau/24;k1=(a+1)*tau/24;rad=.042+i*.003
    m.face([(xx+side*.028,.1+.011*cos(k0),z+.011*sin(k0)),(xx+side*.028,.1+rad*cos(k0),z+rad*sin(k0)),(xx+side*.028,.1+rad*cos(k1),z+rad*sin(k1)),(xx+side*.028,.1+.011*cos(k1),z+.011*sin(k1))],c,ÉTOFFE)
def spoontray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(4):
  xx=x+(i-1.5)*.064;zz=z+(i%2-.5)*.019
  m.poutre((xx,.031,zz-.071),(xx,.035,zz+.031),.005,t,BOIS)
  tour(m,(xx,.024,zz+.043),[(0,.012),(.007,.021),(.015,.026),(.018,.023),(.008,.015)],c,BOIS,20,boucher=False)
def cairnmodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.19),c)
 for i in range(3):
  xx=x+(i-1)*.095;h=.024
  for j in range(2+i):
   rad=.039-j*.007;dy=.026-j*.003;m.boule((xx+(.004 if j%2 else -.003),h+dy*.49,z),(.035-j*.006,dy*.53,rad*.86),t if j%2 else c,GRÈS,18,8);h+=dy*.92
def hedgehogfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.24,.022,.15),c)
 m.boule((x-.013,.054,z),(.073,.035,.041),t,BOIS,26,10);m.boule((x+.067,.052,z),(.028,.022,.023),c,BOIS,18,8)
 for i in range(4):
  xx=x-.059+i*.024
  for j in range(-1,2):
   zz=z+j*.021;m.poutre((xx,.074,zz),(xx-.009,.100-abs(j)*.007,zz+j*.006),.007,c,BOIS)
 m.boule((x-.023,.104,z),(.021,.021,.020),'98725a',BOIS,18,8);m.poutre((x-.023,.123,z),(x-.02,.13,z),.0025,c,BOIS)
def pearplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.076),(.012,.115),(.035,.13),(.041,.122),(.018,.082)],c,ÉMAIL,26,boucher=False)
 for i in range(4):
  a=tau*i/4;xx=x+.055*cos(a);zz=z+.048*sin(a)
  tour(m,(xx,.016,zz),[(0,.015),(.012,.027),(.035,.031),(.051,.02),(.070,.014),(.074,.006)],t if i%2 else 'b2a374',BOIS,20);m.poutre((xx,.09,zz),(xx+.004,.104,zz),.0025,c,BOIS)
def nestedcups(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(2):
  xx=x+(i-.5)*.13
  for j in range(2+i):
   base=.024+j*.036;rad=.046-j*.006
   tour(m,(xx,base,z),[(0,rad*.7),(.008,rad*.82),(.056,rad),(.06,rad*.92),(.019,rad*.65)],t if j%2 else c,ÉMAIL,24,boucher=False)
def pumicebowl(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.068),(.012,.096),(.048,.107),(.053,.098),(.019,.065)],c,ÉMAIL,26,boucher=False)
 m.boule((x,.055,z),(.055,.035,.039),t,GRÈS,20,10)
 for j in range(3):
  for i in range(3):
   xx=x+(i-1)*.021;zz=z+(j-1)*.016;m.boule((xx,.079-abs(i-1)*.004,zz),(.008,.003,.006),c,GRÈS,12,6)
def dividedplatter(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.33,.024,.19),c)
 for su in (-1,1):box(m,(x+su*.156,.036,z),(.018,.035,.19),t);box(m,(x,.036,z+su*.086),(.31,.035,.018),t)
 box(m,(x,.036,z),(.015,.035,.17),t);box(m,(x,.036,z),(.31,.035,.012),t)
 for i in range(4):m.boule((x+(-1 if i%2 else 1)*.075,.045,z+(-1 if i<2 else 1)*.043),(.022,.022,.020),c if i%2 else '8b6750',BOIS,16,8)
def marbletrack(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for j in range(3):
  zz=z+(j-1)*.054
  for s in (-1,1):box(m,(x,.034,zz+s*.020),(.27,.022,.008),t)
  for i in range(2):
   xx=x+(i-.5)*.090+(j-1)*.017;m.boule((xx,.042,zz),(.018,.018,.018),c if i%2 else t,GRÈS,18,8)
F={f.__name__:f for f in (ladlerack,ribbonroller,spoontray,cairnmodels,hedgehogfigure,pearplate,nestedcups,pumicebowl,dividedplatter,marbletrack)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('ladlerack','pearplate','dividedplatter') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV31'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
