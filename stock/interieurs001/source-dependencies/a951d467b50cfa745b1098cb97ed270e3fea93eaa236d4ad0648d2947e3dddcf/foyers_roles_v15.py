"""V15 household uses: ten unique handcrafted prop families, varied private rugs,
original supported wall textiles inherited V14. No address allocation."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v14 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('654a35','b99773','3b2e24','c5a26b','caa67f','ecd9bf'),('456053','92a691','304337','bca97e','83a58e','e0e6d5'),('7c5950','c19b8f','513a40','c7a576','ba8990','f0dbd0'),('544562','a697b7','382d48','c1a982','a78ab4','e7ddef'),('865f3a','c8ac75','593c2a','cba763','d0aa67','f0e2c2'),('49576c','a1b1c9','334158','c1ad8a','93aac9','e9e9e4'),('81583d','c89475','583d32','c7a272','bf886c','f1d8c5'),('5b6440','a9b07c','39452e','b3a775','9aaf6b','e9e7ce'),('6a4b68','b894b4','4d334d','c3a78a','b785b2','eee0e9'),('594e46','b5a393','342e28','bfa68b','c1ac95','e9e0d4'))
DATA=(
('Maison du petit plateau à couverts','Parents et grand-parent','Prépare couverts de bois décoratifs et service du repas','cutlerytray','mealboard',2),
('Foyer du support à tissu plié','Couple de couturiers amateurs','Dispose tissus pliés sur grille de bois et bobines','clothgrate','spindleboard',1),
('Appartement de la petite boîte à signets','Jeune habitante qui lit','Range signets de bois décoratifs et carnet privé','bookmarkcase','readingstand',0),
('Refuge des repères aux petites tours','Quatre compagnons','Compose repères fictifs de tours miniatures et carnet','towerboard','archmodels',3),
('Maison de la petite figurine de mouton','Parents et enfant','Conserve figurine de mouton stylisé et petits jouets','sheepfigure','wheeltoy',2),
('Foyer du panier de noix de bois','Couple de jardiniers amateurs','Range noix stylisées et prépare bol fictif','nutbasket','fruitbowls',1),
('Refuge des rouleaux dans une caissette','Trois marcheurs','Rassemble petits rouleaux fictifs et liens de tissu','scrollcrate','bagstand',3),
('Appartement de la boîte de plumes décoratives','Habitante qui aime écrire','Pose plumes décoratives et notes fictives dans boîte','featherbox','lettercase',0),
('Maison de la coupelle et du petit pot','Famille et deux amis','Prépare coupelle et pot décoratifs pour accueil','potdish','cupstand',2),
('Foyer du jeu de petites arches de bois','Couple et enfant','Trie arches de jouet décoratif dans petite boîte','archtoycase','puzzleboard',2),
('Maison des couverts du matin','Couple de retraités','Réunit couverts de bois et portions de pain','cutlerytray','breadcover',1),
('Appartement des étoffes bien rangées','Apprentie couturière','Range tissus et petites broches sur support','clothgrate','broochpanel',0),
('Maison des signets de famille','Famille et invité','Range signets fictifs et lettres décoratives','bookmarkcase','notechest',2),
('Refuge de la tablette des tours fictives','Guilde de jeunes voyageurs','Compose petites tours de passage fictif et carnet','towerboard','routeframe',3),
('Foyer du mouton et de la poupée','Parents et deux enfants','Décore figurine de bois et poupée textile','sheepfigure','clothdoll',2),
('Appartement du panier de noix légères','Jeune habitant','Dispose noix stylisées et bol de repas','nutbasket','dishstack',0),
('Maison des rouleaux de la veillée','Parents et grand-parent','Range rouleaux sur plateau et cahier d’apprentissage','scrollcrate','folio',2),
('Foyer des plumes dans leur écrin','Couple de promeneurs','Dépose plumes décoratives, notes de mémoire et cachet','featherbox','signetdesk',1),
('Maison du pot de bienvenue','Famille et deux visiteurs','Dispose pot décoratif et tasses pour visiteurs','potdish','teatray',2),
('Appartement de la boîte d’arches','Apprenti artiste','Trie arches abstraites de bois et carnet de dessin','archtoycase','chalktray',0),
('Foyer du service de couverts partagé','Famille de trois','Pose couverts décoratifs et portions à partager','cutlerytray','lunchbasket',2),
('Maison du support de linge de la veillée','Deux proches et ami','Dispose grille de linge et petits rouleaux','clothgrate','clothstand',1),
('Refuge des signets et des notes','Trois compagnons','Trie signets fictifs et notes de route en boîte','bookmarkcase','travelnotebook',3),
('Maison des maquettes de tour de souvenir','Couple de retraités','Compose modèles fictifs de petites tours et coupelle','towerboard','memorytray',1),
('Appartement de la figurine de mouton','Jeune voyageuse','Conserve mouton de bois et petite poupée textile','sheepfigure','toycart',0),
('Maison du panier de noix de la veillée','Famille et un invité','Dispose noix stylisées et bols de fruits décoratifs','nutbasket','fruitbowls',2),
('Refuge des caissettes de rouleaux','Quatre compagnons','Rassemble rouleaux de voyage fictif et petits sacs','scrollcrate','drawstringbag',3),
('Maison des plumes conservées des aïeux','Parents et grand-parent','Conserve plumes et petites pièces de mémoire fictives','featherbox','tokenchest',2),
('Foyer de la coupelle et de la cruche','Couple et visiteur','Dispose pot décoratif et vase de feuilles au seuil','potdish','leafvase',1),
('Maison du jouet en petites arches','Parents et jeune enfant','Range arches de bois et jeu de table décoratif','archtoycase','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def cutlerytray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(4):xx=x+(i-1.5)*.045;m.poutre((xx,.034,z-.06),(xx,.034,z+.040),.007,t,BOIS);m.boule((xx,.041,z+.054),(.014,.007,.023),t,BOIS,14,6)
def clothgrate(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for sx in (-1,1):
  for sz in (-1,1):m.poutre((x+sx*.097,.028,z+sz*.063),(x+sx*.097,.103,z+sz*.063),.011,c,BOIS)
 for i in range(5):xx=x+(i-2)*.048;m.poutre((xx,.104,z-.066),(xx,.104,z+.066),.011,c,BOIS)
 with m.repere(x,.114,z):folded_cloth(m,0,0,.17,.10,t,c,seed)
def bookmarkcase(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.111,.041,z),(.015,.052,.17),c)
 for i in range(4):xx=x+(i-1.5)*.043;box(m,(xx,.037,z),(.025,.018,.13),t if i%2 else c);m.boule((xx,.052,z+.048),(.007,.005,.007),c,LAITON,8,4)
def towerboard(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(3):xx=x+(i-1)*.067;h=.073+.018*((i+seed)%3);box(m,(xx,.028+h*.5,z),(.042,h,.045),t);box(m,(xx,.032+h,z),(.054,.012,.055),c)
def sheepfigure(m,x,z,c,t,seed):
 m.boule((x,.065,z),(.061,.047,.043),t,BOIS,18,8);m.boule((x+.056,.09,z),(.031,.029,.026),c,BOIS,16,7)
 for sx in (-1,1):
  for sz in (-1,1):m.poutre((x+sx*.035,.039,z+sz*.022),(x+sx*.034,.004,z+sz*.024),.011,c,BOIS)
 for s in (-1,1):m.boule((x+.053,.107,z+s*.023),(.020,.010,.012),t,BOIS,12,6)
def nutbasket(m,x,z,c,t,seed):
 basket(m,x,z,c)
 for i in range(8):a=i*tau/8;r=.038 if i%2 else .055;m.boule((x+r*cos(a),.12,z+r*sin(a)),(.021,.026,.022),t,BOIS,14,7)
def scrollcrate(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.18),c)
 for s in (-1,1):box(m,(x+s*.117,.045,z),(.015,.062,.18),c)
 for i in range(3):xx=x+(i-1)*.064;r=.026+.002*((seed+i)%3);m.fut((xx,.028+r,z-.066),(xx,.028+r,z+.066),r,r,t,ÉTOFFE,16)
def featherbox(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.118,.042,z),(.015,.056,.17),c);box(m,(x,.042,z+s*.078),(.22,.056,.015),c)
 for i in range(3):zz=z+(i-1)*.042;m.poutre((x-.10,.036,zz),(x+.10,.036,zz),.005,t,BOIS);m.boule((x+.05,.044,zz),(.045,.008,.013),t,ÉTOFFE,14,6)
def potdish(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 tour(m,(x-.045,.028,z),[(0,.033),(.017,.045),(.073,.043),(.088,.032),(.088,.023),(.025,.024)],t,ÉMAIL,20,boucher=False)
 tour(m,(x+.060,.028,z),[(0,.026),(.018,.046),(.044,.045),(.048,.038),(.018,.022)],c,ÉMAIL,20,boucher=False)
def archtoycase(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.117,.042,z),(.015,.056,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.11
  for k in range(10):a=k*pi/10;b=(k+1)*pi/10;m.poutre((xx+.042*cos(a),.038+.042*sin(a),z),(xx+.042*cos(b),.038+.042*sin(b),z),.010,t,BOIS)
F={f.__name__:f for f in (cutlerytray,clothgrate,bookmarkcase,towerboard,sheepfigure,nutbasket,scrollcrate,featherbox,potdish,archtoycase)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('cutlerytray','nutbasket','potdish') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV15'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
