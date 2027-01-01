"""V17 natural neutral material families, ten original household prop shapes.
Retain V14 wall textile, V15 thin rugs and optional V17 soft bare-seat detail.
No external assets, no address selection."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v16 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('685c4d','c1b6a0','493f36','b49e7c','a18e76','ebe3d5'),('5c665d','b8bfb0','424841','b0a383','83998e','e4e6dd'),('785d52','c6b1a3','51453e','c1aa89','b28b84','eee1d9'),('655c70','c0bac8','484151','b8aa8e','a28db0','ece7ec'),('7d6a53','cabc9d','584b3a','c5ae7f','baa578','eee6d4'),('5a6673','b9c3c9','444e57','b9ae93','8da0b2','e9ece8'),('7c5e4d','c8b3a0','56453b','c3aa87','b98e77','efe2d6'),('656b50','bdc2aa','484d3c','b1aa81','a0a782','eae9d9'),('6a5a68','c7bbc4','4d404f','bfa99a','ae91ab','ede6e9'),('62584e','c0b4a7','453e38','b9a58d','a99b89','ebe2d9'))
DATA=(
('Maison du plat à petites boules de pain','Parents et grand-parent','Prépare boules de pain décoratives et service du repas','rollbowl','mealboard',2),
('Foyer du support à tissu cousu','Couple de couturiers amateurs','Dispose morceaux de tissu sur support et bobines de fil','seamboard','threadreel',1),
('Appartement du carnet et de la feuille sèche','Jeune habitante qui lit','Range petite feuille stylisée sur carnet privé','leafnotebook','leafmarkcase',0),
('Refuge des repères aux petites cabanes','Quatre compagnons','Compose repères fictifs de cabanes miniatures et carnet','hutmodels','millmodels',3),
('Maison du petit écureuil de bois','Parents et enfant','Conserve figurine d’écureuil stylisé et petits jouets','squirrelfigure','wheeltoy',2),
('Foyer du panier de fruits en tranches','Couple de jardiniers amateurs','Range fruits de bois stylisés et parts décoratives','sliceplate','orchardtray',1),
('Refuge du support à sacs et rouleaux','Trois marcheurs','Rassemble petits sacs et rouleaux liés avant départ','packcradle','parcelrack',3),
('Appartement du petit miroir décoratif','Habitante qui aime ranger','Pose miroir de métal non réflectif et peigne de bois','mirrorkit','groomtray',0),
('Maison du pot de cuisson décoratif','Famille et deux amis','Prépare marmite miniature non active et petite vaisselle','cookingpot','jugstand',2),
('Foyer de la boîte de petites pièces rondes','Couple et enfant','Trie pièces rondes de bois décoratives sur plateau','roundcase','wheelcase',2),
('Maison des boules de pain du matin','Couple de retraités','Réunit petits pains décoratifs et coupelles','rollbowl','breadcover',1),
('Appartement des coutures de fil clair','Apprentie couturière','Range tissus reprisés et broches de tissu','seamboard','broochpanel',0),
('Maison des carnets de feuilles de famille','Famille et invité','Range carnet fictif et feuilles stylisées','leafnotebook','letterbundle',2),
('Refuge de la tablette des petites cabanes fictives','Guilde de jeunes voyageurs','Compose maquettes de cabanes fictives et notes','hutmodels','routeframe',3),
('Foyer de l’écureuil et du jouet','Parents et deux enfants','Décore figurine d’écureuil et jouet de bois','squirrelfigure','toycart',2),
('Appartement des tranches de fruits en bois','Jeune habitant','Dispose fragments de fruits stylisés sur plat','sliceplate','dishstack',0),
('Maison des sacs sur berceau de bois','Parents et grand-parent','Range petits sacs et notes privées','packcradle','folio',2),
('Foyer du miroir décoratif et du peigne','Couple de promeneurs','Dépose miroir métallique opaque et peigne','mirrorkit','perfumer',1),
('Maison de la petite marmite des visiteurs','Famille et deux visiteurs','Dispose marmite miniature non active et tasses','cookingpot','teatray',2),
('Appartement des petits ronds de bois','Apprenti artiste','Trie pièces rondes décoratives et carnet de dessin','roundcase','chalktray',0),
('Foyer des petits pains partagés','Famille de trois','Pose petits pains décoratifs et portions à partager','rollbowl','lunchbasket',2),
('Maison du support de couture de la veillée','Deux proches et ami','Dispose support et fils sur tissu replié','seamboard','stringframe',1),
('Refuge des carnets d’herbes de route','Trois compagnons','Trie carnets fictifs et notes de route','leafnotebook','travelnotebook',3),
('Maison des cabanes de souvenir','Couple de retraités','Compose cabanes fictives miniatures et coupelle','hutmodels','memorytray',1),
('Appartement de l’écureuil miniature','Jeune voyageuse','Conserve figurine de bois et poupée textile','squirrelfigure','clothdoll',0),
('Maison du plat de fruits de la fête','Famille et un invité','Dispose fruits stylisés et panier de provisions','sliceplate','fruitbowls',2),
('Refuge des sacs posés pour demain','Quatre compagnons','Rassemble sacs de toile et petits paquets de voyage','packcradle','travelpack',3),
('Maison du miroir des aïeux','Parents et grand-parent','Conserve petit miroir décoratif et pièces de mémoire','mirrorkit','tokenchest',2),
('Foyer du pot et du vase du seuil','Couple et visiteur','Dispose marmite miniature et vase de feuilles au seuil','cookingpot','leafvase',1),
('Maison des petits ronds du jeu d’enfant','Parents et jeune enfant','Range pièces rondes et blocs de bois décoratifs','roundcase','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def rollbowl(m,x,z,c,t,seed):
 tour(m,(x,-.002,z),[(0,.073),(.018,.097),(.058,.099),(.064,.090),(.025,.055)],c,ÉMAIL,24,boucher=False)
 for i in range(4):a=i*tau/4;m.boule((x+.047*cos(a),.083,z+.047*sin(a)),(.032,.030,.032),t,GRÈS,18,8)
def seamboard(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c);box(m,(x,.039,z),(.19,.02,.133),t,ÉTOFFE)
 for i in range(9):xx=x+(i-4)*.018;m.poutre((xx,.051,z-.018),(xx+.009,.051,z+.018),.0035,c,ÉTOFFE)
def leafnotebook(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c);box(m,(x,.044,z),(.19,.032,.13),t,ÉTOFFE)
 for s in (-1,1):m.boule((x+s*.031,.064,z),(.018,.005,.046),c,BOIS,14,6)
 m.poutre((x,.065,z-.043),(x,.065,z+.043),.004,t,BOIS)
def hutmodels(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(2):xx=x+(i-.5)*.11;box(m,(xx,.063,z),(.075,.070,.075),c)
  
 for i in range(2):
  xx=x+(i-.5)*.11
  for s in (-1,1):m.poutre((xx+s*.046,.099,z),(xx,.144,z),.015,t,BOIS);m.poutre((xx+s*.046,.099,z-.034),(xx,.144,z-.034),.015,t,BOIS)
def squirrelfigure(m,x,z,c,t,seed):
 m.boule((x,.057,z),(.046,.052,.035),t,BOIS,18,8);m.boule((x+.036,.123,z),(.028,.027,.025),c,BOIS,16,7)
 for s in (-1,1):m.poutre((x+.026,.142,z+s*.014),(x+.018,.161,z+s*.017),.009,t,BOIS);m.boule((x+s*.02,.015,z+.024),(.02,.015,.022),c,BOIS,12,6)
 m.courbe([(x-.04,.04,z),(x-.075,.073,z+.016),(x-.093,.124,z+.02),(x-.076,.161,z+.02)],.018,t,BOIS,7)
def sliceplate(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(5):xx=x+(i%3-1)*.063;zz=z+(i//3-.5)*.07;m.boule((xx,.04,zz),(.029,.012,.030),t if i%2 else c,BOIS,18,6);m.poutre((xx-.015,.052,zz),(xx+.015,.052,zz),.004,c,BOIS)
def packcradle(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(2):xx=x+(i-.5)*.12;m.boule((xx,.062,z),(.054,.034,.052),t,ÉTOFFE,18,8);m.poutre((xx-.041,.09,z),(xx+.041,.09,z),.006,c,BOIS)
def mirrorkit(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c);m.boule((x-.036,.045,z),(.064,.016,.047),t,LAITON,22,6);m.poutre((x+.024,.049,z),(x+.071,.036,z),.012,c,BOIS)
 for i in range(7):xx=x+.025+i*.010;m.poutre((xx,.034,z+.025),(xx,.034,z+.061),.004,c,BOIS)
def cookingpot(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.22,.028,.17),c);tour(m,(x-.03,.028,z),[(0,.04),(.018,.065),(.074,.062),(.09,.049),(.091,.039),(.029,.03)],t,ÉMAIL,24,boucher=False)
 for s in (-1,1):m.poutre((x-.03+s*.05,.10,z),(x-.03+s*.075,.10,z),.008,c,BOIS)
def roundcase(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.118,.042,z),(.015,.056,.17),c)
 for i in range(6):xx=x+(i%3-1)*.064;zz=z+(i//3-.5)*.059;m.boule((xx,.047,zz),(.023,.017,.023),t if i%2 else c,BOIS,14,6)
F={f.__name__:f for f in (rollbowl,seamboard,leafnotebook,hutmodels,squirrelfigure,sliceplate,packcradle,mirrorkit,cookingpot,roundcase)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('rollbowl','sliceplate','cookingpot') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV17'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
