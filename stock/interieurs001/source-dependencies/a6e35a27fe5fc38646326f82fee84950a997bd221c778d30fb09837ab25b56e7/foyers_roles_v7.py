"""V7 original domestic compositions: role-specific combinations of new props, no address allocation."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v2 import boot,coil,canteen,mini_luggage,spoon,birdhouse,badge,comb,dried,potstand,small_lyre,lanternstand,pegframe
from foyers_roles_v3 import bridge,woodtokens,foldedmap,swatches,writingkit,bedroll,lidded,bookrest,bootbrush,palettepaint
from foyers_roles_v4 import smallpail,pictureframe,basketcover,cakeboard,needlecase,trailmarkers
from foyers_roles_v5 import repairbox,teatray,travelpack,seedbasket,folio,mealboard,fruitboard,engravedtokens,clothdoll,washkit,lanternkit
from foyers_roles_v6 import hero as previous,handmill,woodhouse,perfumer,acornmarks,bouquetbox,laundrypins,puzzleboard,leafpress,canteenrack,mealbell,sewingmeasure,ribbonrack,eggtray,starframe,breadcover,cupboardtoy
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
# Curated subdued plaster/wood/textile contrast, original dimensions and geometry.
P=(('775c49','c3ac91','5a4842','c8ac75','b9a082','e6d9c4'),('75716c','b7c1b2','4a6259','c3b487','94b1a2','e9e4d7'),('8d7069','c7aca0','6c505b','c0a682','c1a6b0','eedfd7'),('685e74','b5a8bf','534d77','bca987','9e92bc','e8dfe8'),('94795d','c3b18d','62543f','c4ac75','bcab7e','ecdfc8'),('6a727b','acb7c2','4d6278','b9af91','9bacca','e5e3e1'),('8c6750','c7a28b','70483f','c5a36d','b58c70','efdbcc'),('77795b','bdbea0','576448','bdac7a','a9b48c','ebe6cf'),('8d697a','c0a4ba','63495e','bda881','b19db7','eddfeb'),('7a675e','bfa99a','695a4d','bea687','b8a085','e9dfd4'))
def D(title,occupants,ritual,motif,pal,t,b,s,h,priv,w,d,bw):
 c=P[pal%len(P)];return R(title,occupants,ritual,c[4],motif,c,t,b,s,h,priv,w,d,bw)
ROLES=(
D('Maison des cuillères suspendues','Famille et une aïeule','Range cuillères à manche de bois près du pot de repas','cuillere',0,'treteaux','alcove','etagere','spoonrack','breadcover',1.72,.94,1.58),
D('Foyer de la petite balance domestique','Couple de jardiniers','Classe graines fictives sur une petite balance à plateaux, sans commerce','balance',1,'etabli','alcove','commode','seedscale','seedbasket',1.68,.94,1.55),
D('Appartement des boutons rangés','Jeune couturière','Conserve boutons de bois compartimentés et note ses modèles','bouton',2,'pied_central','montants','commode','buttoncase','sewingmeasure',1.34,.9,1.06),
D('Refuge des repères peints','Quatre compagnons','Compare petits jalons fictifs colorés, roule carte imaginaire et range paquet','repere',3,'etabli','montants','coffre','routeposts','travelpack',1.78,.94,1.22),
D('Maison des petits pains tressés','Parents et enfant','Prépare panier de pains tressés originaux et deux tasses','tresse',4,'treteaux','alcove','etagere','braidedbread','teatray',1.72,.94,1.58),
D('Appartement du carnet à ruban','Lecteur solitaire','Conserve carnet privé à ruban et petit encrier décoratif','ruban',5,'pied_central','montants','etagere','ribbonbook','folio',1.35,.90,1.07),
D('Foyer des petites lanternes de papier','Famille d’accueil','Décore lanternes de papier non éclairées et conserve un carnet de repas','lanterne',6,'treteaux','alcove','coffre','paperlantern','mealboard',1.72,.94,1.58),
D('Maison des bouquets secs','Couple de cultivateurs amateurs','Range fleurs et brins de paille dans petits vases, conserve rubans','paille',7,'etabli','alcove','etagere','dryarrangement','ribbonrack',1.70,.94,1.56),
D('Refuge du repose-bottes','Trois marcheurs','Nettoie bottes sur support suspendu avant de ranger outils et tissu','botte',8,'etabli','montants','coffre','bootrack','washkit',1.77,.94,1.23),
D('Maison du petit moule en bois','Famille de cuisiniers','Dispose deux moules de bois creux, petit pain et objets privés','moule',9,'treteaux','alcove','commode','breadmold','breadcover',1.72,.94,1.58),
D('Appartement des souvenirs suspendus','Jeune habitante','Expose objets en bois fictifs sur portique, range petit cahier','souvenir',8,'pied_central','montants','commode','keepsakerack','ribbonbook',1.35,.90,1.06),
D('Foyer des touches de couleur','Parents artistes amateurs','Dispose morceaux de craie de couleurs et petite plaque illustrative','craie',2,'etabli','alcove','coffre','chalktray','pictureframe',1.68,.94,1.57),
D('Maison du bol à triple anse','Deux proches et un enfant','Prépare vaisselle à réparer et tasses avant repas familial','anse',1,'treteaux','alcove','etagere','handlepots','mealboard',1.72,.94,1.58),
D('Refuge des filets de fruits','Guilde de quatre voyageurs','Accroche petits filets de fruits décoratifs et range paquets de route','filet',7,'etabli','montants','coffre','fruitnet','travelpack',1.78,.94,1.22),
D('Maison de la petite boîte à jeux','Couple se reposant','Conserve petites pièces rondes et boîte profonde à motifs décoratifs','jeu',3,'pied_central','baldaquin','commode','gamecase','puzzleboard',1.45,.94,1.56),
D('Foyer du pot à cuillères','Retraités et leurs proches','Transmet les cuillères de bois, prépare pain et objets de famille','cuillere',4,'treteaux','alcove','commode','spoonrack','breadmold',1.70,.94,1.57),
D('Maison du petit grain du soir','Couple d’apprentis cultivateurs','Pèse grains décoratifs sur balance, conserve fruits stylisés','graine',7,'etabli','alcove','etagere','seedscale','fruitboard',1.73,.94,1.57),
D('Refuge du nécessaire de réparation','Deux aventuriers','Range boutons, mesures et bottes réparées au retour','bouton',0,'etabli','montants','coffre','buttoncase','bootrack',1.76,.94,1.22),
D('Foyer du carnet aux jalons','Famille de guides fictifs','Examine petits repères de promenade et carnet de route','chemin',5,'treteaux','alcove','etagere','routeposts','ribbonbook',1.70,.94,1.57),
D('Maison du pain du partage','Famille et deux invités','Prépare tresse de pain, petit moule et portions à partager','tresse',6,'treteaux','alcove','commode','braidedbread','breadmold',1.78,.94,1.6),
D('Appartement du carnet d’atelier','Dessinatrice indépendante','Conserve carnet rubané et craies pour esquisses décoratives','dessin',2,'pied_central','montants','commode','ribbonbook','chalktray',1.37,.90,1.07),
D('Maison des lumières en papier','Couple de compagnons','Dispose lanternes de papier non actives et rubans de fête','papier',3,'treteaux','baldaquin','coffre','paperlantern','ribbonrack',1.67,.94,1.57),
D('Foyer du linge parfumé','Couple et grand-parent','Place herbes sèches et tissus propres sur plateau','fleur',1,'etabli','alcove','etagere','dryarrangement','laundrypins',1.69,.94,1.55),
D('Refuge des chaussures du retour','Quatre marcheurs','Nettoie les bottes et range deux sachets de voyage','retour',8,'etabli','montants','coffre','bootrack','travelpack',1.78,.94,1.22),
D('Maison du pain façonné','Couple et enfant','Range moules de table et panier décoratif des petites boules','moule',9,'treteaux','alcove','commode','breadmold','eggtray',1.70,.94,1.57),
D('Foyer de la mémoire des jours','Famille et invité','Suspend souvenirs fictifs et petits jetons de bois, ouvre carnet','memoire',2,'treteaux','alcove','coffre','keepsakerack','engravedtokens',1.72,.94,1.58),
D('Appartement des craies polies','Apprenti artiste','Trie craies décoratives et réserve un petit plateau de couleurs','couleur',5,'pied_central','montants','etagere','chalktray','palettepaint',1.35,.90,1.06),
D('Maison de la vaisselle cassée puis refaite','Couple soigneux','Examine anses de pots décoratifs et réserve outils de bois','pot',0,'etabli','alcove','commode','handlepots','repairbox',1.72,.94,1.56),
D('Refuge du panier de provisions','Guilde de voyageurs','Dispose filets de fruits et petites gourdes avant le départ','fruit',7,'treteaux','montants','etagere','fruitnet','canteenrack',1.78,.94,1.23),
D('Maison des pièces de la veillée','Deux parents et grand-parent','Trie boîte de jeu décorative, compose pièces et prépare tasses','piece',4,'treteaux','alcove','coffre','gamecase','puzzleboard',1.72,.94,1.58),
)
def role(idx):return ROLES[idx]
def spoonrack(m,x,z,c,t):
 box(m,(x,.018,z),(.23,.036,.16),c);m.poutre((x-.10,.03,z-.055),(x-.10,.25,z-.055),.014,c,BOIS);m.poutre((x+.10,.03,z-.055),(x+.10,.25,z-.055),.014,c,BOIS);m.poutre((x-.10,.25,z-.055),(x+.10,.25,z-.055),.016,c,BOIS)
 for i in range(4):
  xx=x+(i-1.5)*.045;m.poutre((xx,.09,z-.04),(xx,.24,z-.04),.009,t,BOIS);m.boule((xx,.073,z-.034),(.019,.032,.009),t,BOIS,14,7)
def seedscale(m,x,z,c,t):
 box(m,(x,.018,z),(.20,.036,.14),c);m.poutre((x,.035,z),(x,.23,z),.015,c,BOIS);m.poutre((x-.117,.22,z),(x+.117,.22,z),.011,t,LAITON)
 for s in (-1,1):
  xx=x+s*.098; m.poutre((xx,.218,z),(xx,.103,z),.005,t,LAITON);m.boule((xx,.10,z),(.066,.012,.066),t,LAITON,18,6);m.boule((xx,.119,z),(.028,.017,.024),c,BOIS,14,7)
def buttoncase(m,x,z,c,t):
 box(m,(x,.018,z),(.24,.036,.17),c)
 for s in (-1,1):box(m,(x+s*.111,.044,z),(.018,.056,.17),c);box(m,(x,.044,z+s*.076),(.22,.056,.018),c)
 for i in range(6):
  xx=x+(i%3-1)*.063;zz=z+(i//3-.5)*.07;m.boule((xx,.047,zz),(.025,.013,.025),t if i%2 else c,BOIS,14,7)
def routeposts(m,x,z,c,t):
 box(m,(x,.018,z),(.25,.036,.17),c)
 for i in range(4):
  xx=x+(i-1.5)*.052;zz=z+.025*(-1)**i;h=.12+.018*(i%3);m.poutre((xx,.036,zz),(xx,h,zz),.013,c,BOIS);box(m,(xx,h,zz),(.043,.034,.022),t)
def braidedbread(m,x,z,c,t):
 box(m,(x,.018,z),(.26,.036,.16),c)
 for s in (-1,1):
  for i in range(9):m.boule((x+(i-4)*.022,.066+.008*sin(i*1.65),z+s*.022*cos(i*1.65)),(.035,.032,.03),t,BOIS,16,8)
def ribbonbook(m,x,z,c,t):
 book(m,x,z,.23,c);box(m,(x,.040,z+.055),(.018,.012,.12),t,ÉTOFFE);m.poutre((x,.045,z+.105),(x+.025,.029,z+.13),.008,t,ÉTOFFE)
def paperlantern(m,x,z,c,t):
 box(m,(x,.015,z),(.17,.03,.16),c)
 for i in range(2):
  xx=x+(i-.5)*.075;m.boule((xx,.10+i*.019,z),(.036,.077,.037),t,ÉTOFFE,18,10);m.poutre((xx,.032,z),(xx,.18+i*.02,z),.006,c,BOIS)
  for yy in (.05,.16+i*.02):m.boule((xx,yy,z),(.031,.01,.031),c,BOIS,16,5)
def dryarrangement(m,x,z,c,t):
 box(m,(x,.015,z),(.21,.03,.17),c)
 for i in range(3):
  xx=x+(i-1)*.064; m.boule((xx,.055,z),(.026,.04,.027),t,ÉMAIL,16,8)
  for j in range(4):a=j*tau/4;m.poutre((xx,.088,z),(xx+.024*cos(a),.18+.013*j,z+.024*sin(a)),.004,c,BOIS);m.boule((xx+.024*cos(a),.18+.013*j,z+.024*sin(a)),(.011,.026,.01),t,ÉTOFFE,10,5)
def bootrack(m,x,z,c,t):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for i in (-1,1):m.poutre((x+i*.075,.03,z-.04),(x+i*.075,.19,z-.04),.014,c,BOIS);m.poutre((x+i*.075,.19,z-.04),(x+i*.075,.19,z+.035),.012,t,BOIS);m.boule((x+i*.055,.08,z+.02),(.040,.052,.059),t,ÉTOFFE,16,8)
def breadmold(m,x,z,c,t):
 for i in range(2):
  xx=x+(i-.5)*.12;box(m,(xx,.018,z),(.103,.036,.15),c)
  for s in (-1,1):box(m,(xx+s*.046,.050,z),(.014,.064,.15),t);box(m,(xx,.05,z+s*.068),(.09,.064,.014),t)
def keepsakerack(m,x,z,c,t):
 box(m,(x,.018,z),(.23,.036,.14),c)
 for i in (-1,1):m.poutre((x+i*.10,.034,z),(x+i*.10,.23,z),.012,c,BOIS)
 m.poutre((x-.10,.23,z),(x+.10,.23,z),.015,c,BOIS)
 for i in range(3):xx=x+(i-1)*.064;m.poutre((xx,.225,z),(xx,.154,z),.006,t,BOIS);m.boule((xx,.13,z),(.026,.034,.013),t if i%2 else c,BOIS,14,6)
def chalktray(m,x,z,c,t):
 box(m,(x,.018,z),(.24,.036,.15),c)
 for i in range(5):xx=x+(i-2)*.044;m.poutre((xx,.04,z-.052),(xx,.04,z+.052),.012,t if i%2 else c,GRÈS)
def handlepots(m,x,z,c,t):
 box(m,(x,.012,z),(.24,.024,.18),c)
 for s in (-1,1):
  xx=x+s*.061;tour(m,(xx,.024,z),[(0,.028),(.014,.042),(.049,.04),(.082,.029),(.085,.021),(.025,.020)],t,ÉMAIL,18,boucher=False)
  for i in range(8):a=i*pi/7;b=(i+1)*pi/7;m.poutre((xx+s*(.033+.022*sin(a)),.044+.023*cos(a),z),(xx+s*(.033+.022*sin(b)),.044+.023*cos(b),z),.007,c,BOIS)
def fruitnet(m,x,z,c,t):
 box(m,(x,.012,z),(.23,.024,.17),c)
 for s in (-1,1):
  xx=x+s*.058;m.boule((xx,.064,z),(.057,.042,.058),t,ÉTOFFE,18,8)
  for k in range(6):a=k*tau/6;m.poutre((xx+.04*cos(a),.032,z+.04*sin(a)),(xx,.119,z),.004,c,ÉTOFFE)
def gamecase(m,x,z,c,t):
 box(m,(x,.018,z),(.25,.036,.16),c)
 for s in (-1,1):box(m,(x+s*.119,.041,z),(.018,.048,.16),c);box(m,(x,.041,z+s*.071),(.22,.048,.018),c)
 for i in range(6):xx=x+(i%3-1)*.063;zz=z+(i//3-.5)*.064;m.boule((xx,.061,zz),(.020,.025,.02),t if i%2 else c,BOIS,14,6)
F={f.__name__:f for f in (spoonrack,seedscale,buttoncase,routeposts,braidedbread,ribbonbook,paperlantern,dryarrangement,bootrack,breadmold,keepsakerack,chalktray,handlepots,fruitnet,gamecase)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t)
 cup(m,a,z,pal.contraste) if kind in ('spoonrack','braidedbread','breadmold','handlepots','fruitnet') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV7'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
