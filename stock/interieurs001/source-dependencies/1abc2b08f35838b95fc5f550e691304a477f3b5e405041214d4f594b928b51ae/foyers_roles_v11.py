"""V11 role catalogue: domestic rituals plus ten new original prop forms.
Uses prior archived V8 detailing and exact tronc; no address selection."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v10 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('825f4b','c3aa90','5d4940','beaa7e','baa18b','e9ddca'),('707f74','b5c1b2','4e655a','bfaa84','96b39c','e4e6d5'),('8d7071','c6aaa7','684f5e','c2a789','c2a2b0','eddfdf'),('74647e','b8aac4','574872','bda883','a89abf','e8dfea'),('957656','c3ac86','6c543e','c5a970','bfa573','ede1cb'),('6a7680','b3bcc5','53617a','b8ab85','9eabc5','e5e3df'),('906b57','c5a78d','6f4f40','c1a575','c6a188','eddccc'),('7c805e','bdc0a3','57654a','bda979','a6b588','e9e7d2'),('88677f','c4a5bc','664f68','c0a68a','b7a0bd','ecdfe9'),('7b6d62','b7aaa0','5e544c','bca78a','b6a08d','e9ded6'))
DATA=(
('Maison du moulin de cuisine à bol','Parents et grand-parent','Réalise préparation fictive sur moulin à bol et réserve de grain','mortarboard','grainjars',2),
('Foyer du petit cadre à broche','Couple de couturiers amateurs','Dispose broches de tissu décoratives sur cadre','broochpanel','embroidery',1),
('Appartement des lettres à ruban noué','Habitante qui aime écrire','Range lettres fictives ficelées dans plateau à couvercle','letterbundle','quillcase',0),
('Refuge des repères aux pierres rondes','Quatre compagnons','Compose repères fictifs de marche et petits souvenirs de bois','stonepath','cairnboard',3),
('Maison de la petite figurine de chat','Parents et enfant','Conserve figurines de bois décoratives et jouets réparés','catfigurine','toycart',2),
('Foyer du panier à pommes de bois','Couple de jardiniers amateurs','Range fruits de bois stylisés et deux petites portions','applecrate','fruitboard',1),
('Refuge des petits anneaux de voyage','Trois marcheurs','Rassemble petits anneaux de bois et liens décoratifs','ringboard','routeposts',3),
('Appartement de la coupelle à bijoux fictifs','Jeune habitante','Pose broche et anneaux décoratifs, conserve un carnet','keepsakedish','notechest',0),
('Maison du bol et de la cruche claire','Famille et deux amis','Prépare eau fictive et petites tasses sur planche','pitchertray','dishdrainer',2),
('Foyer des petites cases du jeu du soir','Couple et enfant','Assemble pièces colorées dans plateau de jeu décoratif','slottedgame','puzzleboard',2),
('Maison du mortier des graines douces','Couple de retraités','Réunit grains décoratifs et bol de bois pour préparation','mortarboard','flourpouch',1),
('Appartement de l’étui à petites broches','Apprentie couturière','Range broches et petite étoffe de travail','broochpanel','mendingboard',0),
('Maison des lettres d’un compagnon','Famille et invité','Rassemble lettres de mémoire et cachets fictifs','letterbundle','signetdesk',2),
('Refuge de la tablette des chemins de pierre','Guilde de jeunes voyageurs','Compose petits repères fictifs sur planche et carnet','stonepath','routeframe',3),
('Foyer du petit chat de bois et des rubans','Parents et deux enfants','Décore figurines de bois et couronne de tissu','catfigurine','festoon',2),
('Appartement du panier de pommes claires','Jeune habitant','Dispose fruits stylisés et bol de repas','applecrate','dishstack',0),
('Maison des anneaux du seuil','Parents et grand-parent','Range anneaux de bois et cordons de tissu décoratifs','ringboard','drawstringbag',2),
('Foyer du souvenir en coupelle','Couple de promeneurs','Dépose objets de mémoire fictifs et petits jetons','keepsakedish','acornmarks',1),
('Maison de la cruche de bienvenue','Famille et deux visiteurs','Prépare cruche décorative et tasses pour visiteurs','pitchertray','teatray',2),
('Appartement du plateau à cases habitables','Apprenti artiste','Trie petits blocs abstraits et carnet de dessin','slottedgame','chalktray',0),
('Foyer du petit bol de cuisine rustique','Famille de trois','Réunit bol de préparation et pain fictif','mortarboard','breadmold',2),
('Maison du cadre à broches de la veillée','Deux proches et ami','Dispose broches, linge et petites lettres familiales','broochpanel','letterbundle',1),
('Refuge des nouvelles attachées','Trois compagnons','Trie lettres fictives attachées dans plateau de voyage','letterbundle','rollcrate',3),
('Maison des pierres de souvenir','Couple de retraités','Compose repères en petites pierres décoratives à garder','stonepath','keepsakedish',1),
('Appartement du chat sur la planche','Jeune voyageuse','Conserve petite figurine de chat et jouet de bois','catfigurine','clothdoll',0),
('Maison du panier de fruits du retour','Famille et un invité','Dispose fruits de bois et paniers de provisions','applecrate','lunchbasket',2),
('Refuge des anneaux pour les sacs','Quatre compagnons','Rassemble boucles de bois décoratives et petits sacs de tissu','ringboard','travelpack',3),
('Maison de la coupelle des aïeux','Parents et grand-parent','Conserve objets privés en coupelle décorative et coffret','keepsakedish','tokenchest',2),
('Foyer de la cruche et du bol du matin','Couple et visiteur','Dispose cruche, bol et tasses mises à sécher','pitchertray','cupstand',1),
('Maison du plateau de jeu en famille','Parents et jeune enfant','Compose cases de jeu décoratif, garde petits blocs','slottedgame','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def mortarboard(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.17),c);tour(m,(x,.028,z),[(0,.046),(.02,.068),(.075,.074),(.081,.061),(.03,.033)],t,GRÈS,24,boucher=False);m.poutre((x-.04,.062,z),(x+.065,.143,z),.019,c,BOIS);m.boule((x+.056,.136,z),(.028,.03,.027),c,BOIS,14,7)
def broochpanel(m,x,z,c,t,seed):
 box(m,(x,.016,z),(.24,.032,.17),c);box(m,(x,.039,z),(.20,.015,.14),t,ÉTOFFE)
 for i in range(5):xx=x+(i%3-1)*.056;zz=z+(i//3-.5)*.064;m.boule((xx,.056,zz),(.019,.011,.019),c,LAITON,14,6);m.poutre((xx-.015,.06,zz),(xx+.015,.06,zz),.006,t,BOIS)
def letterbundle(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.24,.026,.17),c)
 for i in range(4):box(m,(x,.033+i*.008,z),(.17-.006*i,.008,.102+.004*i),t,ÉTOFFE)
 for s in (-1,1):m.poutre((x+s*.037,.066,z-.052),(x+s*.037,.066,z+.052),.005,c,ÉTOFFE)
 m.boule((x,.074,z),(.017,.006,.017),c,LAITON,14,5)
def stonepath(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for i in range(6):xx=x+(i%3-1)*.066;zz=z+(i//3-.5)*.070;m.boule((xx,.045,zz),(.022,.015,.025),t,GRÈS,14,7)
 for i in range(4):m.poutre((x+(i-1.5)*.043,.034,z-.05),(x+(i-1.5)*.043,.034,z+.05),.004,c,BOIS)
def catfigurine(m,x,z,c,t,seed):
 m.boule((x,.059,z),(.052,.059,.044),c,BOIS,18,8);m.boule((x,.135,z),(.039,.036,.034),c,BOIS,16,8)
 for s in (-1,1):m.poutre((x+s*.023,.154,z),(x+s*.032,.191,z),.013,t,BOIS);m.boule((x+s*.028,.02,z+.035),(.021,.02,.026),t,BOIS,12,6)
 m.courbe([(x-.04,.021,z-.03),(x-.075,.026,z-.055),(x-.105,.055,z-.014)],.011,c,BOIS,7)
def applecrate(m,x,z,c,t,seed):
 box(m,(x,.016,z),(.25,.032,.17),c)
 for s in (-1,1):box(m,(x+s*.117,.043,z),(.015,.055,.17),c);box(m,(x,.043,z+s*.078),(.22,.055,.015),c)
 for i in range(5):xx=x+(i%3-1)*.063;zz=z+(i//3-.5)*.07;m.boule((xx,.065,zz),(.030,.033,.031),t if i%2 else c,BOIS,16,8);m.poutre((xx,.095,zz),(xx+.006,.11,zz),.005,c,BOIS)
def ringboard(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for i in range(3):
  xx=x+(i-1)*.065
  for k in range(16):a=k*tau/16;b=(k+1)*tau/16;m.poutre((xx+.025*cos(a),.044,z+.025*sin(a)),(xx+.025*cos(b),.044,z+.025*sin(b)),.007,t,BOIS)
def keepsakedish(m,x,z,c,t,seed):
 tour(m,(x,-.002,z),[(0,.055),(.018,.09),(.045,.097),(.052,.084),(.028,.048)],t,ÉMAIL,24,boucher=False)
 for i in range(3):a=i*tau/3;m.boule((x+.036*cos(a),.051,z+.036*sin(a)),(.015,.014,.015),c,BOIS,14,6)
def pitchertray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.23,.024,.17),c);tour(m,(x-.025,.022,z),[(0,.038),(.018,.053),(.084,.048),(.126,.031),(.137,.033),(.137,.024),(.032,.025)],t,ÉMAIL,22,boucher=False)
 for i in range(8):a=i*pi/8;b=(i+1)*pi/8;m.poutre((x+.018+.023*sin(a),.109+.036*cos(a),z),(x+.018+.023*sin(b),.109+.036*cos(b),z),.007,c,BOIS)
def slottedgame(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for i in range(4):xx=x+(i-1.5)*.054;box(m,(xx,.037,z),(.042,.014,.14),t if i%2 else c)
 for i in range(7):xx=x+(i%4-1.5)*.054;zz=z+(i//4-.5)*.064;m.boule((xx,.057,zz),(.017,.014,.017),c if i%2 else t,BOIS,12,6)
F={f.__name__:f for f in (mortarboard,broochpanel,letterbundle,stonepath,catfigurine,applecrate,ringboard,keepsakedish,pitchertray,slottedgame)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('mortarboard','applecrate','pitchertray') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV11'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
