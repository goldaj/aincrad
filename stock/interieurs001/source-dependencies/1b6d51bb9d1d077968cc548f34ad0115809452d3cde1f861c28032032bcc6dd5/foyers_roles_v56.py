"""V56 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Maison — Serviettes pliées dans anneaux de table de la veillée', 'Parents et enfant', 'Dispose linge et repas pour les proches', 'foldednapkinrings', 'mealboard', 2),
('Foyer — Tortues de bois des petits souvenirs de la veillée', 'Parents et deux enfants', 'Joue et collectionne figurines', 'carvedturtles', 'toycart', 2),
('Logis — Cruches à relief floral de la veillée', 'Couple de retraités', 'Prépare les boissons et bouquets', 'floraljugs', 'handlepots', 1),
('Appartement — Plateaux à sachets d’aromates de la veillée', 'Jeune herboriste', 'Trie petites herbes et linge', 'herbtrays', 'leafpress', 0),
('Appartement — Carnets à bandeaux colorés de la veillée', 'Jeune lettriste', 'Relit les notes privées du soir', 'notebindings', 'folio', 0),
('Refuge — Mâts miniatures des voyages de la veillée', 'Trois voyageurs', 'Garde modèles et notes des lieux', 'miniaturesails', 'routeposts', 3),
('Refuge — Supports de braises de table décoratifs de la veillée', 'Guide et deux compagnons', 'Range accessoires de veille sans flamme', 'braziertrays', 'handlepots', 3),
('Foyer — Cadres de perles des proches de la veillée', 'Deux sœurs', 'Trie souvenirs et bracelets', 'framedbeads', 'buttoncase', 1),
('Maison — Corbeilles à épingles de linge de la veillée', 'Famille avec grand-parent', 'Prépare tissus avant rangement', 'clothpinbaskets', 'needlewheel', 2),
('Maison — Jetons en coquille de jeu de la veillée', 'Famille et invité', 'Trie jeux aux motifs naturels', 'shelltokens', 'gamecase', 2),
('Logis — Serviettes pliées dans anneaux de table des jours sereins', 'Couple de retraités', 'Dispose linge et repas pour les proches', 'foldednapkinrings', 'teatray', 1),
('Appartement — Tortues de bois des petits souvenirs des jours sereins', 'Jeune herboriste', 'Joue et collectionne figurines', 'carvedturtles', 'clothdoll', 0),
('Appartement — Cruches à relief floral des jours sereins', 'Jeune lettriste', 'Prépare les boissons et bouquets', 'floraljugs', 'flowerpress', 0),
('Refuge — Plateaux à sachets d’aromates des jours sereins', 'Trois voyageurs', 'Trie petites herbes et linge', 'herbtrays', 'flowerpress', 3),
('Refuge — Carnets à bandeaux colorés des jours sereins', 'Guide et deux compagnons', 'Relit les notes privées du soir', 'notebindings', 'foldedmap', 3),
('Foyer — Mâts miniatures des voyages des jours sereins', 'Deux sœurs', 'Garde modèles et notes des lieux', 'miniaturesails', 'travelpack', 1),
('Maison — Supports de braises de table décoratifs des jours sereins', 'Famille avec grand-parent', 'Range accessoires de veille sans flamme', 'braziertrays', 'bootrack', 2),
('Maison — Cadres de perles des proches des jours sereins', 'Famille et invité', 'Trie souvenirs et bracelets', 'framedbeads', 'ribbonbook', 2),
('Maison — Corbeilles à épingles de linge des jours sereins', 'Parents et enfant', 'Prépare tissus avant rangement', 'clothpinbaskets', 'ribbonrack', 2),
('Foyer — Jetons en coquille de jeu des jours sereins', 'Parents et deux enfants', 'Trie jeux aux motifs naturels', 'shelltokens', 'toycart', 2),
('Appartement — Serviettes pliées dans anneaux de table des liens du foyer', 'Jeune lettriste', 'Dispose linge et repas pour les proches', 'foldednapkinrings', 'lunchbasket', 0),
('Refuge — Tortues de bois des petits souvenirs des liens du foyer', 'Trois voyageurs', 'Joue et collectionne figurines', 'carvedturtles', 'keepsakerack', 3),
('Refuge — Cruches à relief floral des liens du foyer', 'Guide et deux compagnons', 'Prépare les boissons et bouquets', 'floraljugs', 'fruitboard', 3),
('Foyer — Plateaux à sachets d’aromates des liens du foyer', 'Deux sœurs', 'Trie petites herbes et linge', 'herbtrays', 'fruitnet', 1),
('Maison — Carnets à bandeaux colorés des liens du foyer', 'Famille avec grand-parent', 'Relit les notes privées du soir', 'notebindings', 'pictureframe', 2),
('Maison — Mâts miniatures des voyages des liens du foyer', 'Famille et invité', 'Garde modèles et notes des lieux', 'miniaturesails', 'canteenrack', 2),
('Maison — Supports de braises de table décoratifs des liens du foyer', 'Parents et enfant', 'Range accessoires de veille sans flamme', 'braziertrays', 'teatray', 2),
('Foyer — Cadres de perles des proches des liens du foyer', 'Parents et deux enfants', 'Trie souvenirs et bracelets', 'framedbeads', 'perfumer', 2),
('Logis — Corbeilles à épingles de linge des liens du foyer', 'Couple de retraités', 'Prépare tissus avant rangement', 'clothpinbaskets', 'stringframe', 1),
('Appartement — Jetons en coquille de jeu des liens du foyer', 'Jeune herboriste', 'Trie jeux aux motifs naturels', 'shelltokens', 'chalktray', 0),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 # Strict metric furniture guard: choose an admissible structure before any build.
 if table=="pied_central" and min(w,d)/max(w,d)<.50: table="treteaux"
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))


















def foldednapkinrings(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(3):box(m,(xx,.031+j*.012,z),(.086-j*.005,.012,.124-j*.003),t if j%2 else c)
  m.courbe([(xx+.044*cos(a*tau/28),.043+.023*sin(a*tau/28),z)for a in range(29)],.0035,'b79b64',LAITON,8)
def carvedturtles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.045,z),(.047,.023,.032),t,BOIS,24,12)
  m.boule((xx+.048,.038,z),(.018,.012,.013),c,BOIS,16,8)
  for s in(-1,1):
   for j in(-1,1):m.poutre((xx+j*.026,.035,z+s*.018),(xx+j*.039,.023,z+s*.035),.006,c,BOIS)
  for j in range(6):
   a=tau*j/6;m.poutre((xx,.068,z),(xx+.028*cos(a),.058,z+.026*sin(a)),.0018,c,BOIS)
def floraljugs(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.138
  tour(m,(xx,0,z),[(0,.031),(.009,.044),(.045,.048),(.067,.033),(.082,.021),(.097,.024),(.098,.019),(.018,.020)],t,ÉMAIL,28,boucher=False)
  m.courbe([(xx+.035,.067,z),(xx+.060,.050,z),(xx+.042,.025,z)],.004,c,ÉMAIL,8)
  for j in range(5):
   a=tau*j/5;m.boule((xx+.046*cos(a),.042,z+.046*sin(a)),(.008,.010,.008),c,ÉMAIL,16,8)
def herbtrays(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(3):
   zz=z+(j-1)*.040
   m.boule((xx,.037,zz),(.040,.015,.017),t,ÉTOFFE,20,10)
   m.poutre((xx+.025,.045,zz),(xx+.041,.045,zz),.0025,c,ÉTOFFE)
def notebindings(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.14
  box(m,(xx,.014,z),(.105,.028,.13),t);box(m,(xx,.027,z),(.095,.012,.12),'d8cbb1')
  box(m,(xx,.037,z),(.108,.007,.133),c)
  for s in(-1,1):m.poutre((xx-.047,.042,z+s*.045),(xx+.047,.042,z+s*.045),.003,t,ÉTOFFE)
def miniaturesails(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.poutre((xx,.022,z),(xx,.14,z),.0045,c,BOIS)
  m.poutre((xx-.038,.12,z),(xx+.038,.12,z),.0035,t,BOIS)
  m.face([(xx-.034,.118,z),(xx+.034,.118,z),(xx+.025,.047,z+.017),(xx-.025,.047,z+.017)],t,ÉTOFFE)
def braziertrays(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(3):
   a=tau*j/3;m.poutre((xx+.041*cos(a),.022,z+.041*sin(a)),(xx+.030*cos(a),.048,z+.030*sin(a)),.004,'8f8067',FER)
  tour(m,(xx,.048,z),[(0,.030),(.010,.043),(.022,.048),(.024,.043),(.008,.029)],'8f8067',FER,28,boucher=False)
  for j in range(3):
   a=tau*j/3;m.boule((xx+.020*cos(a),.062,z+.02*sin(a)),(.011,.008,.012),t,GRÈS,16,8)
def framedbeads(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for s in(-1,1):
   box(m,(xx+s*.050,.034,z),(.012,.024,.132),t)
   box(m,(xx,.034,z+s*.061),(.107,.024,.012),c)
  for j in range(9):
   a=tau*j/9;m.boule((xx+.036*cos(a),.033,z+.048*sin(a)),(.007,.009,.007),t if j%2 else c,ÉMAIL,12,8)
def clothpinbaskets(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.14
  tour(m,(xx,0,z),[(0,.034),(.007,.045),(.032,.050),(.034,.042),(.009,.028)],t,BOIS,28,boucher=False)
  for j in range(3):
   zz=z+(j-1)*.020
   for s in(-1,1):m.poutre((xx-.031,.025,zz+s*.004),(xx+.034,.035,zz+s*.004),.0035,c,BOIS)
def shelltokens(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.082;zz=z+(i//3-.5)*.072
  m.boule((xx,.033,zz),(.028,.011,.024),t,GRÈS,18,8)
  for j in range(5):
   a=-.8+j*.4;m.poutre((xx,.034,zz-.019),(xx+.021*sin(a),.040,zz+.018*cos(a)),.0013,c,GRÈS)
F={f.__name__:f for f in (foldednapkinrings,carvedturtles,floraljugs,herbtrays,notebindings,miniaturesails,braziertrays,framedbeads,clothpinbaskets,shelltokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('foldednapkinrings','floraljugs','herbtrays') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV56'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
