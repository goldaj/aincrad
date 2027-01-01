"""V32 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6c6451', 'cfbda2', '423b30', 'c3af8b', 'a78f73', 'f1e7d4'), ('5a6c61', 'c1c9b9', '384a41', 'b4a58c', '879c89', 'e7ede5'), ('805650', 'd0bdae', '533e39', 'c29e84', 'b48f7f', 'f0e2d9'), ('66667b', 'c3c4d2', '444652', 'b8a99a', 'a0a0b2', 'e9e9ee'), ('74694b', 'cabb9b', '504737', 'c4b085', 'b4a26a', 'eee4cf'), ('4c6771', 'b6c8ce', '354c54', 'a9a990', '87a1ac', 'e5edef'), ('865c4a', 'd2c19e', '5a3d30', 'cba778', 'bba270', 'f2e3d1'), ('6a715a', 'c8c9b2', '454c39', 'b9ae91', 'a4a986', 'ebeddf'), ('785665', 'cfbcc7', '503b48', 'bba298', 'b08a9c', 'efe1e6'), ('576159', 'bebfae', '3a453c', 'b6aa89', 'a2a08a', 'e9e8dc'))
DATA=(
('Logis des mortiers de cuisine en pierre', 'Famille de trois', 'Trie herbes et épices dans des mortiers', 'mortarpair', 'mealboard', 2),
('Foyer du coussin à épingles de couture', 'Couple de voisins', 'Range tissu et accessoires', 'pincushion', 'ribbonrack', 1),
('Appartement des plumes dans étui de bois', 'Jeune artisane', 'Organise plumes et dessins', 'quillcase', 'chalktray', 0),
('Refuge des repères aux balises peintes', 'Quatre compagnons', 'Compose repères fictifs de voyage', 'waymarkers', 'routeposts', 3),
('Maison du petit escargot sculpté', 'Parents et enfant', 'Conserve figurine et jouet', 'snailfigure', 'toycart', 2),
('Foyer du plat aux figues de bois', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'figplate', 'fruitboard', 1),
('Refuge des gobelets en cuir rigide', 'Trois marcheurs', 'Rassemble tasses et notes', 'leathercups', 'travelpack', 3),
('Appartement du peigne et de sa coupelle', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'combtray', 'needlewheel', 0),
('Maison des plats hauts sur pieds', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'pedestalplates', 'handlepots', 2),
('Foyer du jeu de jetons dentelés', 'Couple et enfant', 'Trie pièces de jeu en bois', 'notchedtokens', 'gamecase', 2),
('Maison des mortiers du livre de cuisine', 'Couple de retraités', 'Réunit mortiers et souvenirs', 'mortarpair', 'keepsakerack', 1),
('Appartement du coussin cousu à la main', 'Apprentie couturière', 'Range coussin et carnet', 'pincushion', 'ribbonbook', 0),
('Maison des plumes en étui rainuré', 'Famille et invité', 'Range accessoires de dessin et carnet', 'quillcase', 'folio', 2),
('Refuge des balises de chemin de pierre', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'waymarkers', 'foldedmap', 3),
('Foyer de l’escargot et du chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'snailfigure', 'toycart', 2),
('Appartement des figues au plat clair', 'Jeune habitant', 'Dispose fruits stylisés sur plat', 'figplate', 'dishrack', 0),
('Maison des gobelets cousus d’autrefois', 'Parents et grand-parent', 'Range gobelets et notes privées', 'leathercups', 'folio', 2),
('Foyer du peigne et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'combtray', 'perfumer', 1),
('Maison des plats sur socle du dimanche', 'Famille et deux visiteurs', 'Dispose plats et tasses', 'pedestalplates', 'teatray', 2),
('Appartement des jetons découpés et carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'notchedtokens', 'leafpress', 0),
('Foyer des mortiers de la cuisine du midi', 'Famille de trois', 'Pose mortiers et portions', 'mortarpair', 'lunchbasket', 2),
('Maison du coussin à fil de la veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'pincushion', 'stringframe', 1),
('Refuge des plumes du courrier de route', 'Trois compagnons', 'Trie accessoires et notes de route', 'quillcase', 'bootrack', 3),
('Maison des balises peintes de souvenir', 'Couple de retraités', 'Conserve balises et coupelle', 'waymarkers', 'pictureframe', 1),
('Appartement de l’escargot de poche', 'Jeune voyageuse', 'Conserve figurine et poupée', 'snailfigure', 'clothdoll', 0),
('Maison des figues du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'figplate', 'fruitnet', 2),
('Refuge des gobelets gainés du matin', 'Quatre compagnons', 'Rassemble gobelets, sacs et rouleaux', 'leathercups', 'canteenrack', 3),
('Maison du peigne aux dents anciennes', 'Parents et grand-parent', 'Conserve peigne et souvenirs', 'combtray', 'buttoncase', 2),
('Foyer des plats sur pieds et feuilles', 'Couple et visiteur', 'Dispose plats et plante', 'pedestalplates', 'flowerpress', 1),
('Maison des jetons du jeu d’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'notchedtokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+7)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))



def mortarpair(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.137;r=.061-i*.009
  tour(m,(xx,0,z),[(0,r*.69),(.013,r*.82),(.047,r),(.063,r*.98),(.068,r*.87),(.020,r*.60)],t if i else c,GRÈS,26,boucher=False)
  m.poutre((xx-.015,.035,z-.011),(xx+.026,.103,z+.029),.011,c,BOIS);m.boule((xx-.015,.035,z-.011),(.016,.017,.016),c,BOIS,18,8)
def pincushion(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.15),c);m.boule((x,.052,z),(.083,.039,.058),t,ÉTOFFE,28,12)
 for i in range(5):
  xx=x+(i-2)*.025;zz=z+(i%2-.5)*.034;m.poutre((xx,.080,zz),(xx+.008,.107,zz+.006),.0017,c,FER);m.boule((xx+.008,.107,zz+.006),(.005,.005,.005),c,BOIS,12,6)
def quillcase(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for side in (-1,1):box(m,(x+side*.145,.03,z),(.017,.036,.19),t);box(m,(x,.03,z+side*.088),(.29,.036,.017),t)
 for j in range(3):
  zz=z+(j-1)*.052;m.poutre((x-.11,.034,zz),(x+.10,.044,zz),.003,c,BOIS)
  for side in (-1,1):
   for i in range(7):
    xx=x+.02+i*.012;m.poutre((xx,.043,zz),(xx+.017,.044,zz+side*(.018-i*.0015)),.0016,t,ÉTOFFE)
def waymarkers(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.19),c)
 for i in range(3):
  xx=x+(i-1)*.093;h=.095+i*.014;box(m,(xx,.024+h/2,z),(.032,h,.034),c)
  for j in range(2):
   yy=.046+j*.035;box(m,(xx+(.017 if j%2 else -.017),yy,z),(.065,.017,.023),t)
def snailfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.245,.022,.155),c);m.boule((x+.017,.04,z),(.084,.020,.027),t,BOIS,26,10);m.boule((x-.021,.078,z),(.046,.044,.032),c,BOIS,26,10)
 for side in (-1,1):
  m.courbe([(x-.020+.031*(1-a/36)*cos(a*tau/15),.078+.031*(1-a/36)*sin(a*tau/15),z+side*.031)for a in range(32)],.003,t,BOIS,7)
  m.poutre((x+.075,.054,z+side*.010),(x+.090,.076,z+side*.015),.003,c,BOIS)
def figplate(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.077),(.013,.113),(.035,.13),(.039,.12),(.018,.083)],c,ÉMAIL,26,boucher=False)
 for i in range(5):
  a=tau*i/5;xx=x+.058*cos(a);zz=z+.051*sin(a);tour(m,(xx,.014,zz),[(0,.011),(.014,.025),(.032,.024),(.046,.014),(.055,.007)],t if i%2 else '745665',BOIS,20);m.poutre((xx,.067,zz),(xx+.004,.078,zz),.003,c,BOIS)
def leathercups(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.14;rad=.048
  tour(m,(xx,.024,z),[(0,.036),(.012,.04),(.092,rad),(.096,.044),(.023,.031)],t if i else c,BOIS,24,boucher=False)
  for y in (.043,.11):m.courbe([(xx+(.04+(y-.043)*.1)*cos(a*tau/24),y,z+(.04+(y-.043)*.1)*sin(a*tau/24))for a in range(25)],.003,c,ÉTOFFE,7)
  for j in range(5):m.poutre((xx-.006,.048+j*.012,z+.042),(xx+.006,.053+j*.012,z+.043),.0012,t,ÉTOFFE)
def combtray(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.18),c)
 box(m,(x-.03,.042,z+.03),(.13,.027,.039),t)
 for i in range(10):
  xx=x-.087+i*.013;m.poutre((xx,.037,z+.014),(xx,.034,z-.041),.003,c,BOIS)
 m.boule((x+.099,.045,z+.009),(.029,.023,.026),t,GRÈS,18,8)
def pedestalplates(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.135;h=.037+i*.014
  tour(m,(xx,0,z),[(0,.036),(.008,.04),(.018,.021),(h,.019),(h+.005,.046),(h+.019,.061),(h+.022,.055),(h+.010,.04)],c if i else t,ÉMAIL,24,boucher=False)
def notchedtokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.31,.024,.19),c)
 for i in range(5):
  xx=x+(i%3-1)*.082;zz=z+(i//3-.5)*.074;rad=.028
  pts=[(xx+rad*(.82 if j%2 else 1)*cos(j*tau/16),zz+rad*(.82 if j%2 else 1)*sin(j*tau/16))for j in range(16)]
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%16];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.024,v),(a,.024,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.024,zz),(a,.024,b),(u,.024,v)],c,BOIS)
F={f.__name__:f for f in (mortarpair,pincushion,quillcase,waymarkers,snailfigure,figplate,leathercups,combtray,pedestalplates,notchedtokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('mortarpair','figplate','pedestalplates') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV32'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
