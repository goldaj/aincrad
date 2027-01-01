"""V24 bounded baseline closure; new tabletop objects, varied furniture systems."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('79684e','cec7b6','493d2d','c1a47a','ae936c','ede6d7'),('51675f','b8c5bd','364b42','b6a48b','8eaa9b','e4e9e3'),('805d53','d0b8ae','513d39','c0a184','b88f83','f1e4dc'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du dessous de tasse tressé','Famille de trois','Prépare dessous de tasse et vaisselle','wovenmat','mealboard',2),
('Foyer du support à tissu en rouleaux','Couple de voisins','Range rouleaux sur support de bois','linenrack','ribbonrack',1),
('Appartement du plateau à pinceaux courts','Jeune artisane','Organise pinceaux décoratifs et carnet','brushtray','chalktray',0),
('Refuge des repères aux petites rampes','Quatre compagnons','Compose repères fictifs de rampes miniatures','rampmodels','routeposts',3),
('Maison du renardeau de bois taillé','Parents et enfant','Conserve figurine de renard et jouet','foxfigure','toycart',2),
('Foyer du plat de baies rondes','Couple de jardiniers','Range baies stylisées et portions du repas','berryplate','fruitboard',1),
('Refuge des gobelets de voyage emboîtés','Trois marcheurs','Rassemble petits gobelets décoratifs et sacs','nestedcups','travelpack',3),
('Appartement de la bobine à fil foncé','Habitante qui aime repriser','Range bobines, liens et tissus','darkspools','needlewheel',0),
('Maison du vase au petit col large','Famille et deux amis','Prépare vaisselle et petit vase','widevase','handlepots',2),
('Foyer du jeu de quatre cubes gravés','Couple et enfant','Trie cubes de jeu en bois','cubetray','gamecase',2),
('Maison du dessous de tasse des aïeux','Couple de retraités','Réunit dessous de tasse et souvenirs','wovenmat','keepsakerack',1),
('Appartement des rouleaux de couture du soir','Apprentie couturière','Range tissus et carnet de couture','linenrack','ribbonbook',0),
('Maison des pinceaux de souvenir','Famille et invité','Range accessoires de dessin et carnet','brushtray','folio',2),
('Refuge des rampes de repère de la carte','Guilde de jeunes voyageurs','Compose maquettes de rampes et notes','rampmodels','foldedmap',3),
('Foyer du renardeau et du chariot','Parents et deux enfants','Décore figurine et jouet','foxfigure','toycart',2),
('Appartement des baies taillées','Jeune habitant','Dispose baies stylisées sur plat','berryplate','dishrack',0),
('Maison des gobelets emboîtés anciens','Parents et grand-parent','Range gobelets et notes privées','nestedcups','folio',2),
('Foyer de la bobine et du flacon','Couple de promeneurs','Dépose bobine et flacon décoratif','darkspools','perfumer',1),
('Maison du vase des convives','Famille et deux visiteurs','Dispose vase et tasses','widevase','teatray',2),
('Appartement des cubes à trois points','Apprenti artiste','Trie cubes décoratifs et carnet','cubetray','leafpress',0),
('Foyer du dessous de tasse du matin','Famille de trois','Pose dessous de tasse et panier','wovenmat','lunchbasket',2),
('Maison des rouleaux de toile de la veillée','Deux proches et ami','Dispose rouleaux et tissus repliés','linenrack','stringframe',1),
('Refuge des pinceaux du journal de voyage','Trois compagnons','Trie pinceaux décoratifs et notes de route','brushtray','bootrack',3),
('Maison des petites rampes des aïeux','Couple de retraités','Conserve rampes miniatures et coupelle','rampmodels','pictureframe',1),
('Appartement du renardeau à queue courbe','Jeune voyageuse','Conserve figurine et poupée','foxfigure','clothdoll',0),
('Maison des baies du goûter','Famille et un invité','Dispose baies stylisées et panier','berryplate','fruitnet',2),
('Refuge des gobelets préparés pour demain','Quatre compagnons','Rassemble gobelets, sacs et rouleaux','nestedcups','canteenrack',3),
('Maison de la bobine enveloppée des aïeux','Parents et grand-parent','Conserve bobine textile et souvenirs','darkspools','buttoncase',2),
('Foyer du vase col large et des feuilles','Couple et visiteur','Dispose vase et plante au seuil','widevase','flowerpress',1),
('Maison des cubes à points de l’enfant','Parents et jeune enfant','Range cubes décoratifs et jouets','cubetray','toycart',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+4)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+2)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def wovenmat(m,x,z,c,t,seed):
 box(m,(x,.008,z),(.23,.016,.155),c,ÉTOFFE)
 for i in range(10):
  zz=z+(i-4.5)*.014;m.courbe([(x-.102+j*.012,.020+.002*sin(j*pi/2+i),zz)for j in range(18)],.0035,t,ÉTOFFE,6)
 for s in (-1,1):m.poutre((x-.11,.018,z+s*.073),(x+.11,.018,z+s*.073),.005,c,ÉTOFFE)
def linenrack(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for s in (-1,1):m.poutre((x+s*.094,.026,z),(x+s*.094,.10,z),.010,c,BOIS)
 m.poutre((x-.094,.10,z),(x+.094,.10,z),.008,c,BOIS)
 for i in range(3):
  xx=x+(i-1)*.059;m.poutre((xx,.062,z-.039),(xx,.062,z+.039),.035,t,ÉTOFFE);m.poutre((xx,.093,z-.017),(xx,.093,z+.017),.006,c,ÉTOFFE)
def brushtray(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.17),c)
 for i in range(4):
  xx=x+(i-1.5)*.049;m.poutre((xx,.032,z-.06),(xx,.032,z+.030),.005,t,BOIS);m.boule((xx,.031,z+.047),(.008,.010,.023),c,ÉTOFFE,12,6)
def rampmodels(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.115;box(m,(xx,.04,z+.039),(.055,.028,.028),t);m.poutre((xx,.041,z+.039),(xx,.081,z-.046),.022,t,BOIS);box(m,(xx,.05,z-.047),(.044,.045,.026),c)
def foxfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.20,.022,.12),c);m.boule((x-.017,.058,z),(.056,.035,.030),t,BOIS,20,10);m.boule((x+.036,.082,z),(.031,.025,.027),c,BOIS,18,8)
 for s in (-1,1):m.poutre((x+.035,.101,z+s*.014),(x+.025,.132,z+s*.015),.010,t,BOIS)
 m.courbe([(x-.064,.051,z),(x-.09,.082,z+.017),(x-.079,.113,z+.023)],.017,t,BOIS,8)
def berryplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.06),(.013,.083),(.034,.091),(.035,.081),(.016,.064)],c,ÉMAIL,22,boucher=False)
 for i in range(7):
  a=tau*i/7;xx=x+.047*cos(a);zz=z+.047*sin(a);m.boule((xx,.035,zz),(.019,.02,.019),t,BOIS,18,8);m.boule((xx,.054,zz),(.007,.005,.007),c,BOIS,12,6)
def nestedcups(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.24,.024,.15),c)
 for i in range(2):
  xx=x+(i-.5)*.107;tour(m,(xx,.024,z),[(0,.025),(.007,.035),(.064,.037),(.068,.034),(.068,.029),(.013,.02)],t if i%2 else c,ÉMAIL,20,boucher=False)
  if i==1:tour(m,(xx,.037,z),[(0,.017),(.006,.021),(.042,.023),(.045,.018),(.015,.014)],c,ÉMAIL,18,boucher=False)
def darkspools(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),c)
 for i in range(3):
  xx=x+(i-1)*.065;h=.036+i*.006;tour(m,(xx,.024,z),[(0,.024),(.007,.026),(.01,.021),(h,.020),(h+.006,.026),(h+.013,.024)],c,BOIS,18)
  for j in range(3):m.courbe([(xx+.022*cos(a*tau/20),.034+j*.007,z+.022*sin(a*tau/20))for a in range(21)],.004,t,ÉTOFFE,6)
def widevase(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.031),(.013,.041),(.068,.052),(.103,.035),(.115,.046),(.118,.041),(.118,.034),(.023,.021)],t,ÉMAIL,26,boucher=False)
 for s in (-1,1):m.courbe([(x+s*.041,.031,z),(x+s*.068,.058,z),(x+s*.043,.088,z)],.007,c,LAITON,8)
def cubetray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),c)
 for i in range(4):
  xx=x+(i%2-.5)*.094;zz=z+(i//2-.5)*.073;box(m,(xx,.05,zz),(.052,.052,.052),t if i%2 else c)
  for j in range(i%3+1):m.boule((xx+(j-1)*.011,.077,zz),(.003,.002,.003),c if i%2 else t,BOIS,10,5)
F={f.__name__:f for f in (wovenmat,linenrack,brushtray,rampmodels,foxfigure,berryplate,nestedcups,darkspools,widevase,cubetray)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('wovenmat','berryplate','widevase') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV24'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
