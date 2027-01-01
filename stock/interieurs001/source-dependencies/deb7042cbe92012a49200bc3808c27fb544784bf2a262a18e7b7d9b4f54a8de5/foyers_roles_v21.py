"""V21 domestic memories and practical furniture-top arrangements.
Mood palettes range warm honey timber, blue-grey plaster, olive and clay.
Every prop group created here is original, static and non-canonical."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v20 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('79684e','cec7b6','493d2d','c1a47a','ae936c','ede6d7'),('51675f','b8c5bd','364b42','b6a48b','8eaa9b','e4e9e3'),('805d53','d0b8ae','513d39','c0a184','b88f83','f1e4dc'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du plateau de bougies de papier','Famille de trois','Dispose petites chandelles factices et boîte personnelle sans feu','candlestand','letterbundle',2),
('Logis des chutes tressées','Couple de voisins','Range galons de corde et rubans usagés','braidboard','threadreel',1),
('Appartement de la coupelle à perles','Jeune artisane','Organise petites perles de bois à assembler','beadtray','chalktray',0),
('Refuge des repères aux pierres plates','Quatre compagnons','Compose repères fictifs de pierres plates et carnet','stonewaymark','routeframe',3),
('Maison du petit cygne de bois','Parents et enfant','Conserve figurine de cygne et jouet','swanfigure','wheeltoy',2),
('Foyer du présentoir de poires','Couple de jardiniers','Range poires stylisées et parts du repas','pearstand','orchardtray',1),
('Refuge des deux étuis de route','Trois marcheurs','Rassemble petits étuis et rouleaux avant départ','doublecase','travelpack',3),
('Appartement de la brosse à poignée','Habitante qui aime repriser','Range brosse de vêtement et tissus','clothbrush','groomtray',0),
('Maison du pichet à col évasé','Famille et deux amis','Prépare vaisselle et petit pichet','pourjug','jugstand',2),
('Foyer du jeu de petits cônes','Couple et enfant','Trie cônes de jeu de bois sur plateau','conegame','wheelcase',2),
('Maison de la chandelle de souvenir','Couple de retraités','Réunit bougies décoratives sans feu et pièces de mémoire','candlestand','mirrorkit',1),
('Appartement des galons de couture','Apprentie couturière','Range galons et carnet de couture','braidboard','leafnotebook',0),
('Maison des perles de famille','Famille et invité','Range perles et petit carnet fictif','beadtray','folio',2),
('Refuge des pierres de repère de la carte','Guilde de jeunes voyageurs','Compose pierres de repère et notes','stonewaymark','travelnotebook',3),
('Foyer du cygne et du chariot','Parents et deux enfants','Décore figurine de cygne et chariot','swanfigure','toycart',2),
('Appartement des poires de bois','Jeune habitant','Dispose poires stylisées sur plat','pearstand','dishstack',0),
('Maison des étuis de poche anciens','Parents et grand-parent','Range étuis et notes privées','doublecase','folio',2),
('Foyer de la brosse et des rubans','Couple de promeneurs','Dépose brosse et flacon décoratif','clothbrush','perfumer',1),
('Maison du pichet des invités','Famille et deux visiteurs','Dispose pichet et tasses','pourjug','teatray',2),
('Appartement des cônes de jeu gravés','Apprenti artiste','Trie cônes en bois et carnet','conegame','leafmarkcase',0),
('Foyer des chandelles de papier du soir','Famille de trois','Pose bougies décoratives et panier','candlestand','lunchbasket',2),
('Maison des galons de la veillée','Deux proches et ami','Dispose galons et tissus repliés','braidboard','stringframe',1),
('Refuge des perles de mémoire de voyage','Trois compagnons','Trie perles décoratives et notes de route','beadtray','packcradle',3),
('Maison des petits cairns des aïeux','Couple de retraités','Compose pierres miniatures et coupelle','stonewaymark','memorytray',1),
('Appartement du cygne miniature','Jeune voyageuse','Conserve figurine et poupée textile','swanfigure','clothdoll',0),
('Maison des poires de la fête','Famille et un invité','Dispose poires stylisées et panier','pearstand','fruitbowls',2),
('Refuge des étuis rangés pour demain','Quatre compagnons','Rassemble étuis, sacs et rouleaux','doublecase','parcelrack',3),
('Maison de la brosse des aïeux','Parents et grand-parent','Conserve brosse et pièces de mémoire','clothbrush','tokenchest',2),
('Foyer du pichet et des feuilles du seuil','Couple et visiteur','Dispose pichet et vase de feuilles au seuil','pourjug','leafvase',1),
('Maison du jeu de cônes de l’enfant','Parents et jeune enfant','Range cônes décoratifs et blocs','conegame','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def candlestand(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.23,.022,.15),c)
 for i in range(3):
  xx=x+(i-1)*.059;h=.051+i*.017;tour(m,(xx,.022,z),[(0,.023),(.006,.026),(.018,.021)],c,LAITON,18);tour(m,(xx,.037,z),[(0,.016),(h,.015),(h+.003,.011)],t,ÉTOFFE,18)
def braidboard(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(3):
  zz=z+(i-1)*.042
  for s in (-1,1):m.courbe([(x-.102+j*.012,.034+.003*sin(j*pi/2+s),zz+s*.005*cos(j*pi/2))for j in range(18)],.0045,t if s>0 else c,ÉTOFFE,6)
def beadtray(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(12):
  a=tau*i/12;m.boule((x+.073*cos(a),.04,z+.052*sin(a)),(.012,.014,.012),t if i%3 else c,BOIS,14,6)
 m.courbe([(x+.049*cos(a*tau/24),.029,z+.033*sin(a*tau/24))for a in range(25)],.003,c,ÉTOFFE,5)
def stonewaymark(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.11;m.boule((xx,.044,z),(.045,.018,.036),t,GRÈS,18,8);m.boule((xx,.075,z),(.032,.016,.027),c,GRÈS,18,8);m.boule((xx,.099,z),(.017,.010,.018),t,GRÈS,16,6)
def swanfigure(m,x,z,c,t,seed):
 m.boule((x-.013,.038,z),(.079,.039,.037),t,BOIS,22,10);m.courbe([(x+.036,.055,z),(x+.063,.082,z),(x+.063,.131,z),(x+.041,.151,z),(x+.023,.151,z)],.014,t,BOIS,8);m.boule((x+.020,.149,z),(.020,.016,.018),c,BOIS,16,7);m.poutre((x+.008,.146,z),(x-.013,.145,z),.008,c,BOIS)
def pearstand(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(3):
  xx=x+(i-1)*.063;zz=z+(i%2-.5)*.03;m.boule((xx,.055,zz),(.029,.031,.028),t,BOIS,18,8);m.boule((xx,.084,zz),(.018,.023,.019),t,BOIS,16,7);m.poutre((xx,.102,zz),(xx+.008,.117,zz),.003,c,BOIS)
def doublecase(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.17),t,ÉTOFFE)
 for i in range(2):
  xx=x+(i-.5)*.105;m.boule((xx,.052,z),(.044,.032,.049),c,ÉTOFFE,20,8);m.poutre((xx-.035,.076,z-.023),(xx+.035,.076,z-.023),.005,t,ÉTOFFE);m.poutre((xx-.035,.076,z+.023),(xx+.035,.076,z+.023),.005,t,ÉTOFFE)
def clothbrush(m,x,z,c,t,seed):
 box(m,(x,.016,z),(.22,.032,.095),c)
 for i in range(10):
  for j in range(3):m.poutre((x+(i-4.5)*.017,.032,z+(j-1)*.021),(x+(i-4.5)*.017,.051,z+(j-1)*.021),.003,t,ÉTOFFE)
 m.poutre((x+.095,.022,z),(x+.14,.023,z),.014,c,BOIS)
def pourjug(m,x,z,c,t,seed):
 tour(m,(x-.03,0,z),[(0,.036),(.009,.049),(.034,.057),(.09,.046),(.114,.032),(.121,.037),(.12,.029),(.021,.017)],t,ÉMAIL,26,boucher=False)
 m.courbe([(x+.011,.042,z),(x+.04,.057,z),(x+.042,.086,z),(x+.006,.105,z)],.008,c,LAITON,8)
def conegame(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(5):
  xx=x+(i%3-1)*.065;zz=z+(i//3-.5)*.068;tour(m,(xx,.026,zz),[(0,.022),(.006,.024),(.046,.012),(.053,.007)],t if i%2 else c,BOIS,18)
F={f.__name__:f for f in (candlestand,braidboard,beadtray,stonewaymark,swanfigure,pearstand,doublecase,clothbrush,pourjug,conegame)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('pearstand','pourjug','candlestand') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV21'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
