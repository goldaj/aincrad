"""V19 practical daily rituals — neutral timber/plaster and ten object sets."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v18 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('685c4d','c1b6a0','493f36','b49e7c','a18e76','ebe3d5'),('5c665d','b8bfb0','424841','b0a383','83998e','e4e6dd'),('785d52','c6b1a3','51453e','c1aa89','b28b84','eee1d9'),('655c70','c0bac8','484151','b8aa8e','a28db0','ece7ec'),('7d6a53','cabc9d','584b3a','c5ae7f','baa578','eee6d4'),('5a6673','b9c3c9','444e57','b9ae93','8da0b2','e9ece8'),('7c5e4d','c8b3a0','56453b','c3aa87','b98e77','efe2d6'),('656b50','bdc2aa','484d3c','b1aa81','a0a782','eae9d9'),('6a5a68','c7bbc4','4d404f','bfa99a','ae91ab','ede6e9'),('62584e','c0b4a7','453e38','b9a58d','a99b89','ebe2d9'))
DATA=(
('Maison du petit porte-savon ajouré','Parents et grand-parent','Prépare la toilette du matin avec pain de savon inerte','soaprest','mealboard',2),
('Foyer du support à rouleau de cuisine','Couple de voisins','Range rouleau et planche pour pâte du repas','rollingrest','threadreel',1),
('Appartement du godet aux plumes','Jeune dessinatrice','Organise plumes décoratives et carnet','quillrack','chalktray',0),
('Refuge des chevilles de campement','Quatre compagnons','Trie accessoires de fixation de tente et notes','pegroll','routeframe',3),
('Maison de la petite chouette peinte','Parents et enfant','Conserve figurine stylisée et jouets','owlfigure','wheeltoy',2),
('Foyer du plat de prunes taillées','Couple de cueilleurs','Range fruits stylisés et parts du repas','plumdish','orchardtray',1),
('Refuge des attaches de besace','Trois marcheurs','Rassemble courroies avant départ','strapstand','travelpack',3),
('Appartement des fleurs de tissu plié','Habitante qui aime repriser','Confectionne broches décoratives et rubans','fabricflowers','groomtray',0),
('Maison du petit plat à sauce','Famille et deux amis','Prépare vaisselle et petit plat compartimenté','saucedish','jugstand',2),
('Foyer des palets à marques','Couple et enfant','Trie palets de bois décoratifs','markeddiscs','wheelcase',2),
('Maison du savon et du peigne','Couple de retraités','Réunit accessoires de toilette et peigne','soaprest','mirrorkit',1),
('Appartement du rouleau et du carnet','Apprentie boulangère','Range planche et carnet de recettes','rollingrest','leafnotebook',0),
('Maison des plumes de famille','Famille et invité','Range carnet fictif et porte-plumes','quillrack','letterbundle',2),
('Refuge du rangement des piquets','Guilde de jeunes voyageurs','Compose kit de piquets fictifs et repères','pegroll','travelnotebook',3),
('Foyer de la chouette et du chariot','Parents et deux enfants','Décore figurine de chouette et chariot','owlfigure','toycart',2),
('Appartement des prunes sculptées','Jeune habitant','Dispose fruits stylisés sur plat','plumdish','dishstack',0),
('Maison des liens à sacs de toile','Parents et grand-parent','Range attaches et notes privées','strapstand','folio',2),
('Foyer des broches fleur et ruban','Couple de promeneurs','Dépose broches textile et flacon décoratif','fabricflowers','perfumer',1),
('Maison du service de sauces froides','Famille et deux visiteurs','Dispose plat compartimenté et tasses','saucedish','teatray',2),
('Appartement des palets à encoches','Apprenti artiste','Trie palets en bois et carnet','markeddiscs','leafmarkcase',0),
('Foyer du savon et du panier de linge','Famille de trois','Pose savon et linge à laver','soaprest','lunchbasket',2),
('Maison de la planche à pâte de la veillée','Deux proches et ami','Dispose rouleau et accessoires de pâte','rollingrest','stringframe',1),
('Refuge des plumes pour demain','Trois compagnons','Trie plumes décoratives et notes de route','quillrack','packcradle',3),
('Maison des chevilles de mémoire','Couple de retraités','Conserve anciennes chevilles et coupelle','pegroll','memorytray',1),
('Appartement de la chouette de poche','Jeune voyageuse','Conserve figurine et poupée textile','owlfigure','clothdoll',0),
('Maison des prunes de la fête','Famille et un invité','Dispose prunes stylisées et panier','plumdish','fruitbowls',2),
('Refuge des boucles de départ','Quatre compagnons','Rassemble attaches, sacs et rouleaux','strapstand','parcelrack',3),
('Maison des fleurs cousues des aïeux','Parents et grand-parent','Conserve fleurs cousues et pièces de mémoire','fabricflowers','tokenchest',2),
('Foyer du plat et des herbes du seuil','Couple et visiteur','Dispose plat et vase de feuilles au seuil','saucedish','leafvase',1),
('Maison des palets de l’enfant','Parents et jeune enfant','Range palets décoratifs et blocs de bois','markeddiscs','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+7)%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def soaprest(m,x,z,c,t,seed):
 for i in range(7):box(m,(x+(i-3)*.025,.009,z),(.017,.018,.13),c)
 for s in (-1,1):box(m,(x,.009,z+s*.056),(.18,.018,.018),t)
 m.boule((x,.035,z),(.043,.018,.032),t,GRÈS,20,8)
def rollingrest(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.17),c);m.poutre((x-.067,.062,z),(x+.067,.062,z),.033,t,BOIS)
 for s in (-1,1):m.poutre((x+s*.067,.062,z),(x+s*.103,.062,z),.012,c,BOIS)
def quillrack(m,x,z,c,t,seed):
 tour(m,(x-.035,0,z),[(0,.033),(.008,.04),(.07,.039),(.075,.035),(.075,.028),(.014,.024)],c,ÉMAIL,20,boucher=False)
 for i in range(3):
  xx=x-.035+(i-1)*.012;tip=(xx+.018*(i-1),.141,z+.011*(i-1));m.poutre((xx,.012,z),tip,.003,t,BOIS);m.boule((tip[0],.124,tip[2]),(.012,.036,.006),t,ÉTOFFE,14,7)
def pegroll(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),t,ÉTOFFE)
 for i in range(5):
  xx=x+(i-2)*.037;m.poutre((xx,.037,z-.058),(xx,.037,z+.049),.008,c,BOIS);m.poutre((xx-.015,.037,z-.044),(xx+.015,.037,z-.044),.006,c,BOIS)
 for s in (-1,1):m.poutre((x-.101,.05,z+s*.024),(x+.101,.05,z+s*.024),.006,c,ÉTOFFE)
def owlfigure(m,x,z,c,t,seed):
 m.boule((x,.058,z),(.048,.058,.039),t,BOIS,20,10);m.boule((x,.119,z),(.056,.041,.039),c,BOIS,18,8)
 for s in (-1,1):
  m.boule((x+s*.027,.123,z+.032),(.018,.018,.013),t,BOIS,16,7);m.boule((x+s*.027,.123,z+.043),(.006,.006,.003),c,BOIS,12,6);m.poutre((x+s*.039,.139,z),(x+s*.044,.160,z),.011,t,BOIS)
 m.boule((x,.108,z+.039),(.009,.013,.012),t,BOIS,14,6)
def plumdish(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.059),(.013,.083),(.034,.091),(.035,.081),(.016,.064)],c,ÉMAIL,22,boucher=False)
 for i in range(4):
  a=tau*i/4;xx=x+.038*cos(a);zz=z+.038*sin(a);m.boule((xx,.044,zz),(.029,.032,.026),t,BOIS,18,8);m.poutre((xx,.07,zz),(xx+.007,.084,zz),.003,c,BOIS)
def strapstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.095,.025,z),(x+s*.095,.095,z),.011,c,BOIS)
 m.poutre((x-.095,.095,z),(x+.095,.095,z),.009,c,BOIS)
 for i in range(3):
  xx=x+(i-1)*.057;m.courbe([(xx,.047,z-.011),(xx,.091,z-.014),(xx,.105,z),(xx,.091,z+.014),(xx,.046,z+.011)],.007,t,ÉTOFFE,7)
def fabricflowers(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in (-1,1):
  xx=x+i*.058; m.boule((xx,.041,z),(.016,.015,.016),c,ÉTOFFE,14,6)
  for j in range(5):a=tau*j/5;m.boule((xx+.025*cos(a),.040,z+.025*sin(a)),(.02,.012,.02),t,ÉTOFFE,16,6)
def saucedish(m,x,z,c,t,seed):
 for s in (-1,1):tour(m,(x+s*.045,0,z),[(0,.029),(.009,.04),(.029,.046),(.033,.039),(.012,.025)],t if s>0 else c,ÉMAIL,20,boucher=False)
 m.poutre((x-.011,.013,z),(x+.011,.013,z),.008,c,ÉMAIL)
def markeddiscs(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(5):
  xx=x+(i%3-1)*.063;zz=z+(i//3-.5)*.059;tour(m,(xx,.026,zz),[(0,.022),(.004,.026),(.015,.026),(.019,.023)],t,BOIS,16)
  for j in range(i%3+1):m.boule((xx+(j-1)*.008,.046,zz),(.0025,.0015,.0025),c,BOIS,10,5)
F={f.__name__:f for f in (soaprest,rollingrest,quillrack,pegroll,owlfigure,plumdish,strapstand,fabricflowers,saucedish,markeddiscs)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('rollingrest','plumdish','saucedish') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV19'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
