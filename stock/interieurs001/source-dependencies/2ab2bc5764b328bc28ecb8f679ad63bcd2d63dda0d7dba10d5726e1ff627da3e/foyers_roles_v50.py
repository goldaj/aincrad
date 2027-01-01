"""V50 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76533f', 'd9c6af', '4a3428', 'b7a58d', 'b58c64', 'f3e7d4'), ('436863', 'c8d6ca', '27403a', 'a5bba9', '739d8d', 'e9f1e8'), ('815446', 'dbc1b4', '4d322b', 'c1a792', 'c57b61', 'f4e8d9'), ('565c76', 'c8cede', '373a4d', 'afb2c3', '8f9cc4', 'eef1f7'), ('706b45', 'd5d4b0', '49482c', 'b9bb96', 'a8aa64', 'edf1d9'), ('446572', 'c9d8dd', '2a424d', 'a9bac2', '7daaBc', 'eaf3f4'), ('795d3c', 'dfc9a5', '533e26', 'c9b17c', 'ca9d60', 'f5e9d3'), ('5b7453', 'ced9c6', '384c34', 'b4c3a6', '8fae7c', 'eaf2e5'), ('7a596d', 'dbcad8', '4e3647', 'bfaabe', 'c18ca8', 'f4e9ef'), ('556e61', 'cad5c9', '37493c', 'b1c2aa', '8eab8c', 'eaf1ea'))
DATA=(
('Maison — Carnet à lanière croisée du matin', 'Famille de trois', 'Prend des notes de trajet', 'cordjournal', 'folio', 2),
('Foyer — Poisson sculpté des souvenirs du matin', 'Couple de retraités', 'Garde les souvenirs de lac', 'fishcarving', 'keepsakerack', 1),
('Refuge — Support des louches de bois du matin', 'Deux compagnons de guilde', 'Prépare le service du soir', 'ladlestand', 'teatray', 3),
('Appartement — Plateau aux tesselles colorées du matin', 'Jeune habitante', 'Arrange les souvenirs colorés', 'mosaictray', 'pictureframe', 0),
('Logis — Cloches de table à poignée du matin', 'Parents et enfant', 'Couvre les portions avant repas', 'cloches', 'lunchbasket', 2),
('Maison — Tour de blocs des enfants du matin', 'Frère et sœur', 'Joue avec une tour de bois', 'towerblocks', 'toycart', 1),
('Refuge — Étui de roseaux noués du matin', 'Trois marcheurs', 'Garde accessoires et rouleaux', 'reedsatchel', 'travelpack', 3),
('Logis — Pendentifs de lune en bois du matin', 'Famille et invité', 'Conserve les petits ornements', 'moonpendants', 'buttoncase', 2),
('Foyer — Bobines de ruban des proches du matin', 'Apprentie et amie', 'Trie textiles et rubans', 'ribbonspools', 'ribbonrack', 1),
('Appartement — Encriers sous arche de bois du matin', 'Jeune lettriste', 'Classe notes et accessoires', 'archedinkrack', 'chalktray', 0),
('Appartement — Carnet à lanière croisée des proches', 'Jeune habitante', 'Prend des notes de trajet', 'cordjournal', 'folio', 0),
('Logis — Poisson sculpté des souvenirs des proches', 'Parents et enfant', 'Garde les souvenirs de lac', 'fishcarving', 'keepsakerack', 2),
('Maison — Support des louches de bois des proches', 'Frère et sœur', 'Prépare le service du soir', 'ladlestand', 'teatray', 1),
('Refuge — Plateau aux tesselles colorées des proches', 'Trois marcheurs', 'Arrange les souvenirs colorés', 'mosaictray', 'pictureframe', 3),
('Logis — Cloches de table à poignée des proches', 'Famille et invité', 'Couvre les portions avant repas', 'cloches', 'lunchbasket', 2),
('Foyer — Tour de blocs des enfants des proches', 'Apprentie et amie', 'Joue avec une tour de bois', 'towerblocks', 'toycart', 1),
('Appartement — Étui de roseaux noués des proches', 'Jeune lettriste', 'Garde accessoires et rouleaux', 'reedsatchel', 'travelpack', 0),
('Maison — Pendentifs de lune en bois des proches', 'Famille de trois', 'Conserve les petits ornements', 'moonpendants', 'buttoncase', 2),
('Foyer — Bobines de ruban des proches des proches', 'Couple de retraités', 'Trie textiles et rubans', 'ribbonspools', 'ribbonrack', 1),
('Refuge — Encriers sous arche de bois des proches', 'Deux compagnons de guilde', 'Classe notes et accessoires', 'archedinkrack', 'chalktray', 3),
('Refuge — Carnet à lanière croisée des retrouvailles', 'Trois marcheurs', 'Prend des notes de trajet', 'cordjournal', 'folio', 3),
('Logis — Poisson sculpté des souvenirs des retrouvailles', 'Famille et invité', 'Garde les souvenirs de lac', 'fishcarving', 'keepsakerack', 2),
('Foyer — Support des louches de bois des retrouvailles', 'Apprentie et amie', 'Prépare le service du soir', 'ladlestand', 'teatray', 1),
('Appartement — Plateau aux tesselles colorées des retrouvailles', 'Jeune lettriste', 'Arrange les souvenirs colorés', 'mosaictray', 'pictureframe', 0),
('Maison — Cloches de table à poignée des retrouvailles', 'Famille de trois', 'Couvre les portions avant repas', 'cloches', 'lunchbasket', 2),
('Foyer — Tour de blocs des enfants des retrouvailles', 'Couple de retraités', 'Joue avec une tour de bois', 'towerblocks', 'toycart', 1),
('Refuge — Étui de roseaux noués des retrouvailles', 'Deux compagnons de guilde', 'Garde accessoires et rouleaux', 'reedsatchel', 'travelpack', 3),
('Appartement — Pendentifs de lune en bois des retrouvailles', 'Jeune habitante', 'Conserve les petits ornements', 'moonpendants', 'buttoncase', 0),
('Logis — Bobines de ruban des proches des retrouvailles', 'Parents et enfant', 'Trie textiles et rubans', 'ribbonspools', 'ribbonrack', 2),
('Maison — Encriers sous arche de bois des retrouvailles', 'Frère et sœur', 'Classe notes et accessoires', 'archedinkrack', 'chalktray', 1),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))












def cordjournal(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.016,z),(.105,.032,.15),c)
  box(m,(xx,.032,z),(.091,.018,.137),'d8c8a9')
  box(m,(xx,.044,z),(.108,.007,.151),t)
  for s in(-1,1):m.poutre((xx-s*.048,.05,z-.064),(xx+s*.048,.05,z+.064),.004,c,ÉTOFFE)
  m.boule((xx,.056,z),(.011,.005,.011),'b89b6c',LAITON,16,8)
def fishcarving(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.16),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  m.boule((xx,.049,z),(.047,.026,.016),t,BOIS,24,12)
  m.face([(xx-.039,.049,z),(xx-.068,.077,z),(xx-.067,.023,z)],c,BOIS)
  for s in(-1,1):m.boule((xx+.025,.058,z+s*.014),(.006,.006,.003),'68523b',BOIS,12,6)
  m.poutre((xx,.022,z),(xx,.035,z),.009,c,BOIS)
def ladlestand(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.081;m.poutre((xx,.022,z+.062),(xx,.057,z+.062),.006,c,BOIS)
  m.poutre((xx,.057,z+.062),(xx,.039,z-.044),.006,t,BOIS)
  tour(m,(xx,.025,z-.044),[(0,.018),(.008,.028),(.017,.030),(.017,.024),(.006,.015)],t,BOIS,24,boucher=False)
def mosaictray(m,x,z,c,t,seed):
 box(m,(x,.01,z),(.29,.02,.17),c)
 for j in range(3):
  for i in range(5):box(m,(x+(i-2)*.047,.027,z+(j-1)*.046),(.042,.014,.042),(t,c,'bfa77d','71827c')[(i+2*j)%4])
def cloches(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.135
  tour(m,(xx,0,z),[(0,.045),(.006,.057),(.011,.055),(.018,.051),(.044,.045),(.065,.023),(.071,.008)],t,ÉMAIL,30)
  m.courbe([(xx-.014,.070,z),(xx-.012,.088,z),(xx+.012,.088,z),(xx+.014,.070,z)],.004,c,LAITON,8)
def towerblocks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.27,.022,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.115
  for j in range(4):box(m,(xx,.022+(j+.5)*.025,z),(.072-j*.009,.025,.077-j*.009),t if j%2 else c)
  m.boule((xx,.13,z),(.023,.016,.023),'b69b6b',BOIS,18,8)
def reedsatchel(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.130
  for j in range(9):m.poutre((xx+(j-4)*.009,.030,z-.067),(xx+(j-4)*.009,.036,z+.067),.004,t,BOIS)
  for s in(-1,1):
   m.courbe([(xx+.043*cos(a*tau/28),.035+.010*sin(a*tau/28),z+s*.037)for a in range(29)],.003,c,ÉTOFFE,8)
def moonpendants(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  m.courbe([(xx+.03*cos(a*pi/24),.040,z+.048*sin(a*pi/24))for a in range(25)],.008,t,BOIS,8)
  m.courbe([(xx+.022*cos(a*tau/24),.024,z-.039+.022*sin(a*tau/24))for a in range(25)],.0024,c,ÉTOFFE,6)
def ribbonspools(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  tour(m,(xx,.022,z),[(0,.033),(.008,.033),(.012,.019),(.048,.019),(.052,.033),(.060,.033)],c,BOIS,24)
  tour(m,(xx,.030,z),[(0,.025),(.045,.025)],t if i%2 else 'b69b6b',ÉTOFFE,24)
def archedinkrack(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for s in(-1,1):box(m,(x+s*.095,.065,z),(.027,.086,.036),t)
 m.courbe([(x+.097*cos(a*pi/24),.108+.028*sin(a*pi/24),z)for a in range(25)],.010,c,BOIS,8)
 for s in(-1,1):
  xx=x+s*.033;tour(m,(xx,.022,z),[(0,.025),(.007,.032),(.040,.027),(.046,.018),(.046,.012),(.007,.011)],'655f55',GRÈS,24,boucher=False)
F={f.__name__:f for f in (cordjournal,fishcarving,ladlestand,mosaictray,cloches,towerblocks,reedsatchel,moonpendants,ribbonspools,archedinkrack)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('ladlestand','cloches','mosaictray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV50'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
