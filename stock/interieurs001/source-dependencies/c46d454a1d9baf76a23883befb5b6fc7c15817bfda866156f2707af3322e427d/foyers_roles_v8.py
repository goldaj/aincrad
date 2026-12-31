"""V8 role catalogue: daily rituals supported by independently authored prop forms."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v2 import boot,coil,canteen,mini_luggage,spoon,birdhouse,badge,comb,dried,potstand,small_lyre,lanternstand,pegframe
from foyers_roles_v3 import bridge,woodtokens,foldedmap,swatches,writingkit,bedroll,lidded,bookrest,bootbrush,palettepaint
from foyers_roles_v4 import smallpail,pictureframe,basketcover,cakeboard,needlecase,trailmarkers
from foyers_roles_v5 import repairbox,teatray,travelpack,seedbasket,folio,mealboard,fruitboard,engravedtokens,clothdoll,washkit,lanternkit
from foyers_roles_v6 import handmill,woodhouse,perfumer,acornmarks,bouquetbox,laundrypins,puzzleboard,leafpress,canteenrack,mealbell,sewingmeasure,ribbonrack,eggtray,starframe,breadcover,cupboardtoy
from foyers_roles_v7 import hero as previous,spoonrack,seedscale,buttoncase,routeposts,braidedbread,ribbonbook,paperlantern,dryarrangement,bootrack,breadmold,keepsakerack,chalktray,handlepots,fruitnet,gamecase
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('7d6346','c1a68b','5b4b37','c2a876','b7a283','ebddc9'),('7c6f73','b8a7ae','604f68','c0a789','ae9ab8','e9dfe4'),('866b5b','c5ae96','654f3d','bfa77b','bfa78f','efe3d5'),('687b73','b1bdac','4b6355','bbb085','91ae91','e5e7d2'),('6a6573','b7aabd','544b74','bca687','a299bb','e9e2ec'),('8f6c60','c5ab95','6c4d46','c4a873','c3a09b','efded3'),('77785d','b8bca0','59664d','beab77','a4b18b','e9e7d3'),('6e737a','b1bbc4','4d5c79','b7aa8a','9ba8c9','e5e3e3'),('8c6e4f','c3ac88','6a553f','bfa66f','baa175','eadfcb'),('8a6c76','c0aab9','665063','bca784','b29eb0','ece0e7'))
def D(title,occupants,ritual,motif,pal,t,b,s,h,priv,w,d,bw):
 c=P[pal%len(P)];return R(title,occupants,ritual,c[4],motif,c,t,b,s,h,priv,w,d,bw)
ROLES=(
D('Maison du petit cachet de famille','Couple et enfant','Prépare cachet fictif décoratif et lettre, conserve une boîte privée','cachet',0,'treteaux','alcove','commode','signetdesk','notechest',1.72,.94,1.58),
D('Foyer du rouet miniature','Deux couturières amateurs','Range une maquette de rouet non mécanique et fil de tissu','roue',1,'etabli','alcove','etagere','needlewheel','mendingboard',1.72,.94,1.55),
D('Appartement des cordons de couleur','Jeune habitante','Assemble cordons colorés tendus sur petit cadre décoratif','corde',2,'pied_central','montants','commode','stringframe','ribbonbook',1.35,.90,1.06),
D('Maison de la petite salière de bois','Famille avec grand-parent','Prépare salière compartimentée décorative et service du matin','sel',3,'treteaux','alcove','etagere','saltbox','lunchbasket',1.72,.94,1.58),
D('Foyer du chariot de l’enfant','Parents et enfant','Répare jouet chariot, range pièces et souvenirs','jouet',4,'etabli','alcove','coffre','toycart','clothdoll',1.70,.94,1.57),
D('Maison des carreaux fleuris','Couple d’artisans retraités','Dispose carreaux décoratifs à motif floral, garde échantillon de couleur','carreau',5,'treteaux','alcove','etagere','tiletray','flowerpress',1.70,.94,1.57),
D('Refuge des feuilles du trajet','Trois aventuriers','Précautionne fleurs stylisées dans presse de souvenir, range cartes','fleur',6,'etabli','montants','coffre','flowerpress','routeposts',1.78,.94,1.22),
D('Appartement des points repris','Habitante qui entretient ses vêtements','Répare étoffe sur planche et replie linge propre','couture',7,'pied_central','montants','commode','mendingboard','buttoncase',1.35,.9,1.08),
D('Refuge du panier de midi','Quatre compagnons','Prépare petit panier des portions de route et range gourdes','panier',8,'etabli','montants','coffre','lunchbasket','canteenrack',1.80,.94,1.22),
D('Maison des nouvelles mises de côté','Deux proches et invité','Range billets de mémoire dans coffret domestique et prépare tasse','note',9,'treteaux','alcove','commode','notechest','signetdesk',1.72,.94,1.58),
D('Foyer du cachet posé','Deux guides retraités','Conserve petit tampon abstrait et carte fictive de promenade','cachet',3,'treteaux','alcove','commode','signetdesk','routeposts',1.70,.94,1.56),
D('Appartement de la bobine claire','Apprenti textile','Range mini roue et quelques bobines, prépare petite lettre','fil',1,'pied_central','montants','etagere','needlewheel','ribbonbook',1.35,.9,1.07),
D('Maison du petit cadre de trame','Couple recevant un proche','Compose motifs de cordons décoratifs, conserve linge plié','trame',2,'etabli','baldaquin','coffre','stringframe','mendingboard',1.70,.94,1.58),
D('Foyer de la boîte du goûter','Parents et deux enfants','Prépare petite boîte de provisions décoratives et portions pour tous','portion',8,'treteaux','alcove','etagere','saltbox','lunchbasket',1.76,.94,1.60),
D('Maison de la charrette miniature','Parents et enfant rêveur','Assemble chariot de bois miniature, range panneau et pièces','charrette',0,'etabli','alcove','coffre','toycart','woodhouse',1.70,.94,1.57),
D('Appartement de la terre à motifs','Apprentie céramiste','Conserve quelques carreaux fictifs décoratifs et planche de motifs','motif',5,'pied_central','montants','etagere','tiletray','chalktray',1.36,.90,1.06),
D('Maison des feuilles et couleurs','Couple d’amateurs de peinture','Presse feuilles stylisées et prépare échantillon chromatique','feuille',6,'etabli','alcove','etagere','flowerpress','tiletray',1.70,.94,1.57),
D('Refuge des vestes entretenues','Trois équipiers','Répare tissu, range boutons et préparatifs de route','veste',7,'etabli','montants','coffre','mendingboard','travelpack',1.78,.94,1.23),
D('Maison du panier pour demain','Famille et deux voyageurs','Prépare panier de route et boîte de service, range notes','depart',8,'treteaux','alcove','commode','lunchbasket','notechest',1.78,.94,1.6),
D('Foyer du carnet secret','Deux amis','Glisse notes fictives dans boîte à couvercle et garde petit cachet','carnet',9,'treteaux','alcove','commode','notechest','ribbonbook',1.70,.94,1.55),
D('Maison des petits dessins cachetés','Parents et enfant','Dispose cachet fictif, plaque de dessin et cahier d’apprentissage','dessin',2,'etabli','alcove','coffre','signetdesk','chalktray',1.72,.94,1.58),
D('Foyer de la bobine du soir','Couple de réparateurs amateurs','Range fils et rouleau de tissu prêt pour la veillée','bobine',9,'treteaux','baldaquin','commode','needlewheel','mendingboard',1.70,.94,1.57),
D('Maison des cordons noués','Deux proches et invité','Compose motif de cordons, conserve petit panier de linge','noeud',4,'etabli','alcove','etagere','stringframe','laundrypins',1.72,.94,1.57),
D('Appartement de la portion du soir','Jeune voyageur','Dispose boîte de sel décoratif, bol et carnet avant repos','sel',3,'pied_central','montants','etagere','saltbox','mealboard',1.35,.90,1.07),
D('Foyer du chariot de mémoire','Couple retraité','Conserve jouet chariot de voyage avec petits souvenirs de bois','souvenir',0,'treteaux','alcove','commode','toycart','acornmarks',1.70,.94,1.57),
D('Maison des motifs de carreaux du jour','Famille d’artisans amateurs','Associe carreaux de couleur imaginaire et notes de fabrication','terre',5,'etabli','alcove','etagere','tiletray','notechest',1.72,.94,1.58),
D('Appartement des feuilles entre pages','Lectrice et promeneuse','Presse feuilles décoratives, range petits livres et tasse','page',6,'pied_central','montants','etagere','flowerpress','folio',1.35,.90,1.08),
D('Foyer de la couture de voyage','Deux guides et un invité','Répare tissus et corde, range paniers avant départ','linge',7,'etabli','montants','coffre','mendingboard','stringframe',1.76,.94,1.23),
D('Maison des paniers du retour','Famille accueillant deux voisins','Range petit panier de provisions et les tasses de la table','accueil',8,'treteaux','alcove','commode','lunchbasket','teatray',1.78,.94,1.59),
D('Refuge du coffre des souvenirs privés','Guilde de compagnons','Classe billets, cachets fictifs et petits souvenirs dans coffrets','memoire',1,'etabli','montants','coffre','notechest','signetdesk',1.78,.94,1.22),
)
def role(idx):return ROLES[idx]
def signetdesk(m,x,z,c,t):
 box(m,(x,.015,z),(.23,.030,.17),c);box(m,(x-.045,.037,z+.025),(.132,.012,.09),t,ÉTOFFE)
 m.boule((x+.056,.045,z-.037),(.030,.022,.030),t,LAITON,18,8);m.poutre((x+.056,.063,z-.037),(x+.056,.137,z-.037),.017,c,BOIS);m.boule((x+.056,.144,z-.037),(.028,.018,.028),c,BOIS,14,7)
def needlewheel(m,x,z,c,t):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for s in (-1,1):m.poutre((x+s*.065,.03,z),(x+s*.065,.13,z),.015,c,BOIS)
 for i in range(18):a=i*tau/18;b=(i+1)*tau/18;m.poutre((x+.088*cos(a),.145+.088*sin(a),z),(x+.088*cos(b),.145+.088*sin(b),z),.011,c,BOIS);m.poutre((x,.145,z),(x+.088*cos(a),.145+.088*sin(a),z),.005,t,BOIS)
 m.poutre((x-.013,.145,z-.045),(x-.013,.145,z+.052),.012,t,BOIS)
def stringframe(m,x,z,c,t):
 box(m,(x,.016,z),(.25,.032,.17),c)
 for s in (-1,1):box(m,(x+s*.112,.055,z),(.023,.055,.17),t);box(m,(x,.055,z+s*.073),(.20,.055,.024),t)
 for i in range(7):xx=x+(i-3)*.031;m.poutre((xx,.080,z-.068),(xx,.080,z+.068),.0045,c if i%2 else t,ÉTOFFE)
 for i in range(4):zz=z+(i-1.5)*.032;m.poutre((x-.107,.084,zz),(x+.107,.084,zz),.005,t,ÉTOFFE)
def saltbox(m,x,z,c,t):
 box(m,(x,.018,z),(.24,.036,.16),c)
 for s in (-1,1):box(m,(x+s*.110,.065,z),(.020,.094,.16),c);box(m,(x,.065,z+s*.07),(.22,.094,.020),c)
 box(m,(x,.06,z),(.012,.085,.14),t)
 for s in (-1,1):m.boule((x+s*.058,.045,z),(.037,.016,.045),t,GRÈS,18,6)
def toycart(m,x,z,c,t):
 box(m,(x,.066,z),(.19,.035,.126),c);box(m,(x-.075,.095,z),(.035,.025,.126),t)
 for s in (-1,1):
  for v in (-1,1):m.fut((x+s*.067,.04,z+v*.056),(x+s*.067,.04,z+v*.076),.039,.039,t,BOIS,16)
 m.poutre((x+.10,.075,z),(x+.147,.115,z),.012,c,BOIS)
def tiletray(m,x,z,c,t):
 box(m,(x,.016,z),(.25,.032,.17),c)
 for i in range(6):
  xx=x+(i%3-1)*.067;zz=z+(i//3-.5)*.067;box(m,(xx,.041,zz),(.058,.018,.058),t if i%2 else c,ÉMAIL)
  for k in range(4):a=k*tau/4;m.boule((xx+.011*cos(a),.053,zz+.011*sin(a)),(.007,.004,.007),t if i%2==0 else c,ÉMAIL,8,4)
def flowerpress(m,x,z,c,t):
 leafpress(m,x,z,c,t)
 for s in (-1,1):m.poutre((x+s*.04,.102,z),(x+s*.065,.12,z+.065),.005,c,BOIS);m.boule((x+s*.065,.12,z+.065),(.019,.007,.020),t,ÉTOFFE,12,5)
def mendingboard(m,x,z,c,t):
 box(m,(x,.014,z),(.27,.028,.18),c);folded_cloth(m,x,z,.22,.13,t,c,14)
 for s in (-1,1):m.poutre((x+s*.08,.079,z-.035),(x+s*.05,.079,z+.045),.006,c,BOIS)
def lunchbasket(m,x,z,c,t):
 basket(m,x,z,c)
 for s in (-1,1):m.boule((x+s*.046,.107,z),(.044,.045,.055),t,GRÈS,16,8)
 for i in range(12):a=i*pi/12;b=(i+1)*pi/12;m.poutre((x+.104*cos(a),.15+.095*sin(a),z),(x+.104*cos(b),.15+.095*sin(b),z),.010,c,BOIS)
def notechest(m,x,z,c,t):
 box(m,(x,.017,z),(.24,.034,.165),c)
 for s in (-1,1):box(m,(x+s*.111,.050,z),(.020,.07,.165),c);box(m,(x,.05,z+s*.073),(.22,.07,.020),c)
 for i in range(4):box(m,(x,.037+i*.009,z+(i-1.5)*.012),(.16,.009,.085),t,ÉTOFFE)
 box(m,(x,.09,z-.064),(.24,.018,.036),c)
F={f.__name__:f for f in (signetdesk,needlewheel,stringframe,saltbox,toycart,tiletray,flowerpress,mendingboard,lunchbasket,notechest)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t)
 # Add secondary detail on host, different geometry from hero. Keep inside tabletop.
 cup(m,a,z,pal.contraste) if kind in ('saltbox','lunchbasket','tiletray','notechest') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV8'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
