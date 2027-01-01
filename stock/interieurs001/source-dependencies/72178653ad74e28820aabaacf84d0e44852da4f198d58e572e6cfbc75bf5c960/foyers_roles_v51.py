"""V51 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Refuge — Service des planchettes de pain au crépuscule', 'Deux frères et un ami', 'Découpe les portions du repas', 'pairbreadboards', 'mealboard', 3),
('Maison — Coffrets à ferrure des clés au crépuscule', 'Parents et enfant', 'Range clés et souvenirs domestiques', 'lockboxset', 'buttoncase', 2),
('Foyer — Petites outres à liens croisés au crépuscule', 'Couple de retraités', 'Prépare eau et sacs de marche', 'watercarriers', 'travelpack', 1),
('Appartement — Clochettes de table au ruban au crépuscule', 'Jeune habitante', 'Appelle les proches pour le repas', 'clapperbells', 'teatray', 0),
('Logis — Étiquettes peintes des caisses au crépuscule', 'Famille et invité', 'Identifie les affaires à ranger', 'labelcards', 'chalktray', 2),
('Foyer — Fermoirs des châles colorés au crépuscule', 'Deux apprenties', 'Range les attaches des étoffes', 'shawlclasps', 'ribbonrack', 1),
('Refuge — Petites portes sculptées du logis au crépuscule', 'Trois voyageurs', 'Compose des modèles de maison', 'minidoors', 'toycart', 3),
('Maison — Peignes à trame des tissus au crépuscule', 'Couple et enfant', 'Trie objets et textiles domestiques', 'weavecombs', 'stringframe', 2),
('Appartement — Mortiers des herbes du soir au crépuscule', 'Jeune herboriste', 'Écrase les herbes du repas', 'mortarsets', 'flowerpress', 0),
('Maison — Boucles de perles des souvenirs au crépuscule', 'Famille de trois', 'Conserve et trie ornements de famille', 'beadloops', 'perfumer', 2),
('Foyer — Service des planchettes de pain du retour', 'Couple de retraités', 'Découpe les portions du repas', 'pairbreadboards', 'lunchbasket', 1),
('Appartement — Coffrets à ferrure des clés du retour', 'Jeune habitante', 'Range clés et souvenirs domestiques', 'lockboxset', 'keepsakerack', 0),
('Logis — Petites outres à liens croisés du retour', 'Famille et invité', 'Prépare eau et sacs de marche', 'watercarriers', 'canteenrack', 2),
('Foyer — Clochettes de table au ruban du retour', 'Deux apprenties', 'Appelle les proches pour le repas', 'clapperbells', 'ribbonbook', 1),
('Refuge — Étiquettes peintes des caisses du retour', 'Trois voyageurs', 'Identifie les affaires à ranger', 'labelcards', 'pictureframe', 3),
('Maison — Fermoirs des châles colorés du retour', 'Couple et enfant', 'Range les attaches des étoffes', 'shawlclasps', 'needlewheel', 2),
('Appartement — Petites portes sculptées du logis du retour', 'Jeune herboriste', 'Compose des modèles de maison', 'minidoors', 'routeposts', 0),
('Maison — Peignes à trame des tissus du retour', 'Famille de trois', 'Trie objets et textiles domestiques', 'weavecombs', 'ribbonrack', 2),
('Refuge — Mortiers des herbes du soir du retour', 'Deux frères et un ami', 'Écrase les herbes du repas', 'mortarsets', 'fruitnet', 3),
('Maison — Boucles de perles des souvenirs du retour', 'Parents et enfant', 'Conserve et trie ornements de famille', 'beadloops', 'buttoncase', 2),
('Logis — Service des planchettes de pain des visites', 'Famille et invité', 'Découpe les portions du repas', 'pairbreadboards', 'dishrack', 2),
('Foyer — Coffrets à ferrure des clés des visites', 'Deux apprenties', 'Range clés et souvenirs domestiques', 'lockboxset', 'folio', 1),
('Refuge — Petites outres à liens croisés des visites', 'Trois voyageurs', 'Prépare eau et sacs de marche', 'watercarriers', 'bootrack', 3),
('Maison — Clochettes de table au ruban des visites', 'Couple et enfant', 'Appelle les proches pour le repas', 'clapperbells', 'fruitboard', 2),
('Appartement — Étiquettes peintes des caisses des visites', 'Jeune herboriste', 'Identifie les affaires à ranger', 'labelcards', 'foldedmap', 0),
('Maison — Fermoirs des châles colorés des visites', 'Famille de trois', 'Range les attaches des étoffes', 'shawlclasps', 'clothdoll', 2),
('Refuge — Petites portes sculptées du logis des visites', 'Deux frères et un ami', 'Compose des modèles de maison', 'minidoors', 'gamecase', 3),
('Maison — Peignes à trame des tissus des visites', 'Parents et enfant', 'Trie objets et textiles domestiques', 'weavecombs', 'leafpress', 2),
('Foyer — Mortiers des herbes du soir des visites', 'Couple de retraités', 'Écrase les herbes du repas', 'mortarsets', 'handlepots', 1),
('Appartement — Boucles de perles des souvenirs des visites', 'Jeune habitante', 'Conserve et trie ornements de famille', 'beadloops', 'keepsakerack', 0),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))













def pairbreadboards(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.014,z),(.105,.028,.14),t)
  m.poutre((xx,.014,z-.064),(xx,.014,z-.095),.011,c,BOIS)
  for s in(-1,1):m.poutre((xx+s*.041,.03,z-.054),(xx+s*.041,.03,z+.054),.0014,c,BOIS)
  m.boule((xx,.043,z+.012),(.039,.015,.040),'bd905d',GRÈS,22,10)
def lockboxset(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.137;box(m,(xx,.047,z),(.105,.050,.086),t);box(m,(xx,.078,z),(.111,.012,.092),c)
  for s in(-1,1):box(m,(xx+s*.043,.051,z+.044),(.009,.051,.003),'b99a65')
  m.courbe([(xx-.012,.067,z+.049),(xx-.012,.057,z+.054),(xx+.012,.057,z+.054),(xx+.012,.067,z+.049)],.003,'b99a65',LAITON,8)
def watercarriers(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.139;m.boule((xx,.036,z),(.052,.036,.034),t,ÉTOFFE,28,12)
  tour(m,(xx,.063,z),[(0,.018),(.021,.016),(.025,.013)],c,BOIS,24)
  for s in(-1,1):m.courbe([(xx+s*.041,.011,z-.020),(xx,.037,z-.033),(xx-s*.043,.055,z-.014)],.003,c,ÉTOFFE,8)
def clapperbells(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.135
  tour(m,(xx,0,z),[(0,.047),(.005,.047),(.018,.035),(.046,.025),(.059,.017),(.063,.008)],'b79b64',LAITON,32)
  m.courbe([(xx-.010,.060,z),(xx-.012,.079,z),(xx+.012,.079,z),(xx+.010,.060,z)],.0035,c,ÉTOFFE,8)
def labelcards(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for j in range(3):
  for i in range(2):
   xx=x+(i-.5)*.125;zz=z+(j-1)*.050;box(m,(xx,.028,zz),(.096,.012,.039),t if j%2 else 'decdb1')
   m.poutre((xx-.029,.035,zz),(xx+.023,.035,zz),.002,c,BOIS)
   m.courbe([(xx+.043+.013*cos(a*tau/20),.034,zz+.013*sin(a*tau/20))for a in range(21)],.0018,c,ÉTOFFE,6)
def shawlclasps(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  m.courbe([(xx+.028*cos(a*tau/28),.026,z+.044*sin(a*tau/28))for a in range(29)],.0045,'b79b64',LAITON,8)
  m.poutre((xx-.026,.030,z+.015),(xx+.032,.031,z-.016),.002,c,BOIS)
  m.boule((xx,.033,z),(.009,.008,.009),t,ÉMAIL,16,8)
def minidoors(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  box(m,(xx,.066,z),(.075,.088,.025),t)
  for s in(-1,1):box(m,(xx+s*.046,.068,z),(.015,.092,.032),c)
  m.courbe([(xx+.045*cos(a*pi/24),.114+.029*sin(a*pi/24),z)for a in range(25)],.009,c,BOIS,8)
  m.boule((xx+.025,.066,z+.016),(.007,.007,.004),'b79b64',LAITON,16,8)
def weavecombs(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;box(m,(xx,.033,z-.028),(.108,.022,.024),t)
  for j in range(11):m.poutre((xx+(j-5)*.0085,.031,z-.022),(xx+(j-5)*.0085,.031,z+.046),.0028,c,BOIS)
def mortarsets(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.137;tour(m,(xx,0,z),[(0,.035),(.008,.045),(.032,.050),(.043,.047),(.044,.036),(.012,.026)],'a6a18b',GRÈS,28,boucher=False)
  m.poutre((xx-.020,.019,z-.017),(xx+.028,.075,z+.024),.009,t,BOIS)
  m.boule((xx+.028,.075,z+.024),(.012,.014,.012),t,BOIS,16,8)
def beadloops(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.137
  for j in range(17):
   a=tau*j/17;m.boule((xx+.044*cos(a),.029,z+.059*sin(a)),(.0055,.007,.0065),t if j%3 else c,ÉMAIL,12,8)
F={f.__name__:f for f in (pairbreadboards,lockboxset,watercarriers,clapperbells,labelcards,shawlclasps,minidoors,weavecombs,mortarsets,beadloops)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('pairbreadboards','mortarsets','clapperbells') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV51'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
