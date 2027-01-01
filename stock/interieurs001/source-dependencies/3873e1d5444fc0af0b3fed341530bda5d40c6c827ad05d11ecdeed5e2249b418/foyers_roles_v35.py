"""V35 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('765b4c', 'd0c0ab', '49392d', 'c1ad8e', 'a38f77', 'eee5d9'), ('566d64', 'bfcabc', '374a44', 'b4a58c', '879d90', 'e6ede7'), ('805a56', 'cebbad', '533e39', 'c29f82', 'b59480', 'efe3dd'), ('646578', 'c4c6ce', '414450', 'baa996', '9f9eae', 'e9e9ee'), ('746951', 'c7bd9e', '50483b', 'c1ae86', 'b1a270', 'eee5d1'), ('506571', 'b8c5c7', '364d57', 'b1ab96', '8e9da8', 'e6eceb'), ('885f4a', 'd0be9e', '5a402f', 'c8a576', 'bba16f', 'f1e2cf'), ('68705b', 'c5c9b4', '454b3c', 'b9ab90', 'a4a986', 'eaebde'), ('78586a', 'c8b7c4', '503c49', 'b9a197', 'b08a9d', 'efe2e4'), ('5d6055', 'c1c1ad', '3f4238', 'b7a88a', 'a49b88', 'e9e7da'))
DATA=(
('Logis des planches à légumes tranchés', 'Famille de trois', 'Prépare les légumes stylisés et partage les repas', 'rootboard', 'mealboard', 2),
('Foyer du chemin de table plié', 'Couple de voisins', 'Range tissu et accessoires', 'napkinlayers', 'ribbonrack', 1),
('Appartement du plateau à sceaux d’argile', 'Jeune artisane', 'Organise sceaux et dessins', 'claymarks', 'chalktray', 0),
('Refuge du puits miniature au petit seau', 'Quatre compagnons', 'Compose repères fictifs de passage', 'wellmodel', 'routeposts', 3),
('Maison de la clairière de champignons sculptés', 'Parents et enfant', 'Conserve figurines de nature et jouet', 'mushroomcluster', 'toycart', 2),
('Foyer du plat aux quartiers de melon', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'melonwedges', 'fruitboard', 1),
('Refuge des bassines de voyage et savons', 'Trois marcheurs', 'Rassemble objets de toilette et notes', 'travelwash', 'travelpack', 3),
('Appartement des flacons ronds de senteurs', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'scentbottles', 'needlewheel', 0),
('Maison du plateau aux chandelles éteintes', 'Famille et deux amis', 'Prépare l’éclairage décoratif des repas', 'candleholders', 'handlepots', 2),
('Foyer des tuiles hexagonales peintes', 'Couple et enfant', 'Trie pièces de jeu en bois', 'hextilegame', 'gamecase', 2),
('Maison de la planche aux légumes d’hiver', 'Couple de retraités', 'Réunit planche et souvenirs', 'rootboard', 'keepsakerack', 1),
('Appartement du chemin de table brodé', 'Apprentie couturière', 'Range linge et carnet', 'napkinlayers', 'ribbonbook', 0),
('Maison des empreintes d’argile en mosaïque', 'Famille et invité', 'Range accessoires de dessin et carnet', 'claymarks', 'folio', 2),
('Refuge de la maquette de puits et carnet', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'wellmodel', 'foldedmap', 3),
('Foyer des petits champignons et du chariot', 'Parents et deux enfants', 'Décore figurines et jouet', 'mushroomcluster', 'toycart', 2),
('Appartement des quartiers de melon sur grès', 'Jeune habitant', 'Dispose fruits stylisés sur plat', 'melonwedges', 'dishrack', 0),
('Maison des bassines de toilette portatives', 'Parents et grand-parent', 'Range bassines et notes privées', 'travelwash', 'folio', 2),
('Foyer des senteurs et du peigne', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'scentbottles', 'perfumer', 1),
('Maison des petites chandelles du repas', 'Famille et deux visiteurs', 'Dispose chandeliers et tasses', 'candleholders', 'teatray', 2),
('Appartement des tuiles de jeu et carnet', 'Apprenti artiste', 'Trie tuiles et carnet', 'hextilegame', 'leafpress', 0),
('Foyer de la planche aux racines du midi', 'Famille de trois', 'Pose légumes et portions', 'rootboard', 'lunchbasket', 2),
('Maison du chemin de table de veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'napkinlayers', 'stringframe', 1),
('Refuge des sceaux décoratifs du journal', 'Trois compagnons', 'Trie accessoires et notes de route', 'claymarks', 'bootrack', 3),
('Maison du puits miniature de souvenir', 'Couple de retraités', 'Conserve maquette et coupelle', 'wellmodel', 'pictureframe', 1),
('Appartement du petit jardin de champignons', 'Jeune voyageuse', 'Conserve figurines et poupée', 'mushroomcluster', 'clothdoll', 0),
('Maison des melons du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'melonwedges', 'fruitnet', 2),
('Refuge des bassines et linges du matin', 'Quatre compagnons', 'Rassemble bassines, sacs et rouleaux', 'travelwash', 'canteenrack', 3),
('Maison des petits flacons ronds des aïeux', 'Parents et grand-parent', 'Conserve flacons et souvenirs', 'scentbottles', 'buttoncase', 2),
('Foyer des chandelles sur plateau et feuilles', 'Couple et visiteur', 'Dispose chandeliers et plante', 'candleholders', 'flowerpress', 1),
('Maison des tuiles hexagonales de l’enfant', 'Parents et jeune enfant', 'Range tuiles et jouets', 'hextilegame', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+1)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+1)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))






def rootboard(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(3):
  xx=x+(i-1)*.063;zz=z-.021
  m.boule((xx,.045,zz),(.029,.021,.047),'a98b63' if i%2 else 'b2a380',BOIS,24,8)
  m.poutre((xx,.048,zz+.044),(xx+.005,.059,zz+.064),.004,'75805b',BOIS)
 for i in range(3):
  xx=x+.074+(i%2)*.036;zz=z+(i//2)*.040+.025
  tour(m,(xx,.024,zz),[(0,.018),(.010,.019),(.013,.016)],t,BOIS,20)
def napkinlayers(m,x,z,c,t,seed):
 box(m,(x,.008,z),(.31,.016,.18),c)
 for j in range(4):
  xx=x+(j%2-.5)*.021;zz=z+(j%3-1)*.008
  m.boule((xx,.026+j*.018,zz),(.125-j*.005,.013,.072-j*.002),t if j%2 else c,ÉTOFFE,28,10)
 for j in range(5):m.courbe([(x-.09+j*.040,.093+.006*sin(a*pi/12),z-.046+a*.008)for a in range(13)],.0018,c,ÉTOFFE,5)
def claymarks(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.20),c)
 for i in range(5):
  xx=x+(i%3-1)*.076;zz=z+(i//3-.5)*.073
  tour(m,(xx,.024,zz),[(0,.027),(.008,.028),(.014,.025)],t if i%2 else c,GRÈS,24)
  for j in range(3):
   a=tau*j/3;m.poutre((xx,.040,zz),(xx+.017*cos(a),.040,zz+.017*sin(a)),.002,c,GRÈS)
def wellmodel(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.27,.024,.19),c)
 tour(m,(x-.028,.024,z),[(0,.060),(.010,.064),(.064,.064),(.068,.056),(.006,.050)],t,GRÈS,24,boucher=False)
 for s in (-1,1):box(m,(x-.028+s*.067,.090,z),(.016,.132,.022),c)
 m.poutre((x-.10,.156,z),(x+.043,.156,z),.009,c,BOIS)
 m.poutre((x-.028,.156,z),(x-.028,.093,z),.0025,t,ÉTOFFE)
 tour(m,(x-.028,.069,z),[(0,.018),(.027,.022),(.03,.018),(.006,.014)],c,BOIS,16,boucher=False)
def mushroomcluster(m,x,z,c,t,seed):
 box(m,(x,.010,z),(.245,.020,.15),c)
 for i,(u,v,h,r)in enumerate(((-.055,-.014,.078,.034),(.021,.017,.106,.039),(.068,-.025,.058,.027))):
  xx=x+u;zz=z+v;tour(m,(xx,.020,zz),[(0,.012),(.011,.015),(h,.010)],t,BOIS,16);tour(m,(xx,.020+h,zz),[(0,r),(.009,r*.95),(.026,r*.72),(.036,.008)],c if i%2 else '9b7557',BOIS,22,boucher=True)
  for j in range(4):
   a=tau*j/4;m.boule((xx+.014*cos(a),.044+h,zz+.014*sin(a)),(.005,.003,.006),t,BOIS,12,6)
def melonwedges(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.077),(.013,.113),(.035,.13),(.039,.12),(.018,.083)],c,ÉMAIL,26,boucher=False)
 for i in range(3):
  xx=x+(i-1)*.064;zz=z+(i%2-.5)*.033
  pts=[(xx+.030*cos(a*pi/12),.046+.027*sin(a*pi/12),zz)for a in range(13)]
  for j in range(12):
   u,y,v=pts[j];q,h,w=pts[j+1];m.face([(u,y,v-.013),(q,h,w-.013),(q,h,w+.013),(u,y,v+.013)],'87a181',BOIS)
   for side in (-1,1):m.face([(xx,.046,zz+side*.013),(u,y,v+side*.013),(q,h,w+side*.013)],'c39b77',BOIS)
  box(m,(xx,.043,zz),(.060,.006,.026),'7f9470')
def travelwash(m,x,z,c,t,seed):
 tour(m,(x-.045,0,z),[(0,.069),(.011,.086),(.044,.094),(.050,.087),(.017,.065)],t,GRÈS,26,boucher=False)
 m.boule((x-.045,.034,z),(.035,.018,.026),c,GRÈS,18,8)
 box(m,(x+.083,.012,z+.034),(.074,.024,.10),c)
 for j in range(2):m.boule((x+.083,.036+j*.015,z+.034),(.033,.011,.043),t,ÉTOFFE,22,8)
def scentbottles(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.29,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083;h=.036+i*.012
  m.boule((xx,.024+h*.78,z),(.029,h,.028),t if i%2 else c,ÉMAIL,22,10)
  tour(m,(xx,.024+h*1.6,z),[(0,.012),(.022,.014),(.027,.009)],c,BOIS,16)
def candleholders(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083;h=.04+i*.019
  tour(m,(xx,.024,z),[(0,.032),(.007,.035),(.016,.022),(.025,.027),(.028,.021)],t,LAITON,22,boucher=False)
  tour(m,(xx,.04,z),[(0,.019),(h,.020),(h+.006,.018)],'dcc7a5',BOIS,18);m.poutre((xx,.046+h,z),(xx+.002,.058+h,z),.0014,c,BOIS)
def hextilegame(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(6):
  xx=x+(i%3-1)*.078;zz=z+(i//3-.5)*.073;a=(i%2)*pi/6
  tour(m,(xx,.024,zz),[(0,.031),(.009,.031),(.013,.027)],t if i%2 else c,BOIS,6)
  m.poutre((xx-.015*cos(a),.039,zz-.015*sin(a)),(xx+.015*cos(a),.039,zz+.015*sin(a)),.002,c,BOIS)
F={f.__name__:f for f in (rootboard,napkinlayers,claymarks,wellmodel,mushroomcluster,melonwedges,travelwash,scentbottles,candleholders,hextilegame)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('rootboard','melonwedges','candleholders') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV35'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
