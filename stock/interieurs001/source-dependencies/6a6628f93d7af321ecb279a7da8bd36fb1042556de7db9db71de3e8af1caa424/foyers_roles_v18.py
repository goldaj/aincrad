"""V18 neutral material groups and ten new domestic object families; no external assets."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v17 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('685c4d','c1b6a0','493f36','b49e7c','a18e76','ebe3d5'),('5c665d','b8bfb0','424841','b0a383','83998e','e4e6dd'),('785d52','c6b1a3','51453e','c1aa89','b28b84','eee1d9'),('655c70','c0bac8','484151','b8aa8e','a28db0','ece7ec'),('7d6a53','cabc9d','584b3a','c5ae7f','baa578','eee6d4'),('5a6673','b9c3c9','444e57','b9ae93','8da0b2','e9ece8'),('7c5e4d','c8b3a0','56453b','c3aa87','b98e77','efe2d6'),('656b50','bdc2aa','484d3c','b1aa81','a0a782','eae9d9'),('6a5a68','c7bbc4','4d404f','bfa99a','ae91ab','ede6e9'),('62584e','c0b4a7','453e38','b9a58d','a99b89','ebe2d9'))
DATA=(
('Maison du moulin à sel','Famille de cuisiniers','Dispose le moulin manuel décoratif et prépare la table','saltmill','mealboard',2),
('Foyer du support de pinces à linge','Couple de voisins','Range pinces stylisées et bobines de fil','pegstand','threadreel',1),
('Appartement des trois petits pots à crayons','Jeune dessinatrice','Organise crayons factices et carnet','pencilpots','chalktray',0),
('Refuge des repères aux deux tours','Quatre compagnons','Compose repères fictifs de tours miniatures et carnet','towerscene','routeframe',3),
('Maison du hérisson de bois','Parents et enfant','Conserve figurine stylisée et petits jouets','hedgehogtoy','wheeltoy',2),
('Foyer du plat de châtaignes','Couple de cueilleurs','Range fruits de bois stylisés et parts décoratives','chestnuttray','orchardtray',1),
('Refuge des nœuds de rangement','Trois marcheurs','Rassemble petits rouleaux liés avant départ','knotrack','travelpack',3),
('Appartement du plateau à boutons','Habitante qui aime repriser','Trie boutons de bois et peigne','buttonkit','groomtray',0),
('Maison de la petite louche et du bol','Famille et deux amis','Prépare vaisselle et petite louche décorative','ladlebowl','jugstand',2),
('Foyer du jeu de jetons à rainures','Couple et enfant','Trie jetons de bois décoratifs sur plateau','groovetokens','wheelcase',2),
('Maison du moulin de cuisine','Couple de retraités','Réunit moulin manuel et coupelles','saltmill','breadcover',1),
('Appartement des pinces et du fil','Apprentie couturière','Range tissus reprisés et pinces','pegstand','broochpanel',0),
('Maison des crayons du souvenir','Famille et invité','Range carnet fictif et pots de crayons','pencilpots','letterbundle',2),
('Refuge des tours et des marques de route','Guilde de jeunes voyageurs','Compose maquettes de tours fictives et repères','towerscene','travelnotebook',3),
('Foyer du hérisson et du chariot','Parents et deux enfants','Décore figurine de hérisson et chariot de bois','hedgehogtoy','toycart',2),
('Appartement des châtaignes sculptées','Jeune habitant','Dispose fragments de fruits stylisés sur plat','chestnuttray','dishstack',0),
('Maison du présentoir de cordons noués','Parents et grand-parent','Range cordons et notes privées','knotrack','folio',2),
('Foyer du plateau de boutons cousus','Couple de promeneurs','Dépose boutons en bois et flacon décoratif','buttonkit','perfumer',1),
('Maison de la louche des visiteurs','Famille et deux visiteurs','Dispose louche et tasses','ladlebowl','teatray',2),
('Appartement des jetons gravés','Apprenti artiste','Trie jetons en bois et carnet de dessin','groovetokens','leafnotebook',0),
('Foyer du moulin et du panier partagé','Famille de trois','Pose petit moulin et portions à partager','saltmill','lunchbasket',2),
('Maison des pinces de la veillée','Deux proches et ami','Dispose pinces et fils sur tissu replié','pegstand','stringframe',1),
('Refuge des pots à crayons de route','Trois compagnons','Trie crayons fictifs et notes de route','pencilpots','packcradle',3),
('Maison des tours de mémoire','Couple de retraités','Compose tours fictives miniatures et coupelle','towerscene','memorytray',1),
('Appartement du hérisson miniature','Jeune voyageuse','Conserve figurine de bois et poupée textile','hedgehogtoy','clothdoll',0),
('Maison des châtaignes de la table','Famille et un invité','Dispose châtaignes stylisées et panier de provisions','chestnuttray','fruitbowls',2),
('Refuge des nœuds préparés pour demain','Quatre compagnons','Rassemble cordons, sacs et rouleaux de voyage','knotrack','parcelrack',3),
('Maison des boutons des aïeux','Parents et grand-parent','Conserve boutons décoratifs et pièces de mémoire','buttonkit','tokenchest',2),
('Foyer de la louche et du vase','Couple et visiteur','Dispose louche et vase de feuilles au seuil','ladlebowl','leafvase',1),
('Maison des jetons de l’enfant','Parents et jeune enfant','Range jetons décoratifs et blocs de bois','groovetokens','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+3)%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def saltmill(m,x,z,c,t,seed):
 tour(m,(x-.025,0,z),[(0,.048),(.022,.055),(.045,.044),(.135,.041),(.155,.052),(.165,.049)],c,BOIS,24);m.poutre((x-.025,.165,z),(x+.025,.165,z),.008,t,FER);m.boule((x+.025,.178,z),(.015,.017,.015),t,BOIS,16,6)
def pegstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.092,.025,z),(x+s*.092,.105,z),.012,c,BOIS)
 m.poutre((x-.09,.105,z),(x+.09,.105,z),.008,t,BOIS)
 for s in (-1,0,1):
  for i in (-1,1):m.poutre((x+s*.055+i*.005,.065,z-i*.008),(x+s*.055+i*.005,.122,z+i*.006),.006,c,BOIS)
def pencilpots(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.067;tour(m,(xx,0,z),[(0,.022),(.008,.028),(.054,.027),(.06,.029),(.06,.024),(.014,.019)],c if i%2 else t,ÉMAIL,18,boucher=False)
  for j in range(3):m.poutre((xx+(j-1)*.008,.012,z),(xx+(j-1)*.011,.089+(j%2)*.021,z+(j-1)*.008),.0035,t,BOIS)
def towerscene(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.11;h=.09+i*.035;tour(m,(xx,.028,z),[(0,.042),(.009,.044),(h,.033),(h+.012,.042),(h+.021,.042)],t,BOIS,12)
  for j in range(4):a=j*tau/4;box(m,(xx+.028*cos(a),.053+h,z+.028*sin(a)),(.016,.017,.016),c)
def hedgehogtoy(m,x,z,c,t,seed):
 m.boule((x,.050,z),(.075,.049,.05),t,BOIS,20,10);m.boule((x+.071,.03,z),(.032,.026,.031),c,BOIS,16,8)
 for i in range(7):
  a=pi*(i+1)/8;m.poutre((x-.065*cos(a),.051+.047*sin(a),z),(x-.082*cos(a),.059+.052*sin(a),z),.007,c,BOIS)
def chestnuttray(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.062),(.01,.079),(.028,.089),(.029,.081),(.012,.065)],c,BOIS,22,boucher=False)
 for i in range(5):a=tau*i/5;m.boule((x+.044*cos(a),.034,z+.044*sin(a)),(.023,.021,.022),t,BOIS,18,8)
def knotrack(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(3):
  xx=x+(i-1)*.069;path=[(xx+.020*cos(a*tau/16),.037,z+.035*sin(a*tau/16))for a in range(17)];m.courbe(path,.007,t,ÉTOFFE,7);m.poutre((xx-.008,.04,z-.025),(xx+.008,.04,z+.025),.008,c,ÉTOFFE)
def buttonkit(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.17),c)
 for i in range(5):
  xx=x+(i%3-1)*.059;zz=z+(i//3-.5)*.065;tour(m,(xx,.022,zz),[(0,.018),(.004,.023),(.012,.021),(.013,.015),(.005,.007)],t,BOIS,18,boucher=False)
def ladlebowl(m,x,z,c,t,seed):
 tour(m,(x-.035,0,z),[(0,.041),(.025,.069),(.068,.074),(.072,.067),(.025,.035)],t,ÉMAIL,22,boucher=False)
 m.boule((x+.077,.021,z-.036),(.031,.017,.022),c,BOIS,18,8);m.poutre((x+.074,.027,z-.019),(x+.097,.034,z+.077),.009,c,BOIS)
def groovetokens(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(5):
  xx=x+(i%3-1)*.063;zz=z+(i//3-.5)*.059;tour(m,(xx,.026,zz),[(0,.022),(.004,.027),(.013,.026),(.016,.022)],t,BOIS,16);m.poutre((xx-.011,.043,zz),(xx+.011,.043,zz),.0025,c,BOIS)
F={f.__name__:f for f in (saltmill,pegstand,pencilpots,towerscene,hedgehogtoy,chestnuttray,knotrack,buttonkit,ladlebowl,groovetokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('saltmill','chestnuttray','ladlebowl') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV18'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
