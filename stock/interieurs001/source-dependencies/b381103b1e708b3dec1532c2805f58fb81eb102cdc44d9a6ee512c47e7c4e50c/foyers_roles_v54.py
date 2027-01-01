"""V54 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Foyer — Boîtes à bagues de souvenir des retrouvailles', 'Couple de retraités', 'Range les bagues familiales', 'ringcases', 'buttoncase', 1),
('Maison — Tasses aux manchons tressés des retrouvailles', 'Parents et enfant', 'Sert la boisson du retour', 'cupsleeves', 'teatray', 2),
('Logis — Cartes illustrées sur cadres de table des retrouvailles', 'Deux sœurs', 'Garde les dessins de voyage', 'cardframes', 'pictureframe', 1),
('Maison — Perles à compter réparties sur rails des retrouvailles', 'Famille et invité', 'Compte les portions et souvenirs', 'abacusrails', 'gamecase', 2),
('Appartement — Mangeoires de fenêtre miniatures des retrouvailles', 'Jeune habitante', 'Soigne les oiseaux du foyer', 'birdfeeders', 'flowerpress', 0),
('Foyer — Petits tambours décoratifs de jouets des retrouvailles', 'Parents et deux enfants', 'Range jouets et souvenirs des fêtes', 'toydrums', 'toycart', 2),
('Refuge — Dévidoirs à liens de voyage des retrouvailles', 'Trois voyageurs', 'Trie les ficelles et accessoires de route', 'linewinders', 'travelpack', 3),
('Appartement — Éteignoirs à bougie de table des retrouvailles', 'Jeune lectrice', 'Prépare les veilles du foyer', 'candlesnuffers', 'handlepots', 0),
('Refuge — Cartes pliées dans étuis de table des retrouvailles', 'Deux guides et ami', 'Prépare et classe les trajets', 'mapfolders', 'routeposts', 3),
('Maison — Petits bols à couvercle étoilé des retrouvailles', 'Famille avec grand-parent', 'Range les aromates de cuisine', 'spicebowls', 'fruitboard', 2),
('Maison — Boîtes à bagues de souvenir des petits rites', 'Famille et invité', 'Range les bagues familiales', 'ringcases', 'keepsakerack', 2),
('Appartement — Tasses aux manchons tressés des petits rites', 'Jeune habitante', 'Sert la boisson du retour', 'cupsleeves', 'lunchbasket', 0),
('Foyer — Cartes illustrées sur cadres de table des petits rites', 'Parents et deux enfants', 'Garde les dessins de voyage', 'cardframes', 'chalktray', 2),
('Refuge — Perles à compter réparties sur rails des petits rites', 'Trois voyageurs', 'Compte les portions et souvenirs', 'abacusrails', 'toycart', 3),
('Appartement — Mangeoires de fenêtre miniatures des petits rites', 'Jeune lectrice', 'Soigne les oiseaux du foyer', 'birdfeeders', 'fruitnet', 0),
('Refuge — Petits tambours décoratifs de jouets des petits rites', 'Deux guides et ami', 'Range jouets et souvenirs des fêtes', 'toydrums', 'clothdoll', 3),
('Maison — Dévidoirs à liens de voyage des petits rites', 'Famille avec grand-parent', 'Trie les ficelles et accessoires de route', 'linewinders', 'bootrack', 2),
('Foyer — Éteignoirs à bougie de table des petits rites', 'Couple de retraités', 'Prépare les veilles du foyer', 'candlesnuffers', 'folio', 1),
('Maison — Cartes pliées dans étuis de table des petits rites', 'Parents et enfant', 'Prépare et classe les trajets', 'mapfolders', 'foldedmap', 2),
('Logis — Petits bols à couvercle étoilé des petits rites', 'Deux sœurs', 'Range les aromates de cuisine', 'spicebowls', 'dishrack', 1),
('Refuge — Boîtes à bagues de souvenir des veilles tranquilles', 'Trois voyageurs', 'Range les bagues familiales', 'ringcases', 'ribbonbook', 3),
('Appartement — Tasses aux manchons tressés des veilles tranquilles', 'Jeune lectrice', 'Sert la boisson du retour', 'cupsleeves', 'mealboard', 0),
('Refuge — Cartes illustrées sur cadres de table des veilles tranquilles', 'Deux guides et ami', 'Garde les dessins de voyage', 'cardframes', 'folio', 3),
('Maison — Perles à compter réparties sur rails des veilles tranquilles', 'Famille avec grand-parent', 'Compte les portions et souvenirs', 'abacusrails', 'chalktray', 2),
('Foyer — Mangeoires de fenêtre miniatures des veilles tranquilles', 'Couple de retraités', 'Soigne les oiseaux du foyer', 'birdfeeders', 'leafpress', 1),
('Maison — Petits tambours décoratifs de jouets des veilles tranquilles', 'Parents et enfant', 'Range jouets et souvenirs des fêtes', 'toydrums', 'keepsakerack', 2),
('Logis — Dévidoirs à liens de voyage des veilles tranquilles', 'Deux sœurs', 'Trie les ficelles et accessoires de route', 'linewinders', 'stringframe', 1),
('Maison — Éteignoirs à bougie de table des veilles tranquilles', 'Famille et invité', 'Prépare les veilles du foyer', 'candlesnuffers', 'teatray', 2),
('Appartement — Cartes pliées dans étuis de table des veilles tranquilles', 'Jeune habitante', 'Prépare et classe les trajets', 'mapfolders', 'canteenrack', 0),
('Foyer — Petits bols à couvercle étoilé des veilles tranquilles', 'Parents et deux enfants', 'Range les aromates de cuisine', 'spicebowls', 'lunchbasket', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
















def ringcases(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.033,z),(.107,.022,.116),t)
  for s in(-1,1):
   box(m,(xx+s*.050,.050,z),(.012,.035,.115),c)
   box(m,(xx,.050,z+s*.053),(.108,.035,.012),c)
  for j in range(2):m.courbe([(xx+(j-.5)*.040+.017*cos(a*tau/28),.047+.017*sin(a*tau/28),z)for a in range(29)],.003,'b79b64',LAITON,8)
def cupsleeves(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.14
  tour(m,(xx,0,z),[(0,.035),(.009,.044),(.060,.046),(.066,.043),(.066,.036),(.010,.026)],'bcb59f',ÉMAIL,28,boucher=False)
  for j in range(6):m.courbe([(xx+.046*cos(a*tau/28),.018+j*.006+.001*sin(a*tau/7),z+.046*sin(a*tau/28))for a in range(29)],.0026,t if j%2 else c,ÉTOFFE,6)
def cardframes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  box(m,(xx,.039,z+.032),(.106,.034,.024),t)
  m.face([(xx-.043,.040,z+.034),(xx+.043,.040,z+.034),(xx+.043,.104,z-.030),(xx-.043,.104,z-.030)],'dbc9a7',BOIS)
  for s in(-1,1):m.poutre((xx+s*.043,.040,z+.034),(xx+s*.043,.104,z-.030),.0035,c,BOIS)
  m.poutre((xx-.028,.065,z+.008),(xx+.029,.065,z+.008),.0025,t,BOIS)
  m.poutre((xx,.065,z+.008),(xx,.094,z-.021),.003,c,BOIS)
def abacusrails(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for s in(-1,1):box(m,(xx+s*.049,.055,z),(.011,.066,.132),t)
  for j in range(4):
   zz=z+(j-1.5)*.025;m.poutre((xx-.044,.046,zz),(xx+.044,.046,zz),.0028,c,BOIS)
   for k in range(3):m.boule((xx-.027+.018*k+.006*(j%2),.046,zz),(.007,.009,.009),t if k%2 else c,BOIS,14,8)
def birdfeeders(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  box(m,(xx,.034,z),(.093,.024,.094),t)
  for sx in(-1,1):
   for sz in(-1,1):m.poutre((xx+sx*.038,.045,z+sz*.038),(xx+sx*.038,.099,z+sz*.038),.004,c,BOIS)
  for s in(-1,1):m.face([(xx+s*.052,.099,z-.052),(xx+s*.052,.099,z+.052),(xx,.130,z+.052),(xx,.130,z-.052)],c,BOIS)
def toydrums(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.137;tour(m,(xx,0,z),[(0,.040),(.009,.049),(.057,.048),(.066,.046)],t,BOIS,28)
  tour(m,(xx,.065,z),[(0,.046),(.004,.045)],'dbd0b4',ÉTOFFE,28)
  for j in range(8):
   a=tau*j/8;b=a+tau/16;m.poutre((xx+.048*cos(a),.008,z+.048*sin(a)),(xx+.048*cos(b),.064,z+.048*sin(b)),.002,c,ÉTOFFE)
def linewinders(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for s in(-1,1):box(m,(xx,.033,z+s*.053),(.084,.022,.014),t)
  m.poutre((xx,.041,z-.053),(xx,.041,z+.053),.008,c,BOIS)
  for j in range(10):
   zz=z+(j-4.5)*.0085;m.courbe([(xx+.017*cos(a*tau/24),.040+.017*sin(a*tau/24),zz)for a in range(25)],.0025,t,ÉTOFFE,6)
def candlesnuffers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  tour(m,(xx,.022,z+.035),[(0,.027),(.006,.026),(.029,.020),(.045,.009)],'b79b64',LAITON,24)
  m.poutre((xx,.064,z+.035),(xx,.037,z-.074),.0035,c,BOIS)
def mapfolders(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.033,z),(.103,.020,.132),t)
  m.face([(xx-.043,.044,z-.053),(xx,.058,z-.053),(xx+.045,.045,z-.053),(xx+.045,.045,z+.053),(xx,.058,z+.053),(xx-.043,.044,z+.053)],'dbc9aa',BOIS)
  for j in range(4):m.poutre((xx-.031,.048+j*.001,z-.034+j*.021),(xx+.028,.050+j*.001,z-.023+j*.021),.0014,c,BOIS)
def spicebowls(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.14;tour(m,(xx,0,z),[(0,.030),(.008,.045),(.032,.050),(.041,.045)],t,ÉMAIL,28)
  tour(m,(xx,.040,z),[(0,.046),(.007,.050),(.015,.038),(.018,.012)],c,ÉMAIL,24)
  for j in range(6):
   a=tau*j/6;m.poutre((xx,.062,z),(xx+.024*cos(a),.056,z+.024*sin(a)),.0016,'b79b64',LAITON)
F={f.__name__:f for f in (ringcases,cupsleeves,cardframes,abacusrails,birdfeeders,toydrums,linewinders,candlesnuffers,mapfolders,spicebowls)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('cupsleeves','spicebowls','candlesnuffers') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV54'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
