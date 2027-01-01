"""V48 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('71543f', 'd6c6af', '483729', 'b7a88f', 'b68b65', 'f3e7d4'), ('4b6a62', 'c9d4c8', '2b3f36', 'a6b8aa', '749d8a', 'e9f1e8'), ('7f5446', 'd9c1b2', '4c322a', 'bfa691', 'c77c61', 'f4e8d9'), ('565a73', 'c6cdde', '35394c', 'aeb2c1', '8d9ac3', 'edf0f7'), ('6a6d45', 'd5d4b0', '444a2c', 'b9bb94', 'a6aa63', 'edf1d8'), ('426570', 'c8d7dc', '2a424d', 'a9b9c1', '7da9ba', 'eaf2f4'), ('795c3b', 'dec8a4', '533d25', 'c8b07b', 'c99c5f', 'f4e8d2'), ('5a7352', 'cdd8c5', '374b33', 'b3c2a5', '8ead7b', 'eaf1e4'), ('79586c', 'dac9d7', '4d3546', 'bda9bd', 'c08ba7', 'f3e8ef'), ('546d60', 'c9d4c8', '35483b', 'b0c1a9', '8daa8b', 'e9f1e9'))
DATA=(
('Logis des paniers à petits pains tressés', 'Famille de trois', 'Pose portions et paniers de repas', 'breadweaves', 'mealboard', 2),
('Foyer des châles à franges roulées', 'Couple de voisins', 'Range accessoires privés', 'shawlfolds', 'ribbonrack', 1),
('Appartement des plaques à motifs de céramique', 'Jeune artisane', 'Entretient échantillons et carnet', 'ceramicstamps', 'chalktray', 0),
('Refuge des puits miniatures du parcours', 'Quatre compagnons', 'Compose repères fictifs de passage', 'wellmodels', 'routeposts', 3),
('Maison du caneton sculpté à bec rond', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'duckfigure', 'toycart', 2),
('Foyer des tasses à oreilles de jardin', 'Couple de jardiniers', 'Prépare vaisselle et portions', 'earcups', 'fruitboard', 1),
('Refuge des mèches de lanterne de route', 'Trois marcheurs', 'Rassemble objets de route et notes', 'wickspools', 'travelpack', 3),
('Appartement des petites boîtes à outils de reprise', 'Habitante qui aime repriser', 'Range accessoires de couture', 'tooltrays', 'needlewheel', 0),
('Maison des boules de fil en corbeille', 'Famille et deux amis', 'Prépare travaux de reprise et repas', 'yarnbowls', 'handlepots', 2),
('Foyer des jetons à petites étoiles de bois', 'Couple et enfant', 'Trie pièces de jeu en bois', 'starcutouts', 'gamecase', 2),
('Maison des paniers à pains des aînés', 'Couple de retraités', 'Réunit paniers et souvenirs', 'breadweaves', 'keepsakerack', 1),
('Appartement des châles à reprise et linge', 'Apprentie couturière', 'Range tissus et carnet', 'shawlfolds', 'ribbonbook', 0),
('Maison des plaques de céramique de famille', 'Famille et invité', 'Range accessoires décoratifs', 'ceramicstamps', 'folio', 2),
('Refuge des puits miniatures de la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'wellmodels', 'foldedmap', 3),
('Foyer du caneton taillé et des jouets', 'Parents et deux enfants', 'Décore figurine et jouet', 'duckfigure', 'toycart', 2),
('Appartement des tasses à oreilles du goûter', 'Jeune habitant', 'Dispose portions et vaisselle', 'earcups', 'dishrack', 0),
('Maison des mèches de lanternes du retour', 'Parents et grand-parent', 'Range équipements de route', 'wickspools', 'folio', 2),
('Foyer des boîtes à reprise des promeneurs', 'Couple de promeneurs', 'Dépose accessoires de couture', 'tooltrays', 'perfumer', 1),
('Maison des corbeilles de fil des convives', 'Famille et deux visiteurs', 'Dispose tissus et coupelles', 'yarnbowls', 'teatray', 2),
('Appartement des étoiles de bois du carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'starcutouts', 'leafpress', 0),
('Foyer des pains tressés du goûter', 'Famille de trois', 'Pose pains et portions', 'breadweaves', 'lunchbasket', 2),
('Maison des châles de la veillée froide', 'Deux proches et ami', 'Range tissus et souvenirs', 'shawlfolds', 'stringframe', 1),
('Refuge des plaques de céramique de voyage', 'Trois compagnons', 'Trie accessoires et notes de route', 'ceramicstamps', 'bootrack', 3),
('Maison des puits de souvenir en miniature', 'Couple de retraités', 'Conserve maquettes et coupelle', 'wellmodels', 'pictureframe', 1),
('Appartement du caneton miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'duckfigure', 'clothdoll', 0),
('Maison des tasses à oreilles des cousins', 'Famille et un invité', 'Dispose tasses et portions', 'earcups', 'fruitnet', 2),
('Refuge des mèches du départ aux lanternes', 'Quatre compagnons', 'Rassemble mèches et sacs', 'wickspools', 'canteenrack', 3),
('Maison des boîtes à reprise des anciens', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'tooltrays', 'buttoncase', 2),
('Foyer des corbeilles à fil du jardin', 'Couple et visiteur', 'Dispose corbeilles et plante', 'yarnbowls', 'flowerpress', 1),
('Maison des étoiles de bois du jeu enfantin', 'Parents et jeune enfant', 'Range jetons et jouets', 'starcutouts', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+2)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def breadweaves(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.068),(.009,.087),(.048,.108),(.054,.103),(.018,.070)],c,BOIS,30,boucher=False)
 for i in range(3):
  zz=z+(i-1)*.040
  m.boule((x,.035,zz),(.058,.024,.021),'b48455',BOIS,24,10)
  for j in range(5):m.courbe([(x-.045+j*.022,.050,zz-.014),(x-.036+j*.022,.058,zz),(x-.045+j*.022,.050,zz+.014)],.002,'e2bf8a',BOIS,6)
def shawlfolds(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(3):m.boule((xx,.034+j*.016,z),(.053-j*.002,.010,.054-j*.003),t if j%2 else c,ÉTOFFE,26,10)
  for s in(-1,1):
   for j in range(7):
    u=xx-.042+j*.014;m.courbe([(u,.065,z+s*.050),(u+.002,.061,z+s*.059),(u-.002,.054,z+s*.065)],.0018,c,ÉTOFFE,6)
def ceramicstamps(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086
  box(m,(xx,.033,z),(.066,.022,.096),t if i%2 else c)
  for j in range(5):
   a=tau*j/5;m.courbe([(xx+.020*cos(a+.3),.045,z+.033*sin(a+.3)),(xx+.020*cos(a-.3),.045,z+.033*sin(a-.3))],.002,c,ÉMAIL,6)
  m.courbe([(xx+.014*cos(a*tau/20),.045,z+.014*sin(a*tau/20))for a in range(21)],.0018,c,ÉMAIL,6)
def wellmodels(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  tour(m,(xx,.022,z),[(0,.039),(.007,.044),(.044,.045),(.049,.039),(.012,.030)],'a6a18f',GRÈS,24,boucher=False)
  for side in (-1,1):m.poutre((xx+side*.043,.022,z),(xx+side*.043,.121,z),.005,t,BOIS)
  for side in (-1,1):m.face([(xx,.138,z-.043),(xx+side*.052,.118,z-.043),(xx+side*.052,.118,z+.043),(xx,.138,z+.043)],c,BOIS)
  m.poutre((xx-.043,.104,z),(xx+.043,.104,z),.004,c,BOIS)
def duckfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.16),c)
 m.boule((x,.052,z),(.047,.031,.034),t,BOIS,24,12)
 m.boule((x+.036,.080,z),(.022,.028,.020),c,BOIS,22,10)
 m.boule((x+.060,.073,z),(.018,.008,.012),'c89a59',BOIS,16,8)
 for s in(-1,1):
  m.boule((x-.013,.054,z+s*.029),(.032,.016,.009),c,BOIS,24,10)
  m.boule((x+.044,.087,z+s*.014),(.004,.004,.004),t,BOIS,12,6)
  m.boule((x+.012,.025,z+s*.013),(.017,.005,.011),c,BOIS,16,8)
 m.face([(x-.038,.067,z-.013),(x-.066,.076,z-.019),(x-.066,.076,z+.019),(x-.038,.067,z+.013)],c,BOIS)
def earcups(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.132
  tour(m,(xx,0,z),[(0,.031),(.009,.042),(.050,.044),(.060,.041),(.062,.036),(.012,.027)],t if i%2 else c,ÉMAIL,28,boucher=False)
  for s in(-1,1):m.courbe([(xx+s*.041,.022,z),(xx+s*.059,.026,z),(xx+s*.061,.042,z),(xx+s*.043,.049,z)],.004,c,ÉMAIL,8)
def wickspools(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086
  tour(m,(xx,.022,z-.018),[(0,.025),(.007,.031),(.011,.026),(.048,.019),(.052,.031),(.057,.025)],c,BOIS,24)
  for j in range(6):m.courbe([(xx+.022*cos(a*tau/24),.036+.004*j,z-.018+.022*sin(a*tau/24))for a in range(25)],.0025,'d6c3a2',ÉTOFFE,7)
  m.courbe([(xx+.019,.039,z-.004),(xx+.027,.033,z+.018),(xx+.020,.029,z+.043),(xx+.006,.029,z+.058)],.0025,t,ÉTOFFE,6)
def tooltrays(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  box(m,(xx,.030,z),(.108,.016,.126),c)
  for s in(-1,1):
   box(m,(xx+s*.050,.048,z),(.008,.028,.124),t);box(m,(xx,.048,z+s*.059),(.096,.028,.008),t)
  for j in range(3):
   u=xx+(j-1)*.025;m.poutre((u,.041,z-.042),(u,.042,z+.036),.0035,c,BOIS)
   m.boule((u,.043,z-.042),(.006,.005,.009),t,BOIS,14,7)
def yarnbowls(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.074),(.009,.093),(.048,.113),(.055,.108),(.016,.076)],c,BOIS,28,boucher=False)
 for i in range(3):
  a=tau*i/3;xx=x+.046*cos(a);zz=z+.046*sin(a)
  m.boule((xx,.045,zz),(.031,.027,.029),t if i%2 else 'b59775',ÉTOFFE,26,12)
  for j in range(4):
   angle=j*pi/4
   m.courbe([(xx+.031*cos(a*tau/24)*cos(angle),.045+.026*sin(a*tau/24),zz+.029*cos(a*tau/24)*sin(angle))for a in range(25)],.002,c,ÉTOFFE,7)
def starcutouts(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.08;zz=z+(i//3-.5)*.073;pts=[]
  for j in range(10):
   a=j*tau/10;rr=.026 if j%2==0 else .015;pts.append((xx+rr*cos(a),zz+rr*sin(a)))
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%10];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.022,v),(a,.022,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.022,zz),(a,.022,b),(u,.022,v)],c,BOIS)
F={f.__name__:f for f in (breadweaves,shawlfolds,ceramicstamps,wellmodels,duckfigure,earcups,wickspools,tooltrays,yarnbowls,starcutouts)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('breadweaves','earcups','yarnbowls') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV48'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
