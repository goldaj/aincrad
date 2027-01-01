"""V55 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Appartement — Poids à lettre sculptés des soirs d’été', 'Jeune lectrice', 'Retient les lettres du foyer', 'writingweights', 'folio', 0),
('Foyer — Flacons peints à col étroit des soirs d’été', 'Deux sœurs', 'Trie les flacons de toilette', 'paintedbottles', 'perfumer', 1),
('Maison — Couvercles tressés pour corbeilles des soirs d’été', 'Parents et enfant', 'Protège les affaires domestiques', 'braidlids', 'fruitnet', 2),
('Logis — Supports à théière et coupelle des soirs d’été', 'Couple de retraités', 'Prépare les boissons des proches', 'teapotrests', 'teatray', 1),
('Foyer — Bancs miniatures pour les jouets des soirs d’été', 'Parents et deux enfants', 'Joue avec les petites maquettes', 'miniaturesettles', 'toycart', 2),
('Maison — Toupies tournées et plateau de jeu des soirs d’été', 'Famille avec invité', 'Joue avant le repas', 'spinningtops', 'gamecase', 2),
('Foyer — Cercles à broder du foyer des soirs d’été', 'Apprentie et amie', 'Entrepose travaux d’étoffe', 'stitchhoops', 'needlewheel', 1),
('Appartement — Sachets de graines étiquetés des soirs d’été', 'Jeune herboriste', 'Classe souvenirs végétaux et semences', 'seedpouches', 'leafpress', 0),
('Refuge — Cordons à glands des voyageurs des soirs d’été', 'Trois compagnons', 'Prépare les ornements de sac', 'taselledcords', 'travelpack', 3),
('Refuge — Coffrets ouverts à deux battants des soirs d’été', 'Guide et deux voyageurs', 'Range petits objets des marcheurs', 'foldingcases', 'keepsakerack', 3),
('Maison — Poids à lettre sculptés au retour de visite', 'Parents et enfant', 'Retient les lettres du foyer', 'writingweights', 'chalktray', 2),
('Logis — Flacons peints à col étroit au retour de visite', 'Couple de retraités', 'Trie les flacons de toilette', 'paintedbottles', 'flowerpress', 1),
('Foyer — Couvercles tressés pour corbeilles au retour de visite', 'Parents et deux enfants', 'Protège les affaires domestiques', 'braidlids', 'lunchbasket', 2),
('Maison — Supports à théière et coupelle au retour de visite', 'Famille avec invité', 'Prépare les boissons des proches', 'teapotrests', 'dishrack', 2),
('Foyer — Bancs miniatures pour les jouets au retour de visite', 'Apprentie et amie', 'Joue avec les petites maquettes', 'miniaturesettles', 'clothdoll', 1),
('Appartement — Toupies tournées et plateau de jeu au retour de visite', 'Jeune herboriste', 'Joue avant le repas', 'spinningtops', 'toycart', 0),
('Refuge — Cercles à broder du foyer au retour de visite', 'Trois compagnons', 'Entrepose travaux d’étoffe', 'stitchhoops', 'ribbonrack', 3),
('Refuge — Sachets de graines étiquetés au retour de visite', 'Guide et deux voyageurs', 'Classe souvenirs végétaux et semences', 'seedpouches', 'flowerpress', 3),
('Appartement — Cordons à glands des voyageurs au retour de visite', 'Jeune lectrice', 'Prépare les ornements de sac', 'taselledcords', 'canteenrack', 0),
('Foyer — Coffrets ouverts à deux battants au retour de visite', 'Deux sœurs', 'Range petits objets des marcheurs', 'foldingcases', 'foldedmap', 1),
('Foyer — Poids à lettre sculptés des objets précieux', 'Parents et deux enfants', 'Retient les lettres du foyer', 'writingweights', 'pictureframe', 2),
('Maison — Flacons peints à col étroit des objets précieux', 'Famille avec invité', 'Trie les flacons de toilette', 'paintedbottles', 'handlepots', 2),
('Foyer — Couvercles tressés pour corbeilles des objets précieux', 'Apprentie et amie', 'Protège les affaires domestiques', 'braidlids', 'mealboard', 1),
('Appartement — Supports à théière et coupelle des objets précieux', 'Jeune herboriste', 'Prépare les boissons des proches', 'teapotrests', 'fruitboard', 0),
('Refuge — Bancs miniatures pour les jouets des objets précieux', 'Trois compagnons', 'Joue avec les petites maquettes', 'miniaturesettles', 'keepsakerack', 3),
('Refuge — Toupies tournées et plateau de jeu des objets précieux', 'Guide et deux voyageurs', 'Joue avant le repas', 'spinningtops', 'buttoncase', 3),
('Appartement — Cercles à broder du foyer des objets précieux', 'Jeune lectrice', 'Entrepose travaux d’étoffe', 'stitchhoops', 'ribbonbook', 0),
('Foyer — Sachets de graines étiquetés des objets précieux', 'Deux sœurs', 'Classe souvenirs végétaux et semences', 'seedpouches', 'fruitnet', 1),
('Maison — Cordons à glands des voyageurs des objets précieux', 'Parents et enfant', 'Prépare les ornements de sac', 'taselledcords', 'stringframe', 2),
('Logis — Coffrets ouverts à deux battants des objets précieux', 'Couple de retraités', 'Range petits objets des marcheurs', 'foldingcases', 'bootrack', 1),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))

















def writingweights(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.026,z),(.106,.008,.135),'ddccb0')
  m.boule((xx,.041,z+.030),(.032,.014,.025),t,GRÈS,24,10)
  m.poutre((xx-.024,.054,z+.030),(xx+.024,.054,z+.030),.003,c,BOIS)
  for s in(-1,1):m.poutre((xx,.053,z+.012),(xx+s*.024,.047,z+.045),.002,c,BOIS)
def paintedbottles(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.138
  tour(m,(xx,0,z),[(0,.033),(.008,.045),(.049,.044),(.068,.028),(.095,.014),(.107,.017),(.108,.011)],t,ÉMAIL,28,boucher=False)
  tour(m,(xx,.105,z),[(0,.012),(.011,.013),(.015,.009)],c,BOIS,24)
  for j in range(6):
   a=tau*j/6;m.boule((xx+.044*cos(a),.035,z+.044*sin(a)),(.009,.011,.009),c,ÉMAIL,14,8)
def braidlids(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.140
  tour(m,(xx,0,z),[(0,.038),(.008,.053),(.037,.055),(.045,.054)],t,BOIS,28)
  for j in range(8):m.courbe([(xx+(.008+.006*j)*cos(a*tau/32),.046+.002*sin(a*tau/8),z+(.008+.006*j)*sin(a*tau/32))for a in range(33)],.0024,c if j%2 else t,BOIS,7)
  m.boule((xx,.055,z),(.011,.008,.011),'b89b6c',BOIS,18,8)
def teapotrests(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(3):
   a=tau*j/3;m.poutre((xx+.043*cos(a),.022,z+.043*sin(a)),(xx+.018*cos(a),.049,z+.018*sin(a)),.005,t,BOIS)
  m.courbe([(xx+.04*cos(a*tau/28),.046,z+.04*sin(a*tau/28))for a in range(29)],.0035,c,BOIS,8)
  tour(m,(xx,.048,z),[(0,.027),(.006,.038),(.022,.042),(.023,.037),(.008,.026)],'b9b29b',ÉMAIL,28,boucher=False)
def miniaturesettles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for sx in(-1,1):
   for sz in(-1,1):m.poutre((xx+sx*.038,.022,z+sz*.041),(xx+sx*.038,.061,z+sz*.041),.004,c,BOIS)
  box(m,(xx,.065,z),(.105,.014,.11),t)
  for s in(-1,1):m.poutre((xx+s*.042,.065,z+.042),(xx+s*.042,.129,z+.042),.004,c,BOIS)
  for j in range(2):box(m,(xx,.086+j*.026,z+.043),(.092,.014,.012),t)
def spinningtops(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  tour(m,(xx,.022,z),[(0,.004),(.014,.023),(.027,.031),(.043,.024),(.046,.006),(.069,.005)],t,BOIS,24)
  for j in range(2):m.courbe([(xx+(.024+j*.004)*cos(a*tau/24),.040-j*.009,z+(.024+j*.004)*sin(a*tau/24))for a in range(25)],.0018,c,BOIS,7)
def stitchhoops(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.face([(xx+.045*cos(a*tau/32),.027,z+.055*sin(a*tau/32))for a in range(32)],'d8cbb1',ÉTOFFE)
  m.courbe([(xx+.047*cos(a*tau/32),.030,z+.057*sin(a*tau/32))for a in range(33)],.004,c,BOIS,8)
  for s in(-1,1):m.poutre((xx+s*.025,.032,z-.034),(xx-s*.025,.032,z+.034),.002,t,ÉTOFFE)
def seedpouches(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.082;m.boule((xx,.044,z),(.035,.022,.038),t,ÉTOFFE,24,10)
  m.boule((xx,.068,z),(.014,.013,.012),t,ÉTOFFE,20,8)
  m.courbe([(xx+.015*cos(a*tau/24),.064,z+.013*sin(a*tau/24))for a in range(25)],.0024,c,ÉTOFFE,7)
  box(m,(xx,.042,z+.037),(.024,.022,.004),'d6c6a9')
def taselledcords(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  m.courbe([(xx+.043*cos(a*tau/28),.027,z+.047*sin(a*tau/28))for a in range(29)],.0035,c,ÉTOFFE,8)
  for s in(-1,1):
   u=xx+s*.022;m.poutre((u,.029,z+.038),(u,.029,z+.063),.003,t,ÉTOFFE)
   for j in range(6):m.poutre((u,.029,z+.063),(u+(j-2.5)*.003,.028,z+.078),.0014,c,ÉTOFFE)
def foldingcases(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.037,z),(.100,.030,.102),t)
  for s in(-1,1):
   m.face([(xx+s*.050,.051,z-.049),(xx+s*.050,.051,z+.049),(xx+s*.061,.089,z+.049),(xx+s*.061,.089,z-.049)],c,BOIS)
   m.poutre((xx+s*.05,.051,z-.046),(xx+s*.05,.051,z+.046),.0035,'b79b64',LAITON)
  box(m,(xx,.054,z),(.070,.005,.076),'cebda1')
F={f.__name__:f for f in (writingweights,paintedbottles,braidlids,teapotrests,miniaturesettles,spinningtops,stitchhoops,seedpouches,taselledcords,foldingcases)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('teapotrests','braidlids','paintedbottles') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV55'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
