"""V25 adult-scale household object arrangements, bounded V1–8 source closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('79684e','cec7b6','493d2d','c1a47a','ae936c','ede6d7'),('51675f','b8c5bd','364b42','b6a48b','8eaa9b','e4e9e3'),('805d53','d0b8ae','513d39','c0a184','b88f83','f1e4dc'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du grand plat de portions','Famille de trois','Prépare plat de portions et tasse','portiondish','mealboard',2),
('Foyer du support à torchon plié','Couple de voisins','Range torchon propre et linge du repas','towelstand','ribbonrack',1),
('Appartement du plateau à encriers et plume','Jeune artisane','Organise encriers décoratifs et carnet','inktraylarge','chalktray',0),
('Refuge des repères aux petites bornes','Quatre compagnons','Compose repères fictifs de bornes de route','milemarkers','routeposts',3),
('Maison du petit cerf de bois','Parents et enfant','Conserve figurine de cerf et jouet','deerfigure','toycart',2),
('Foyer de la corbeille de poireaux','Couple de jardiniers','Range légumes stylisés et portions du repas','leekbasket','fruitboard',1),
('Refuge des deux gourdes sur plateau','Trois marcheurs','Rassemble gourdes et sacs avant départ','flasktray','travelpack',3),
('Appartement du coffre à rubans ouvert','Habitante qui aime repriser','Range rubans dans coffret de tissu','ribbonchest','needlewheel',0),
('Maison du plat à collation ovoïde','Famille et deux amis','Prépare plat et vaisselle','ovalplatter','handlepots',2),
('Foyer du jeu de quatre cylindres','Couple et enfant','Trie cylindres de jeu en bois','cylindergame','gamecase',2),
('Maison du plat à portions des aïeux','Couple de retraités','Réunit plat et objets de mémoire','portiondish','keepsakerack',1),
('Appartement des torchons de cuisine','Apprentie couturière','Range linge et carnet de couture','towelstand','ribbonbook',0),
('Maison des encriers de souvenir','Famille et invité','Range encriers et petit carnet','inktraylarge','folio',2),
('Refuge des bornes de repère de la carte','Guilde de jeunes voyageurs','Compose maquettes de bornes et notes','milemarkers','foldedmap',3),
('Foyer du cerf et du chariot','Parents et deux enfants','Décore figurine et jouet','deerfigure','toycart',2),
('Appartement des légumes de bois','Jeune habitant','Dispose légumes stylisés dans corbeille','leekbasket','dishrack',0),
('Maison des anciennes gourdes','Parents et grand-parent','Range gourdes et notes privées','flasktray','folio',2),
('Foyer du coffre de rubans et du flacon','Couple de promeneurs','Dépose rubans et flacon décoratif','ribbonchest','perfumer',1),
('Maison du plat ovale des invités','Famille et deux visiteurs','Dispose plat et tasses','ovalplatter','teatray',2),
('Appartement des cylindres à lignes peintes','Apprenti artiste','Trie cylindres décoratifs et carnet','cylindergame','leafpress',0),
('Foyer des portions du goûter','Famille de trois','Pose portions et panier','portiondish','lunchbasket',2),
('Maison du torchon de la veillée','Deux proches et ami','Dispose torchon et tissus repliés','towelstand','stringframe',1),
('Refuge des encriers du journal de route','Trois compagnons','Trie encriers décoratifs et notes','inktraylarge','bootrack',3),
('Maison des bornes de souvenir','Couple de retraités','Conserve bornes miniatures et coupelle','milemarkers','pictureframe',1),
('Appartement du cerf aux petits bois','Jeune voyageuse','Conserve figurine et poupée','deerfigure','clothdoll',0),
('Maison de la corbeille de légumes de fête','Famille et un invité','Dispose légumes stylisés et panier','leekbasket','fruitnet',2),
('Refuge des gourdes préparées pour demain','Quatre compagnons','Rassemble gourdes, sacs et rouleaux','flasktray','canteenrack',3),
('Maison du coffre à rubans des aïeux','Parents et grand-parent','Conserve coffret textile et souvenirs','ribbonchest','buttoncase',2),
('Foyer du plat ovale et des feuilles du seuil','Couple et visiteur','Dispose plat et plante','ovalplatter','flowerpress',1),
('Maison des cylindres du jeu d’enfant','Parents et jeune enfant','Range cylindres et jouets','cylindergame','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+7)%len(P)];table=('pied_central','treteaux','etabli')[(i+size)%3];bed=('montants','alcove','baldaquin')[(i//2+size)%3];stock=('etagere','commode','coffre')[(i//3+size)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def portiondish(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(5):
  a=tau*i/5;xx=x+.071*cos(a);zz=z+.071*sin(a);m.boule((xx,.045,zz),(.029,.026,.031),t,GRÈS,18,8)
def towelstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.32,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.125,.026,z),(x+s*.125,.17,z),.014,c,BOIS)
 m.poutre((x-.125,.17,z),(x+.125,.17,z),.010,c,BOIS)
 # Folded cloth attached over rail, two panels, slight taper.
 for s in (-1,1):
  pts=[(x-.102,.177,z+s*.012),(x+.102,.177,z+s*.012),(x+.095,.065,z+s*.014),(x-.095,.062,z+s*.014)];m.face(pts,t,ÉTOFFE);m.face(pts[::-1],t,ÉTOFFE)
 m.poutre((x-.102,.176,z),(x+.102,.176,z),.009,t,ÉTOFFE)
def inktraylarge(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(2):
  xx=x+(i-.5)*.11;tour(m,(xx,.024,z-.025),[(0,.031),(.01,.038),(.051,.035),(.064,.021),(.067,.017),(.016,.012)],t,ÉMAIL,22,boucher=False)
 m.poutre((x-.096,.029,z+.067),(x+.106,.029,z+.067),.004,c,BOIS);m.boule((x+.073,.033,z+.067),(.041,.009,.014),t,ÉTOFFE,18,6)
def milemarkers(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.32,.026,.19),c)
 for i in range(3):
  xx=x+(i-1)*.086;h=.07+i*.024;tour(m,(xx,.026,z),[(0,.032),(.009,.037),(h,.026),(h+.012,.018)],t,GRÈS,14)
  m.poutre((xx-.015,.057,z+.026),(xx+.015,.057,z+.026),.003,c,BOIS)
def deerfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.27,.022,.15),c);m.boule((x-.02,.090,z),(.072,.035,.034),t,BOIS,24,10)
 for s in (-1,1):
  for k in (-1,1):m.poutre((x+s*.046,.022,z+k*.020),(x+s*.042,.075,z+k*.019),.010,t,BOIS)
 m.courbe([(x+.045,.10,z),(x+.082,.128,z),(x+.087,.16,z)],.017,t,BOIS,8);m.boule((x+.102,.16,z),(.031,.022,.025),c,BOIS,18,8)
 for s in (-1,1):m.poutre((x+.082,.174,z+s*.008),(x+.078,.198,z+s*.017),.006,t,BOIS)
def leekbasket(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.082),(.012,.092),(.076,.124),(.080,.116),(.022,.079)],c,BOIS,24,boucher=False)
 for i in range(4):
  zz=z+(i-1.5)*.038;m.poutre((x-.072,.047,zz),(x+.067,.085,zz),.015,t,ÉTOFFE);m.poutre((x-.072,.047,zz),(x-.037,.057,zz),.019,'dfd7af',ÉTOFFE)
def flasktray(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.32,.026,.19),c)
 for i in range(2):
  xx=x+(i-.5)*.145;m.boule((xx,.091,z),(.054,.065,.044),t,ÉTOFFE,24,10);tour(m,(xx,.147,z),[(0,.021),(.024,.022),(.028,.016)],c,BOIS,16);m.courbe([(xx+.053,.08,z),(xx+.066,.123,z),(xx+.023,.151,z)],.008,c,ÉTOFFE,7)
def ribbonchest(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.32,.026,.19),c)
 for s in (-1,1):box(m,(x+s*.151,.044,z),(.018,.062,.19),c);box(m,(x,.044,z+s*.087),(.28,.062,.016),c)
 for i in range(3):
  xx=x+(i-1)*.075;m.courbe([(xx+.027*cos(j*tau/24),.036,z+.055*sin(j*tau/24))for j in range(25)],.008,t if i%2 else c,ÉTOFFE,7)
def ovalplatter(m,x,z,c,t,seed):
 # oval shallow plate mesh with outer/inner ellipse surfaces, no fake closed cylinder top
 rings=[(.0,.12,.064),(.012,.151,.078),(.035,.167,.089),(.038,.157,.080),(.013,.117,.06)];N=32
 for (h,rx,rz),(h2,rx2,rz2) in zip(rings,rings[1:]):
  for i in range(N):
   a=i*tau/N;b=(i+1)*tau/N;m.face([(x+rx*cos(a),h,z+rz*sin(a)),(x+rx*cos(b),h,z+rz*sin(b)),(x+rx2*cos(b),h2,z+rz2*sin(b)),(x+rx2*cos(a),h2,z+rz2*sin(a))],t,ÉMAIL)
 for i in range(N):a=i*tau/N;b=(i+1)*tau/N;m.face([(x,.013,z),(x+.117*cos(a),.013,z+.06*sin(a)),(x+.117*cos(b),.013,z+.06*sin(b))],c,ÉMAIL)
def cylindergame(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(4):
  xx=x+(i%2-.5)*.111;zz=z+(i//2-.5)*.085;h=.045+(i%3)*.008;tour(m,(xx,.024,zz),[(0,.028),(.006,.032),(h,.032),(h+.006,.028)],t if i%2 else c,BOIS,22)
  m.courbe([(xx+.032*cos(a*tau/22),.045,zz+.032*sin(a*tau/22))for a in range(23)],.003,c if i%2 else t,BOIS,6)
F={f.__name__:f for f in (portiondish,towelstand,inktraylarge,milemarkers,deerfigure,leekbasket,flasktray,ribbonchest,ovalplatter,cylindergame)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('portiondish','leekbasket','ovalplatter') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV25'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
