"""V26 woven, ceramic and timber domestic arrangements; bounded V1–8 closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('79684e','cec7b6','493d2d','c1a47a','ae936c','ede6d7'),('51675f','b8c5bd','364b42','b6a48b','8eaa9b','e4e9e3'),('805d53','d0b8ae','513d39','c0a184','b88f83','f1e4dc'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du tamis à lattes de bois','Famille de trois','Prépare tamis de cuisine et vaisselle','woodensieve','mealboard',2),
('Foyer du support à cuillères suspendues','Couple de voisins','Range cuillères de cuisine sur petit support','hangingladles','ribbonrack',1),
('Appartement de la petite roue de fil','Jeune artisane','Organise roue de fil décorative et carnet','threadwheel','chalktray',0),
('Refuge des repères aux petites barques','Quatre compagnons','Compose repères fictifs de barques miniatures','boatmodels','routeposts',3),
('Maison des dés de bois à six faces','Parents et enfant','Conserve jeu de dés décoratifs et jouets','dicetray','toycart',2),
('Foyer du plat de carottes de bois','Couple de jardiniers','Range légumes stylisés et portions du repas','carrotplate','fruitboard',1),
('Refuge du casier à flacons de voyage','Trois marcheurs','Rassemble flacons de voyage et sacs','bottlecaddy','travelpack',3),
('Appartement du plateau à linge plié','Habitante qui aime repriser','Range linge propre par couches','linenfold','needlewheel',0),
('Maison du support de lecture incliné','Famille et deux amis','Prépare carnet sur support incliné','readingstand','handlepots',2),
('Foyer du dé à coudre décoratif','Couple et enfant','Trie accessoires de couture décoratifs','thimblecase','gamecase',2),
('Maison du tamis des aïeux','Couple de retraités','Réunit tamis et objets de mémoire','woodensieve','keepsakerack',1),
('Appartement du support à cuillères du matin','Apprentie couturière','Range ustensiles et carnet','hangingladles','ribbonbook',0),
('Maison de la roue textile du souvenir','Famille et invité','Range roue de fil et petit carnet','threadwheel','folio',2),
('Refuge des barques de repère de la carte','Guilde de jeunes voyageurs','Compose maquettes de barques et notes','boatmodels','foldedmap',3),
('Foyer des dés et du chariot','Parents et deux enfants','Décore jeu de dés et jouet','dicetray','toycart',2),
('Appartement des carottes sculptées','Jeune habitant','Dispose légumes stylisés sur plat','carrotplate','dishrack',0),
('Maison des flacons au casier ancien','Parents et grand-parent','Range flacons et notes privées','bottlecaddy','folio',2),
('Foyer du linge et du flacon décoratif','Couple de promeneurs','Dépose linge et flacon','linenfold','perfumer',1),
('Maison du pupitre des invités','Famille et deux visiteurs','Dispose carnet et tasses','readingstand','teatray',2),
('Appartement des dés à coudre rangés','Apprenti artiste','Trie accessoires textiles et carnet','thimblecase','leafpress',0),
('Foyer du tamis de cuisine du soir','Famille de trois','Pose tamis et panier','woodensieve','lunchbasket',2),
('Maison des cuillères de la veillée','Deux proches et ami','Dispose cuillères et tissus repliés','hangingladles','stringframe',1),
('Refuge de la roue de fil du voyage','Trois compagnons','Trie accessoires et notes de route','threadwheel','bootrack',3),
('Maison des barques des aïeux','Couple de retraités','Conserve barques miniatures et coupelle','boatmodels','pictureframe',1),
('Appartement du jeu de dés de poche','Jeune voyageuse','Conserve jeu et poupée','dicetray','clothdoll',0),
('Maison des carottes du repas partagé','Famille et un invité','Dispose légumes stylisés et panier','carrotplate','fruitnet',2),
('Refuge des flacons préparés pour demain','Quatre compagnons','Rassemble flacons, sacs et rouleaux','bottlecaddy','canteenrack',3),
('Maison du linge brodé conservé','Parents et grand-parent','Conserve linge et souvenirs','linenfold','buttoncase',2),
('Foyer du pupitre et des feuilles du seuil','Couple et visiteur','Dispose pupitre et plante','readingstand','flowerpress',1),
('Maison des accessoires de couture de l’enfant','Parents et jeune enfant','Range objets décoratifs et jouets','thimblecase','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+2)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def woodensieve(m,x,z,c,t,seed):
 # Open woven lattice, crossed slats rest in wooden ring.
 for h in (.014,.044):m.courbe([(x+.115*cos(a*tau/32),h,z+.115*sin(a*tau/32))for a in range(33)],.014,c,BOIS,8)
 for i in range(-4,5):
  xx=i*.022;l=sqrt(.103**2-xx*xx);m.poutre((x+xx,.022,z-l),(x+xx,.022,z+l),.004,t,BOIS);m.poutre((x-l,.028,z+xx),(x+l,.028,z+xx),.004,t,BOIS)
 for a in range(8):u=a*tau/8;m.poutre((x+.115*cos(u),.011,z+.115*sin(u)),(x+.115*cos(u),.046,z+.115*sin(u)),.009,c,BOIS)
def hangingladles(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.32,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.125,.026,z),(x+s*.125,.17,z),.012,c,BOIS)
 m.poutre((x-.125,.17,z),(x+.125,.17,z),.009,c,BOIS)
 for i in range(3):
  xx=x+(i-1)*.075;m.courbe([(xx,.17,z),(xx,.175,z+.009),(xx,.158,z+.016)],.004,c,BOIS,6);m.poutre((xx,.16,z+.016),(xx,.077,z+.016),.006,t,BOIS);m.boule((xx,.062,z+.016),(.022,.023,.013),t,BOIS,18,8)
def threadwheel(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.28,.024,.17),c)
 for s in (-1,1):m.poutre((x+s*.087,.023,z),(x+s*.087,.106,z),.01,c,BOIS)
 m.poutre((x-.087,.106,z),(x+.087,.106,z),.007,c,BOIS)
 m.courbe([(x,.106+.065*cos(a*tau/28),z+.065*sin(a*tau/28))for a in range(29)],.007,t,BOIS,8)
 for i in range(6):a=tau*i/6;m.poutre((x,.106,z),(x,.106+.06*cos(a),z+.06*sin(a)),.004,c,BOIS)
def boatmodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135;m.boule((xx,.047,z),(.053,.024,.044),t,BOIS,20,8);m.poutre((xx,.068,z),(xx,.15,z),.004,c,BOIS)
  pts=[(xx,.088,z),(xx,.145,z),(xx+.038,.096,z)];m.face(pts,t,ÉTOFFE);m.face(pts[::-1],t,ÉTOFFE)
def dicetray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.19),c)
 for i in range(4):
  xx=x+(i%2-.5)*.105;zz=z+(i//2-.5)*.079;box(m,(xx,.053,zz),(.058,.058,.058),t if i%2 else c)
  for j in range(i%3+1):
   m.boule((xx+(j-1)*.014,.083,zz),(.004,.002,.004),c if i%2 else t,BOIS,10,5)
def carrotplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(4):
  zz=z+(i-1.5)*.038;m.poutre((x-.072,.047,zz),(x+.067,.052,zz),.014,'b47e50',BOIS);m.poutre((x-.072,.047,zz),(x-.094,.067,zz),.006,t,BOIS)
def bottlecaddy(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.32,.026,.19),c)
 for s in (-1,1):box(m,(x+s*.151,.044,z),(.018,.062,.19),c);box(m,(x,.044,z+s*.087),(.28,.062,.016),c)
 for i in range(3):
  xx=x+(i-1)*.085;tour(m,(xx,.026,z),[(0,.027),(.009,.034),(.076,.03),(.094,.018),(.104,.02),(.105,.014),(.015,.011)],t if i%2 else c,ÉMAIL,20,boucher=False)
def linenfold(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.32,.022,.19),c)
 for i in range(3):
  zz=z+(i-1)*.023;m.boule((x,.037+i*.022,zz),(.134,.014,.068),t if i%2 else c,ÉTOFFE,24,8);m.poutre((x-.119,.045+i*.022,zz-.025),(x+.119,.045+i*.022,zz-.025),.0035,c if i%2 else t,ÉTOFFE)
def readingstand(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for s in (-1,1):m.poutre((x+s*.12,.024,z-.07),(x+s*.12,.12,z+.047),.014,c,BOIS)
 pts=[(x-.135,.042,z-.071),(x+.135,.042,z-.071),(x+.135,.124,z+.062),(x-.135,.124,z+.062)];m.face(pts,t,BOIS);m.face(pts[::-1],t,BOIS);m.poutre((x-.135,.047,z-.071),(x+.135,.047,z-.071),.012,c,BOIS)
 # thin folio rests on inclined board
 for s in (-1,1):m.face([(x+s*.006,.049,z-.060),(x+s*.096,.049,z-.060),(x+s*.096,.116,z+.048),(x+s*.006,.116,z+.048)],c,ÉTOFFE)
def thimblecase(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(3):
  xx=x+(i-1)*.08;tour(m,(xx,.024,z),[(0,.025),(.007,.03),(.047,.021),(.052,.012),(.053,.006)],t,LAITON,18)
  for j in range(6):a=tau*j/6;m.boule((xx+.024*cos(a),.045,z+.024*sin(a)),(.003,.003,.003),c,LAITON,10,5)
F={f.__name__:f for f in (woodensieve,hangingladles,threadwheel,boatmodels,dicetray,carrotplate,bottlecaddy,linenfold,readingstand,thimblecase)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('woodensieve','carrotplate','bottlecaddy') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV26'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
