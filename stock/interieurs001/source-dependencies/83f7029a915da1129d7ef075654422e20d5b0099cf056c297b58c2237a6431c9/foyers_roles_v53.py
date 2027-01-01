"""V53 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Maison — Oiseaux sculptés du panier de jouets du jour de repos', 'Parents et enfant', 'Joue et entretient les petits oiseaux de bois', 'birdfigures', 'toycart', 2),
('Foyer — Éventails pliants de visite du jour de repos', 'Couple de retraités', 'Range objets personnels et étoffes', 'foldfans', 'ribbonrack', 1),
('Appartement — Étagère de table à petits livres du jour de repos', 'Jeune lectrice', 'Lit et range les notes du jour', 'bookcaddies', 'folio', 0),
('Refuge — Tresses de lanières des marcheurs du jour de repos', 'Trois compagnons', 'Prépare les lanières avant une sortie', 'wovenstraps', 'travelpack', 3),
('Logis — Coupelles d’huile et chiffons du jour de repos', 'Frère et sœur', 'Entretient les petits objets du foyer', 'oildishes', 'needlewheel', 1),
('Maison — Présentoirs à fruits du repas du jour de repos', 'Famille avec invité', 'Prépare dessert et collation', 'fruitstands', 'fruitboard', 2),
('Maison — Anneaux empilés du jeu de table du jour de repos', 'Parents et deux enfants', 'Joue avec les proches après le repas', 'tossrings', 'gamecase', 2),
('Refuge — Fenêtres miniatures du carnet de voyage du jour de repos', 'Deux guides et ami', 'Conserve maquettes de lieux visités', 'miniarches', 'routeposts', 3),
('Appartement — Petits cadeaux en étoffe nouée du jour de repos', 'Jeune artisane', 'Rassemble objets offerts aux proches', 'giftwraps', 'clothdoll', 0),
('Foyer — Coupelles pétales de fête familiale du jour de repos', 'Couple et enfant', 'Dispose les tasses et portions de fête', 'petalcups', 'teatray', 2),
('Appartement — Oiseaux sculptés du panier de jouets des souvenirs lointains', 'Jeune lectrice', 'Joue et entretient les petits oiseaux de bois', 'birdfigures', 'clothdoll', 0),
('Refuge — Éventails pliants de visite des souvenirs lointains', 'Trois compagnons', 'Range objets personnels et étoffes', 'foldfans', 'ribbonbook', 3),
('Logis — Étagère de table à petits livres des souvenirs lointains', 'Frère et sœur', 'Lit et range les notes du jour', 'bookcaddies', 'foldedmap', 1),
('Maison — Tresses de lanières des marcheurs des souvenirs lointains', 'Famille avec invité', 'Prépare les lanières avant une sortie', 'wovenstraps', 'bootrack', 2),
('Maison — Coupelles d’huile et chiffons des souvenirs lointains', 'Parents et deux enfants', 'Entretient les petits objets du foyer', 'oildishes', 'handlepots', 2),
('Refuge — Présentoirs à fruits du repas des souvenirs lointains', 'Deux guides et ami', 'Prépare dessert et collation', 'fruitstands', 'mealboard', 3),
('Appartement — Anneaux empilés du jeu de table des souvenirs lointains', 'Jeune artisane', 'Joue avec les proches après le repas', 'tossrings', 'toycart', 0),
('Foyer — Fenêtres miniatures du carnet de voyage des souvenirs lointains', 'Couple et enfant', 'Conserve maquettes de lieux visités', 'miniarches', 'foldedmap', 2),
('Maison — Petits cadeaux en étoffe nouée des souvenirs lointains', 'Parents et enfant', 'Rassemble objets offerts aux proches', 'giftwraps', 'keepsakerack', 2),
('Foyer — Coupelles pétales de fête familiale des souvenirs lointains', 'Couple de retraités', 'Dispose les tasses et portions de fête', 'petalcups', 'dishrack', 1),
('Logis — Oiseaux sculptés du panier de jouets du retour à la maison', 'Frère et sœur', 'Joue et entretient les petits oiseaux de bois', 'birdfigures', 'keepsakerack', 1),
('Maison — Éventails pliants de visite du retour à la maison', 'Famille avec invité', 'Range objets personnels et étoffes', 'foldfans', 'perfumer', 2),
('Maison — Étagère de table à petits livres du retour à la maison', 'Parents et deux enfants', 'Lit et range les notes du jour', 'bookcaddies', 'pictureframe', 2),
('Refuge — Tresses de lanières des marcheurs du retour à la maison', 'Deux guides et ami', 'Prépare les lanières avant une sortie', 'wovenstraps', 'canteenrack', 3),
('Appartement — Coupelles d’huile et chiffons du retour à la maison', 'Jeune artisane', 'Entretient les petits objets du foyer', 'oildishes', 'stringframe', 0),
('Foyer — Présentoirs à fruits du repas du retour à la maison', 'Couple et enfant', 'Prépare dessert et collation', 'fruitstands', 'lunchbasket', 2),
('Maison — Anneaux empilés du jeu de table du retour à la maison', 'Parents et enfant', 'Joue avec les proches après le repas', 'tossrings', 'buttoncase', 2),
('Foyer — Fenêtres miniatures du carnet de voyage du retour à la maison', 'Couple de retraités', 'Conserve maquettes de lieux visités', 'miniarches', 'pictureframe', 1),
('Appartement — Petits cadeaux en étoffe nouée du retour à la maison', 'Jeune lectrice', 'Rassemble objets offerts aux proches', 'giftwraps', 'ribbonbook', 0),
('Refuge — Coupelles pétales de fête familiale du retour à la maison', 'Trois compagnons', 'Dispose les tasses et portions de fête', 'petalcups', 'flowerpress', 3),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))















def birdfigures(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.056,z),(.038,.024,.021),t,BOIS,24,12)
  m.boule((xx+.025,.080,z),(.018,.019,.016),t,BOIS,20,10)
  for s in(-1,1):
   m.boule((xx-.011,.056,z+s*.018),(.028,.012,.007),c,BOIS,18,8)
   m.poutre((xx,.043,z+s*.010),(xx,.022,z+s*.010),.004,c,BOIS)
  m.poutre((xx+.038,.079,z),(xx+.054,.073,z),.004,'b89b6c',BOIS)
  m.poutre((xx-.030,.058,z),(xx-.062,.072,z),.006,c,BOIS)
def foldfans(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(8):
   a=-.8+j*.23;b=a+.23
   p=lambda q,r:(xx+r*sin(q),.028+.0005*j,z-.046+r*cos(q))
   m.face([p(a,.024),p(a,.092),p(b,.092),p(b,.024)],t if j%2 else c,ÉTOFFE)
   m.poutre((xx,.027,z-.046),p(a,.094),.0025,c,BOIS)
  m.boule((xx,.031,z-.046),(.008,.003,.008),'b79b64',LAITON,14,8)
def bookcaddies(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  box(m,(xx,.037,z+.035),(.105,.030,.023),t)
  for s in(-1,1):box(m,(xx+s*.050,.055,z),(.013,.066,.094),c)
  for j in range(4):box(m,(xx+(j-1.5)*.022,.052,z-.006),(.019,.059,.074),t if j%2 else 'bba888')
def wovenstraps(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(5):m.courbe([(xx+(j-2)*.007+.004*sin(a*tau/6),.028+.002*cos(a*tau/6),z-.069+a*.0086)for a in range(17)],.003,c if j%2 else t,ÉTOFFE,6)
  for s in(-1,1):m.poutre((xx-.024,.029,z+s*.047),(xx+.024,.029,z+s*.047),.0028,t,ÉTOFFE)
def oildishes(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.14
  tour(m,(xx,0,z),[(0,.032),(.007,.048),(.024,.052),(.030,.043),(.030,.035),(.009,.027)],t,ÉMAIL,28,boucher=False)
  m.poutre((xx-.025,.019,z-.017),(xx+.034,.048,z+.031),.005,c,BOIS)
def fruitstands(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.137
  tour(m,(xx,0,z),[(0,.033),(.008,.033),(.015,.014),(.045,.018),(.049,.050),(.060,.054),(.063,.048),(.050,.038)],c,BOIS,28,boucher=False)
  for j in range(3):
   a=tau*j/3;m.boule((xx+.022*cos(a),.067,z+.022*sin(a)),(.017,.017,.017),('a88b4e','b06c53','77935a')[j],GRÈS,18,10)
def tossrings(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  m.poutre((xx,.022,z),(xx,.101,z),.007,c,BOIS)
  for j in range(4):m.courbe([(xx+(.045-j*.006)*cos(a*tau/28),.027+j*.011,z+(.045-j*.006)*sin(a*tau/28))for a in range(29)],.0045,t if j%2 else c,BOIS,8)
def miniarches(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for s in(-1,1):box(m,(xx+s*.039,.063,z),(.014,.082,.022),t)
  m.courbe([(xx+.040*cos(a*pi/24),.106+.034*sin(a*pi/24),z)for a in range(25)],.008,c,BOIS,8)
  m.poutre((xx-.044,.046,z),(xx+.044,.046,z),.006,t,BOIS)
  m.poutre((xx,.045,z),(xx,.138,z),.0035,c,BOIS)
  m.poutre((xx-.037,.087,z),(xx+.037,.087,z),.0035,c,BOIS)
def giftwraps(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  m.boule((xx,.048,z),(.050,.026,.057),t,ÉTOFFE,28,12)
  m.courbe([(xx+.045*cos(a*tau/28),.048+.025*sin(a*tau/28),z)for a in range(29)],.003,c,ÉTOFFE,8)
  m.courbe([(xx,.048+.025*cos(a*tau/28),z+.050*sin(a*tau/28))for a in range(29)],.003,c,ÉTOFFE,8)
  for s in(-1,1):m.courbe([(xx,.078,z),(xx+s*.026,.091,z+.009),(xx+s*.015,.079,z+.020),(xx,.078,z)],.003,t,ÉTOFFE,7)
def petalcups(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.14
  tour(m,(xx,0,z),[(0,.032),(.007,.042),(.029,.049),(.036,.045),(.036,.038),(.008,.029)],t,ÉMAIL,28,boucher=False)
  for j in range(6):
   a=tau*j/6;m.boule((xx+.038*cos(a),.024,z+.038*sin(a)),(.010,.008,.010),c,ÉMAIL,16,8)
F={f.__name__:f for f in (birdfigures,foldfans,bookcaddies,wovenstraps,oildishes,fruitstands,tossrings,miniarches,giftwraps,petalcups)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('oildishes','fruitstands','petalcups') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV53'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
