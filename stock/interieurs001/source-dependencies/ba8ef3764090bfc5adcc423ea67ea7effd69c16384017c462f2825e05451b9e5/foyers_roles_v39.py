"""V39 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b5c4c', 'd0c0ab', '49392d', 'c1ad8e', 'a38f77', 'eee5d9'), ('536c65', 'bfcabc', '374a44', 'b4a58c', '879d90', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646578', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746951', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f4a', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis des repas aux gousses de pois', 'Famille de trois', 'Trie gousses stylisées et prépare repas', 'peapods', 'mealboard', 2),
('Foyer du support aux petites bobines horizontales', 'Couple de voisins', 'Range bobines, tissus et accessoires', 'horizspools', 'ribbonrack', 1),
('Appartement du plateau à pinceaux de fibres', 'Jeune artisane', 'Organise outils de dessin et carnet', 'fiberbrushes', 'chalktray', 0),
('Refuge des repères aux pierres percées', 'Quatre compagnons', 'Compose repères fictifs de passage', 'holedstones', 'routeposts', 3),
('Maison de la petite grenouille en bois peint', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'frogfigure', 'toycart', 2),
('Foyer du panier aux noix sculptées', 'Couple de jardiniers', 'Pose noix décoratives et portions du repas', 'walnutbasket', 'fruitboard', 1),
('Refuge des étuis à cartes dans tissus', 'Trois marcheurs', 'Rassemble objets de route et notes', 'mapwrappers', 'travelpack', 3),
('Appartement des coupelles aux savons ovales', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'ovalssoap', 'needlewheel', 0),
('Maison du plat aux bols sur anneau', 'Famille et deux amis', 'Prépare vaisselle et repas ensemble', 'ringholderbowls', 'handlepots', 2),
('Foyer des jetons en forme d’étoile arrondie', 'Couple et enfant', 'Trie pièces de jeu en bois', 'starpawns', 'gamecase', 2),
('Maison des gousses dans les coupelles d’été', 'Couple de retraités', 'Réunit gousses et souvenirs', 'peapods', 'keepsakerack', 1),
('Appartement des bobines sur deux axes', 'Apprentie couturière', 'Range tissus et carnet', 'horizspools', 'ribbonbook', 0),
('Maison des pinceaux sur berceau de fibres', 'Famille et invité', 'Range accessoires de dessin et carnet', 'fiberbrushes', 'folio', 2),
('Refuge des pierres percées de la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'holedstones', 'foldedmap', 3),
('Foyer de la grenouille et chariot miniature', 'Parents et deux enfants', 'Décore figurine et jouet', 'frogfigure', 'toycart', 2),
('Appartement des noix sur corbeille basse', 'Jeune habitant', 'Dispose noix stylisées en panier', 'walnutbasket', 'dishrack', 0),
('Maison des étuis à cartes recouverts', 'Parents et grand-parent', 'Range cartes et notes privées', 'mapwrappers', 'folio', 2),
('Foyer des savons ovales et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'ovalssoap', 'perfumer', 1),
('Maison des bols sur anneau des convives', 'Famille et deux visiteurs', 'Dispose bols et coupelles', 'ringholderbowls', 'teatray', 2),
('Appartement des jetons étoiles et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'starpawns', 'leafpress', 0),
('Foyer des gousses du repas du midi', 'Famille de trois', 'Pose gousses et portions', 'peapods', 'lunchbasket', 2),
('Maison des bobines horizontales des veillées', 'Deux proches et ami', 'Dispose tissus repliés', 'horizspools', 'stringframe', 1),
('Refuge des pinceaux du carnet illustré', 'Trois compagnons', 'Trie accessoires et notes de route', 'fiberbrushes', 'bootrack', 3),
('Maison des petites pierres percées de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'holedstones', 'pictureframe', 1),
('Appartement de la grenouille miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'frogfigure', 'clothdoll', 0),
('Maison des noix du repas partagé', 'Famille et un invité', 'Dispose cônes de bois et panier', 'walnutbasket', 'fruitnet', 2),
('Refuge des étuis enveloppés du matin', 'Quatre compagnons', 'Rassemble étuis, sacs et rouleaux', 'mapwrappers', 'canteenrack', 3),
('Maison des coupelles à savons ovales anciennes', 'Parents et grand-parent', 'Conserve coupelles et souvenirs', 'ovalssoap', 'buttoncase', 2),
('Foyer des bols et anneaux du seuil', 'Couple et visiteur', 'Dispose coupelles et plante', 'ringholderbowls', 'flowerpress', 1),
('Maison des jetons étoiles de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'starpawns', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+9)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))










def peapods(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  zz=z+(i-1)*.049;xx=x+(i%2-.5)*.045
  m.boule((xx,.034,zz),(.075,.018,.021),'758556',BOIS,24,10)
  for j in range(4):m.boule((xx+(j-1.5)*.028,.048,zz),(.014,.010,.013),'a4ac75',BOIS,16,8)
  m.poutre((xx-.074,.035,zz),(xx-.087,.042,zz+.005),.003,c,BOIS)
def horizspools(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.32,.022,.18),c)
 for i in range(2):
  zz=z+(i-.5)*.078
  for s in (-1,1):box(m,(x+s*.131,.046,zz),(.020,.068,.035),t)
  m.poutre((x-.137,.068,zz),(x+.137,.068,zz),.007,c,BOIS)
  for j in range(3):
   xx=x+(j-1)*.081
   for side in (-1,1):m.poutre((xx+side*.029,.068,zz),(xx+side*.034,.068,zz),.027,c,BOIS)
   for a in range(20):
    k0=a*tau/20;k1=(a+1)*tau/20;rad=.022
    m.face([(xx-.028,.068+rad*cos(k0),zz+rad*sin(k0)),(xx+.028,.068+rad*cos(k0),zz+rad*sin(k0)),(xx+.028,.068+rad*cos(k1),zz+rad*sin(k1)),(xx-.028,.068+rad*cos(k1),zz+rad*sin(k1))],t if (j+i)%2 else c,ÉTOFFE)
def fiberbrushes(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.18),c);box(m,(x,.039,z+.036),(.25,.030,.028),t)
 for j in range(4):
  xx=x+(j-1.5)*.056;m.poutre((xx,.035,z-.072),(xx,.054,z+.043),.005,c,BOIS)
  for a in range(5):m.poutre((xx,.055,z+.046),(xx+(a-2)*.003,.059,z+.075),.0025,t,ÉTOFFE)
def holedstones(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.091;rad=.040
  for j in range(24):
   a=j*tau/24;b=(j+1)*tau/24;inn=.016;yy=.024+rad
   m.face([(xx+inn*cos(a),yy+inn*sin(a),z-.013),(xx+rad*cos(a),yy+rad*sin(a),z-.013),(xx+rad*cos(b),yy+rad*sin(b),z-.013),(xx+inn*cos(b),yy+inn*sin(b),z-.013)],t if i%2 else c,GRÈS)
   m.face([(xx+inn*cos(b),yy+inn*sin(b),z+.013),(xx+rad*cos(b),yy+rad*sin(b),z+.013),(xx+rad*cos(a),yy+rad*sin(a),z+.013),(xx+inn*cos(a),yy+inn*sin(a),z+.013)],c,GRÈS)
   for rr in (inn,rad):m.face([(xx+rr*cos(a),yy+rr*sin(a),z-.013),(xx+rr*cos(b),yy+rr*sin(b),z-.013),(xx+rr*cos(b),yy+rr*sin(b),z+.013),(xx+rr*cos(a),yy+rr*sin(a),z+.013)],c,GRÈS)
def frogfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.24,.022,.15),c)
 m.boule((x,.054,z),(.061,.030,.041),t,BOIS,24,10);m.boule((x+.036,.074,z),(.037,.028,.034),c,BOIS,24,10)
 for side in (-1,1):
  m.boule((x+.052,.095,z+side*.022),(.014,.015,.013),t,BOIS,18,8);m.boule((x+.058,.104,z+side*.022),(.005,.005,.005),c,BOIS,14,7)
  m.boule((x-.028,.038,z+side*.037),(.029,.016,.026),c,BOIS,18,8)
  m.poutre((x+.019,.047,z+side*.026),(x+.052,.030,z+side*.043),.008,t,BOIS)
def walnutbasket(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.073),(.015,.092),(.070,.12),(.076,.113),(.028,.075)],c,BOIS,24,boucher=False)
 for i in range(6):
  a=tau*i/6;xx=x+.055*cos(a);zz=z+.051*sin(a)
  m.boule((xx,.044,zz),(.025,.021,.022),'a18a62',BOIS,20,10)
  m.courbe([(xx+.024*cos(j*tau/24),.044+.022*sin(j*tau/24),zz)for j in range(25)],.0018,c,BOIS,6)
def mapwrappers(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13
  m.boule((xx,.056,z),(.044,.030,.073),t if i else c,ÉTOFFE,24,10)
  for s in (-1,1):
   m.courbe([(xx+.043*cos(a*tau/24),.056+.030*sin(a*tau/24),z+s*.047)for a in range(25)],.004,c,ÉTOFFE,8)
  m.courbe([(xx+.030*(1-j/30)*cos(j*tau/13),.056+.024*(1-j/30)*sin(j*tau/13),z+.072)for j in range(28)],.0024,c,BOIS,6)
def ovalssoap(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.13
  tour(m,(xx,0,z),[(0,.044),(.009,.058),(.028,.064),(.033,.06),(.011,.041)],c,ÉMAIL,26,boucher=False)
  m.boule((xx,.034,z),(.037,.020,.027),t if i%2 else 'bcb19b',GRÈS,24,10)
  for j in range(3):m.courbe([(xx+.027*cos(a*pi/12),.042+.012*sin(a*pi/12),z+(j-1)*.013)for a in range(13)],.0018,c,GRÈS,6)
def ringholderbowls(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133
  tour(m,(xx,.024,z),[(0,.047),(.008,.053),(.017,.048),(.004,.042)],t,BOIS,24,boucher=False)
  tour(m,(xx,.041,z),[(0,.039),(.007,.041),(.044,.056),(.050,.050),(.016,.039)],c if i else t,ÉMAIL,26,boucher=False)
def starpawns(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.073;pts=[(xx+(.028 if j%2==0 else .015)*cos(j*tau/10),zz+(.028 if j%2==0 else .015)*sin(j*tau/10))for j in range(10)]
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%10];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.024,v),(a,.024,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.024,zz),(a,.024,b),(u,.024,v)],c,BOIS)
F={f.__name__:f for f in (peapods,horizspools,fiberbrushes,holedstones,frogfigure,walnutbasket,mapwrappers,ovalssoap,ringholderbowls,starpawns)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('peapods','walnutbasket','ringholderbowls') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV39'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
