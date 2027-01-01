"""V20 regional timber/plaster neutrals with individually tinted textile accents.
Ten original everyday object sets, no external assets or addresses."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v19 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('715f46','c8c0ab','4a4033','bd9d6f','a68a62','e8dfcb'),('53645f','b8c2b9','384a44','b39f7e','8baca0','e2e8de'),('79594d','d0b6a4','533d36','c5a984','b38977','eee0d5'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du heurtoir de réserve','Parents et grand-parent','Range petit heurtoir de bois et anneau en attente de pose','doorstopkit','mealboard',2),
('Foyer du peigne à étui souple','Couple de voisins','Range accessoires de toilette dans étui textile','combcase','threadreel',1),
('Appartement de la coupelle à fuseau','Jeune fileuse','Organise fuseau décoratif et pelote stylisée','spindledish','chalktray',0),
('Refuge des sacs à pain roulés','Quatre compagnons','Compose portions de voyage dans sac en toile','breadwrap','routeframe',3),
('Maison du coffret de poche à coulisse','Parents et enfant','Conserve petites pièces et jouets dans coffret','slidebox','wheeltoy',2),
('Foyer des carreaux de table','Couple de décorateurs amateurs','Range dessous de plats en céramique','tabletiles','orchardtray',1),
('Refuge de la mesure de provisions','Trois marcheurs','Rassemble mesures et portions avant départ','measureset','travelpack',3),
('Appartement du vase à anses inerte','Habitante qui aime décorer','Dépose vase à anses décoratif sans chauffe','piercedpot','groomtray',0),
('Maison du cercle de broderie','Famille et deux amis','Prépare tissu sur cercle et fil décoratif','embroideryring','jugstand',2),
('Foyer des petites bourses à cordon','Couple et enfant','Trie bourses de tissu décoratives sur plateau','pouchettes','wheelcase',2),
('Maison du heurtoir et de la poignée','Couple de retraités','Réunit petit heurtoir et pièces de mémoire','doorstopkit','mirrorkit',1),
('Appartement du peigne des matins','Apprentie couturière','Range peigne et carnet privé','combcase','leafnotebook',0),
('Maison des fuseaux du souvenir','Famille et invité','Range fuseaux et carnet fictif','spindledish','letterbundle',2),
('Refuge du pain préparé pour la route','Guilde de jeunes voyageurs','Compose pain en toile et repères','breadwrap','travelnotebook',3),
('Foyer des coffrets de jeu','Parents et deux enfants','Décore coffret à coulisse et chariot','slidebox','toycart',2),
('Appartement des trois dessous de plat','Jeune habitant','Dispose carreaux stylisés et vaisselle','tabletiles','dishstack',0),
('Maison des mesures de cuisine anciennes','Parents et grand-parent','Range mesures de bois et notes privées','measureset','folio',2),
('Foyer du vase des rubans','Couple de promeneurs','Dépose vase à anses et flacon décoratif','piercedpot','perfumer',1),
('Maison du cercle à fil des visiteurs','Famille et deux visiteurs','Dispose cercle à broder et tasses','embroideryring','teatray',2),
('Appartement des bourses à souvenir','Apprenti artiste','Trie petites bourses et carnet','pouchettes','leafmarkcase',0),
('Foyer du heurtoir avant les réparations','Famille de trois','Pose petit heurtoir en attente et panier','doorstopkit','lunchbasket',2),
('Maison de l’étui du soir','Deux proches et ami','Dispose peigne et tissus repliés','combcase','stringframe',1),
('Refuge des fuseaux et des notes','Trois compagnons','Trie accessoires textiles et notes de route','spindledish','packcradle',3),
('Maison du pain enveloppé des aïeux','Couple de retraités','Conserve pain enveloppé et coupelle','breadwrap','memorytray',1),
('Appartement du coffret à couvercle glissé','Jeune voyageuse','Conserve coffret de bois et poupée','slidebox','clothdoll',0),
('Maison des carreaux de fête','Famille et un invité','Dispose carreaux stylisés et panier','tabletiles','fruitbowls',2),
('Refuge des mesures pour demain','Quatre compagnons','Rassemble mesures, sacs et rouleaux','measureset','parcelrack',3),
('Maison du vase sculpté des aïeux','Parents et grand-parent','Conserve vase à anses et pièces de mémoire','piercedpot','tokenchest',2),
('Foyer du cercle et des feuilles du seuil','Couple et visiteur','Dispose cercle à broder et vase','embroideryring','leafvase',1),
('Maison des bourses du jeu d’enfant','Parents et jeune enfant','Range bourses décoratives et blocs','pouchettes','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+2)%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def doorstopkit(m,x,z,c,t,seed):
 box(m,(x-.032,.019,z),(.14,.038,.11),c);m.poutre((x-.10,.042,z),(x+.028,.08,z),.023,c,BOIS);path=[(x+.055+.034*cos(a*tau/20),.034,z+.034*sin(a*tau/20))for a in range(21)];m.courbe(path,.007,t,FER,8)
def combcase(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.23,.022,.13),t,ÉTOFFE);m.poutre((x-.082,.034,z-.027),(x+.082,.034,z-.027),.011,c,BOIS)
 for i in range(12):xx=x+(i-5.5)*.013;m.poutre((xx,.034,z-.020),(xx,.034,z+.026),.0035,c,BOIS)
 for s in (-1,1):m.poutre((x+s*.094,.026,z-.052),(x+s*.094,.026,z+.052),.005,c,ÉTOFFE)
def spindledish(m,x,z,c,t,seed):
 tour(m,(x-.044,0,z),[(0,.035),(.008,.047),(.036,.054),(.039,.046),(.013,.029)],c,ÉMAIL,22,boucher=False);m.boule((x-.045,.057,z),(.036,.030,.037),t,ÉTOFFE,18,8);m.poutre((x+.035,.018,z-.067),(x+.035,.018,z+.075),.006,c,BOIS);m.boule((x+.035,.022,z),(.024,.022,.028),t,BOIS,18,8)
def breadwrap(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.17),t,ÉTOFFE);m.boule((x,.050,z),(.091,.039,.048),c,GRÈS,24,10)
 for s in (-1,1):m.courbe([(x+s*.035,.024,z-.049),(x+s*.035,.063,z-.034),(x+s*.035,.091,z),(x+s*.035,.063,z+.034),(x+s*.035,.024,z+.049)],.006,t,ÉTOFFE,7)
def slidebox(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.22,.026,.13),c)
 for s in (-1,1):box(m,(x+s*.102,.036,z),(.016,.046,.13),c);box(m,(x,.036,z+s*.057),(.19,.046,.016),c)
 box(m,(x+.031,.065,z),(.146,.016,.105),t);m.poutre((x+.063,.075,z-.023),(x+.063,.075,z+.023),.006,c,BOIS)
def tabletiles(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.067;box(m,(xx,.009,z),(.061,.018,.105),t if i%2 else c,ÉMAIL)
  for s in (-1,1):m.poutre((xx-.02,.02,z+s*.031),(xx+.02,.02,z+s*.031),.0025,c if i%2 else t,ÉMAIL)
def measureset(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.064;h=.041+i*.012;tour(m,(xx,0,z),[(0,.021),(.008,.029),(h,.029),(h+.005,.026),(h+.005,.022),(.012,.017)],t,BOIS,18,boucher=False);m.poutre((xx,.012,z+.025),(xx,.031,z+.057),.008,c,BOIS)
def piercedpot(m,x,z,c,t,seed):
 tour(m,(x-.035,0,z),[(0,.037),(.008,.043),(.022,.048),(.065,.049),(.081,.036),(.086,.033),(.086,.027),(.018,.02)],t,ÉMAIL,22,boucher=False)
 for s in (-1,1):m.courbe([(x-.035+s*.043,.036,z),(x-.035+s*.067,.054,z),(x-.035+s*.045,.074,z)],.006,c,LAITON,7)
def embroideryring(m,x,z,c,t,seed):
 m.boule((x,.014,z),(.068,.014,.068),t,ÉTOFFE,24,6);path=[(x+.069*cos(a*tau/32),.025,z+.069*sin(a*tau/32))for a in range(33)];m.courbe(path,.007,c,BOIS,8)
 for i in range(5):xx=x+(i-2)*.012;m.poutre((xx,.027,z-.019),(xx+.006,.027,z+.019),.0025,c,ÉTOFFE)
def pouchettes(m,x,z,c,t,seed):
 for i in range(3):
  xx=x+(i-1)*.065;zz=z+(i%2-.5)*.04;m.boule((xx,.028,zz),(.029,.029,.035),t if i%2 else c,ÉTOFFE,18,8);m.poutre((xx-.017,.052,zz),(xx+.017,.052,zz),.007,c,ÉTOFFE);m.courbe([(xx-.008,.054,zz),(xx-.021,.057,zz+.020),(xx-.006,.058,zz+.014)],.003,c,ÉTOFFE,6)
F={f.__name__:f for f in (doorstopkit,combcase,spindledish,breadwrap,slidebox,tabletiles,measureset,piercedpot,embroideryring,pouchettes)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('breadwrap','tabletiles','measureset') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV20'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
