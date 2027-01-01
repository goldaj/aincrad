"""V41 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('675344', 'd8c8aa', '3b3028', 'afa383', 'b18b67', 'f0e2cc'), ('4b6560', 'c4d2c2', '293b37', 'a4b29b', '7d9d89', 'e9eee2'), ('825344', 'd5b9ab', '4b3028', 'bda18b', 'c46d56', 'f3e4d7'), ('53596f', 'c8c8d6', '34394b', 'ada7bb', '8a8cae', 'edeaf3'), ('68623e', 'd3c99e', '42402a', 'c0b27a', 'a5a35b', 'eee6cb'), ('3e596b', 'c8d5d9', '293e49', 'a5b2b7', '76a1bb', 'eaf2f2'), ('79573b', 'ddc4a0', '513b2b', 'c7ab76', 'bd9459', 'f4e8d2'), ('536c50', 'c7d4be', '344330', 'a8bb9b', '83a26c', 'eaf0e0'), ('765360', 'd7c3d0', '482f3e', 'b8a5b4', 'ba849f', 'f1e7ee'), ('495e57', 'c5cbc1', '2d3d35', 'aeb7a2', '7f9b86', 'e8ede5'))
DATA=(
('Logis des moules à rosace du goûter', 'Famille de trois', 'Trie moules et portions', 'rosettemolds', 'mealboard', 2),
('Foyer du dévidoir à deux bras', 'Couple de voisins', 'Range fils et bobines de reprises', 'spindlecradle', 'ribbonrack', 1),
('Appartement des baguettes de mesure liées', 'Jeune artisane', 'Mesure et conserve notes', 'measuringrods', 'chalktray', 0),
('Refuge des repères aux ponts arqués', 'Quatre compagnons', 'Compose repères fictifs de passage', 'bridgearches', 'routeposts', 3),
('Maison de la petite tortue de bois', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'turtlefigure', 'toycart', 2),
('Foyer des figues séchées en corbeille', 'Couple de jardiniers', 'Pose fruits secs décoratifs et portions', 'figbasket', 'fruitboard', 1),
('Refuge des gaines de rouleaux cousues', 'Trois marcheurs', 'Rassemble objets de route et notes', 'scrollsheaths', 'travelpack', 3),
('Appartement des palettes à savon ondulées', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'soapboards', 'needlewheel', 0),
('Maison du plat aux verseuses fines', 'Famille et deux amis', 'Prépare vaisselle et repas ensemble', 'pourers', 'handlepots', 2),
('Foyer des jetons au losange arrondi', 'Couple et enfant', 'Trie pièces de jeu en bois', 'lozengetokens', 'gamecase', 2),
('Maison des rosaces de pâte des anciens', 'Couple de retraités', 'Réunit souvenirs et portions', 'rosettemolds', 'keepsakerack', 1),
('Appartement du dévidoir et tissu replié', 'Apprentie couturière', 'Range tissus et carnet', 'spindlecradle', 'ribbonbook', 0),
('Maison des baguettes et du carnet quadrillé', 'Famille et invité', 'Range accessoires de dessin et carnet', 'measuringrods', 'folio', 2),
('Refuge des ponts miniatures sur carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'bridgearches', 'foldedmap', 3),
('Foyer de la tortue et du petit chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'turtlefigure', 'toycart', 2),
('Appartement des figues en panier tressé', 'Jeune habitant', 'Dispose fruits stylisés en panier', 'figbasket', 'dishrack', 0),
('Maison des gaines à rouleaux de voyage', 'Parents et grand-parent', 'Range étuis et notes privées', 'scrollsheaths', 'folio', 2),
('Foyer des palettes à savon des promeneurs', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'soapboards', 'perfumer', 1),
('Maison des verseuses des proches', 'Famille et deux visiteurs', 'Dispose cruches et coupelles', 'pourers', 'teatray', 2),
('Appartement des jetons losange et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'lozengetokens', 'leafpress', 0),
('Foyer des moules à rosaces de fête', 'Famille de trois', 'Pose moules et portions', 'rosettemolds', 'lunchbasket', 2),
('Maison des deux dévidoirs de veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'spindlecradle', 'stringframe', 1),
('Refuge des baguettes du cartographe amateur', 'Trois compagnons', 'Trie accessoires et notes de route', 'measuringrods', 'bootrack', 3),
('Maison des ponts de souvenir en miniature', 'Couple de retraités', 'Conserve maquettes et coupelle', 'bridgearches', 'pictureframe', 1),
('Appartement de la tortue de voyage sculptée', 'Jeune voyageuse', 'Conserve figurine et poupée', 'turtlefigure', 'clothdoll', 0),
('Maison des figues du repas des cousins', 'Famille et un invité', 'Dispose fruits de bois et panier', 'figbasket', 'fruitnet', 2),
('Refuge des gaines cousues du départ', 'Quatre compagnons', 'Rassemble étuis, sacs et rouleaux', 'scrollsheaths', 'canteenrack', 3),
('Maison des palettes ondulées du grand-père', 'Parents et grand-parent', 'Conserve palettes et souvenirs', 'soapboards', 'buttoncase', 2),
('Foyer des verseuses et feuilles du matin', 'Couple et visiteur', 'Dispose coupelles et plante', 'pourers', 'flowerpress', 1),
('Maison des losanges du jeu de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'lozengetokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+2)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def rosettemolds(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;pts=[]
  for j in range(32):
   a=tau*j/32;r=.031+.006*cos(6*a);pts.append((xx+r*cos(a),z+r*sin(a)))
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%32];m.face([(u,.022,v),(a,.022,b),(a,.053,b),(u,.053,v)],t,BOIS);m.face([(xx,.022,z),(a,.022,b),(u,.022,v)],c,BOIS)
  for s in (-1,1):m.poutre((xx+s*.028,.037,z),(xx+s*.042,.037,z),.004,c,BOIS)
def spindlecradle(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.27,.024,.18),c)
 for i in (-1,1):
  xx=x+i*.075
  m.poutre((xx,.024,z-.047),(xx,.104,z-.047),.008,c,BOIS)
  m.poutre((xx,.024,z+.047),(xx,.104,z+.047),.008,c,BOIS)
  m.poutre((xx-.015,.104,z-.047),(xx+.015,.104,z+.047),.008,c,BOIS)
  for j in range(3):
   zz=z+(j-1)*.027;m.courbe([(xx+.04*cos(a*tau/24),.060+.003*j,zz+.015*sin(a*tau/24))for a in range(25)],.003,t,ÉTOFFE,8)
def measuringrods(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(3):
  zz=z+(i-1)*.045;w=.22-.025*i
  box(m,(x,.034,zz),(w,.020,.023),t if i%2 else c)
  for j in range(6):
   u=x-w/2+.025+j*w/7
   m.poutre((u,.044,zz-.008),(u,.044,zz+.007),.0014,c,BOIS)
  m.boule((x+w/2-.012,.048,zz),(.006,.004,.006),c,BOIS,14,6)
def bridgearches(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;rr=.044+.004*i
  for s in (-1,1):
   m.courbe([(xx+rr*cos(a*pi/20),.034+rr*sin(a*pi/20),z+s*.028)for a in range(21)],.006,t,BOIS,8)
  for j in range(11):
   a=pi*j/10;u=xx+rr*cos(a);v=.034+rr*sin(a)
   m.poutre((u,v,z-.036),(u,v,z+.036),.005,c,BOIS)
  for s in (-1,1):box(m,(xx+s*rr,.030,z),(.022,.012,.08),c)
def turtlefigure(m,x,z,c,t,seed):
 box(m,(x,.010,z),(.25,.020,.16),c)
 m.boule((x,.050,z),(.052,.031,.042),t,BOIS,28,12)
 for a in range(6):
  r=.027;m.courbe([(x+r*cos(a*pi/3+j*pi/9),.073-.013*j/3,z+r*sin(a*pi/3+j*pi/9))for j in range(4)],.002,c,BOIS,7)
 for u in (-1,1):
  for v in (-1,1):m.boule((x+u*.036,.028,z+v*.039),(.021,.009,.014),c,BOIS,20,8)
 m.boule((x+.067,.052,z),(.023,.017,.018),c,BOIS,20,10)
 for v in (-1,1):m.boule((x+.077,.059,z+v*.012),(.004,.004,.004),t,BOIS,12,6)
def figbasket(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.066),(.013,.083),(.053,.108),(.060,.101),(.019,.065)],c,BOIS,28,boucher=False)
 for i in range(7):
  a=tau*i/7;xx=x+.048*cos(a);zz=z+.048*sin(a)
  m.boule((xx,.041,zz),(.022,.023,.020),'8a6654',BOIS,24,10)
  m.poutre((xx,.059,zz),(xx+.005,.070,zz),.002,t,BOIS)
def scrollsheaths(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13
  m.boule((xx,.049,z),(.042,.027,.063),t if i%2 else c,ÉTOFFE,28,12)
  for s in (-1,1):m.courbe([(xx+.038*cos(a*tau/32),.049+.026*sin(a*tau/32),z+s*.034)for a in range(33)],.003,c,ÉTOFFE,8)
  m.poutre((xx-.024,.075,z),(xx+.024,.075,z),.004,c,ÉTOFFE)
def soapboards(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.143
  m.boule((xx,.012,z),(.063,.012,.050),c,BOIS,28,10)
  for j in range(4):
   u=xx+(j-1.5)*.023;m.courbe([(u+.003*sin(a*pi/8),.025,z-.036+a*.009)for a in range(9)],.002,t,BOIS,6)
  m.boule((xx,.039,z),(.037,.016,.027),t if i%2 else 'bcbca7',GRÈS,26,12)
def pourers(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.132;h=.080+.025*i
  tour(m,(xx,.024,z),[(0,.025),(.013,.035),(.044,.045),(h-.019,.028),(h,.020),(h+.009,.024),(h+.012,.020),(.019,.019)],t if i else c,ÉMAIL,26,boucher=False)
  m.courbe([(xx+.035,.064,z),(xx+.060,.068,z),(xx+.050,.024+h-.004,z),(xx+.023,.024+h,z)],.004,c,ÉMAIL,8)
def lozengetokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.08;zz=z+(i//3-.5)*.075;pts=[]
  for j in range(24):
   a=j*tau/24;rad=.023/(abs(cos(a))**1.5+abs(sin(a))**1.5)**(1/1.5)
   pts.append((xx+rad*cos(a),zz+rad*sin(a)))
  for j,(u,v) in enumerate(pts):
   a,b=pts[(j+1)%24];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.024,v),(a,.024,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.024,zz),(a,.024,b),(u,.024,v)],c,BOIS)
F={f.__name__:f for f in (rosettemolds,spindlecradle,measuringrods,bridgearches,turtlefigure,figbasket,scrollsheaths,soapboards,pourers,lozengetokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('rosettemolds','figbasket','pourers') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV41'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
