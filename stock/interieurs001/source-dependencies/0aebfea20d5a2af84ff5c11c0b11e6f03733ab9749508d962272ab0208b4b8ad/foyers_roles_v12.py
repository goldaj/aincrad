"""V12 distinct household uses, handcrafted prop compositions, V8 occupancy.
Procedural origin only; no address selection or canon assertions."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v11 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('845f49','c2a88f','5f4a3c','c4ac80','bba18a','ecdecb'),('6b7b70','b5c2b1','4c6654','bda982','96b199','e9e6d1'),('8e6e72','c6aaa7','684f5e','c0a789','c3a2b3','eee0dc'),('73647e','b8aac4','584872','bba884','aa9bbe','e9dfea'),('967656','c3ad89','6b563d','c4aa73','bfa573','ede1cb'),('697781','b2bdc7','50617a','b9ab86','9daec8','e9e6e1'),('916b58','c5a88e','6e4f40','c1a678','c5a188','efddcc'),('7a805e','bec0a1','56664b','beaa76','a7b48a','e9e6d4'),('86687e','c2a6bc','674d68','bfa88a','b8a0bd','ecdfe9'),('7b6e61','b8aa9b','62564b','bca78a','b3a08d','e9ded4'))
DATA=(
('Maison du petit support de lecture','Parents et grand-parent','Prépare lecture du soir, ouvre livre sur support de bois','readingstand','folio',2),
('Foyer du métier à petit ruban','Couple de couturiers amateurs','Dispose petit cadre de tricotage décoratif et fil','knitframe','threadreel',1),
('Appartement du plateau à clés fictives','Habitante qui aime ranger','Range petites clés de bois fictives et carnet privé','keytray','notechest',0),
('Refuge des repères peints de marche','Quatre compagnons','Compose repères fictifs de bois peints et notes','paintposts','routeframe',3),
('Maison du petit oiseau de bois','Parents et enfant','Conserve figurine d’oiseau stylisé sur petite branche','birdornament','toycart',2),
('Foyer du petit panier de poires','Couple de jardiniers amateurs','Range fruits de bois stylisés et prépare portion','pearcrate','fruitboard',1),
('Refuge du support à rouleaux de carte','Trois marcheurs','Range rouleaux fictifs sur support bas et carnet de voyage','scrollstand','rollcrate',3),
('Appartement du linge sur tréteau','Jeune habitante','Pose linge plié sur petit support de bois et tasse','clothstand','laundrypins',0),
('Maison du vase de feuilles au seuil','Famille et deux amis','Prépare vase décoratif et coupelles pour accueil','leafvase','dishstack',2),
('Foyer de la boîte de formes empilées','Couple et enfant','Range cubes et formes géométriques décoratives','shapebox','blockcase',2),
('Maison de la lecture partagée','Couple de retraités','Dispose livre sur support et tasse du soir','readingstand','ribbonbook',1),
('Appartement des fils sur cadre','Apprentie couturière','Range fil et petits tissus prêts pour travail','knitframe','buttoncase',0),
('Maison des clés de mémoire fictives','Famille et invité','Range clés de bois décoratives et lettres fictives','keytray','letterbundle',2),
('Refuge du chemin aux piquets bleus','Guilde de jeunes voyageurs','Compose repères peints fictifs sur planche et cartes','paintposts','trailmarkers',3),
('Foyer de l’oiseau et du ruban','Parents et deux enfants','Décore figurine d’oiseau de bois et rubans de fête','birdornament','ribbonrack',2),
('Appartement du panier de poires légères','Jeune habitant','Dispose fruits stylisés et bol de repas','pearcrate','dishstack',0),
('Maison des rouleaux soigneusement posés','Parents et grand-parent','Range rouleaux décoratifs sur support et notes privées','scrollstand','notechest',2),
('Foyer du linge et de la lavette','Couple de promeneurs','Dépose linge propre sur support et petite bassine','clothstand','washkit',1),
('Maison du vase des invités','Famille et deux visiteurs','Prépare vase à feuilles stylisées et tasses pour visiteurs','leafvase','teatray',2),
('Appartement des formes du jeu de table','Apprenti artiste','Trie petites formes abstraites de bois et dessin','shapebox','chalktray',0),
('Foyer de la lecture après le repas','Famille de trois','Pose livre sur support, conserve portions et carnet','readingstand','mealboard',2),
('Maison du cadre à fils du soir','Deux proches et ami','Dispose petit cadre de fil et tissus colorés','knitframe','stringframe',1),
('Refuge des trousseaux fictifs de voyage','Trois compagnons','Trie clés de bois décoratives et notes de route','keytray','drawstringbag',3),
('Maison des marques de souvenir','Couple de retraités','Compose repères de promenade fictive et coupelle','paintposts','keepsakedish',1),
('Appartement de l’oiseau miniature','Jeune voyageuse','Conserve oiseau de bois et petite poupée textile','birdornament','clothdoll',0),
('Maison du panier de fruits du matin','Famille et un invité','Dispose poires stylisées et paniers de provisions','pearcrate','lunchbasket',2),
('Refuge des rouleaux bien serrés','Quatre compagnons','Rassemble rouleaux de carte fictifs et petits sacs','scrollstand','travelpack',3),
('Maison du linge d’accueil','Parents et grand-parent','Prépare linge plié sur support de bois et tasses','clothstand','cupstand',2),
('Foyer du vase des feuilles délicates','Couple et visiteur','Dispose vase et plantes décoratives et petit carnet','leafvase','herbtray',1),
('Maison des petites formes d’enfant','Parents et jeune enfant','Range formes et cubes sur plateau compartimenté','shapebox','puzzleboard',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def readingstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.08,.028,z-.055),(x+s*.08,.148,z+.05),.012,c,BOIS);m.poutre((x+s*.08,.028,z+.067),(x+s*.08,.148,z+.05),.012,t,BOIS)
 for i in range(5):xx=x+(i-2)*.037;m.poutre((xx,.04,z-.055),(xx,.148,z+.05),.011,c,BOIS)
 box(m,(x,.045,z-.055),(.20,.022,.027),t)
def knitframe(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.10,.032,z),(x+s*.10,.20,z),.013,c,BOIS)
 for y in (.072,.18):m.poutre((x-.10,y,z),(x+.10,y,z),.012,c,BOIS)
 for i in range(8):xx=x+(i-3.5)*.021;m.poutre((xx,.075,z),(xx+.008*sin(i+seed%5),.18,z),.004,t,ÉTOFFE)
def keytray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for i in range(3):
  xx=x+(i-1)*.063;zz=z-.032
  for k in range(12):a=k*tau/12;b=(k+1)*tau/12;m.poutre((xx+.014*cos(a),.04,zz+.014*sin(a)),(xx+.014*cos(b),.04,zz+.014*sin(b)),.004,t,BOIS)
  m.poutre((xx,.04,zz+.014),(xx,.04,zz+.080),.005,t,BOIS);m.poutre((xx,.04,zz+.080),(xx+.014,.04,zz+.080),.005,t,BOIS)
def paintposts(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(4):xx=x+(i-1.5)*.055;h=.12+.02*((i+seed)%3);m.poutre((xx,.03,z),(xx,h,z),.013,c,BOIS);box(m,(xx,h-.02,z+.014),(.03,.034,.01),t,ÉMAIL)
def birdornament(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.15),c);m.poutre((x-.08,.032,z-.045),(x+.07,.11,z+.05),.014,c,BOIS)
 m.boule((x+.005,.122,z),(.051,.035,.038),t,BOIS,18,8);m.boule((x+.045,.155,z),(.025,.025,.025),c,BOIS,14,7)
 m.poutre((x+.065,.153,z),(x+.088,.146,z),.011,t,BOIS);m.poutre((x-.029,.12,z),(x-.075,.15,z),.012,c,BOIS)
 for s in (-1,1):m.poutre((x+s*.016,.092,z),(x+s*.016,.071,z),.006,c,BOIS)
def pearcrate(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for s in (-1,1):box(m,(x+s*.117,.043,z),(.015,.056,.17),c);box(m,(x,.043,z+s*.078),(.22,.056,.015),c)
 for i in range(5):xx=x+(i%3-1)*.065;zz=z+(i//3-.5)*.07;m.boule((xx,.064,zz),(.029,.033,.03),t,BOIS,16,8);m.boule((xx,.086,zz),(.018,.024,.021),t,BOIS,14,7);m.poutre((xx,.108,zz),(xx+.006,.12,zz),.004,c,BOIS)
def scrollstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(3):xx=x+(i-1)*.065;m.poutre((xx,.028,z-.055),(xx,.045,z-.055),.012,c,BOIS);m.poutre((xx,.028,z+.055),(xx,.045,z+.055),.012,c,BOIS);m.fut((xx,.056,z-.067),(xx,.056,z+.067),.027,.027,t,ÉTOFFE,16)
def clothstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.22,.028,.17),c)
 for sx in (-1,1):
  for sz in (-1,1):m.poutre((x+sx*.079,.03,z+sz*.05),(x+sx*.079,.115,z+sz*.05),.012,c,BOIS)
 box(m,(x,.125,z),(.20,.02,.14),c)
 with m.repere(x,.134,z):folded_cloth(m,0,0,.17,.10,t,c,seed)
def leafvase(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.22,.024,.17),c);tour(m,(x,.024,z),[(0,.033),(.024,.046),(.094,.038),(.129,.024),(.130,.018),(.04,.023)],t,ÉMAIL,24,boucher=False)
 for i in range(5):a=i*tau/5;m.poutre((x,.035,z),(x+.034*cos(a),.18+.012*i,z+.034*sin(a)),.004,c,BOIS);m.boule((x+.04*cos(a),.17+.012*i,z+.04*sin(a)),(.012,.024,.012),t,ÉTOFFE,10,5)
def shapebox(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for s in (-1,1):box(m,(x+s*.118,.042,z),(.015,.054,.17),c);box(m,(x,.042,z+s*.078),(.22,.054,.015),c)
 for i in range(6):
  xx=x+(i%3-1)*.066;zz=z+(i//3-.5)*.06
  if i%3==0:box(m,(xx,.050,zz),(.043,.04,.043),t)
  elif i%3==1:m.boule((xx,.051,zz),(.022,.021,.022),c,BOIS,12,6)
  else:m.poutre((xx-.02,.041,zz),(xx+.02,.065,zz),.015,t,BOIS)
F={f.__name__:f for f in (readingstand,knitframe,keytray,paintposts,birdornament,pearcrate,scrollstand,clothstand,leafvase,shapebox)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('pearcrate','leafvase') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV12'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
