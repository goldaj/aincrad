"""V42 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('72513f', 'd6c1a8', '462f26', 'ada082', 'b87755', 'f4e3d2'), ('45635a', 'c8d1c5', '2c4036', 'a1b29d', '6b9b84', 'e8efe7'), ('775b3e', 'dac9aa', '483725', 'c5b286', 'cb9f5d', 'f2edda'), ('4b4d65', 'c3c4d2', '313143', 'a4a5b8', '8997b8', 'e9ebf2'), ('666d45', 'd0d4b8', '424a31', 'aab48b', '8eaa67', 'eef0db'), ('416066', 'c8d4d4', '294148', 'a1b6b9', '79a6a6', 'eaf1ef'), ('805344', 'ddc4af', '503229', 'c3a78f', 'c07c61', 'f3e7d8'), ('55704f', 'cbd6c3', '3b4e34', 'b4bf9e', '8aa978', 'eaf0e4'), ('77566b', 'ddcbd6', '4a3445', 'c0aabe', 'b88ca6', 'f3e7ef'), ('536c65', 'c7d1c6', '35463f', 'b4bfae', '99b59b', 'e9f0e9'))
DATA=(
('Logis des pinces de séchage au soleil', 'Famille de trois', 'Trie linge et pinces de séchage', 'clothespegs', 'mealboard', 2),
('Foyer de la guirlande aux fanions sourds', 'Couple de voisins', 'Prépare et répare marques de fête', 'festivalflags', 'ribbonrack', 1),
('Appartement du mortier à épices de cuisine', 'Jeune habitante', 'Prépare ses aromates avec carnet', 'kitchenmortars', 'chalktray', 0),
('Refuge des peignes de toilette du départ', 'Quatre compagnons', 'Se prépare avant une marche', 'combstands', 'routeposts', 3),
('Maison de la cachette aux petits cadenas', 'Parents et enfant', 'Garde coffret et jeux de clés décoratives', 'lockboxes', 'toycart', 2),
('Foyer des lanternons sculptés de veillée', 'Couple de jardiniers', 'Prépare petites lanternes décoratives', 'lanternornaments', 'fruitboard', 1),
('Refuge des boucles de cuir à réparer', 'Trois marcheurs', 'Range pièces de sac et notes', 'strapbuckles', 'travelpack', 3),
('Appartement des filtres à tisane percés', 'Habitante qui aime repriser', 'Dispose les accessoires de tisane', 'teaeggs', 'needlewheel', 0),
('Maison du jeu des toupies des enfants', 'Famille et deux amis', 'Prépare les jeux de table', 'spintops', 'handlepots', 2),
('Foyer des médaillons des anniversaires', 'Couple et enfant', 'Conserve bijoux décoratifs et souvenirs', 'memorialmedals', 'gamecase', 2),
('Maison du linge et des pinces des aînés', 'Couple de retraités', 'Réunit tissus à plier', 'clothespegs', 'keepsakerack', 1),
('Appartement des fanions de la fête du seuil', 'Apprentie couturière', 'Range tissus et fanions reliés', 'festivalflags', 'ribbonbook', 0),
('Maison du mortier aux aromates partagés', 'Famille et invité', 'Prépare les assaisonnements', 'kitchenmortars', 'folio', 2),
('Refuge des peignes du retour de piste', 'Guilde de jeunes voyageurs', 'Range accessoires personnels', 'combstands', 'foldedmap', 3),
('Foyer des coffrets à cachette de famille', 'Parents et deux enfants', 'Range trésors et jouets', 'lockboxes', 'toycart', 2),
('Appartement du lanternon de bois au matin', 'Jeune habitant', 'Dispose objets sculptés', 'lanternornaments', 'dishrack', 0),
('Maison des sangles de la veille', 'Parents et grand-parent', 'Range équipements de route', 'strapbuckles', 'folio', 2),
('Foyer des filtres à infusion du balcon', 'Couple de promeneurs', 'Dépose accessoires de tisane', 'teaeggs', 'perfumer', 1),
('Maison des toupies du repas des cousins', 'Famille et deux visiteurs', 'Prépare jeux et repas', 'spintops', 'teatray', 2),
('Appartement du médaillon de carnet', 'Apprenti artiste', 'Conserve médaille et carnet', 'memorialmedals', 'leafpress', 0),
('Foyer des pinces à linge fines du soir', 'Famille de trois', 'Prépare le linge du lendemain', 'clothespegs', 'lunchbasket', 2),
('Maison des fanions à recoudre de veillée', 'Deux proches et ami', 'Recoud fanions décoratifs', 'festivalflags', 'stringframe', 1),
('Refuge du mortier des marcheurs', 'Trois compagnons', 'Prépare herbes et notes de route', 'kitchenmortars', 'bootrack', 3),
('Maison des peignes de souvenir sculptés', 'Couple de retraités', 'Conserve accessoires et souvenirs', 'combstands', 'pictureframe', 1),
('Appartement du petit coffret verrouillé', 'Jeune voyageuse', 'Conserve objets privés', 'lockboxes', 'clothdoll', 0),
('Maison des lanternons des convives', 'Famille et un invité', 'Dispose décors et repas', 'lanternornaments', 'fruitnet', 2),
('Refuge des sangles du départ matinal', 'Quatre compagnons', 'Rassemble sangles, sacs et rouleaux', 'strapbuckles', 'canteenrack', 3),
('Maison des filtres à tisane des anciens', 'Parents et grand-parent', 'Prépare tisane et souvenirs', 'teaeggs', 'buttoncase', 2),
('Foyer des toupies du jardin de cour', 'Couple et visiteur', 'Dispose jouets et plante', 'spintops', 'flowerpress', 1),
('Maison des médaillons de l’enfant', 'Parents et jeune enfant', 'Range objets de souvenir', 'memorialmedals', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+8)%len(P)];table=('pied_central','treteaux','etabli')[(i+size)%3];bed=('montants','alcove','baldaquin')[(i//2+size)%3];stock=('etagere','commode','coffre')[(i//3+size)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def clothespegs(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.077;zz=z+(i//3-.5)*.069
  for s in (-1,1):
   m.poutre((xx+s*.009,.032,zz-.025),(xx+s*.006,.038,zz+.026),.008,t if i%2 else c,BOIS)
  m.courbe([(xx+.013*cos(a*tau/20),.044+.011*sin(a*tau/20),zz)for a in range(21)],.0018,'988a70',FER,7)
def festivalflags(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.092;zz=z-.015
  m.poutre((xx-.039,.032,zz-.044),(xx+.039,.032,zz-.044),.003,c,BOIS)
  for j in range(4):
   u=xx-.033+j*.016;v=u+.018
   m.face([(u,.032,zz-.041),(v,.032,zz-.041),(v,.035,zz+.025),(u+.009,.039,zz+.037),(u,.035,zz+.025)],t if (j+i)%2 else c,ÉTOFFE)
def kitchenmortars(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.146
  tour(m,(xx,0,z),[(0,.042),(.009,.051),(.028,.052),(.056,.067),(.062,.064),(.048,.051),(.012,.036)],t if i%2 else c,GRÈS,26,boucher=False)
  m.poutre((xx-.023,.024,z-.018),(xx+.045,.101,z+.033),.009,c,BOIS)
  m.boule((xx-.023,.027,z-.018),(.015,.013,.014),c,BOIS,18,8)
def combstands(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13
  box(m,(xx,.035,z-.011),(.097,.024,.024),t)
  for j in range(9):m.poutre((xx-.044+j*.011,.034,z-.001),(xx-.044+j*.011,.031,z+.041),.003,c,BOIS)
  m.courbe([(xx+.036*cos(a*pi/20),.047+.017*sin(a*pi/20),z-.02)for a in range(21)],.003,c,BOIS,8)
def lockboxes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133
  box(m,(xx,.047,z),(.104,.050,.09),t)
  box(m,(xx,.077,z),(.110,.012,.095),c)
  for s in (-1,1):box(m,(xx+s*.034,.052,z+.047),(.012,.056,.004),c)
  box(m,(xx,.048,z+.050),(.029,.033,.005),'b49a68')
  m.courbe([(xx+.009*cos(a*pi/16),.064+.018*sin(a*pi/16),z+.053)for a in range(17)],.003,'b49a68',LAITON,7)
def lanternornaments(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.13;h=.080+.022*i
  tour(m,(xx,.022,z),[(0,.042),(.006,.046),(.012,.039)],c,BOIS,16)
  for j in range(6):
   a=tau*j/6;m.poutre((xx+.036*cos(a),.030,z+.036*sin(a)),(xx+.030*cos(a),.022+h,z+.030*sin(a)),.004,t,BOIS)
  tour(m,(xx,.022+h,z),[(0,.042),(.010,.036),(.026,.012)],c,BOIS,16)
  m.courbe([(xx+.012*cos(a*pi/12),.048+h+.012*sin(a*pi/12),z)for a in range(13)],.003,c,BOIS,8)
def strapbuckles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  box(m,(xx,.030,z),(.020,.016,.119),t if i%2 else c)
  for u,v in (((-.018,-.015),(.018,-.015)),((.018,-.015),(.018,.021)),((.018,.021),(-.018,.021)),((-.018,.021),(-.018,-.015))):
   m.poutre((xx+u[0],.045,z+u[1]),(xx+v[0],.045,z+v[1]),.003,'b69b6b',LAITON)
  m.poutre((xx,.044,z-.015),(xx,.044,z+.023),.0025,'b69b6b',LAITON)
def teaeggs(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133
  tour(m,(xx,.022,z),[(0,.025),(.010,.039),(.04,.045),(.061,.026),(.064,.021),(.016,.020)],c,ÉMAIL,26,boucher=False)
  for j in range(16):
   a=j*tau/16
   m.courbe([(xx+.041*cos(a),.045,z+.041*sin(a)),(xx+.040*cos(a+.1),.061,z+.040*sin(a+.1)),(xx+.030*cos(a+.2),.077,z+.030*sin(a+.2))],.002,'a69875',LAITON,6)
  m.courbe([(xx+.017*cos(a*pi/12),.086+.016*sin(a*pi/12),z)for a in range(13)],.0025,'a69875',LAITON,7)
def spintops(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.089;h=.051+.01*(i%2)
  tour(m,(xx,.022,z),[(0,.003),(.012,.013),(.025,.034),(.033,.035),(h,.020),(h+.006,.008),(h+.023,.006)],t if i%2 else c,BOIS,30)
  m.courbe([(xx+.035*cos(a*tau/32),.053,z+.035*sin(a*tau/32))for a in range(33)],.002,c,BOIS,7)
def memorialmedals(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;radius=.028+i*.002
  tour(m,(xx,.022,z),[(0,radius),(.005,radius+.002),(.012,radius+.002),(.015,radius-.002)],'b29b6c',LAITON,32)
  for j in range(4):
   a=j*tau/4;m.poutre((xx,.038,z),(xx+.020*cos(a),.038,z+.020*sin(a)),.002,t,BOIS)
  m.courbe([(xx+.008*cos(a*tau/24),.036,z+.037+.008*sin(a*tau/24))for a in range(25)],.0025,'b29b6c',LAITON,8)
F={f.__name__:f for f in (clothespegs,festivalflags,kitchenmortars,combstands,lockboxes,lanternornaments,strapbuckles,teaeggs,spintops,memorialmedals)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('kitchenmortars','teaeggs','spintops') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV42'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
