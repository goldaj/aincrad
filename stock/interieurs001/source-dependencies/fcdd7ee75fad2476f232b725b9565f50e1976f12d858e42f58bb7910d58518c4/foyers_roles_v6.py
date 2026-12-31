"""Original V6 household scenes. New prop silhouettes, no address selection."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v2 import boot,coil,canteen,mini_luggage,spoon,birdhouse,badge,comb,dried,potstand,small_lyre,lanternstand,pegframe
from foyers_roles_v3 import bridge,woodtokens,foldedmap,swatches,writingkit,bedroll,lidded,bookrest,bootbrush,palettepaint
from foyers_roles_v4 import smallpail,pictureframe,basketcover,cakeboard,needlecase,trailmarkers
from foyers_roles_v5 import hero as previous,repairbox,teatray,travelpack,seedbasket,folio,mealboard,fruitboard,engravedtokens,clothdoll,washkit,lanternkit
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('80654f','bca78c','5d5743','bda870','a6a17b','e9dfc9'),('7f625d','c1a6a0','66506b','c3aa82','a488b4','efe0df'),('8a7c61','c5b794','5d6a52','c0ae76','a6bb9b','e8e3cc'),('756d73','b8b1be','514c72','b9ae87','9c9bbd','e5e0e9'),('846450','c5a187','795149','c7a773','c2997b','eddbc7'),('6a7774','acb7ac','4b6664','bda98b','8eaea9','e5e3d6'),('916b63','c5a79d','6e4d59','bca781','caaaac','eaddd7'),('6d665c','b6a992','565f4b','bda877','9caa85','e8dfc7'),('776b61','bbb0a1','586477','bda786','90a4bf','e5e0d7'),('7e6453','c1a691','624e3f','c4b08a','c2a073','ebdbc2'))
def D(title,occupants,ritual,motif,pal,t,b,s,h,priv,w,d,bw):
 c=P[pal%len(P)];return R(title,occupants,ritual,c[4],motif,c,t,b,s,h,priv,w,d,bw)
ROLES=(
D('Logis du moulin à main','Couple préparant le petit déjeuner','Moud les grains imaginaires dans un moulin de table; conserve récipient et linge','grain',0,'treteaux','alcove','commode','handmill','mealboard',1.72,.94,1.58),
D('Foyer des petites fenêtres de bois','Parents et enfant','Compose fenêtres miniatures et petits panneaux à peindre','fenetre',1,'etabli','alcove','coffre','woodhouse','clothdoll',1.64,.94,1.56),
D('Maison du carnet de parfum','Habitante qui aime collectionner','Range fioles bouchées et cahier d’odeurs imaginaires, préparation purement décorative','fiole',2,'pied_central','montants','etagere','perfumer','folio',1.35,.90,1.07),
D('Refuge des glands gravés','Deux guides de retour','Dépose bourse et petites marques de bois pour mémoriser le voyage','gland',3,'etabli','montants','coffre','acornmarks','travelpack',1.77,.93,1.22),
D('Maison de la tasse aux fleurs','Couple et grand-parent','Compose bouquet de fleurs imaginaires de table et deux tasses','fleur',4,'treteaux','alcove','commode','bouquetbox','teatray',1.76,.94,1.58),
D('Appartement des pinces de linge','Une jeune voyageuse','Range épingles, tissu et nécessaire couture après son retour','pince',5,'pied_central','montants','etagere','laundrypins','needlecase',1.38,.9,1.06),
D('Foyer du puzzle familial','Parents et deux enfants','Assemble petites pièces de bois décoratives sur tablette de jeu, sans mécanique','puzzle',6,'treteaux','alcove','coffre','puzzleboard','woodhouse',1.72,.94,1.57),
D('Maison des feuilles pressées','Deux botanistes amateurs','Range feuillets et feuilles stylisées dans presse de lecture','feuille',7,'etabli','alcove','etagere','leafpress','seedbasket',1.72,.94,1.57),
D('Refuge des gourdes alignées','Trois marcheurs','Rassemble gourdes et porte-gourdes de tissu avant départ','gourde',8,'etabli','montants','coffre','canteenrack','bedroll',1.78,.94,1.22),
D('Maison de la cloche du repas','Famille et invité','Dispose cloche de table et couverts pour annoncer repas fictif','cloche',9,'treteaux','alcove','commode','mealbell','mealboard',1.76,.94,1.58),
D('Appartement du tissu à mesurer','Habitant habile des mains','Dépose règle de couture, tissu et carnet, près du petit coffre','mesure',5,'pied_central','montants','commode','sewingmeasure','folio',1.35,.90,1.06),
D('Maison des nœuds de rubans','Deux amis et une enfant','Range rubans décoratifs sur piquets et conserve petit objet souvenir','ruban',6,'treteaux','alcove','coffre','ribbonrack','clothdoll',1.68,.94,1.56),
D('Foyer du petit panier d’œufs','Famille de trois','Réunit œufs en bois décoratifs, panier et service du matin','oeuf',0,'treteaux','alcove','etagere','eggtray','teatray',1.72,.94,1.58),
D('Refuge des cartes d’étoiles','Guilde de compagnons','Compare tableau abstrait d’étoiles et note les lieux imaginaires visités','etoile',3,'etabli','montants','coffre','starframe','foldedmap',1.79,.94,1.22),
D('Maison du petit pain couvert','Couple de lève-tôt','Range pain en panier avec couverture rabattue et deux portions','couvercle',4,'treteaux','alcove','commode','breadcover','mealboard',1.72,.93,1.56),
D('Appartement du moulin ancien','Habitante retraitée','Conserve moulin de table, vieux bol et souvenir d’un quartier fictif','moulin',9,'pied_central','montants','etagere','handmill','acornmarks',1.34,.9,1.08),
D('Maison des modèles de portes','Famille d’artisans','Examine maquettes de portes et couleurs de façade sans réplique canonique','porte',5,'etabli','alcove','coffre','woodhouse','pictureframe',1.68,.94,1.57),
D('Foyer des fioles du repos','Deux proches','Trie petits flacons décoratifs et serviette de toilette','fiole',2,'treteaux','alcove','commode','perfumer','washkit',1.70,.92,1.55),
D('Maison des glands et carnets','Couple de collecteurs de petits objets','Pose fruits de bois taillés et feuilles, garde un cahier illustré','gland',7,'treteaux','baldaquin','etagere','acornmarks','leafpress',1.66,.94,1.56),
D('Foyer du bouquet de bienvenue','Famille d’accueil','Compose fleurs stylisées et bol de fruits pour visiteurs','bouquet',6,'etabli','alcove','commode','bouquetbox','fruitboard',1.76,.94,1.58),
D('Appartement de la petite lessive','Colocataire indépendant','Sèche quelques tissus décoratifs sur petits supports, prépare paquet','linge',8,'pied_central','montants','commode','laundrypins','travelpack',1.35,.9,1.06),
D('Maison du plateau de petits chemins','Deux parents','Compose chemins en pièces de bois, prépare deux boissons imaginaires','ligne',1,'treteaux','alcove','coffre','puzzleboard','cupboardtoy',1.70,.94,1.57),
D('Refuge de l’herbier du retour','Trois compagnons de collecte','Conserve échantillons de feuilles stylisées et repères de promenade','herbier',7,'etabli','montants','etagere','leafpress','trailmarkers',1.76,.94,1.22),
D('Maison du voyageur lent','Couple de marcheurs retraités','Range les gourdes sur plateau et quelques souvenirs, prépare pain','gourde',0,'treteaux','alcove','commode','canteenrack','breadcover',1.74,.94,1.57),
D('Foyer du matin paisible','Deux proches et un enfant','Dispose petite cloche de table, pain, bols propres et carnet','matin',4,'treteaux','alcove','etagere','mealbell','folio',1.68,.94,1.56),
D('Maison de la toile à carreaux','Couturier amateur et sa conjointe','Plie étoffes et règle graduée abstraite, range petites pinces','carreau',8,'etabli','baldaquin','commode','sewingmeasure','laundrypins',1.76,.94,1.58),
D('Maison des rubans de fête','Famille et grand-parent','Conserve rubans, souvenirs et fleurs décoratives pour fêtes fictives','fete',6,'treteaux','alcove','coffre','ribbonrack','bouquetbox',1.70,.94,1.58),
D('Appartement du panier clair','Jeune habitant','Dépose petits œufs décoratifs et pain dans panier, range un carnet','panier',2,'pied_central','montants','etagere','eggtray','breadcover',1.35,.9,1.08),
D('Maison du tableau du soir','Couple d’investigateurs de ciel','Compose marques du ciel en bois avec notes, pas de carte réelle','ciel',3,'etabli','baldaquin','commode','starframe','lanternkit',1.7,.94,1.57),
D('Refuge des portions de route','Quatre compagnons','Prépare panier de pain avec couvercle, gourdes et objets privés','pain',9,'treteaux','montants','coffre','breadcover','canteenrack',1.78,.94,1.22),
)
def role(idx):return ROLES[idx]
def handmill(m,x,z,c,t):
    m.boule((x,.035,z),(.14,.035,.14),c,BOIS,24,8);m.boule((x,.09,z),(.13,.027,.13),t,GRÈS,24,8);m.boule((x,.139,z),(.125,.025,.125),c,GRÈS,24,8);m.poutre((x+.08,.15,z),(x+.08,.23,z),.018,t,BOIS)
def woodhouse(m,x,z,c,t):
    box(m,(x,.085,z),(.21,.17,.13),c);box(m,(x,.024,z+.07),(.054,.06,.02),t);box(m,(x-.064,.105,z+.07),(.048,.05,.02),t);box(m,(x+.064,.105,z+.07),(.048,.05,.02),t)
    for s in (-1,1):m.poutre((x+s*.125,.165,z),(x,.237,z),.031,t,BOIS);m.poutre((x+s*.125,.165,z-.06),(x,.237,z-.06),.031,t,BOIS)
    box(m,(x,.014,z),(.29,.028,.20),c)
def perfumer(m,x,z,c,t):
    box(m,(x,.012,z),(.25,.024,.20),c)
    for i in range(3):
        xx=x+(i-1)*.075;hh=.115+.018*i;m.boule((xx,hh*.42+.024,z),(.034,hh*.42,.034),t if i%2 else c,ÉMAIL,16,8);m.poutre((xx,hh*.71+.024,z),(xx,hh+.024,z),.018,c,BOIS)
def acornmarks(m,x,z,c,t):
    box(m,(x,.012,z),(.24,.024,.16),c)
    for i in range(5):
        xx=x+(i%3-1)*.066;zz=z+(i//3-.5)*.064;m.boule((xx,.056,zz),(.027,.032,.026),t,BOIS,14,7);m.boule((xx,.082,zz),(.03,.014,.028),c,BOIS,14,6)
def bouquetbox(m,x,z,c,t):
    box(m,(x,.04,z),(.21,.08,.14),c)
    for i in range(6):
        a=i*tau/6;xx=x+.08*cos(a);zz=z+.05*sin(a);h=.21+.025*(i%3);m.poutre((x,.075,z),(xx,h,zz),.007,c,BOIS)
        for k in range(5):
            b=k*tau/5;m.boule((xx+.025*cos(b),h,zz+.025*sin(b)),(.018,.012,.018),t,ÉTOFFE,12,5)
def laundrypins(m,x,z,c,t):
    box(m,(x,.035,z),(.22,.07,.17),t,ÉTOFFE)
    for i in range(5):
        xx=x+(i-2)*.04;m.poutre((xx,.075,z-.055),(xx,.075,z+.048),.014,c,BOIS);m.poutre((xx+.013,.075,z-.055),(xx+.013,.075,z+.048),.014,c,BOIS)
def puzzleboard(m,x,z,c,t):
    box(m,(x,.015,z),(.28,.03,.20),c)
    for i in range(8):
        xx=x+(i%4-1.5)*.056;zz=z+(i//4-.5)*.072;box(m,(xx,.041,zz),(.044,.022,.053),t if i%3 else c);m.boule((xx+.018,.043,zz),(.016,.011,.014),t if i%3 else c,BOIS,12,6)
def leafpress(m,x,z,c,t):
    for y in (.022,.083):box(m,(x,y,z),(.24,.035,.17),c)
    for xx in (x-.087,x+.087):m.poutre((xx,.038,z),(xx,.155,z),.012,t,BOIS);m.poutre((xx-.025,.145,z),(xx+.025,.145,z),.012,c,BOIS)
    for i in range(3):box(m,(x,.045+i*.009,z),(.20-i*.008,.009,.145),t,ÉTOFFE)
def canteenrack(m,x,z,c,t):
    box(m,(x,.025,z),(.25,.05,.17),c)
    for i in range(3):m.boule((x+(i-1)*.07,.10,z),(.032,.055,.028),t if i%2 else c,ÉMAIL,16,8);m.poutre((x+(i-1)*.07,.145,z),(x+(i-1)*.07,.174,z),.016,c,BOIS)
def mealbell(m,x,z,c,t):
    box(m,(x,.016,z),(.18,.032,.17),c)
    tour(m,(x,.034,z),[(0,.066),(.018,.060),(.091,.041),(.109,.022),(.117,.016)],t,LAITON,32,boucher=False)
    m.boule((x,.167,z),(.018,.020,.018),c,BOIS,16,6)
def sewingmeasure(m,x,z,c,t):
    box(m,(x,.022,z),(.24,.044,.16),t,ÉTOFFE)
    box(m,(x,.056,z-.04),(.24,.025,.03),c)
    for i in range(9):m.poutre((x+(i-4)*.021,.070,z-.049),(x+(i-4)*.021,.070,z-.034),.003,t,BOIS)
def ribbonrack(m,x,z,c,t):
    box(m,(x,.019,z),(.24,.038,.17),c)
    for i in range(4):
        xx=x+(i-1.5)*.055;m.poutre((xx,.038,z),(xx,.18,z),.012,c,BOIS);m.boule((xx,.086,z),(.025,.038,.025),t,ÉTOFFE,16,8);m.poutre((xx,.09,z+.02),(xx+.01,.065,z+.065),.011,t,ÉTOFFE)
def eggtray(m,x,z,c,t):
    box(m,(x,.02,z),(.25,.04,.16),c)
    for i in range(6):m.boule((x+(i%3-1)*.071,.078,z+(i//3-.5)*.073),(.026,.039,.028),t,BOIS,16,8)
def starframe(m,x,z,c,t):
    box(m,(x,.016,z),(.28,.032,.19),c)
    for i in range(7):
        xx=x+(i%4-1.5)*.055;zz=z+(i//4-.5)*.06;m.boule((xx,.054,zz),(.018,.026,.018),t,LAITON,14,6)
        if i:m.poutre((xx,.037,zz),(x,.037,z),.006,t,BOIS)
def breadcover(m,x,z,c,t):
    box(m,(x,.018,z),(.26,.036,.18),c)
    for i in range(2):m.boule((x+(i-.5)*.095,.072,z),(.057,.041,.067),t,BOIS,18,8)
    box(m,(x,.12,z-.04),(.25,.02,.08),c,ÉTOFFE)
def cupboardtoy(m,x,z,c,t):
    box(m,(x,.07,z),(.14,.14,.08),c);box(m,(x,.14,z+.006),(.16,.02,.10),t);box(m,(x,.071,z+.045),(.10,.10,.01),t)
F={f.__name__:f for f in (handmill,woodhouse,perfumer,acornmarks,bouquetbox,laundrypins,puzzleboard,leafpress,canteenrack,mealbell,sewingmeasure,ribbonrack,eggtray,starframe,breadcover,cupboardtoy)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
    if kind not in F:return previous(m,kind,pal,seed,w,d)
    c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15)
    F[kind](m,-a,0,c,t);cup(m,a,z,pal.contraste) if kind in ('handmill','mealbell','breadcover','eggtray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
    kind=kind or r.hero;name='RecitV6'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12]
    d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
    from mobilier_variantes import signature_structure
    q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
