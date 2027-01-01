"""V43 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('654d38', 'd5c4a4', '403026', 'b6a581', 'ba9a5c', 'f1e4d1'), ('47645d', 'c4d1c9', '293e37', 'a6b8a9', '769c90', 'e9f1ea'), ('7f5041', 'd5bdad', '4b3228', 'bda58e', 'bc775e', 'f2e5d7'), ('535c78', 'c4cbdc', '343950', 'abb3c6', '8699c1', 'edf0f7'), ('746c44', 'd8d1b3', '4b462b', 'bdb78f', 'ada264', 'f0ead4'), ('43616d', 'c2d5da', '29414a', 'a2b7c0', '75a8bd', 'e9f0f3'), ('785638', 'dec5a4', '513924', 'c8af78', 'c99c5c', 'f4e9d4'), ('587050', 'c6d6c1', '34482e', 'b0c1a6', '8eac79', 'eaf1e4'), ('79546a', 'd9c9d4', '4d3545', 'bdaabe', 'c08ba5', 'f1e6ef'), ('506357', 'c9d2c7', '334137', 'b0bdaa', '8ba78d', 'e9efe6'))
DATA=(
('Logis des lutrins de prière domestiques', 'Famille de trois', 'Range livres et pupitres domestiques', 'foldinglecterns', 'mealboard', 2),
('Foyer des coupelles aux perles taillées', 'Couple de voisins', 'Trie accessoires de couture', 'beadtrays', 'ribbonrack', 1),
('Appartement des navettes à main', 'Jeune artisane', 'Répare tissus et conserve notes', 'weavingshuttles', 'chalktray', 0),
('Refuge des maquettes d’abri de forêt', 'Quatre compagnons', 'Compose repères fictifs de passage', 'sheltermodels', 'routeposts', 3),
('Maison du petit hérisson de bois', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'hedgehogfigure', 'toycart', 2),
('Foyer du panier aux poires sculptées', 'Couple de jardiniers', 'Pose fruits et portions', 'peartrays', 'fruitboard', 1),
('Refuge des sandales à lacets du retour', 'Trois marcheurs', 'Répare lacets et chaussures', 'sandalrepair', 'travelpack', 3),
('Appartement des éventails de papier huilé', 'Habitante qui aime repriser', 'Range accessoires personnels', 'foldingfans', 'needlewheel', 0),
('Maison des boîtes à sel des repas', 'Famille et deux amis', 'Prépare vaisselle et assaisonnements', 'saltboxes', 'handlepots', 2),
('Foyer des heurtoirs miniatures de collection', 'Couple et enfant', 'Trie ornements en bois et laiton', 'knockermodels', 'gamecase', 2),
('Maison des pupitres de lecture des aînés', 'Couple de retraités', 'Réunit livres et souvenirs', 'foldinglecterns', 'keepsakerack', 1),
('Appartement des perles de manche cousues', 'Apprentie couturière', 'Range tissus et accessoires', 'beadtrays', 'ribbonbook', 0),
('Maison des navettes du coffre à laine', 'Famille et invité', 'Range accessoires textiles', 'weavingshuttles', 'folio', 2),
('Refuge des abris miniatures de route', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'sheltermodels', 'foldedmap', 3),
('Foyer du hérisson taillé et des jouets', 'Parents et deux enfants', 'Décore figurine et jouet', 'hedgehogfigure', 'toycart', 2),
('Appartement des poires de la collation', 'Jeune habitant', 'Dispose fruits stylisés en plateau', 'peartrays', 'dishrack', 0),
('Maison des sandales restaurées du soir', 'Parents et grand-parent', 'Range équipements de route', 'sandalrepair', 'folio', 2),
('Foyer des éventails bruns du promeneur', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'foldingfans', 'perfumer', 1),
('Maison des boîtes à sel des convives', 'Famille et deux visiteurs', 'Dispose condiments et coupelles', 'saltboxes', 'teatray', 2),
('Appartement des heurtoirs en modèle réduit', 'Apprenti artiste', 'Trie modèles et carnet', 'knockermodels', 'leafpress', 0),
('Foyer des lutrins de contes du goûter', 'Famille de trois', 'Pose livres et portions', 'foldinglecterns', 'lunchbasket', 2),
('Maison des perles de ruban de veillée', 'Deux proches et ami', 'Trie accessoires de réparation', 'beadtrays', 'stringframe', 1),
('Refuge des navettes à réparer de voyage', 'Trois compagnons', 'Trie accessoires et notes de route', 'weavingshuttles', 'bootrack', 3),
('Maison des abris d’étape en souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'sheltermodels', 'pictureframe', 1),
('Appartement du hérisson de voyage miniature', 'Jeune voyageuse', 'Conserve figurine et poupée', 'hedgehogfigure', 'clothdoll', 0),
('Maison des poires du repas de printemps', 'Famille et un invité', 'Dispose fruits de bois et portions', 'peartrays', 'fruitnet', 2),
('Refuge des sandales du départ avant l’aube', 'Quatre compagnons', 'Rassemble sacs et chaussures', 'sandalrepair', 'canteenrack', 3),
('Maison des éventails du grand-père', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'foldingfans', 'buttoncase', 2),
('Foyer des sels et feuilles du matin', 'Couple et visiteur', 'Dispose condiments et plante', 'saltboxes', 'flowerpress', 1),
('Maison des heurtoirs miniatures de l’enfant', 'Parents et jeune enfant', 'Range modèles et jouets', 'knockermodels', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+3)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def foldinglecterns(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;w=.105
  for s in (-1,1):
   m.poutre((xx+s*w/2,.022,z+.055),(xx+s*w/2,.108,z-.032),.006,c,BOIS)
   m.poutre((xx+s*w/2,.108,z-.032),(xx+s*w/2,.022,z-.057),.006,t,BOIS)
  m.face([(xx-w/2,.033,z+.045),(xx+w/2,.033,z+.045),(xx+w/2,.103,z-.027),(xx-w/2,.103,z-.027)],t,BOIS)
  m.poutre((xx-w/2,.038,z+.046),(xx+w/2,.038,z+.046),.004,c,BOIS)
def beadtrays(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.085
  tour(m,(xx,.024,z),[(0,.029),(.009,.039),(.028,.042),(.032,.039),(.008,.025)],t if i%2 else c,ÉMAIL,26,boucher=False)
  for j in range(6):
   a=tau*j/6;m.courbe([(xx+.015*cos(a)+.008*cos(b*tau/16),.042,z+.015*sin(a)+.008*sin(b*tau/16))for b in range(17)],.0035,'b4a07b' if j%2 else t,BOIS,7)
def weavingshuttles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  zz=z+(i-1)*.049;w=.117-.014*i
  for s in (-1,1):
   m.courbe([(x+w*cos(a*pi/24),.040,zz+s*.015*sin(a*pi/24))for a in range(25)],.005,t,BOIS,8)
  m.poutre((x-w*.72,.038,zz),(x+w*.72,.038,zz),.004,c,BOIS)
  for j in range(8):
   xx=x+(j-3.5)*.014;m.courbe([(xx,.038+.009*cos(a*tau/16),zz+.009*sin(a*tau/16))for a in range(17)],.0025,c,ÉTOFFE,6)
def sheltermodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133;h=.073+i*.018
  for s in (-1,1):
   m.face([(xx,.024+h,z-.047),(xx+s*.057,.024,z-.047),(xx+s*.057,.024,z+.047),(xx,.024+h,z+.047)],t,ÉTOFFE)
   for zz in (-.047,.047):m.poutre((xx,.024+h,z+zz),(xx+s*.057,.024,z+zz),.004,c,BOIS)
  m.poutre((xx,.024+h,z-.049),(xx,.024+h,z+.049),.004,c,BOIS)
def hedgehogfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.16),c)
 m.boule((x,.056,z),(.052,.031,.039),t,BOIS,28,12)
 for i in range(5):
  for j in range(6):
   a=(j-2.5)*pi/8;u=x-.043+i*.016;v=z+.034*sin(a)
   y=.056+.027*cos(a);m.poutre((u,y,v),(u-.006,y+.013*cos(a),v+.012*sin(a)),.003,c,BOIS)
 m.boule((x+.055,.044,z),(.031,.017,.024),c,BOIS,22,10)
 for v in(-1,1):m.boule((x+.064,.052,z+v*.015),(.005,.005,.005),t,BOIS,14,7)
 m.boule((x+.084,.043,z),(.007,.005,.007),t,BOIS,16,8)
def peartrays(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.083),(.009,.100),(.019,.117),(.023,.111),(.009,.079)],c,BOIS,30,boucher=False)
 for i in range(5):
  a=tau*i/5;xx=x+.047*cos(a);zz=z+.047*sin(a)
  tour(m,(xx,.009,zz),[(0,.012),(.011,.026),(.029,.028),(.047,.018),(.064,.010),(.069,.004)],'c7ab73',BOIS,22)
  m.poutre((xx,.078,zz),(xx+.004,.089,zz-.003),.0025,t,BOIS)
def sandalrepair(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.131
  m.boule((xx,.032,z),(.039,.010,.068),c,BOIS,30,10)
  for zz in(-.032,.025):
   m.courbe([(xx+.034*cos(a*pi/20),.042+.016*sin(a*pi/20),z+zz)for a in range(21)],.006,t,ÉTOFFE,8)
  for s in(-1,1):m.courbe([(xx+s*.030,.042,z-.050),(xx+s*.015,.056,z-.010),(xx-s*.025,.046,z+.035)],.003,c,ÉTOFFE,7)
def foldingfans(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.139;zz=z-.040;pts=[]
  for j in range(13):
   a=(-.85+j*1.7/12);u=xx+.067*sin(a);v=zz+.076*cos(a)
   pts.append((u,.047+.003*(j%2),v));m.poutre((xx,.026,zz),(u,.047+.003*(j%2),v),.0025,c,BOIS)
  for j in range(12):m.face([(xx,.026,zz),pts[j],pts[j+1]],t,ÉTOFFE)
  m.boule((xx,.028,zz),(.008,.005,.008),c,BOIS,14,6)
def saltboxes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13
  tour(m,(xx,.022,z),[(0,.039),(.011,.047),(.046,.047),(.051,.042),(.012,.036)],t if i else c,BOIS,26,boucher=False)
  tour(m,(xx,.073,z),[(0,.045),(.005,.049),(.014,.034),(.018,.012)],c,BOIS,26)
  m.boule((xx,.095,z),(.012,.009,.012),t,BOIS,18,8)
def knockermodels(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;zz=z
  box(m,(xx,.032,zz),(.060,.020,.112),t if i%2 else c)
  m.boule((xx,.050,zz-.025),(.013,.009,.013),'b79a69',LAITON,16,8)
  m.courbe([(xx+.022*cos(a*tau/32),.053,zz+.021*sin(a*tau/32))for a in range(33)],.005,'b79a69',LAITON,10)
  m.poutre((xx,.053,zz-.022),(xx,.053,zz-.031),.005,'b79a69',LAITON)
F={f.__name__:f for f in (foldinglecterns,beadtrays,weavingshuttles,sheltermodels,hedgehogfigure,peartrays,sandalrepair,foldingfans,saltboxes,knockermodels)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('peartrays','saltboxes','foldinglecterns') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV43'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
