"""V9 recovery edition, not byte-reproduction of volatile lost pre-reset export.
Thirty original household stories, ten genuinely different handcrafted object
compositions. Prior V1–8 modules immutable. Cup stand explicitly supported."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('765e48','bda58c','5d4d40','c1ab80','b6a086','e8dcca'),('6a776a','b3beab','4a6250','baa97e','90ad92','e7e5d1'),('8e7168','c5a79f','6b4c58','c0a682','be9bac','edddd9'),('7c6a7c','c0acc3','594b71','bba786','aa99bb','eae0e9'),('967659','c6b08c','67513c','c1a671','c2a678','ecdfcb'),('6b7780','b1bcc7','526079','bdab83','9aaec9','e7e5e2'),('8b6b5b','c6aa98','6e5143','c1a781','c4a48f','eddccf'),('7e8061','c3c0a5','59674a','bdab79','a8b589','e9e5d4'),('86657e','c1a3ba','654d67','c0aa8a','bba0c0','eadce9'),('7b6e62','b7a99a','60554a','bca786','b5a08a','e9ddd3'))
# (title, occupants, distinct ritual, hero, private, layout household size)
DATA=(
('Maison des petites coupelles empilées','Parents et grand-parent','Trie coupelles de bois et argile avant repas','dishstack','mealboard',2),
('Foyer du panier à broderie','Couple de couturiers amateurs','Rassemble fil, tambour miniature et linge propre','embroidery','mendingboard',1),
('Appartement des plumes taillées','Un habitant qui écrit','Range notes et plumes décoratives','quillrack','notechest',0),
('Refuge du cadre des itinéraires','Quatre compagnons de guilde','Compose itinéraires fictifs, range paquetage','routeframe','trailmarkers',3),
('Maison de la fête miniature','Parents et deux enfants','Prépare couronnes décoratives, conserve jouets','festoon','toycart',2),
('Foyer aux paniers de grains','Famille de cultivateurs amateurs','Range pots de grains, répartit portions','grainjars','handmill',2),
('Refuge des trousses à fermer','Deux aventuriers','Prépare trousse à cordon, conserve outils privés','drawstringbag','repairbox',3),
('Appartement du plateau à plantes','Jeune botaniste amateur','Dispose plantes stylisées et carnet de dessin','herbtray','leafpress',0),
('Maison des petites tasses sur portique','Couple et un invité','Pose tasses sur berceau de bois à rebords, prépare service','cupstand','teatray',1),
('Foyer du coffre de pièces rondes','Deux proches et enfant','Conserve pièces rondes décoratives et jouets','tokenchest','gamecase',2),
('Maison des coupelles du matin','Couple de retraités','Prépare bols empilés, pain et carnet du jour','dishstack','breadcover',1),
('Appartement du cercle de couture','Une couturière indépendante','Conserve tambour, boutons et petits tissus','embroidery','buttoncase',0),
('Maison du courrier mis au sec','Famille et un proche','Range plumes et lettres fictives, conserve cachets','quillrack','signetdesk',2),
('Refuge des chemins reliés','Guilde de jeunes marcheurs','Compose petits jalons fictifs et liens de trajet','routeframe','ribbonbook',3),
('Foyer des rubans de la veillée','Famille et une aïeule','Assemble petite couronne et rubans de fête','festoon','ribbonrack',2),
('Appartement de la réserve claire','Jeune voyageuse','Range pots de grains et portion de pain','grainjars','braidedbread',0),
('Maison des petits sacs du seuil','Parents et deux enfants','Répare trousses de tissu, prépare petit paquet','drawstringbag','travelpack',2),
('Foyer des feuilles du dimanche','Couple de promeneurs','Dispose plantes séchées stylisées et souvenirs','herbtray','acornmarks',1),
('Maison des tasses du dernier repas','Famille et deux voyageurs','Range tasses encochées sur support stable','cupstand','handlepots',2),
('Appartement des pièces de la soirée','Jeune habitant','Trie petits jetons fictifs et cahier de dessins','tokenchest','folio',0),
('Foyer du nécessaire de cuisine claire','Famille de trois','Empile vaisselle et prépare portions','dishstack','lunchbasket',2),
('Maison du tambour et des boutons','Deux proches et invité','Répare étoffe avec tambour miniature','embroidery','sewingmeasure',1),
('Refuge des messages de retour','Trois aventuriers','Conserve mots fictifs et notes de route','quillrack','notechest',3),
('Maison du cadre de souvenirs du voyage','Couple de guides retraités','Compose repères fictifs de promenade','routeframe','keepsakerack',1),
('Appartement de la guirlande privée','Apprentie artiste','Prépare couronne décorative et petit souvenir','festoon','pictureframe',0),
('Maison de la réserve du pain chaud','Couple et enfant','Range pots de grains, moules et pain du jour','grainjars','breadmold',2),
('Refuge des cordons renforcés','Quatre équipiers','Répare petits sacs et cordons de tissu','drawstringbag','canteenrack',3),
('Maison du petit herbier visuel','Parents et grand-parent','Presse plantes stylisées et range dessins','herbtray','flowerpress',2),
('Foyer de la tasse dédiée','Couple et visiteur','Dispose tasses et petit bouquet de bienvenue','cupstand','bouquetbox',1),
('Maison du jeu familial conservé','Parents et jeune enfant','Range boîte de jetons fictifs, puzzle décoratif','tokenchest','puzzleboard',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def dishstack(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.23,.03,.18),c)
 for i in range(3+(seed%2)):
  rr=.083-.006*i;yy=.03+i*.021;tour(m,(x,yy,z),[(0,rr*.6),(.009,rr),(.018,rr*.94),(.009,rr*.65)],t if i%2 else c,ÉMAIL,24,boucher=False)
def embroidery(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.24,.026,.18),c);r=.068+.003*(seed%3)
 for i in range(24):a=i*tau/24;b=(i+1)*tau/24;m.poutre((x+r*cos(a),.045,z+r*sin(a)),(x+r*cos(b),.045,z+r*sin(b)),.009,c,BOIS)
 for i in range(3):m.poutre((x-.05,.038,z+(i-1)*.025),(x+.05,.038,z+(i-1)*.025),.010,t,ÉTOFFE)
 m.poutre((x+r,.045,z),(x+.104,.07,z),.009,c,BOIS)
def quillrack(m,x,z,c,t,seed):
 box(m,(x,.018,z),(.25,.036,.16),c);box(m,(x,.060,z-.045),(.22,.038,.045),t)
 for i in range(3+seed%2):xx=x+(i-1.5)*.043;m.poutre((xx,.045,z-.04),(xx+.035,.18,z+.045),.005,c,BOIS);m.boule((xx+.025,.15,z+.024),(.014,.047,.009),t,ÉTOFFE,14,7)
def routeframe(m,x,z,c,t,seed):
 box(m,(x,.018,z),(.25,.036,.17),c)
 for i in range(5+seed%3):
  xx=x+(i%3-1)*.065;zz=z+(i//3-.8)*.047;m.boule((xx,.055,zz),(.014,.019,.014),t,BOIS,10,5)
  if i:m.poutre((xx,.042,zz),(x,.042,z),.006,c,BOIS)
def festoon(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.17),c)
 for i in range(12):a=i*tau/12;b=(i+1)*tau/12;m.poutre((x+.073*cos(a),.050,z+.057*sin(a)),(x+.073*cos(b),.050,z+.057*sin(b)),.009,c,BOIS);m.boule((x+.073*cos(a),.065+.004*sin(i+seed%7),z+.055*sin(a)),(.019,.017,.019),t,ÉTOFFE,12,5)
def grainjars(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.071;h=.094+.012*((i+seed)%4);tour(m,(xx,.024,z),[(0,.025),(.02,.031),(h-.025,.031),(h,.022),(h,.017),(.03,.017)],t,ÉMAIL,16,boucher=False);m.boule((xx,h+.023,z),(.022,.008,.022),c,BOIS,12,6)
def drawstringbag(m,x,z,c,t,seed):
 for s in (-1,1):
  xx=x+s*.062;h=.058+.003*((s+seed)%3);m.boule((xx,h,z),(.059,h,.060),t if s>0 else c,ÉTOFFE,18,8);m.poutre((xx,h*1.8,z),(xx,h*2.35,z),.024,c,ÉTOFFE);m.boule((xx,h*1.9,z),(.029,.008,.030),c,BOIS,16,6)
def herbtray(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.030,.17),c)
 for i in range(4):
  xx=x+(i-1.5)*.046;m.poutre((xx,.034,z-.06),(xx+.025,.07,z+.042),.005,c,BOIS)
  for j in range(3):m.boule((xx+.01*(-1)**j,.05+j*.008,z-.035+j*.027),(.013,.008,.019),t,ÉTOFFE,12,5)
def cupstand(m,x,z,c,t,seed):
 # actual platform, cup base enters solid support; rear rail entirely decorative.
 box(m,(x,.016,z),(.25,.032,.17),c)
 for s in (-1,1):m.poutre((x+s*.104,.032,z-.060),(x+s*.104,.216,z-.060),.012,c,BOIS)
 m.poutre((x-.104,.216,z-.060),(x+.104,.216,z-.060),.012,c,BOIS)
 for s in (-1,1):
  xx=x+s*.054;cy=.032;tour(m,(xx,cy-.002,z),[(0,.026),(.018,.035),(.072,.037),(.076,.03),(.02,.023)],t,ÉMAIL,16,boucher=False)
  path=[(xx+s*.032,.084,z),(xx+s*.058,.084,z),(xx+s*.061,.069,z),(xx+s*.058,.053,z),(xx+s*.032,.053,z)]
  for a,b in zip(path,path[1:]):m.poutre(a,b,.006,t,ÉMAIL)
def tokenchest(m,x,z,c,t,seed):
 box(m,(x,.018,z),(.25,.036,.17),c)
 for s in (-1,1):box(m,(x+s*.116,.05,z),(.018,.064,.17),c);box(m,(x,.05,z+s*.076),(.22,.064,.018),c)
 for i in range(6+seed%3):xx=x+(i%4-1.5)*.052;zz=z+(i//4-.7)*.055;m.boule((xx,.050,zz),(.020,.013,.020),t if i%2 else c,BOIS,14,6)
F={f.__name__:f for f in (dishstack,embroidery,quillrack,routeframe,festoon,grainjars,drawstringbag,herbtray,cupstand,tokenchest)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('dishstack','grainjars','cupstand') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV9R'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
