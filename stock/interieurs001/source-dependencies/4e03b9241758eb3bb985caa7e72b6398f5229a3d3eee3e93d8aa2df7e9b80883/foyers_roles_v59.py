"""V59 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Foyer — Plateaux marquetés du foyer des routes parcourues', 'Couple de retraités', 'Dispose les souvenirs à la table', 'inlaidtrays', 'keepsakerack', 1),
('Maison — Renards sculptés des enfants des routes parcourues', 'Parents et enfant', 'Joue avec figurines de l’imaginaire', 'carvedfoxes', 'toycart', 2),
('Logis — Plateaux à cuillères du repas des routes parcourues', 'Famille avec grand-parent', 'Prépare les ustensiles avant dîner', 'ladletrays', 'mealboard', 2),
('Refuge — Bourses tressées de voyage des routes parcourues', 'Trois voyageurs', 'Range les petites affaires de départ', 'wovenpurses', 'travelpack', 3),
('Appartement — Porte-lettres aux arcs de bois des routes parcourues', 'Jeune lectrice', 'Lit les messages et trie le courrier privé', 'letterracks', 'folio', 0),
('Foyer — Roues miniatures des jouets des routes parcourues', 'Parents et deux enfants', 'Joue avec les petites pièces rondes', 'woodenwheels', 'toycart', 2),
('Maison — Bols à thé et motifs gravés des routes parcourues', 'Famille avec invité', 'Prépare la boisson du foyer', 'teabowls', 'teatray', 2),
('Appartement — Cadres de feuilles séchées des routes parcourues', 'Jeune herboriste', 'Conserve plantes et dessins privés', 'pressedleafframes', 'leafpress', 0),
('Refuge — Épingles décoratives des carnets des routes parcourues', 'Deux guides et ami', 'Range souvenirs et accessoires du trajet', 'travelpins', 'routeposts', 3),
('Logis — Plateaux marquetés du foyer des veillées de famille', 'Famille avec grand-parent', 'Dispose les souvenirs à la table', 'inlaidtrays', 'ribbonbook', 2),
('Refuge — Renards sculptés des enfants des veillées de famille', 'Trois voyageurs', 'Joue avec figurines de l’imaginaire', 'carvedfoxes', 'clothdoll', 3),
('Appartement — Plateaux à cuillères du repas des veillées de famille', 'Jeune lectrice', 'Prépare les ustensiles avant dîner', 'ladletrays', 'dishrack', 0),
('Foyer — Bourses tressées de voyage des veillées de famille', 'Parents et deux enfants', 'Range les petites affaires de départ', 'wovenpurses', 'canteenrack', 2),
('Maison — Porte-lettres aux arcs de bois des veillées de famille', 'Famille avec invité', 'Lit les messages et trie le courrier privé', 'letterracks', 'foldedmap', 2),
('Appartement — Roues miniatures des jouets des veillées de famille', 'Jeune herboriste', 'Joue avec les petites pièces rondes', 'woodenwheels', 'buttoncase', 0),
('Refuge — Bols à thé et motifs gravés des veillées de famille', 'Deux guides et ami', 'Prépare la boisson du foyer', 'teabowls', 'fruitboard', 3),
('Foyer — Cadres de feuilles séchées des veillées de famille', 'Couple de retraités', 'Conserve plantes et dessins privés', 'pressedleafframes', 'flowerpress', 1),
('Maison — Épingles décoratives des carnets des veillées de famille', 'Parents et enfant', 'Range souvenirs et accessoires du trajet', 'travelpins', 'travelpack', 2),
('Appartement — Plateaux marquetés du foyer du premier matin', 'Jeune lectrice', 'Dispose les souvenirs à la table', 'inlaidtrays', 'pictureframe', 0),
('Foyer — Renards sculptés des enfants du premier matin', 'Parents et deux enfants', 'Joue avec figurines de l’imaginaire', 'carvedfoxes', 'gamecase', 2),
('Maison — Plateaux à cuillères du repas du premier matin', 'Famille avec invité', 'Prépare les ustensiles avant dîner', 'ladletrays', 'lunchbasket', 2),
('Appartement — Bourses tressées de voyage du premier matin', 'Jeune herboriste', 'Range les petites affaires de départ', 'wovenpurses', 'bootrack', 0),
('Refuge — Porte-lettres aux arcs de bois du premier matin', 'Deux guides et ami', 'Lit les messages et trie le courrier privé', 'letterracks', 'chalktray', 3),
('Foyer — Roues miniatures des jouets du premier matin', 'Couple de retraités', 'Joue avec les petites pièces rondes', 'woodenwheels', 'stringframe', 1),
('Maison — Bols à thé et motifs gravés du premier matin', 'Parents et enfant', 'Prépare la boisson du foyer', 'teabowls', 'dishrack', 2),
('Logis — Cadres de feuilles séchées du premier matin', 'Famille avec grand-parent', 'Conserve plantes et dessins privés', 'pressedleafframes', 'fruitnet', 2),
('Refuge — Épingles décoratives des carnets du premier matin', 'Trois voyageurs', 'Range souvenirs et accessoires du trajet', 'travelpins', 'ribbonrack', 3),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 # Strict metric furniture guard: choose an admissible structure before any build.
 if table=="pied_central" and min(w,d)/max(w,d)<.50: table="treteaux"
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))





















def inlaidtrays(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.011,z),(.105,.022,.14),t)
  for s in(-1,1):
   box(m,(xx+s*.048,.028,z),(.010,.012,.14),c)
   box(m,(xx,.028,z+s*.064),(.105,.012,.010),c)
  for j in range(5):
   a=tau*j/5;m.poutre((xx,.024,z),(xx+.032*cos(a),.024,z+.044*sin(a)),.0018,c,BOIS)
def carvedfoxes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.053,z),(.038,.023,.019),t,BOIS,24,12)
  m.boule((xx+.031,.080,z),(.021,.017,.016),t,BOIS,20,10)
  m.poutre((xx+.042,.078,z),(xx+.060,.075,z),.004,c,BOIS)
  for s in(-1,1):
   m.poutre((xx+.024,.092,z+s*.009),(xx+.024,.117,z+s*.010),.005,c,BOIS)
   for j in(-1,1):m.poutre((xx+j*.026,.043,z+s*.011),(xx+j*.030,.022,z+s*.012),.004,c,BOIS)
  m.courbe([(xx-.029,.056,z),(xx-.061,.044,z+.016),(xx-.065,.031,z+.030)],.008,t,BOIS,8)
def ladletrays(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for s in(-1,1):
   u=xx+s*.027;m.poutre((u,.029,z-.06),(u,.029,z+.014),.0035,t,BOIS)
   m.boule((u,.034,z+.034),(.019,.007,.024),t,BOIS,18,8)
  m.poutre((xx-.048,.025,z-.042),(xx+.048,.025,z-.042),.0035,c,BOIS)
def wovenpurses(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.052,z),(.046,.030,.036),t,ÉTOFFE,28,12)
  m.courbe([(xx+.043*cos(a*tau/28),.056+.024*sin(a*tau/28),z)for a in range(29)],.003,c,ÉTOFFE,8)
  m.courbe([(xx-.023,.074,z),(xx-.018,.099,z),(xx+.018,.099,z),(xx+.023,.074,z)],.0035,t,ÉTOFFE,8)
def letterracks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for s in(-1,1):m.courbe([(xx+s*.043,.024,z-.052),(xx+s*.043,.092,z-.040),(xx+s*.043,.102,z+.035),(xx+s*.043,.024,z+.052)],.004,c,BOIS,8)
  for j in range(3):box(m,(xx,.055+j*.014,z+.036-j*.026),(.082,.045,.009),'d7cdb5')
def woodenwheels(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.courbe([(xx+.046*cos(a*tau/28),.030,z+.046*sin(a*tau/28))for a in range(29)],.005,t,BOIS,8)
  m.boule((xx,.030,z),(.011,.005,.011),c,BOIS,16,8)
  for j in range(6):
   a=tau*j/6;m.poutre((xx,.030,z),(xx+.045*cos(a),.030,z+.045*sin(a)),.0028,c,BOIS)
def teabowls(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.138
  tour(m,(xx,0,z),[(0,.031),(.009,.044),(.028,.052),(.044,.051),(.045,.044),(.012,.029)],t,ÉMAIL,28,boucher=False)
  for j in range(6):
   a=tau*j/6;m.poutre((xx+.047*cos(a),.025,z+.047*sin(a)),(xx+.050*cos(a+.15),.038,z+.050*sin(a+.15)),.0017,c,ÉMAIL)
def pressedleafframes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  box(m,(xx,.027,z),(.106,.010,.135),'c6b59b')
  m.poutre((xx,.035,z-.046),(xx,.035,z+.046),.0018,c,BOIS)
  for j in range(5):
   zz=z-.035+j*.018;s=(-1)**j
   m.face([(xx,.035,zz),(xx+s*.030,.035,zz+.010),(xx+s*.009,.035,zz+.025)],t,BOIS)
def travelpins(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  m.courbe([(xx+.028*cos(a*tau/28),.028,z+.037*sin(a*tau/28))for a in range(29)],.003,'b79b64',LAITON,8)
  m.poutre((xx-.026,.030,z-.037),(xx+.026,.030,z+.037),.0025,c,BOIS)
F={f.__name__:f for f in (inlaidtrays,carvedfoxes,ladletrays,wovenpurses,letterracks,woodenwheels,teabowls,pressedleafframes,travelpins)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('inlaidtrays','ladletrays','teabowls') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV59'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
