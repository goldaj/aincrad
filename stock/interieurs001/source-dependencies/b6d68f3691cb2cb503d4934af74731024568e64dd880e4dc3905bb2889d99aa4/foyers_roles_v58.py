"""V58 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Appartement — Marque-pages sculptés du soir pour les jours pluvieux', 'Jeune lectrice', 'Relit les livres et conserve repères', 'bookmarksets', 'folio', 0),
('Maison — Lapins de bois pour les petits pour les jours pluvieux', 'Parents et enfant', 'Joue avec les animaux miniatures', 'woodenrabbits', 'toycart', 2),
('Logis — Rouleaux de pâte de la cuisine pour les jours pluvieux', 'Famille avec grand-parent', 'Prépare les portions à cuire', 'doughrollers', 'mealboard', 2),
('Foyer — Petites fioles sur supports pour les jours pluvieux', 'Couple de retraités', 'Range accessoires de toilette', 'tincturestands', 'perfumer', 1),
('Maison — Carrés de tissu sur plateau pour les jours pluvieux', 'Deux sœurs', 'Trie chutes d’étoffe et linge', 'clothpatchtrays', 'ribbonrack', 1),
('Refuge — Crochets décoratifs de sac pour les jours pluvieux', 'Trois voyageurs', 'Prépare petites attaches de voyage', 'travelhooks', 'travelpack', 3),
('Foyer — Petites niches de mémoire pour les jours pluvieux', 'Parents et deux enfants', 'Dispose figurines souvenirs sans canon', 'miniatureshrines', 'keepsakerack', 2),
('Maison — Dessous de tasse en bois tourné pour les jours pluvieux', 'Famille avec invité', 'Prépare service de boisson commun', 'coasters', 'teatray', 2),
('Appartement — Galets de jeu en cases pour les jours pluvieux', 'Jeune habitante', 'Joue avec les galets du matin', 'pebblegames', 'gamecase', 0),
('Refuge — Breloques de chemin sculptées pour les jours pluvieux', 'Deux guides et ami', 'Range souvenirs de route', 'routecharms', 'foldedmap', 3),
('Logis — Marque-pages sculptés du soir dans la maison accueillante', 'Famille avec grand-parent', 'Relit les livres et conserve repères', 'bookmarksets', 'pictureframe', 2),
('Foyer — Lapins de bois pour les petits dans la maison accueillante', 'Couple de retraités', 'Joue avec les animaux miniatures', 'woodenrabbits', 'clothdoll', 1),
('Maison — Rouleaux de pâte de la cuisine dans la maison accueillante', 'Deux sœurs', 'Prépare les portions à cuire', 'doughrollers', 'dishrack', 1),
('Refuge — Petites fioles sur supports dans la maison accueillante', 'Trois voyageurs', 'Range accessoires de toilette', 'tincturestands', 'handlepots', 3),
('Foyer — Carrés de tissu sur plateau dans la maison accueillante', 'Parents et deux enfants', 'Trie chutes d’étoffe et linge', 'clothpatchtrays', 'needlewheel', 2),
('Maison — Crochets décoratifs de sac dans la maison accueillante', 'Famille avec invité', 'Prépare petites attaches de voyage', 'travelhooks', 'bootrack', 2),
('Appartement — Petites niches de mémoire dans la maison accueillante', 'Jeune habitante', 'Dispose figurines souvenirs sans canon', 'miniatureshrines', 'pictureframe', 0),
('Refuge — Dessous de tasse en bois tourné dans la maison accueillante', 'Deux guides et ami', 'Prépare service de boisson commun', 'coasters', 'fruitboard', 3),
('Appartement — Galets de jeu en cases dans la maison accueillante', 'Jeune lectrice', 'Joue avec les galets du matin', 'pebblegames', 'toycart', 0),
('Maison — Breloques de chemin sculptées dans la maison accueillante', 'Parents et enfant', 'Range souvenirs de route', 'routecharms', 'stringframe', 2),
('Maison — Marque-pages sculptés du soir des souvenirs partagés', 'Deux sœurs', 'Relit les livres et conserve repères', 'bookmarksets', 'chalktray', 1),
('Refuge — Lapins de bois pour les petits des souvenirs partagés', 'Trois voyageurs', 'Joue avec les animaux miniatures', 'woodenrabbits', 'keepsakerack', 3),
('Foyer — Rouleaux de pâte de la cuisine des souvenirs partagés', 'Parents et deux enfants', 'Prépare les portions à cuire', 'doughrollers', 'lunchbasket', 2),
('Maison — Petites fioles sur supports des souvenirs partagés', 'Famille avec invité', 'Range accessoires de toilette', 'tincturestands', 'flowerpress', 2),
('Appartement — Carrés de tissu sur plateau des souvenirs partagés', 'Jeune habitante', 'Trie chutes d’étoffe et linge', 'clothpatchtrays', 'ribbonbook', 0),
('Refuge — Crochets décoratifs de sac des souvenirs partagés', 'Deux guides et ami', 'Prépare petites attaches de voyage', 'travelhooks', 'canteenrack', 3),
('Appartement — Petites niches de mémoire des souvenirs partagés', 'Jeune lectrice', 'Dispose figurines souvenirs sans canon', 'miniatureshrines', 'buttoncase', 0),
('Maison — Dessous de tasse en bois tourné des souvenirs partagés', 'Parents et enfant', 'Prépare service de boisson commun', 'coasters', 'dishrack', 2),
('Logis — Galets de jeu en cases des souvenirs partagés', 'Famille avec grand-parent', 'Joue avec les galets du matin', 'pebblegames', 'routeposts', 2),
('Foyer — Breloques de chemin sculptées des souvenirs partagés', 'Couple de retraités', 'Range souvenirs de route', 'routecharms', 'travelpack', 1),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 # Strict metric furniture guard: choose an admissible structure before any build.
 if table=="pied_central" and min(w,d)/max(w,d)<.50: table="treteaux"
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))




















def bookmarksets(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(5):
  xx=x+(i-2)*.052;box(m,(xx,.027,z),(.029,.009,.134),t if i%2 else c)
  for s in(-1,1):m.poutre((xx,.033,z-.025),(xx+s*.009,.033,z+.018),.0014,c,BOIS)
  m.courbe([(xx+.009*cos(a*tau/20),.034,z-.067+.009*sin(a*tau/20))for a in range(21)],.0018,'b79b64',LAITON,6)
def woodenrabbits(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.054,z),(.038,.032,.026),t,BOIS,24,12)
  m.boule((xx+.024,.092,z),(.023,.024,.021),t,BOIS,20,10)
  for s in(-1,1):m.boule((xx+.018,.136,z+s*.012),(.007,.032,.008),c,BOIS,18,8)
  m.boule((xx-.039,.062,z),(.014,.014,.014),c,BOIS,16,8)
def doughrollers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.poutre((xx,.044,z-.044),(xx,.044,z+.044),.021,t,BOIS)
  for s in(-1,1):m.poutre((xx,.044,z+s*.043),(xx,.044,z+s*.073),.008,c,BOIS)
  for j in range(3):m.courbe([(xx+.022*cos(a*tau/24),.044+.022*sin(a*tau/24),z+(j-1)*.025)for a in range(25)],.0014,c,BOIS,6)
def tincturestands(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.084
  tour(m,(xx,.022,z),[(0,.025),(.006,.034),(.010,.028)],c,BOIS,24)
  tour(m,(xx,.032,z),[(0,.023),(.008,.028),(.057,.025),(.066,.012),(.078,.012),(.079,.007)],t,ÉMAIL,24,boucher=False)
  tour(m,(xx,.077,z),[(0,.009),(.010,.010),(.015,.006)],'b79b64',BOIS,20)
def clothpatchtrays(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(4):box(m,(xx+(j%2-.5)*.042,.027+j*.003,z+(j//2-.5)*.051),(.050,.007,.062),t if j%2 else c)
  for j in range(6):m.poutre((xx-.047+j*.018,.047,z-.036),(xx-.047+j*.018,.047,z-.027),.0014,c,ÉTOFFE)
def travelhooks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.084
  m.courbe([(xx-.028,.026,z-.03),(xx-.028,.026,z+.028),(xx,.026,z+.054),(xx+.027,.026,z+.028),(xx+.019,.026,z+.008)],.0035,'8c8370',FER,8)
  m.courbe([(xx+.017*cos(a*tau/24),.025,z-.042+.017*sin(a*tau/24))for a in range(25)],.0025,c,ÉTOFFE,7)
def miniatureshrines(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  box(m,(xx,.071,z-.032),(.104,.098,.012),t)
  for s in(-1,1):box(m,(xx+s*.045,.067,z),(.014,.09,.071),c)
  m.courbe([(xx+.046*cos(a*pi/24),.114+.023*sin(a*pi/24),z+.033)for a in range(25)],.009,t,BOIS,8)
  m.boule((xx,.047,z+.017),(.016,.020,.013),'b79b64',BOIS,20,10)
def coasters(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136
  tour(m,(xx,0,z),[(0,.044),(.007,.057),(.011,.056),(.014,.048)],t,BOIS,30)
  for j in range(8):
   a=tau*j/8;m.poutre((xx+.020*cos(a),.014,z+.020*sin(a)),(xx+.049*cos(a),.014,z+.049*sin(a)),.0015,c,BOIS)
def pebblegames(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.082;zz=z+(i//3-.5)*.075
  m.courbe([(xx+.030*cos(a*tau/24),.026,zz+.030*sin(a*tau/24))for a in range(25)],.002,t,BOIS,7)
  m.boule((xx,.034,zz),(.019,.011,.018),t if i%2 else 'b1a897',GRÈS,18,8)
def routecharms(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  box(m,(xx,.028,z),(.045,.012,.075),t)
  for s in(-1,1):m.poutre((xx,.036,z-.020),(xx+s*.018,.036,z+.018),.0025,c,BOIS)
  m.courbe([(xx+.016*cos(a*tau/24),.029,z-.05+.016*sin(a*tau/24))for a in range(25)],.0024,'b79b64',LAITON,7)
F={f.__name__:f for f in (bookmarksets,woodenrabbits,doughrollers,tincturestands,clothpatchtrays,travelhooks,miniatureshrines,coasters,pebblegames,routecharms)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('doughrollers','coasters','tincturestands') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV58'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
