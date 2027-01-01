"""V49 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76533f', 'd9c6af', '4a3428', 'b7a58d', 'b58c64', 'f3e7d4'), ('436863', 'c8d6ca', '27403a', 'a5bba9', '739d8d', 'e9f1e8'), ('815446', 'dbc1b4', '4d322b', 'c1a792', 'c57b61', 'f4e8d9'), ('565c76', 'c8cede', '373a4d', 'afb2c3', '8f9cc4', 'eef1f7'), ('706b45', 'd5d4b0', '49482c', 'b9bb96', 'a8aa64', 'edf1d9'), ('446572', 'c9d8dd', '2a424d', 'a9bac2', '7daaBc', 'eaf3f4'), ('795d3c', 'dfc9a5', '533e26', 'c9b17c', 'ca9d60', 'f5e9d3'), ('5b7453', 'ced9c6', '384c34', 'b4c3a6', '8fae7c', 'eaf2e5'), ('7a596d', 'dbcad8', '4e3647', 'bfaabe', 'c18ca8', 'f4e9ef'), ('556e61', 'cad5c9', '37493c', 'b1c2aa', '8eab8c', 'eaf1ea'))
DATA=(
('Logis des sets de table en corde fine', 'Famille de trois', 'Pose repas commun avant le départ des enfants', 'braidplacemats', 'mealboard', 2),
('Refuge des supports de lampes de veille', 'Deux compagnons de guilde', 'Nettoie et trie petits supports de lampe', 'lanterncradles', 'travelpack', 3),
('Appartement du carnet sur petit chevalet', 'Apprentie lettriste', 'Copie notes de voyage et souvenirs', 'notebookstands', 'chalktray', 0),
('Maison du séchoir à petites tasses', 'Couple recevant souvent', 'Dispose vaisselle propre et portions', 'dryingcupframes', 'teatray', 1),
('Foyer du cheval sculpté au petit harnais', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'horsefigure', 'toycart', 2),
('Refuge des balises aux arcs de pierre', 'Guilde de jeunes voyageurs', 'Compose repères fictifs de passage', 'archedmarkers', 'routeposts', 3),
('Maison des étendards domestiques repliés', 'Frère et sœur', 'Entretient étoffes ornementales sans métier commercial', 'bannerrolls', 'ribbonrack', 1),
('Appartement des bougeoirs à pieds triples', 'Jeune habitant', 'Range veilleuses et carnet privé', 'tripodholders', 'folio', 0),
('Foyer des coupelles festonnées des voisins', 'Famille et deux amis', 'Prépare vaisselle et repas ensemble', 'scallopcups', 'handlepots', 2),
('Maison des jetons à deux points gravés', 'Couple et enfant', 'Trie pièces de jeu en bois', 'dotdominoes', 'gamecase', 2),
('Maison des cordons de table des aînés', 'Couple de retraités', 'Réunit repas et souvenirs des anciens', 'braidplacemats', 'keepsakerack', 1),
('Refuge des supports de lampe du veilleur', 'Trois marcheurs', 'Rassemble objets de route et notes', 'lanterncradles', 'canteenrack', 3),
('Foyer des notes et chevalets de dessin', 'Parents et grand-parent', 'Conserve dessins et notes privées', 'notebookstands', 'pictureframe', 2),
('Appartement du séchoir à tasses du soir', 'Jeune artisane', 'Entretient objets de cuisine', 'dryingcupframes', 'dishrack', 0),
('Maison du cheval miniaturisé des jouets', 'Parents et deux enfants', 'Décore figurine et jouet', 'horsefigure', 'toycart', 2),
('Refuge des arcs de repère de la carte', 'Quatre compagnons', 'Compose repères et notes', 'archedmarkers', 'foldedmap', 3),
('Foyer des rouleaux d’étendard des amis', 'Couple de voisins', 'Range tissus et carnet', 'bannerrolls', 'ribbonbook', 1),
('Maison de la lampe à pieds triples du seuil', 'Famille et invité', 'Dispose bougie et carnets', 'tripodholders', 'folio', 2),
('Appartement des coupelles festonnées de collation', 'Jeune habitante', 'Dispose portions et vaisselle', 'scallopcups', 'fruitboard', 0),
('Foyer des pions points et ardoise', 'Apprenti artiste', 'Trie jetons et carnet', 'dotdominoes', 'leafpress', 0),
('Maison des sets de corde de la fête', 'Famille de trois', 'Pose sets de table et portions', 'braidplacemats', 'lunchbasket', 2),
('Foyer des supports à lampe du retour', 'Deux proches et ami', 'Range lampes et accessoires de reprise', 'lanterncradles', 'stringframe', 1),
('Refuge des carnets sur chevalet de guide', 'Trois compagnons', 'Trie accessoires et notes de route', 'notebookstands', 'bootrack', 3),
('Maison des séchoirs à tasses en souvenir', 'Couple de retraités', 'Conserve objets de vaisselle', 'dryingcupframes', 'keepsakerack', 1),
('Appartement du cheval miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'horsefigure', 'clothdoll', 0),
('Maison des balises en arche des cousins', 'Famille et un invité', 'Dispose maquettes et portions', 'archedmarkers', 'fruitnet', 2),
('Refuge des étendards du départ avant l’aube', 'Quatre compagnons', 'Rassemble étoffes et sacs', 'bannerrolls', 'travelpack', 3),
('Maison des bougeoirs des anciens marcheurs', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'tripodholders', 'buttoncase', 2),
('Foyer des coupelles du jardin à festons', 'Couple et visiteur', 'Dispose coupelles et plante', 'scallopcups', 'flowerpress', 1),
('Maison des pions à points de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'dotdominoes', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def braidplacemats(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136
  for j in range(9):
   rr=.006+j*.0052;m.courbe([(xx+rr*cos(a*tau/32),.004+.0008*sin(a*tau/8),z+rr*1.1*sin(a*tau/32))for a in range(33)],.0024,t if j%2 else c,ÉTOFFE,6)
  for j in range(6):
   a=tau*j/6;m.poutre((xx+.014*cos(a),.007,z+.014*sin(a)),(xx+.050*cos(a),.007,z+.054*sin(a)),.0016,c,ÉTOFFE)
def lanterncradles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  tour(m,(xx,.022,z),[(0,.044),(.008,.051),(.014,.047),(.014,.034)],'b49b69',LAITON,28,boucher=False)
  for j in range(3):
   a=tau*j/3;u=xx+.043*cos(a);v=z+.043*sin(a)
   m.courbe([(u,.033,v),(xx+.051*cos(a),.064,z+.051*sin(a)),(xx+.034*cos(a),.097,z+.034*sin(a))],.0035,c,BOIS,8)
  m.courbe([(xx+.034*cos(a*tau/28),.097,z+.034*sin(a*tau/28))for a in range(29)],.0035,'b49b69',LAITON,8)
def notebookstands(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for s in(-1,1):
   m.poutre((xx+s*.044,.022,z+.048),(xx+s*.044,.092,z-.041),.005,c,BOIS)
   m.poutre((xx+s*.044,.092,z-.041),(xx+s*.044,.022,z-.060),.005,t,BOIS)
  m.face([(xx-.043,.038,z+.036),(xx+.043,.038,z+.036),(xx+.043,.083,z-.027),(xx-.043,.083,z-.027)],'d5c6a9',BOIS)
  for j in range(4):m.poutre((xx-.029,.047+j*.008,z+.023-j*.012),(xx+.028,.047+j*.008,z+.023-j*.012),.001,c,BOIS)
def dryingcupframes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(3):
   zz=z+(j-1)*.040
   m.poutre((xx-.047,.031,zz),(xx+.047,.031,zz),.004,c,BOIS)
  for s in(-1,1):m.poutre((xx+s*.049,.022,z-.063),(xx+s*.049,.022,z+.063),.005,t,BOIS)
  for s in(-1,1):
   u=xx+s*.026
   tour(m,(u,.035,z),[(0,.025),(.007,.028),(.033,.023),(.045,.018),(.047,.014)],t,ÉMAIL,24)
   m.courbe([(u+.025,.043,z),(u+.037,.054,z),(u+.025,.068,z)],.003,c,ÉMAIL,7)
def horsefigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.16),c)
 m.boule((x,.065,z),(.048,.024,.021),t,BOIS,26,12)
 for s in(-1,1):
  for j in(-1,1):m.poutre((x+j*.029,.055,z+s*.014),(x+j*.031,.022,z+s*.014),.006,c,BOIS)
 m.poutre((x+.036,.074,z),(x+.053,.107,z),.015,t,BOIS)
 m.boule((x+.063,.111,z),(.025,.014,.014),t,BOIS,22,10)
 for s in(-1,1):
  m.poutre((x+.047,.121,z+s*.009),(x+.050,.137,z+s*.009),.004,c,BOIS)
  m.boule((x+.073,.115,z+s*.010),(.004,.004,.004),c,BOIS,12,6)
 m.courbe([(x-.043,.068,z),(x-.058,.053,z),(x-.065,.031,z)],.004,c,BOIS,8)
def archedmarkers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for side in (-1,1):box(m,(xx+side*.038,.051,z),(.025,.058,.048),'a9a18f')
  m.courbe([(xx+.039*cos(a*pi/24),.080+.040*sin(a*pi/24),z)for a in range(25)],.012,t,GRÈS,8)
  for j in range(5):
   a=j*pi/4;m.poutre((xx+.038*cos(a),.080+.038*sin(a),z-.013),(xx+.038*cos(a),.080+.038*sin(a),z+.013),.0025,c,GRÈS)
def bannerrolls(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  m.boule((xx,.046,z),(.043,.024,.063),t,ÉTOFFE,26,12)
  m.poutre((xx,.046,z-.074),(xx,.046,z+.074),.005,c,BOIS)
  for s in(-1,1):m.courbe([(xx+.043*cos(a*tau/28),.046+.023*sin(a*tau/28),z+s*.037)for a in range(29)],.0028,c,ÉTOFFE,7)
def tripodholders(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for j in range(3):
   a=tau*j/3;m.courbe([(xx+.048*cos(a),.022,z+.048*sin(a)),(xx+.024*cos(a),.048,z+.024*sin(a)),(xx+.013*cos(a),.071,z+.013*sin(a))],.0045,'b79b64',LAITON,8)
  tour(m,(xx,.071,z),[(0,.033),(.007,.038),(.011,.033),(.011,.019)],c,LAITON,24,boucher=False)
  tour(m,(xx,.082,z),[(0,.013),(.033,.012),(.040,.010)],'d9c8a9',PLEIN,24)
  m.poutre((xx,.122,z),(xx+.002,.131,z),.0015,t,BOIS)
def scallopcups(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.140;r0=.047
  tour(m,(xx,0,z),[(0,.034),(.010,.045),(.032,.050),(.040,.046),(.010,.031)],t if i%2 else c,ÉMAIL,30,boucher=False)
  m.courbe([(xx+(r0+.004*cos(a*pi/5))*cos(a*tau/40),.041,z+(r0+.004*cos(a*pi/5))*sin(a*tau/40))for a in range(41)],.0028,c,ÉMAIL,8)
def dotdominoes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.081;zz=z+(i//3-.5)*.072
  box(m,(xx,.030,zz),(.047,.016,.063),t if i%2 else c)
  m.poutre((xx-.022,.039,zz),(xx+.022,.039,zz),.0015,c,BOIS)
  for j in range(1+i%3):
   m.boule((xx-.012+j*.012,.040,zz-.015),(.003,.002,.003),c,BOIS,12,6)
  m.boule((xx,.040,zz+.015),(.003,.002,.003),c,BOIS,12,6)
F={f.__name__:f for f in (braidplacemats,lanterncradles,notebookstands,dryingcupframes,horsefigure,archedmarkers,bannerrolls,tripodholders,scallopcups,dotdominoes)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('braidplacemats','dryingcupframes','scallopcups') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV49'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
