"""V10 original domestic stories: ten different handcrafted prop families,
V8 occupation detail. No address selection or externally sourced geometry."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v9 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('82654d','c1a78c','5e4d3e','c5ad84','bda38b','ebdfcf'),('68756d','b2beaf','476355','baa87d','95af9a','e5e7d5'),('8d6868','c5a5a2','684b58','c1a784','bda0aa','eeddd9'),('7c6e7c','c2acc5','584b70','b9a784','ab9abd','eadfea'),('957656','c4b18e','68503d','c2a66f','bfa77a','ede0ca'),('6a7480','b3bdc9','50617a','b9ac86','9daec9','e9e6e1'),('926c58','c6a890','6f5143','c3a680','c4a486','eddccc'),('7d815e','c2c2a7','5a694b','bdae7a','adb78d','eae6d3'),('85697f','c2a6bc','674d67','c0aa8a','b5a0bd','ecdfe9'),('7a6e61','b9aa9b','62574d','bca78a','b3a08c','eaded4'))
DATA=(
('Maison des sachets de farine ficelés','Famille et une aïeule','Rassemble petits sachets de provisions et planche du repas','flourpouch','mealboard',2),
('Foyer du rouet et du ruban','Couple de couturiers amateurs','Réalise maquette de bobines sur petit bâti et tissu','threadreel','mendingboard',1),
('Appartement de la plume dans son écrin','Un lecteur qui écrit','Range plume décorative dans petit écrin fermé en partie','quillcase','notechest',0),
('Refuge des repères de pierre','Guilde de jeunes marcheurs','Compose petits cairns de voyage fictif avec carnet','cairnboard','trailmarkers',3),
('Maison des œufs d’argile peints','Parents et enfant','Décore œufs en bois sur support de couleur','paintedeggs','chalktray',2),
('Foyer de la boîte à herbes du soir','Couple de promeneurs','Range brins stylisés et sachets de linge propre','herbbox','leafpress',1),
('Refuge des rouleaux réunis','Trois compagnons','Assemble paquet de rouleaux ficelés sur planche','rollcrate','travelpack',3),
('Appartement de la petite lanterne de bois','Jeune habitante','Conserve lanterne de table non active et notes','lanterncradle','folio',0),
('Maison de la vaisselle à égoutter','Famille et deux proches','Pose bols et tasses dans séchoir de bois décoratif','dishdrainer','dishstack',2),
('Foyer de la petite boîte à morceaux','Couple et un enfant','Range cubes décoratifs dans coffret compartimenté','blockcase','toycart',2),
('Maison du repas de réserve','Couple de retraités','Prépare farine fictive et petites portions pour demain','flourpouch','breadcover',1),
('Appartement des fils et du carnet','Couturière indépendante','Range bobines, mesure et carnet privé','threadreel','sewingmeasure',0),
('Maison des lettres sous couvercle','Famille et invité','Conserve plume dans écrin de bois et lettres fictives','quillcase','signetdesk',2),
('Refuge de la tablette des cairns','Quatre compagnons','Compare petits cairns fictifs et rouleau de chemin','cairnboard','routeframe',3),
('Foyer des œufs de fête','Famille et grand-parent','Dispose œufs décoratifs et couronne de papier','paintedeggs','festoon',2),
('Appartement des sachets de senteurs','Jeune botaniste amateur','Range brins décoratifs et sachets de tissu','herbbox','dryarrangement',0),
('Maison des rouleaux à dresser','Parents et deux enfants','Range rouleaux sur plateau et cahier d’apprentissage','rollcrate','folio',2),
('Foyer de la lanterne et du livre','Couple de lecteurs','Conserve lanterne non active et carnet lié','lanterncradle','ribbonbook',1),
('Maison du petit égouttoir du matin','Famille et deux amis','Prépare vaisselle propre et portions du matin','dishdrainer','teatray',2),
('Appartement des blocs souvenirs','Jeune habitant','Trie petits blocs colorés et dessins fictifs','blockcase','puzzleboard',0),
('Foyer des sacs de grains clairs','Famille de trois','Pose petits sachets de farine et service du soir','flourpouch','grainjars',2),
('Maison du petit bâti à bobines','Deux amis et invité','Répare fil et range textile plié','threadreel','stringframe',1),
('Refuge des lettres de départ','Trois aventuriers','Range écrin de plume et billet de route fictif','quillcase','routeposts',3),
('Maison des repères du jardin fictif','Couple de retraités','Compose petites pierres décoratives et notes de promenade','cairnboard','seedbasket',1),
('Appartement de la couleur du matin','Apprentie artiste','Prépare œufs en bois peints et petit plateau de couleur','paintedeggs','tiletray',0),
('Maison de la boîte à brins secs','Famille et un proche','Range brins stylisés, petit panier et notes privées','herbbox','herbtray',2),
('Refuge des rouleaux et des gourdes','Quatre équipiers','Réunit rouleaux de tissu et gourdes avant le départ','rollcrate','canteenrack',3),
('Maison de la petite lumière du soir','Parents et grand-parent','Dispose lanterne non active et souvenir de bois','lanterncradle','keepsakerack',2),
('Foyer des coupelles lavées','Couple et visiteur','Range coupelles égouttées et tasse pour accueil','dishdrainer','cupstand',1),
('Maison des blocs du jeu d’enfant','Parents et jeune enfant','Range petits blocs dans coffret et jouet en bois','blockcase','clothdoll',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def flourpouch(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.23,.03,.17),c)
 for i in range(3):xx=x+(i-1)*.063;h=.041+.005*((i+seed)%3);m.boule((xx,.03+h,z),(.035,h,.048),t if i%2 else c,ÉTOFFE,18,8);m.poutre((xx,.03+h*1.7,z),(xx,.03+h*2.35,z),.014,c,ÉTOFFE);m.boule((xx,.03+h*1.78,z),(.019,.005,.019),c,BOIS,14,5)
def threadreel(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for s in (-1,1):m.poutre((x+s*.104,.03,z-.045),(x+s*.104,.185,z-.045),.013,c,BOIS)
 m.poutre((x-.104,.185,z-.045),(x+.104,.185,z-.045),.010,c,BOIS)
 for i in range(3):xx=x+(i-1)*.061;m.fut((xx,.09,z),(xx,.145,z),.023,.023,t,ÉTOFFE,16);m.boule((xx,.09,z),(.031,.01,.031),c,BOIS,14,6);m.boule((xx,.145,z),(.030,.010,.030),c,BOIS,14,6);m.poutre((xx,.03,z),(xx,.09,z),.007,c,BOIS)
def quillcase(m,x,z,c,t,seed):
 box(m,(x,.017,z),(.25,.034,.15),c)
 for s in (-1,1):box(m,(x+s*.118,.05,z),(.018,.064,.15),c);box(m,(x,.05,z+s*.068),(.22,.064,.016),c)
 for i in range(2):zz=z+(i-.5)*.045;m.poutre((x-.095,.047,zz),(x+.08,.047,zz),.007,t,BOIS);m.boule((x+.05,.052,zz),(.047,.006,.014),t,ÉTOFFE,14,5)
 box(m,(x,.083,z-.055),(.25,.015,.04),c)
def cairnboard(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.24,.03,.17),c)
 for i in range(3):xx=x+(i-1)*.066;h=.02+.004*((i+seed)%3);m.boule((xx,.03+h,z),(.027,h,.028),t,GRÈS,14,7);m.boule((xx,.03+2*h+.014,z),(.021,.014,.021),c,GRÈS,12,6);m.boule((xx,.03+2*h+.035,z),(.014,.007,.015),t,GRÈS,12,5)
def paintedeggs(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for i in range(6):
  xx=x+(i%3-1)*.067;zz=z+(i//3-.5)*.067;m.boule((xx,.070,zz),(.026,.04,.027),t if i%2 else c,BOIS,16,8)
  for k in range(6):a=k*tau/6;m.boule((xx+.025*cos(a),.070,zz+.025*sin(a)),(.005,.007,.005),c if i%2 else t,BOIS,8,4)
def herbbox(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.24,.03,.17),c)
 for s in (-1,1):box(m,(x+s*.113,.04,z),(.015,.05,.17),c);box(m,(x,.04,z+s*.078),(.22,.05,.015),c)
 for i in range(5):xx=x+(i-2)*.037;m.poutre((xx,.034,z-.056),(xx+.018,.062,z+.054),.005,c,BOIS);m.boule((xx+.014,.057,z+.03),(.012,.008,.024),t,ÉTOFFE,10,5)
def rollcrate(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.18),c)
 for s in (-1,1):box(m,(x+s*.118,.039,z),(.015,.048,.18),c)
 for i in range(3):xx=x+(i-1)*.065;r=.025+.002*((seed+i)%3);m.fut((xx,.03+r,z-.066),(xx,.03+r,z+.066),r,r,t,ÉTOFFE,16);m.fut((xx,.03+r,z-.012),(xx,.03+r,z+.012),r+.004,r+.004,c,BOIS,16)
def lanterncradle(m,x,z,c,t,seed):
 box(m,(x,.016,z),(.18,.032,.17),c);box(m,(x,.045,z),(.12,.026,.10),t)
 for sx in (-1,1):
  for sz in (-1,1):m.poutre((x+sx*.047,.058,z+sz*.041),(x+sx*.047,.212,z+sz*.041),.010,c,BOIS)
 box(m,(x,.215,z),(.12,.025,.10),c);m.boule((x,.113,z),(.029,.055,.029),t,ÉTOFFE,16,8)
def dishdrainer(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(5):xx=x+(i-2)*.043;m.poutre((xx,.028,z-.055),(xx,.11,z-.035),.009,c,BOIS)
 for i in range(3):xx=x+(i-1)*.057;tour(m,(xx,.028,z+.03),[(0,.025),(.018,.033),(.052,.034),(.055,.027),(.018,.022)],t,ÉMAIL,16,boucher=False)
def blockcase(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for s in (-1,1):box(m,(x+s*.118,.045,z),(.015,.06,.17),c);box(m,(x,.045,z+s*.077),(.22,.06,.015),c)
 for i in range(6):xx=x+(i%3-1)*.065;zz=z+(i//3-.5)*.06;h=.025+.005*((i+seed)%3);box(m,(xx,.03+h*.5,zz),(.048,h,.045),t if i%2 else c)
F={f.__name__:f for f in (flourpouch,threadreel,quillcase,cairnboard,paintedeggs,herbbox,rollcrate,lanterncradle,dishdrainer,blockcase)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('flourpouch','dishdrainer','paintedeggs') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV10'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
