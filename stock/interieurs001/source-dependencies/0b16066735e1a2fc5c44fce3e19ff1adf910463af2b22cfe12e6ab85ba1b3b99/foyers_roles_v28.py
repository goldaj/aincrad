"""V28 everyday kitchen, textile and timber props; bounded V1–8 source closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('765e4c','d0c3b0','4a3e34','c3ad89','a99777','eee5d7'),('536c62','b7c8ba','364d43','b2a287','88ab98','e6e9de'),('825e53','cfb8aa','543e38','c4a280','b78d83','f1e4dc'),('625b70','c0bdcc','454050','bca98e','a28db4','ece8ed'),('746746','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du plat à œufs ovales','Famille de trois','Prépare œufs décoratifs et vaisselle','eggdish','mealboard',2),
('Foyer du petit couvre-plat textile','Couple de voisins','Range couvre-plat et linge du repas','clothcover','ribbonrack',1),
('Appartement du plateau à pointes de plume','Jeune artisane','Organise accessoires d’écriture décoratifs','nibstand','chalktray',0),
('Refuge des repères aux petites échelles','Quatre compagnons','Compose repères fictifs d’échelles miniatures','laddermodels','routeposts',3),
('Maison du petit mouton sculpté','Parents et enfant','Conserve figurine de mouton et jouet','sheepfigure','toycart',2),
('Foyer du plat de cerises stylisées','Couple de jardiniers','Range cerises décoratives et portions du repas','cherryplate','fruitboard',1),
('Refuge des deux lanternes inertes sur plateau','Trois marcheurs','Rassemble petits objets lanternes non actives','lanternpair','travelpack',3),
('Appartement de la trousse de couture souple','Habitante qui aime repriser','Range trousse textile et tissus','sewingpouch','needlewheel',0),
('Maison du plat aux deux poignées','Famille et deux amis','Prépare plat de service et tasses','handledtray','handlepots',2),
('Foyer des petites plaquettes de jeu','Couple et enfant','Trie plaquettes de jeu en bois','dominoes','gamecase',2),
('Maison des œufs décoratifs des aïeux','Couple de retraités','Réunit plat et objets de mémoire','eggdish','keepsakerack',1),
('Appartement du couvre-plat de cuisine','Apprentie couturière','Range linge et carnet','clothcover','ribbonbook',0),
('Maison des pointes de plume du souvenir','Famille et invité','Range accessoires de plume et carnet','nibstand','folio',2),
('Refuge des échelles de repère de la carte','Guilde de jeunes voyageurs','Compose maquettes d’échelles et notes','laddermodels','foldedmap',3),
('Foyer du mouton et du chariot','Parents et deux enfants','Décore figurine et jouet','sheepfigure','toycart',2),
('Appartement des cerises en bois','Jeune habitant','Dispose cerises décoratives sur plat','cherryplate','dishrack',0),
('Maison des deux lanternes anciennes','Parents et grand-parent','Range lanternes décoratives et notes privées','lanternpair','folio',2),
('Foyer de la trousse et du flacon','Couple de promeneurs','Dépose trousse et flacon','sewingpouch','perfumer',1),
('Maison du plateau à poignées des invités','Famille et deux visiteurs','Dispose plateau et tasses','handledtray','teatray',2),
('Appartement des plaquettes à points peintes','Apprenti artiste','Trie plaquettes décoratives et carnet','dominoes','leafpress',0),
('Foyer du plat d’œufs du matin','Famille de trois','Pose portions et panier','eggdish','lunchbasket',2),
('Maison du couvre-plat de la veillée','Deux proches et ami','Dispose couvre-plat et tissus repliés','clothcover','stringframe',1),
('Refuge des pointes de plume du voyage','Trois compagnons','Trie accessoires et notes de route','nibstand','bootrack',3),
('Maison des échelles de souvenir','Couple de retraités','Conserve échelles miniatures et coupelle','laddermodels','pictureframe',1),
('Appartement du mouton de poche','Jeune voyageuse','Conserve figurine et poupée','sheepfigure','clothdoll',0),
('Maison des cerises du repas partagé','Famille et un invité','Dispose cerises stylisées et panier','cherryplate','fruitnet',2),
('Refuge des lanternes inertes pour demain','Quatre compagnons','Rassemble objets lanternes, sacs et rouleaux','lanternpair','canteenrack',3),
('Maison de la trousse de couture des aïeux','Parents et grand-parent','Conserve trousse et souvenirs','sewingpouch','buttoncase',2),
('Foyer du plateau et des feuilles du seuil','Couple et visiteur','Dispose plateau et plante','handledtray','flowerpress',1),
('Maison des plaquettes du jeu d’enfant','Parents et jeune enfant','Range plaquettes et jouets','dominoes','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+8)%len(P)];table=('pied_central','treteaux','etabli')[(i+size)%3];bed=('montants','alcove','baldaquin')[(i//2+size)%3];stock=('etagere','commode','coffre')[(i//3+size)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def eggdish(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(5):
  a=tau*i/5;xx=x+.071*cos(a);zz=z+.071*sin(a);m.boule((xx,.056,zz),(.029,.039,.028),'d9c8a0',GRÈS,20,10)
def clothcover(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.085),(.013,.117),(.035,.13)],c,ÉMAIL,28)
 m.boule((x,.035,z),(.127,.045,.112),t,ÉTOFFE,28,12)
 for i in range(3):
  zz=z+(i-1)*.063;m.courbe([(x+.11*cos(a*pi/14),.054+.024*sin(a*pi/14),zz)for a in range(15)],.0035,c,ÉTOFFE,6)
def nibstand(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(3):
  xx=x+(i-1)*.092;tour(m,(xx,.024,z-.024),[(0,.028),(.01,.033),(.049,.029),(.052,.026),(.052,.02),(.016,.015)],t,ÉMAIL,20,boucher=False)
  for j in range(2):m.poutre((xx+(j-.5)*.014,.04,z-.024),(xx+(j-.5)*.022,.114,z+.006),.0035,c,BOIS)
def laddermodels(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  for s in (-1,1):m.poutre((xx+s*.035,.024,z-.04),(xx+s*.035,.145,z+.042),.008,c,BOIS)
  for j in range(5):v=j/4;m.poutre((xx-.035,.027+.116*v,z-.04+.082*v),(xx+.035,.027+.116*v,z-.04+.082*v),.005,t,BOIS)
def sheepfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.15),c);m.boule((x-.018,.091,z),(.077,.048,.048),t,BOIS,24,10);m.boule((x+.067,.11,z),(.032,.026,.027),c,BOIS,18,8)
 for s in (-1,1):
  for k in (-1,1):m.poutre((x+s*.047,.022,z+k*.028),(x+s*.044,.070,z+k*.027),.010,c,BOIS)
 for i in range(5):a=tau*i/5;m.boule((x+.044*cos(a),.128,z+.03*sin(a)),(.022,.012,.02),t,BOIS,14,7)
def cherryplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.014,.116),(.040,.133),(.044,.12),(.018,.085)],c,ÉMAIL,30,boucher=False)
 for i in range(7):
  a=tau*i/7;xx=x+.075*cos(a);zz=z+.075*sin(a);m.boule((xx,.039,zz),(.022,.022,.022),'a5564a',BOIS,18,8);m.poutre((xx,.057,zz),(xx+.008,.079,zz+.006),.003,t,BOIS)
def lanternpair(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for i in range(2):
  xx=x+(i-.5)*.145;h=.12+i*.02;tour(m,(xx,.024,z),[(0,.033),(.008,.04),(.082,.036),(h,.026),(h+.01,.013)],t,BOIS,10)
  for j in range(4):a=tau*j/4;m.poutre((xx+.036*cos(a),.036,z+.036*sin(a)),(xx+.03*cos(a),.024+h,z+.03*sin(a)),.004,c,BOIS)
  m.courbe([(xx-.021,.024+h+.006,z),(xx-.016,.024+h+.035,z),(xx+.016,.024+h+.035,z),(xx+.021,.024+h+.006,z)],.004,c,BOIS,7)
def sewingpouch(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c);m.boule((x,.056,z),(.135,.035,.077),t,ÉTOFFE,28,12)
 for i in range(10):xx=x+(i-4.5)*.021;m.poutre((xx,.083,z-.034),(xx+.009,.083,z-.034),.0025,c,ÉTOFFE)
 m.courbe([(x-.11,.058,z),(x-.091,.073,z+.055),(x+.091,.073,z+.055),(x+.11,.058,z)],.004,c,ÉTOFFE,7)
def handledtray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.30,.028,.185),c)
 for s in (-1,1):
  box(m,(x+s*.141,.040,z),(.018,.052,.185),t);box(m,(x,.044,z+s*.084),(.27,.06,.017),t)
  m.courbe([(x+s*.145,.047,z-.039),(x+s*.18,.05,z-.035),(x+s*.18,.05,z+.035),(x+s*.145,.047,z+.039)],.006,c,BOIS,7)
def dominoes(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(5):
  xx=x+(i%3-1)*.08;zz=z+(i//3-.5)*.075;box(m,(xx,.038,zz),(.056,.028,.067),t if i%2 else c);m.poutre((xx-.022,.053,zz),(xx+.022,.053,zz),.002,c,BOIS)
  for s in (-1,1):m.boule((xx+(i%2-.5)*.014,.054,zz+s*.018),(.004,.002,.004),c if i%2 else t,BOIS,10,5)
F={f.__name__:f for f in (eggdish,clothcover,nibstand,laddermodels,sheepfigure,cherryplate,lanternpair,sewingpouch,handledtray,dominoes)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('eggdish','cherryplate','handledtray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV28'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
