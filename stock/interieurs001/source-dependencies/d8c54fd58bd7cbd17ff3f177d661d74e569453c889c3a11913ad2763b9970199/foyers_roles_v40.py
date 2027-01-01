"""V40 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b4938', 'd6bea0', '382a22', 'a98c65', 'c78d59', 'f4e3c9'), ('395c58', 'b7c9c1', '273c39', '9ca58a', '689e90', 'e5efeb'), ('7c493f', 'd4beaf', '4b3029', 'bfa18a', 'a85242', 'f4e6d9'), ('4b5675', 'bfc7db', '30364e', 'a8a6aa', '899bc1', 'e9edf6'), ('6a603a', 'd4cda0', '403b27', 'bbaa7f', 'b69b4c', 'eee8d1'), ('365662', 'bfd1d4', '263c47', 'a3b2a7', '79a6b0', 'e6f0ee'), ('87502f', 'dac09b', '53321e', 'c8ac75', 'c58d42', 'f4e7d0'), ('596247', 'cad0b9', '39422f', 'b0b296', '899b66', 'ecefdd'), ('704658', 'd0bccb', '4a2d3e', 'b8a5a8', 'a6729b', 'f1e4eb'), ('526059', 'c7cdbf', '303b34', 'b6b29a', '9ba88b', 'eceee3'))
DATA=(
('Logis des coupelles aux dattes de bois', 'Famille de trois', 'Trie fruits décoratifs et prépare repas', 'datebowls', 'mealboard', 2),
('Foyer des écheveaux à trois teintes', 'Couple de voisins', 'Range écheveaux, tissus et accessoires', 'yarnhanks', 'ribbonrack', 1),
('Appartement du plateau à cales de dessin', 'Jeune artisane', 'Organise outils de dessin et carnet', 'drawingwedges', 'chalktray', 0),
('Refuge des repères aux petites haltes', 'Quatre compagnons', 'Compose repères fictifs de passage', 'waystationmodels', 'routeposts', 3),
('Maison du petit crabe sculpté', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'crabfigure', 'toycart', 2),
('Foyer du panier aux noix longues', 'Couple de jardiniers', 'Pose fruits secs décoratifs et portions', 'almondbasket', 'fruitboard', 1),
('Refuge des étuis cylindriques de voyage', 'Trois marcheurs', 'Rassemble objets de route et notes', 'tubecases', 'travelpack', 3),
('Appartement des coupelles et galets polis', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'stonecups', 'needlewheel', 0),
('Maison du plateau à petites cruches', 'Famille et deux amis', 'Prépare vaisselle et repas ensemble', 'jugtray', 'handlepots', 2),
('Foyer des jetons à trois pétales', 'Couple et enfant', 'Trie pièces de jeu en bois', 'trilobetokens', 'gamecase', 2),
('Maison des dattes dans les coupelles des aînés', 'Couple de retraités', 'Réunit fruits et souvenirs', 'datebowls', 'keepsakerack', 1),
('Appartement des écheveaux liés et linge', 'Apprentie couturière', 'Range tissus et carnet', 'yarnhanks', 'ribbonbook', 0),
('Maison des cales du plateau de dessin', 'Famille et invité', 'Range accessoires de dessin et carnet', 'drawingwedges', 'folio', 2),
('Refuge des haltes miniatures sur la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'waystationmodels', 'foldedmap', 3),
('Foyer du crabe sculpté et du chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'crabfigure', 'toycart', 2),
('Appartement des amandes en panier bas', 'Jeune habitant', 'Dispose fruits stylisés en panier', 'almondbasket', 'dishrack', 0),
('Maison des étuis cylindriques des voyageurs', 'Parents et grand-parent', 'Range étuis et notes privées', 'tubecases', 'folio', 2),
('Foyer des galets polis et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'stonecups', 'perfumer', 1),
('Maison des petites cruches des convives', 'Famille et deux visiteurs', 'Dispose cruches et coupelles', 'jugtray', 'teatray', 2),
('Appartement des jetons pétales et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'trilobetokens', 'leafpress', 0),
('Foyer des dattes du goûter', 'Famille de trois', 'Pose dattes et portions', 'datebowls', 'lunchbasket', 2),
('Maison des écheveaux liés de veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'yarnhanks', 'stringframe', 1),
('Refuge des cales de dessin du carnet', 'Trois compagnons', 'Trie accessoires et notes de route', 'drawingwedges', 'bootrack', 3),
('Maison des petites haltes de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'waystationmodels', 'pictureframe', 1),
('Appartement du crabe miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'crabfigure', 'clothdoll', 0),
('Maison des amandes du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'almondbasket', 'fruitnet', 2),
('Refuge des étuis cylindriques du matin', 'Quatre compagnons', 'Rassemble étuis, sacs et rouleaux', 'tubecases', 'canteenrack', 3),
('Maison des coupelles aux galets anciens', 'Parents et grand-parent', 'Conserve coupelles et souvenirs', 'stonecups', 'buttoncase', 2),
('Foyer des cruches et feuilles du seuil', 'Couple et visiteur', 'Dispose coupelles et plante', 'jugtray', 'flowerpress', 1),
('Maison des jetons pétales de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'trilobetokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+2)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def datebowls(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.090;zz=z+(i%2-.5)*.032
  tour(m,(xx,0,zz),[(0,.032),(.010,.039),(.034,.045),(.037,.041),(.012,.029)],t if i%2 else c,ÉMAIL,22,boucher=False)
  for j in range(4):
   a=tau*j/4;m.boule((xx+.016*cos(a),.024,zz+.016*sin(a)),(.009,.011,.016),'8e563d',BOIS,18,8);m.poutre((xx+.016*cos(a),.034,zz+.016*sin(a)-.011),(xx+.016*cos(a),.034,zz+.016*sin(a)+.011),.0014,'b68a65',BOIS)
def yarnhanks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.32,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.088
  for j in range(5):
   m.courbe([(xx+(.025+j*.0015)*cos(a*tau/32),.036+.002*j,z+(.062-j*.004)*sin(a*tau/32))for a in range(33)],.003,t if i%2 else c,ÉTOFFE,7)
  for s in (-1,1):m.poutre((xx-.029,.046,z+s*.038),(xx+.029,.046,z+s*.038),.004,c,ÉTOFFE)
def drawingwedges(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;u=xx-.033;v=xx+.033;zz=z-.037
  p=(u,.024,zz);q=(v,.024,zz);r=(v,.061,zz);P=(u,.024,z+.037);Q=(v,.024,z+.037);R=(v,.061,z+.037)
  for face in ((p,r,q),(P,Q,R),(p,q,Q,P),(q,r,R,Q),(r,p,P,R)):m.face(list(face),t if i%2 else c,BOIS)
  for j in range(3):m.poutre((u+.014+j*.014,.031+j*.008,z-.028),(u+.014+j*.014,.031+j*.008,z+.028),.0015,c,BOIS)
def waystationmodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.145;h=.080+.008*i
  box(m,(xx,.050,z),(.086,.052,.075),t)
  for s in (-1,1):m.poutre((xx+s*.05,.024,z-.038),(xx+s*.05,.024+h,z-.038),.004,c,BOIS)
  for s in (-1,1):m.face([(xx,.024+h+.019,z-.052),(xx+s*.060,.024+h,z-.052),(xx+s*.060,.024+h,z+.052),(xx,.024+h+.019,z+.052)],c,BOIS)
  box(m,(xx,.037,z+.039),(.032,.026,.004),c)
def crabfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.245,.022,.15),c);m.boule((x,.052,z),(.053,.030,.039),t,BOIS,24,10)
 for side in (-1,1):
  for j in range(3):
   xx=x+(j-1)*.027;m.courbe([(xx,.046,z+side*.029),(xx-.007,.038,z+side*.053),(xx+.010,.030,z+side*.064)],.005,c,BOIS,8)
  m.poutre((x+.036,.055,z+side*.024),(x+.070,.064,z+side*.033),.009,t,BOIS);m.boule((x+.085,.066,z+side*.030),(.017,.014,.013),c,BOIS,18,8)
  m.poutre((x+.020,.075,z+side*.015),(x+.029,.092,z+side*.018),.003,c,BOIS);m.boule((x+.029,.093,z+side*.018),(.006,.006,.006),c,BOIS,14,7)
def almondbasket(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.073),(.015,.092),(.070,.12),(.076,.113),(.028,.075)],c,BOIS,24,boucher=False)
 for i in range(10):
  a=tau*i/10;xx=x+.048*cos(a);zz=z+.048*sin(a)
  m.boule((xx,.042,zz),(.012,.014,.021),'b79a68',BOIS,18,8)
  m.poutre((xx,.054,zz-.013),(xx,.054,zz+.013),.0015,c,BOIS)
def tubecases(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13;h=.083+i*.022
  tour(m,(xx,.024,z),[(0,.034),(.008,.039),(h,.038),(h+.007,.036)],t if i else c,BOIS,24)
  for j in (.024,.053):m.courbe([(xx+.04*cos(a*tau/24),.024+j,z+.04*sin(a*tau/24))for a in range(25)],.003,c,ÉTOFFE,8)
  m.courbe([(xx+.023*cos(a*pi/12),.030+h+.018*sin(a*pi/12),z)for a in range(13)],.004,c,BOIS,8)
def stonecups(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.13
  tour(m,(xx,0,z),[(0,.044),(.009,.058),(.028,.064),(.033,.06),(.011,.041)],c,ÉMAIL,26,boucher=False)
  for j in range(3):
   a=tau*j/3;m.boule((xx+.021*cos(a),.023,z+.021*sin(a)),(.019,.013,.017),t if i%2 else 'b1b2a4',GRÈS,22,10)
def jugtray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134;h=.074+i*.030
  tour(m,(xx,.024,z),[(0,.026),(.011,.038),(.04,.044),(h-.022,.033),(h,.023),(h+.008,.026),(h+.010,.022),(.018,.021)],t if i else c,ÉMAIL,24,boucher=False)
  m.courbe([(xx-.034,.060,z),(xx-.061,.072,z),(xx-.054,.024+h-.012,z),(xx-.025,.024+h,z)],.004,c,ÉMAIL,8)
def trilobetokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.073;pts=[]
  for j in range(24):
   a=j*tau/24;rad=.023+.005*cos(3*a);pts.append((xx+rad*cos(a),zz+rad*sin(a)))
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%24];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.024,v),(a,.024,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.024,zz),(a,.024,b),(u,.024,v)],c,BOIS)
F={f.__name__:f for f in (datebowls,yarnhanks,drawingwedges,waystationmodels,crabfigure,almondbasket,tubecases,stonecups,jugtray,trilobetokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('datebowls','almondbasket','jugtray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV40'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
