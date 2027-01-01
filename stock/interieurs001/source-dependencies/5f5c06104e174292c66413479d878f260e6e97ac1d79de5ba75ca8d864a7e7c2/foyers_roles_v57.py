"""V57 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Refuge — Écharpes pliées pour le voyage des visites familiales', 'Deux guides et ami', 'Prépare les étoffes de route', 'foldedscarves', 'travelpack', 3),
('Maison — Coquetiers du petit déjeuner des visites familiales', 'Parents et enfant', 'Sert le repas du matin', 'eggcups', 'mealboard', 2),
('Foyer — Étuis à aiguilles de couture des visites familiales', 'Deux sœurs', 'Range les accessoires réservés', 'needlecases', 'needlewheel', 1),
('Logis — Balances miniatures de portions des visites familiales', 'Couple de retraités', 'Pèse portions domestiques sans activité commerciale', 'domesticscales', 'fruitboard', 1),
('Appartement — Porte-éventails des souvenirs des visites familiales', 'Jeune lectrice', 'Range éventails et dessins', 'fanshelves', 'perfumer', 0),
('Maison — Plateaux à poignées de collation des visites familiales', 'Famille avec invité', 'Prépare service des proches', 'handledplatters', 'handlepots', 2),
('Foyer — Petites poupées sur socle des visites familiales', 'Parents et deux enfants', 'Joue avec les poupées du foyer', 'dollstands', 'clothdoll', 2),
('Refuge — Supports de lanternes de voyage des visites familiales', 'Trois voyageurs', 'Range veilleuses et sacs', 'lanternhooks', 'canteenrack', 3),
('Appartement — Cartes ornées de graines des visites familiales', 'Jeune herboriste', 'Classe dessins et souvenirs végétaux', 'seedcards', 'leafpress', 0),
('Maison — Petites cordes nouées des jeux des visites familiales', 'Famille et enfant', 'Entrepose cordages et jouets', 'knottoys', 'stringframe', 2),
('Foyer — Écharpes pliées pour le voyage du matin ensoleillé', 'Deux sœurs', 'Prépare les étoffes de route', 'foldedscarves', 'bootrack', 1),
('Logis — Coquetiers du petit déjeuner du matin ensoleillé', 'Couple de retraités', 'Sert le repas du matin', 'eggcups', 'teatray', 1),
('Appartement — Étuis à aiguilles de couture du matin ensoleillé', 'Jeune lectrice', 'Range les accessoires réservés', 'needlecases', 'ribbonbook', 0),
('Maison — Balances miniatures de portions du matin ensoleillé', 'Famille avec invité', 'Pèse portions domestiques sans activité commerciale', 'domesticscales', 'dishrack', 2),
('Foyer — Porte-éventails des souvenirs du matin ensoleillé', 'Parents et deux enfants', 'Range éventails et dessins', 'fanshelves', 'pictureframe', 2),
('Refuge — Plateaux à poignées de collation du matin ensoleillé', 'Trois voyageurs', 'Prépare service des proches', 'handledplatters', 'fruitnet', 3),
('Appartement — Petites poupées sur socle du matin ensoleillé', 'Jeune herboriste', 'Joue avec les poupées du foyer', 'dollstands', 'toycart', 0),
('Maison — Supports de lanternes de voyage du matin ensoleillé', 'Famille et enfant', 'Range veilleuses et sacs', 'lanternhooks', 'travelpack', 2),
('Refuge — Cartes ornées de graines du matin ensoleillé', 'Deux guides et ami', 'Classe dessins et souvenirs végétaux', 'seedcards', 'flowerpress', 3),
('Maison — Petites cordes nouées des jeux du matin ensoleillé', 'Parents et enfant', 'Entrepose cordages et jouets', 'knottoys', 'toycart', 2),
('Appartement — Écharpes pliées pour le voyage du repos partagé', 'Jeune lectrice', 'Prépare les étoffes de route', 'foldedscarves', 'ribbonrack', 0),
('Maison — Coquetiers du petit déjeuner du repos partagé', 'Famille avec invité', 'Sert le repas du matin', 'eggcups', 'lunchbasket', 2),
('Foyer — Étuis à aiguilles de couture du repos partagé', 'Parents et deux enfants', 'Range les accessoires réservés', 'needlecases', 'buttoncase', 2),
('Refuge — Balances miniatures de portions du repos partagé', 'Trois voyageurs', 'Pèse portions domestiques sans activité commerciale', 'domesticscales', 'mealboard', 3),
('Appartement — Porte-éventails des souvenirs du repos partagé', 'Jeune herboriste', 'Range éventails et dessins', 'fanshelves', 'keepsakerack', 0),
('Maison — Plateaux à poignées de collation du repos partagé', 'Famille et enfant', 'Prépare service des proches', 'handledplatters', 'lunchbasket', 2),
('Refuge — Petites poupées sur socle du repos partagé', 'Deux guides et ami', 'Joue avec les poupées du foyer', 'dollstands', 'gamecase', 3),
('Maison — Supports de lanternes de voyage du repos partagé', 'Parents et enfant', 'Range veilleuses et sacs', 'lanternhooks', 'routeposts', 2),
('Foyer — Cartes ornées de graines du repos partagé', 'Deux sœurs', 'Classe dessins et souvenirs végétaux', 'seedcards', 'chalktray', 1),
('Logis — Petites cordes nouées des jeux du repos partagé', 'Couple de retraités', 'Entrepose cordages et jouets', 'knottoys', 'foldedmap', 1),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 # Strict metric furniture guard: choose an admissible structure before any build.
 if table=="pied_central" and min(w,d)/max(w,d)<.50: table="treteaux"
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))



















def foldedscarves(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(3):box(m,(xx,.026+j*.010,z),(.104,.010,.12-j*.010),t if j%2 else c)
  for j in range(8):m.poutre((xx+(j-3.5)*.010,.041,z+.047),(xx+(j-3.5)*.010,.037,z+.067),.0014,c,ÉTOFFE)
def eggcups(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.138
  tour(m,(xx,0,z),[(0,.033),(.008,.033),(.021,.017),(.036,.024),(.046,.036),(.050,.033),(.049,.026),(.034,.018)],t,ÉMAIL,28,boucher=False)
  m.boule((xx,.062,z),(.025,.034,.025),'e0d4b8',GRÈS,24,12)
def needlecases(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.039,z),(.031,.017,.065),t,BOIS,24,12)
  for s in(-1,1):m.poutre((xx+s*.027,.041,z-.051),(xx+s*.027,.041,z+.051),.0025,c,BOIS)
  m.courbe([(xx+.03*cos(a*tau/24),.040+.017*sin(a*tau/24),z+.025)for a in range(25)],.0024,'b79b64',LAITON,7)
def domesticscales(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.18),c)
 m.poutre((x,.022,z),(x,.126,z),.005,t,BOIS)
 m.poutre((x-.090,.112,z),(x+.090,.112,z),.004,'b79b64',LAITON)
 for s in(-1,1):
  xx=x+s*.090
  for j in range(3):
   a=tau*j/3;m.poutre((xx,.112,z),(xx+.029*cos(a),.059,z+.029*sin(a)),.0018,c,ÉTOFFE)
  tour(m,(xx,.052,z),[(0,.021),(.006,.033),(.012,.036),(.012,.030),(.004,.020)],'b79b64',LAITON,24,boucher=False)
def fanshelves(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  box(m,(xx,.026,z),(.108,.008,.133),t)
  for j in range(6):
   a=-.8+j*.32
   m.poutre((xx,.031,z-.05),(xx+.075*sin(a),.036,z-.05+.075*cos(a)),.0028,c,BOIS)
  m.courbe([(xx+.079*sin(-.8+j*1.6/24),.036,z-.05+.079*cos(-.8+j*1.6/24))for j in range(25)],.003,t,ÉTOFFE,8)
def handledplatters(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136
  tour(m,(xx,0,z),[(0,.037),(.008,.046),(.019,.052),(.024,.051),(.024,.043),(.009,.034)],t,ÉMAIL,28,boucher=False)
  for s in(-1,1):
   m.courbe([(xx-.021,.022,z+s*.050),(xx-.018,.025,z+s*.071),(xx+.018,.025,z+s*.071),(xx+.021,.022,z+s*.050)],.003,c,ÉMAIL,8)
def dollstands(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  tour(m,(xx,.022,z),[(0,.028),(.011,.026)],c,BOIS,20)
  m.boule((xx,.069,z),(.025,.040,.021),t,ÉTOFFE,20,10)
  m.boule((xx,.115,z),(.017,.017,.017),'d6b897',BOIS,18,10)
  for s in(-1,1):m.poutre((xx+s*.017,.092,z),(xx+s*.040,.064,z),.004,t,ÉTOFFE)
def lanternhooks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.poutre((xx-.029,.022,z),(xx-.029,.136,z),.005,t,BOIS)
  m.courbe([(xx-.03,.136,z),(xx+.026,.136,z),(xx+.032,.125,z),(xx+.027,.113,z)],.004,c,FER,8)
  m.courbe([(xx+.027+.015*cos(a*tau/24),.10+.014*sin(a*tau/24),z)for a in range(25)],.0027,'b79b64',LAITON,8)
  m.poutre((xx+.027,.086,z),(xx+.027,.053,z),.005,t,BOIS)
def seedcards(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.027,z),(.106,.010,.13),'d9c8ac')
  for j in range(5):
   zz=z+(j-2)*.020;m.boule((xx,.035,zz),(.013,.005,.006),c,BOIS,16,8)
   m.poutre((xx+.018,.034,zz),(xx+.041,.034,zz),.0013,t,BOIS)
def knottoys(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for s in(-1,1):m.courbe([(xx+s*.021+.024*cos(a*tau/28),.029+.002*sin(a*tau/7),z+.049*sin(a*tau/28))for a in range(29)],.0037,t if s>0 else c,ÉTOFFE,8)
  m.boule((xx,.034,z),(.017,.008,.015),c,ÉTOFFE,20,10)
F={f.__name__:f for f in (foldedscarves,eggcups,needlecases,domesticscales,fanshelves,handledplatters,dollstands,lanternhooks,seedcards,knottoys)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('eggcups','handledplatters','domesticscales') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV57'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
