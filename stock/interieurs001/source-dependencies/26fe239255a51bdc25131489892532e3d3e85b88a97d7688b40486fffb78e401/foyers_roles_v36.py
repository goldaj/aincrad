"""V36 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b5c4c', 'd0c0ab', '49392d', 'c1ad8e', 'a38f77', 'eee5d9'), ('536c65', 'bfcabc', '374a44', 'b4a58c', '879d90', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646578', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746951', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f4a', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis des petits pots de confiture', 'Famille de trois', 'Trie pots et prépare goûters', 'jamjars', 'mealboard', 2),
('Foyer du support aux rubans tissés', 'Couple de voisins', 'Range rubans et tissu', 'ribbonloom', 'ribbonrack', 1),
('Appartement du plateau à crayons de bois', 'Jeune artisane', 'Organise crayons et dessins', 'pencilrack', 'chalktray', 0),
('Refuge des repères aux arches miniatures', 'Quatre compagnons', 'Compose repères fictifs de passage', 'archmodels', 'routeposts', 3),
('Maison de la barque de jeu sculptée', 'Parents et enfant', 'Conserve barque miniature et jouet', 'toyboat', 'toycart', 2),
('Foyer du plat aux coings sculptés', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'quinceplate', 'fruitboard', 1),
('Refuge des petites couvertures de route', 'Trois marcheurs', 'Rassemble linge et notes', 'blanketrolls', 'travelpack', 3),
('Appartement des poudriers à couvercle', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'powderboxes', 'needlewheel', 0),
('Maison des pichets et bols sur plateau', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'pitchertray', 'handlepots', 2),
('Foyer des jetons gravés de spirales', 'Couple et enfant', 'Trie pièces de jeu en bois', 'spiraltokens', 'gamecase', 2),
('Maison des pots de confiture de grand-mère', 'Couple de retraités', 'Réunit pots et souvenirs', 'jamjars', 'keepsakerack', 1),
('Appartement du support à rubans tressés', 'Apprentie couturière', 'Range rubans et carnet', 'ribbonloom', 'ribbonbook', 0),
('Maison des crayons sur berceau gravé', 'Famille et invité', 'Range accessoires de dessin et carnet', 'pencilrack', 'folio', 2),
('Refuge des arches de la carte familiale', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'archmodels', 'foldedmap', 3),
('Foyer de la petite barque et du chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'toyboat', 'toycart', 2),
('Appartement des coings sur plat de grès', 'Jeune habitant', 'Dispose fruits stylisés sur plat', 'quinceplate', 'dishrack', 0),
('Maison des couvertures de voyage roulées', 'Parents et grand-parent', 'Range couvertures et notes privées', 'blanketrolls', 'folio', 2),
('Foyer des poudriers et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'powderboxes', 'perfumer', 1),
('Maison des pichets du plateau des convives', 'Famille et deux visiteurs', 'Dispose pichets et tasses', 'pitchertray', 'teatray', 2),
('Appartement des jetons à spirales et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'spiraltokens', 'leafpress', 0),
('Foyer des confitures du goûter', 'Famille de trois', 'Pose pots et portions', 'jamjars', 'lunchbasket', 2),
('Maison des rubans tissés des veillées', 'Deux proches et ami', 'Dispose tissus repliés', 'ribbonloom', 'stringframe', 1),
('Refuge des crayons de bois du carnet', 'Trois compagnons', 'Trie accessoires et notes de route', 'pencilrack', 'bootrack', 3),
('Maison des petites arches de souvenir', 'Couple de retraités', 'Conserve maquettes et coupelle', 'archmodels', 'pictureframe', 1),
('Appartement de la barque de poche', 'Jeune voyageuse', 'Conserve barque et poupée', 'toyboat', 'clothdoll', 0),
('Maison des coings du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'quinceplate', 'fruitnet', 2),
('Refuge des couvertures roulées du matin', 'Quatre compagnons', 'Rassemble linge, sacs et rouleaux', 'blanketrolls', 'canteenrack', 3),
('Maison des poudriers des aïeux', 'Parents et grand-parent', 'Conserve poudriers et souvenirs', 'powderboxes', 'buttoncase', 2),
('Foyer du plateau à pichets et feuilles', 'Couple et visiteur', 'Dispose pichets et plante', 'pitchertray', 'flowerpress', 1),
('Maison des jetons spirales de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'spiraltokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+3)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))







def jamjars(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.086;zz=z+(i%2-.5)*.032;h=.073+i*.013
  tour(m,(xx,0,zz),[(0,.029),(.009,.035),(.021,.036),(h-.021,.034),(h-.005,.026),(h,.027)],t if i%2 else c,ÉMAIL,26);tour(m,(xx,h-.002,zz),[(0,.028),(.011,.034),(.014,.028)],c,BOIS,24)
  for j in range(5):m.poutre((xx-.015+j*.007,h+.012,zz-.019),(xx-.015+j*.007,h+.012,zz+.019),.0014,t,ÉTOFFE)
def ribbonloom(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for s in (-1,1):
  box(m,(x+s*.131,.046,z),(.024,.068,.168),t);m.poutre((x-.139,.068,z+s*.068),(x+.139,.068,z+s*.068),.008,c,BOIS)
 for i in range(10):
  xx=x+(i-4.5)*.019;m.poutre((xx,.067,z-.068),(xx,.067,z+.068),.0025,t if i%2 else c,ÉTOFFE)
 for j in range(6):
  zz=z+(j-2.5)*.016;m.poutre((x-.093,.070,zz),(x+.093,.070,zz),.002,c,ÉTOFFE)
def pencilrack(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.19),c);box(m,(x,.043,z-.053),(.26,.042,.032),t);box(m,(x,.042,z+.048),(.26,.040,.032),t)
 for j in range(5):
  xx=x+(j-2)*.045;m.poutre((xx,.056,z-.074),(xx+.008,.057,z+.066),.004,c if j%2 else t,BOIS);m.poutre((xx+.008,.057,z+.066),(xx+.008,.057,z+.077),.002,'6c6259',BOIS)
def archmodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;rad=.042+i*.008
  for s in (-1,1):box(m,(xx+s*rad,.046,z),(.026,.044,.061),t)
  for j in range(9):
   a=(j+.5)*pi/9;px=xx+rad*cos(a);yy=.065+rad*sin(a);m.boule((px,yy,z),(.015,.014,.032),c,GRÈS,14,6)
def toyboat(m,x,z,c,t,seed):
 box(m,(x,.010,z),(.25,.020,.15),c)
 m.boule((x,.050,z),(.090,.032,.041),t,BOIS,28,10);box(m,(x,.079,z),(.113,.011,.044),c)
 m.poutre((x,.083,z),(x,.19,z),.004,c,BOIS)
 for s in (-1,1):
  m.face([(x,.18,z+s*.002),(x,.085,z+s*.002),(x+.061,.105,z+s*.002)],t,ÉTOFFE)
 m.poutre((x,.096,z),(x+.068,.096,z),.0035,c,BOIS)
def quinceplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.077),(.013,.113),(.035,.13),(.039,.12),(.018,.083)],c,ÉMAIL,26,boucher=False)
 for i in range(4):
  a=tau*i/4;xx=x+.055*cos(a);zz=z+.048*sin(a)
  tour(m,(xx,.016,zz),[(0,.016),(.013,.028),(.033,.03),(.052,.026),(.066,.012),(.073,.008)],t if i%2 else 'b2a46d',BOIS,24);m.poutre((xx,.089,zz),(xx+.005,.102,zz),.0028,c,BOIS)
def blanketrolls(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13
  m.boule((xx,.062,z),(.050,.038,.071),t if i else c,ÉTOFFE,28,12)
  for s in (-1,1):
   m.courbe([(xx+(.039+.006*cos(j*tau/24))*cos(j*tau/24),.060+.038*sin(j*tau/24),z+s*.037)for j in range(25)],.004,c,ÉTOFFE,8)
  m.courbe([(xx+.03*(1-j/30)*cos(j*tau/15),.062+.03*(1-j/30)*sin(j*tau/15),z+.066)for j in range(29)],.0024,c,ÉTOFFE,6)
def powderboxes(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.28,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.125;h=.039+i*.011
  tour(m,(xx,.024,z),[(0,.035),(.010,.045),(h,.046)],t if i%2 else c,ÉMAIL,24);tour(m,(xx,.024+h,z),[(0,.048),(.009,.049),(.015,.037),(.022,.012)],c,GRÈS,24);m.boule((xx,.055+h,z),(.012,.009,.012),t,BOIS,16,6)
def pitchertray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for side in (-1,1):box(m,(x+side*.145,.03,z),(.020,.028,.18),t)
 xx=x-.065;tour(m,(xx,.024,z),[(0,.031),(.016,.040),(.052,.041),(.083,.030),(.098,.034),(.101,.030),(.020,.023)],t,ÉMAIL,26,boucher=False)
 m.courbe([(xx-.034,.061,z),(xx-.059,.080,z),(xx-.053,.11,z),(xx-.027,.121,z)],.005,c,ÉMAIL,8)
 tour(m,(x+.083,.024,z+.018),[(0,.031),(.009,.039),(.042,.056),(.046,.051),(.016,.032)],c,ÉMAIL,24,boucher=False)
def spiraltokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.079;zz=z+(i//3-.5)*.073
  tour(m,(xx,.024,zz),[(0,.028),(.009,.030),(.014,.025)],t if i%2 else c,BOIS,24)
  m.courbe([(xx+.020*(1-j/24)*cos(j*tau/11),.038,zz+.020*(1-j/24)*sin(j*tau/11))for j in range(23)],.0018,c,BOIS,6)
F={f.__name__:f for f in (jamjars,ribbonloom,pencilrack,archmodels,toyboat,quinceplate,blanketrolls,powderboxes,pitchertray,spiraltokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('jamjars','quinceplate','pitchertray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV36'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
