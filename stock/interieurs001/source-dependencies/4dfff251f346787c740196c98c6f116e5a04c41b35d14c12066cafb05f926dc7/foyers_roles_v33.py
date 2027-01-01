"""V33 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b5d4d', 'd0c0ad', '49392d', 'c1ad8e', 'a28f77', 'eee5d9'), ('536c64', 'bfcabc', '374a44', 'b4a58c', '879d8f', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646579', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746a50', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f49', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis du cadran solaire de table', 'Famille de trois', 'Observe les repères du jour et partage le repas', 'sundial', 'mealboard', 2),
('Foyer du support aux trois bobines de fil', 'Couple de voisins', 'Range bobines, tissus et accessoires', 'spoolstand', 'ribbonrack', 1),
('Appartement du plateau de formes d’étude', 'Jeune artisane', 'Organise formes géométriques et dessins', 'shapeplate', 'chalktray', 0),
('Refuge du cadre aux fleurs séchées de route', 'Quatre compagnons', 'Conserve plantes cueillies lors de trajets fictifs', 'dryflowerframe', 'routeposts', 3),
('Maison de la mésange sculptée sur branche', 'Parents et enfant', 'Conserve figurine et jouet', 'birdbranch', 'toycart', 2),
('Foyer du plat aux couronnes de pain', 'Couple de boulangers retraités', 'Pose petites couronnes de pain décoratives', 'breadrings', 'fruitboard', 1),
('Refuge des lanternes sur socle de bois', 'Trois marcheurs', 'Rassemble petits éclairages inertes et notes', 'lanternpedestal', 'travelpack', 3),
('Appartement du miroir rond à poignée', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'handmirror', 'needlewheel', 0),
('Maison des bols sur plateau à rebords', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'bowltray', 'handlepots', 2),
('Foyer du jeu de jetons gravés sur planche', 'Couple et enfant', 'Trie pièces de jeu en bois', 'inlaidgame', 'gamecase', 2),
('Maison du cadran des heures du repas', 'Couple de retraités', 'Réunit calendrier et souvenirs', 'sundial', 'keepsakerack', 1),
('Appartement des bobines de reprise', 'Apprentie couturière', 'Range bobines et carnet', 'spoolstand', 'ribbonbook', 0),
('Maison des formes d’étude des enfants', 'Famille et invité', 'Range accessoires de dessin et carnet', 'shapeplate', 'folio', 2),
('Refuge des plantes de l’herbier familial', 'Guilde de jeunes voyageurs', 'Compose souvenirs végétaux et notes', 'dryflowerframe', 'foldedmap', 3),
('Foyer de la mésange et du petit chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'birdbranch', 'toycart', 2),
('Appartement des couronnes de table', 'Jeune habitant', 'Dispose pains et vaisselle', 'breadrings', 'dishrack', 0),
('Maison des lanternes de famille du crépuscule', 'Parents et grand-parent', 'Range lanternes et notes privées', 'lanternpedestal', 'folio', 2),
('Foyer du miroir à main et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'handmirror', 'perfumer', 1),
('Maison des bols du plateau des convives', 'Famille et deux visiteurs', 'Dispose bols et tasses', 'bowltray', 'teatray', 2),
('Appartement des jetons gravés et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'inlaidgame', 'leafpress', 0),
('Foyer du cadran de la table des aînés', 'Famille de trois', 'Pose cadran décoratif et portions', 'sundial', 'lunchbasket', 2),
('Maison des bobines de fil des veillées', 'Deux proches et ami', 'Dispose tissus repliés', 'spoolstand', 'stringframe', 1),
('Refuge des formes de bois du carnet', 'Trois compagnons', 'Trie accessoires et notes de route', 'shapeplate', 'bootrack', 3),
('Maison des fleurs séchées du chemin ancien', 'Couple de retraités', 'Conserve herbier et coupelle', 'dryflowerframe', 'pictureframe', 1),
('Appartement de la mésange de poche', 'Jeune voyageuse', 'Conserve figurine et poupée', 'birdbranch', 'clothdoll', 0),
('Maison des couronnes du repas partagé', 'Famille et un invité', 'Dispose pains et panier', 'breadrings', 'fruitnet', 2),
('Refuge des lanternes de présentation du matin', 'Quatre compagnons', 'Rassemble éclairages inertes, sacs et rouleaux', 'lanternpedestal', 'canteenrack', 3),
('Maison du miroir aux bords sculptés', 'Parents et grand-parent', 'Conserve miroir et souvenirs', 'handmirror', 'buttoncase', 2),
('Foyer du plateau à bols et feuilles', 'Couple et visiteur', 'Dispose bols et plante', 'bowltray', 'flowerpress', 1),
('Maison des jetons en bois incrusté', 'Parents et jeune enfant', 'Range jetons et jouets', 'inlaidgame', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+8)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))




def sundial(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.077),(.012,.091),(.025,.10),(.031,.094)],c,GRÈS,26)
 for i in range(12):
  a=tau*i/12;m.poutre((x+.073*cos(a),.032,z+.073*sin(a)),(x+.086*cos(a),.032,z+.086*sin(a)),.0025,t,LAITON)
 m.face([(x-.005,.031,z-.052),(x-.005,.031,z+.054),(x-.005,.104,z+.054)],t,BOIS);m.face([(x+.005,.031,z+.054),(x+.005,.031,z-.052),(x+.005,.104,z+.054)],t,BOIS);m.face([(x-.005,.031,z-.052),(x-.005,.104,z+.054),(x+.005,.104,z+.054),(x+.005,.031,z-.052)],c,BOIS);box(m,(x,.068,z+.054),(.010,.074,.006),c)
def spoolstand(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.09;h=.051+i*.012
  tour(m,(xx,.024,z),[(0,.034),(.008,.037),(.015,.028),(h,.028),(h+.006,.037),(h+.013,.031)],c,BOIS,24)
  for j in range(4):m.courbe([(xx+.03*cos(a*tau/24),.040+j*.009,z+.03*sin(a*tau/24))for a in range(25)],.0035,t,ÉTOFFE,7)
def shapeplate(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 box(m,(x-.09,.055,z),(.048,.062,.06),t)
 tour(m,(x,.024,z),[(0,.035),(.064,.035),(.07,.025)],c,GRÈS,18)
 # solid triangular prism
 p1=(x+.06,.024,z-.027);p2=(x+.124,.024,z-.027);p3=(x+.092,.092,z-.027);q1=(p1[0],p1[1],z+.027);q2=(p2[0],p2[1],z+.027);q3=(p3[0],p3[1],z+.027)
 for face in ((p1,p2,p3),(q3,q2,q1),(p1,q1,q2,p2),(p2,q2,q3,p3),(p3,q3,q1,p1)):m.face(list(face),t,BOIS)
def dryflowerframe(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for side in (-1,1):box(m,(x+side*.145,.03,z),(.019,.032,.19),t);box(m,(x,.03,z+side*.088),(.29,.032,.019),t)
 for j in range(3):
  xx=x+(j-1)*.079;m.poutre((xx,.027,z-.064),(xx+.017,.035,z+.045),.0025,'758052',BOIS)
  for i in range(5):
   a=tau*i/5;m.boule((xx+.017+.016*cos(a),.039,z+.045+.016*sin(a)),(.012,.004,.008),t,ÉTOFFE,14,6)
  m.boule((xx+.017,.042,z+.045),(.008,.004,.008),c,BOIS,14,6)
def birdbranch(m,x,z,c,t,seed):
 box(m,(x,.009,z),(.245,.018,.14),c);m.poutre((x-.093,.031,z),(x+.095,.042,z+.012),.018,t,BOIS)
 for side in (-1,1):m.poutre((x+.01,.037,z),(x+.025,.072,z+side*.018),.005,c,BOIS)
 m.boule((x+.002,.087,z),(.059,.035,.032),t,BOIS,24,10);m.boule((x+.048,.113,z),(.025,.026,.023),c,BOIS,18,8);m.poutre((x+.069,.114,z),(x+.085,.114,z),.006,t,BOIS)
 m.boule((x-.022,.084,z+.026),(.035,.019,.010),c,BOIS,18,8)
def breadrings(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.085),(.012,.12),(.031,.132),(.037,.12),(.016,.09)],c,ÉMAIL,26,boucher=False)
 for i in range(3):
  a=tau*i/3;xx=x+.052*cos(a);zz=z+.052*sin(a)
  m.courbe([(xx+.027*cos(j*tau/24),.034,zz+.027*sin(j*tau/24))for j in range(25)],.012,'a87c4f',BOIS,10)
  for j in range(5):
   k=tau*j/5;m.poutre((xx+.029*cos(k),.043,zz+.029*sin(k)),(xx+.021*cos(k+.18),.046,zz+.021*sin(k+.18)),.0016,'dfc39a',BOIS)
def lanternpedestal(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.29,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135;h=.10+i*.025
  tour(m,(xx,.024,z),[(0,.038),(.011,.042),(.019,.036)],c,FER,16)
  for j in range(4):
   a=j*tau/4;m.poutre((xx+.032*cos(a),.042,z+.032*sin(a)),(xx+.032*cos(a),h,z+.032*sin(a)),.0035,c,FER)
  m.boule((xx,h*.65,z),(.022,.032,.022),t,GRÈS,18,8)
  tour(m,(xx,h,z),[(0,.039),(.021,.035),(.035,.008)],c,FER,16)
  m.courbe([(xx+.015*cos(a*pi/12),h+.037+.014*sin(a*pi/12),z)for a in range(13)],.003,t,FER,7)
def handmirror(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.27,.024,.18),c);tour(m,(x-.037,.024,z),[(0,.062),(.011,.067),(.019,.065),(.024,.056),(.017,.051)],t,BOIS,30,boucher=False)
 tour(m,(x-.037,.038,z),[(0,.051),(.007,.052)],'8e9d9a',LAITON,30)
 m.poutre((x+.025,.043,z),(x+.096,.049,z),.011,c,BOIS);m.boule((x+.101,.049,z),(.014,.014,.014),t,BOIS,16,8)
def bowltray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for side in (-1,1):box(m,(x+side*.15,.031,z),(.018,.021,.19),t);box(m,(x,.031,z+side*.091),(.31,.021,.018),t)
 for i in range(2):
  xx=x+(i-.5)*.135;tour(m,(xx,.024,z),[(0,.029),(.009,.036),(.044,.058),(.048,.053),(.016,.028)],c if i else t,ÉMAIL,26,boucher=False)
def inlaidgame(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for j in range(5):
  for i in range(3):
   xx=x+(i-1)*.075;zz=z+(j-2)*.034;box(m,(xx,.025,zz),(.058,.002,.025),t if (i+j)%2 else c)
 for i in range(4):
  xx=x+(i%2-.5)*.079;zz=z+(i//2-.5)*.072
  tour(m,(xx,.027,zz),[(0,.019),(.008,.022),(.012,.018)],t if i%2 else c,BOIS,20)
F={f.__name__:f for f in (sundial,spoolstand,shapeplate,dryflowerframe,birdbranch,breadrings,lanternpedestal,handmirror,bowltray,inlaidgame)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('sundial','breadrings','bowltray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV33'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
