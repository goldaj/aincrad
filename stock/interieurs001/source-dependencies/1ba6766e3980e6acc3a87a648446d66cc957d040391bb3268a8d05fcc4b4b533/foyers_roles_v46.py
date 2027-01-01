"""V46 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('68523f', 'd7c6ae', '453429', 'b3a68d', 'b58a65', 'f1e4d3'), ('4b6962', 'c8d4c8', '2d4139', 'a8baa9', '779e8b', 'e9f1e8'), ('785048', 'd9c0b3', '4b302c', 'c0a591', 'bf7c64', 'f3e7d9'), ('565c74', 'c6ccdd', '363a4d', 'aeb2c0', '8c9bc2', 'eef0f6'), ('6a6b45', 'd4d2ad', '45482c', 'b9b994', 'a6a961', 'edf0d8'), ('41636b', 'c6d6d7', '2a4149', 'a7b9bf', '7ba7b6', 'eaf2f2'), ('76593b', 'dcc6a2', '503d25', 'c8b07a', 'c39b5e', 'f4e8d2'), ('567250', 'cbd6c2', '374b32', 'b1c1a2', '8bab77', 'eaf1e4'), ('77536a', 'd9c6d5', '4b3345', 'bda6bb', 'bc87a6', 'f2e7ef'), ('536c5f', 'c8d3c7', '34463a', 'afc0a9', '8daa8b', 'e9f0e9'))
DATA=(
('Logis des claies d’aromates du repas', 'Famille de trois', 'Trie herbes de cuisine et portions', 'herbdrytrays', 'mealboard', 2),
('Foyer des anneaux à clés de la maison', 'Couple de voisins', 'Range accessoires privés', 'keyloops', 'ribbonrack', 1),
('Appartement des miroirs ovales sculptés', 'Jeune artisane', 'Entretient accessoires et carnet', 'handmirrors', 'chalktray', 0),
('Refuge des chariots miniatures du parcours', 'Quatre compagnons', 'Compose repères fictifs de passage', 'cartmodels', 'routeposts', 3),
('Maison de la mésange taillée en bois', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'birdperches', 'toycart', 2),
('Foyer des petits plateaux tissés du jardin', 'Couple de jardiniers', 'Prépare plateaux de récolte', 'wovenserving', 'fruitboard', 1),
('Refuge des sangles de tapis roulés', 'Trois marcheurs', 'Rassemble objets de route et notes', 'rugrolls', 'travelpack', 3),
('Appartement des tambours à repriser ronds', 'Habitante qui aime repriser', 'Range accessoires de couture', 'embroiderycushions', 'needlewheel', 0),
('Maison des plats rangés sur chevilles', 'Famille et deux amis', 'Prépare vaisselle et repas ensemble', 'plateracks', 'handlepots', 2),
('Foyer des pions aux gouttes de cire', 'Couple et enfant', 'Trie pièces de jeu en bois', 'droptokens', 'gamecase', 2),
('Maison des claies à herbes des grands-parents', 'Couple de retraités', 'Réunit herbes et souvenirs', 'herbdrytrays', 'keepsakerack', 1),
('Appartement des anneaux de clés et tissus', 'Apprentie couturière', 'Range tissus et carnet', 'keyloops', 'ribbonbook', 0),
('Maison des miroirs des lettres privées', 'Famille et invité', 'Range accessoires de toilette', 'handmirrors', 'folio', 2),
('Refuge des chariots miniatures et de la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'cartmodels', 'foldedmap', 3),
('Foyer de la mésange sculptée et des jouets', 'Parents et deux enfants', 'Décore figurine et jouet', 'birdperches', 'toycart', 2),
('Appartement des plateaux tissés de la collation', 'Jeune habitant', 'Dispose portions en plateau', 'wovenserving', 'dishrack', 0),
('Maison des tapis de marche roulés', 'Parents et grand-parent', 'Range équipements de route', 'rugrolls', 'folio', 2),
('Foyer des tambours ronds de reprise', 'Couple de promeneurs', 'Dépose accessoires de couture', 'embroiderycushions', 'perfumer', 1),
('Maison des plats sur chevilles des convives', 'Famille et deux visiteurs', 'Dispose cruches et coupelles', 'plateracks', 'teatray', 2),
('Appartement des pions goutte et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'droptokens', 'leafpress', 0),
('Foyer des herbes séchées du goûter', 'Famille de trois', 'Pose herbes et portions', 'herbdrytrays', 'lunchbasket', 2),
('Maison des anneaux de clés de la veillée', 'Deux proches et ami', 'Range accessoires privés', 'keyloops', 'stringframe', 1),
('Refuge des miroirs de voyage dans l’étui', 'Trois compagnons', 'Trie accessoires et notes de route', 'handmirrors', 'bootrack', 3),
('Maison des chariots de souvenir sculptés', 'Couple de retraités', 'Conserve maquettes et coupelle', 'cartmodels', 'pictureframe', 1),
('Appartement de la mésange de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'birdperches', 'clothdoll', 0),
('Maison des plateaux tissés des cousins', 'Famille et un invité', 'Dispose plateaux et portions', 'wovenserving', 'fruitnet', 2),
('Refuge des tapis roulés du départ matinal', 'Quatre compagnons', 'Rassemble tapis, sacs et rouleaux', 'rugrolls', 'canteenrack', 3),
('Maison des tambours à repriser des anciens', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'embroiderycushions', 'buttoncase', 2),
('Foyer des plats sur chevilles du jardin', 'Couple et visiteur', 'Dispose coupelles et plante', 'plateracks', 'flowerpress', 1),
('Maison des pions gouttes de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'droptokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+4)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+2)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def herbdrytrays(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086
  for s in(-1,1):
   m.poutre((xx+s*.034,.035,z-.057),(xx+s*.034,.035,z+.057),.004,c,BOIS)
   m.poutre((xx-.034,.035,z+s*.057),(xx+.034,.035,z+s*.057),.004,c,BOIS)
  for j in range(5):m.poutre((xx-.027+j*.0135,.033,z-.051),(xx-.027+j*.0135,.033,z+.051),.0025,t,BOIS)
  for j in range(4):
   zz=z-.041+j*.025;m.poutre((xx-.029,.042,zz),(xx+.029,.044,zz+.006),.0014,'7a895b',BOIS)
   for s in(-1,1):m.boule((xx+s*.015,.044,zz+s*.005),(.010,.003,.006),'8d9d69',BOIS,14,6)
def keyloops(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;zz=z-.025
  m.courbe([(xx+.023*cos(a*tau/32),.036,zz+.023*sin(a*tau/32))for a in range(33)],.0035,'b69b6b',LAITON,8)
  for j in range(3):
   u=xx+(j-1)*.028;v=z+.043
   m.poutre((u,.035,zz+.016),(u,.035,v),.003,'b69b6b',LAITON)
   box(m,(u+.007,.035,v-.006),(.014,.007,.012),t)
   m.courbe([(u+.008*cos(a*tau/16),.036,zz+.016+.008*sin(a*tau/16))for a in range(17)],.0025,'b69b6b',LAITON,7)
def handmirrors(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135;pts=[]
  for j in range(40):
   a=tau*j/40;pts.append((xx+.039*cos(a),.039,z-.022+.043*sin(a)))
  for j,(u,v,w)in enumerate(pts):m.face([(xx,.039,z-.022),(u,v,w),pts[(j+1)%40]],'b1b8b2',FER)
  m.courbe(pts+[pts[0]],.004,c,BOIS,8)
  m.poutre((xx,.034,z+.020),(xx,.045,z+.064),.008,t,BOIS)
  m.boule((xx,.046,z+.064),(.011,.008,.013),c,BOIS,18,8)
def cartmodels(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133
  box(m,(xx,.062,z),(.080,.028,.095),t)
  for s in(-1,1):
   for j in(-1,1):
    zz=z+j*.033;y=.044;u=xx+s*.049
    m.courbe([(u,y+.021*cos(a*tau/20),zz+.021*sin(a*tau/20))for a in range(21)],.004,c,BOIS,8)
    for a in range(4):m.poutre((u,y,zz),(u,y+.021*cos(a*pi/2),zz+.021*sin(a*pi/2)),.0025,t,BOIS)
   m.poutre((xx+s*.020,.059,z+.043),(xx+s*.027,.049,z+.079),.004,c,BOIS)
def birdperches(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.16),c)
 m.poutre((x-.043,.035,z),(x+.043,.035,z),.010,c,BOIS)
 m.boule((x,.065,z),(.041,.032,.026),t,BOIS,24,12)
 m.boule((x+.036,.085,z),(.022,.021,.020),t,BOIS,20,10)
 for side in (-1,1):
  m.boule((x-.009,.067,z+side*.022),(.031,.018,.009),c,BOIS,22,10)
  m.poutre((x+.005,.040,z+side*.012),(x+.005,.034,z+side*.012),.003,c,BOIS)
  m.boule((x+.044,.091,z+side*.014),(.004,.004,.004),c,BOIS,12,6)
 m.face([(x+.049,.085,z-.005),(x+.068,.084,z),(x+.049,.085,z+.005)],'c79e6b',BOIS)
 m.face([(x-.034,.072,z-.010),(x-.069,.085,z-.012),(x-.066,.085,z+.012),(x-.034,.072,z+.010)],c,BOIS)
def wovenserving(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(9):m.poutre((xx-.055,.035,z-.052+j*.013),(xx+.055,.035,z-.052+j*.013),.0025,t,BOIS)
  for j in range(9):m.courbe([(xx-.050+j*.0125,.036+.003*((j+a)%2),z-.052+a*.013)for a in range(9)],.0025,c,BOIS,6)
  for s in(-1,1):
   m.poutre((xx+s*.055,.034,z-.055),(xx+s*.055,.034,z+.055),.004,t,BOIS);m.poutre((xx-.055,.034,z+s*.055),(xx+.055,.034,z+s*.055),.004,t,BOIS)
def rugrolls(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  m.boule((xx,.051,z),(.048,.029,.067),t,ÉTOFFE,28,12)
  for j in(-1,1):m.courbe([(xx+.046*cos(a*tau/32),.051+.027*sin(a*tau/32),z+j*.038)for a in range(33)],.003,c,ÉTOFFE,8)
  for j in(-1,1):m.courbe([(xx+(.038-.0005*a)*cos(a*tau/18),.051+(.024-.00032*a)*sin(a*tau/18),z+j*.063)for a in range(54)],.0018,c,ÉTOFFE,7)
def embroiderycushions(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133
  m.boule((xx,.041,z),(.047,.019,.045),t,ÉTOFFE,28,12)
  m.courbe([(xx+.047*cos(a*tau/36),.041,z+.047*sin(a*tau/36))for a in range(37)],.003,c,BOIS,8)
  for j in range(6):
   a=tau*j/6;m.poutre((xx,.060,z),(xx+.027*cos(a),.058,z+.027*sin(a)),.0015,c,ÉTOFFE)
def plateracks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  box(m,(xx,.030,z),(.108,.016,.112),c)
  for j in range(4):
   zz=z-.044+j*.029
   for s in(-1,1):m.poutre((xx+s*.042,.038,zz),(xx+s*.042,.078,zz),.004,c,BOIS)
  for j in range(3):
   zz=z-.026+j*.027;pts=[]
   for a in range(32):
    v=tau*a/32;pts.append((xx+.038*cos(v),.076+.037*sin(v),zz))
   for k,v in enumerate(pts):m.face([(xx,.076,zz),v,pts[(k+1)%32]],t,ÉMAIL)
   m.courbe(pts+[pts[0]],.002,c,ÉMAIL,7)
def droptokens(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.080;zz=z+(i//3-.5)*.072;pts=[]
  for j in range(28):
   a=tau*j/28;pts.append((xx+(.022-.007*cos(a)) *cos(a),zz+.024*sin(a)))
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%28];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.022,v),(a,.022,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.022,zz),(a,.022,b),(u,.022,v)],c,BOIS)
F={f.__name__:f for f in (herbdrytrays,keyloops,handmirrors,cartmodels,birdperches,wovenserving,rugrolls,embroiderycushions,plateracks,droptokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('herbdrytrays','wovenserving','plateracks') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV46'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
