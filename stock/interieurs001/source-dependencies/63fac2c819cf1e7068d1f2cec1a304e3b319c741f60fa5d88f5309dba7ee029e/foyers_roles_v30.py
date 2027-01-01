"""V30 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('71604f', 'c8c0ab', '4a3831', 'bda58e', 'a38c71', 'eee5d9'), ('536b65', 'bdc7be', '374e48', 'b2a28c', '879c91', 'e5ede6'), ('805a50', 'cdb9ac', '543b36', 'c29f82', 'b5907b', 'f1e4dc'), ('626579', 'c4c6cf', '414350', 'b9aa96', '9f9faf', 'eae9ee'), ('746a4e', 'c8bc9c', '504738', 'c2af83', 'b2a26d', 'ede4d0'), ('596872', 'b5c5c8', '3e4c57', 'afaa96', '909eaa', 'e6eced'), ('875d48', 'cebf9e', '5b402e', 'c9a877', 'b9a170', 'f0e2d0'), ('696b57', 'c5c9b5', '454a3d', 'b8ab92', 'a2a984', 'eaebdf'), ('775866', 'c6b6c1', '503b48', 'b8a198', 'b18b9e', 'efe3e4'), ('5e6057', 'c1c1af', '3e4339', 'b8a98c', 'a49b88', 'e9e7da'))
DATA=(
('Logis du tamis à deux poignées', 'Famille de trois', 'Trie herbes et farine sur un tamis décoratif', 'herbsieve', 'mealboard', 2),
('Foyer du châle plié et noué', 'Couple de voisins', 'Range tissu et accessoires', 'boundshawl', 'ribbonrack', 1),
('Appartement des trois cachets de bois', 'Jeune artisane', 'Organise cachets et dessins', 'stamptray', 'chalktray', 0),
('Refuge du repère à cadran incliné', 'Quatre compagnons', 'Compose repères fictifs de voyage', 'dialstand', 'routeposts', 3),
('Maison de l’écureuil au gland sculpté', 'Parents et enfant', 'Conserve figurine et jouet', 'squirrelfigure', 'toycart', 2),
('Foyer du plat aux prunes sculptées', 'Couple de jardiniers', 'Pose fruits de bois et portions du repas', 'plumdish', 'fruitboard', 1),
('Refuge des flacons à capuchons striés', 'Trois marcheurs', 'Rassemble petits flacons et notes', 'ribbedflasks', 'travelpack', 3),
('Appartement du pot d’onguent à couvercle', 'Habitante qui aime repriser', 'Range accessoires de toilette', 'balmjar', 'needlewheel', 0),
('Maison des deux écuelles longues', 'Famille et deux amis', 'Prépare les plats et vaisselle', 'woodtrenchers', 'handlepots', 2),
('Foyer du jeu des anneaux sur axe', 'Couple et enfant', 'Trie pièces de jeu en bois', 'ringstack', 'gamecase', 2),
('Maison des tamis de table des aïeux', 'Couple de retraités', 'Réunit tamis et souvenirs', 'herbsieve', 'keepsakerack', 1),
('Appartement du châle des soirs frais', 'Apprentie couturière', 'Range châle et carnet', 'boundshawl', 'ribbonbook', 0),
('Maison des cachets sur plateau gravé', 'Famille et invité', 'Range accessoires de dessin et carnet', 'stamptray', 'folio', 2),
('Refuge du cadran des chemins éloignés', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'dialstand', 'foldedmap', 3),
('Foyer de l’écureuil et du chariot', 'Parents et deux enfants', 'Décore figurine et jouet', 'squirrelfigure', 'toycart', 2),
('Appartement des prunes sur plat ovale', 'Jeune habitant', 'Dispose fruits stylisés sur plat', 'plumdish', 'dishrack', 0),
('Maison des flacons au col de laiton', 'Parents et grand-parent', 'Range flacons et notes privées', 'ribbedflasks', 'folio', 2),
('Foyer du pot d’onguent et du flacon', 'Couple de promeneurs', 'Dépose accessoires de toilette', 'balmjar', 'perfumer', 1),
('Maison des écuelles taillées des convives', 'Famille et deux visiteurs', 'Dispose écuelles et tasses', 'woodtrenchers', 'teatray', 2),
('Appartement des anneaux de jeu et carnet', 'Apprenti artiste', 'Trie pièces et carnet', 'ringstack', 'leafpress', 0),
('Foyer du tamis des herbes du goûter', 'Famille de trois', 'Pose tamis décoratif et portions', 'herbsieve', 'lunchbasket', 2),
('Maison du châle noué de la veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'boundshawl', 'stringframe', 1),
('Refuge des cachets du carnet de route', 'Trois compagnons', 'Trie accessoires et notes de route', 'stamptray', 'bootrack', 3),
('Maison du cadran souvenir des saisons', 'Couple de retraités', 'Conserve cadran décoratif et coupelle', 'dialstand', 'pictureframe', 1),
('Appartement de l’écureuil de poche', 'Jeune voyageuse', 'Conserve figurine et poupée', 'squirrelfigure', 'clothdoll', 0),
('Maison des prunes du repas partagé', 'Famille et un invité', 'Dispose fruits de bois et panier', 'plumdish', 'fruitnet', 2),
('Refuge des flacons striés pour demain', 'Quatre compagnons', 'Rassemble flacons, sacs et rouleaux', 'ribbedflasks', 'canteenrack', 3),
('Maison du pot rond et des souvenirs', 'Parents et grand-parent', 'Conserve pot et souvenirs', 'balmjar', 'buttoncase', 2),
('Foyer des écuelles et feuilles du seuil', 'Couple et visiteur', 'Dispose écuelles et plante', 'woodtrenchers', 'flowerpress', 1),
('Maison des anneaux de jeu d’enfant', 'Parents et jeune enfant', 'Range anneaux et jouets', 'ringstack', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+4)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+1)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))

def herbsieve(m,x,z,c,t,seed):
 tour(m,(x,.018,z),[(0,.095),(.015,.113),(.055,.122),(.062,.113),(.006,.103)],c,BOIS,24,boucher=False)
 for i in range(-4,5):
  k=i*.019;d=sqrt(.099**2-k*k);m.poutre((x+k,.024,z-d),(x+k,.024,z+d),.0025,t,BOIS);m.poutre((x-d,.028,z+k),(x+d,.028,z+k),.0025,t,BOIS)
 for side in (-1,1):
  box(m,(x+side*.145,.042,z),(.060,.023,.055),t)
def boundshawl(m,x,z,c,t,seed):
 box(m,(x,.009,z),(.30,.018,.20),c)
 for i in range(3):
  m.boule((x+(i-1)*.008,.03+i*.021,z),(.119,.017,.075-i*.004),t if i%2 else c,ÉTOFFE,28,8)
 for u in (-.063,.063):m.courbe([(x+u,.020,z-.08),(x+u,.068,z-.08),(x+u,.088,z),(x+u,.054,z+.08)],.005,c,ÉTOFFE,8)
def stamptray(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.32,.024,.20),c)
 for i in range(3):
  xx=x+(i-1)*.091;box(m,(xx,.041,z),(.061,.034,.064),t);tour(m,(xx,.058,z),[(0,.023),(.012,.017),(.036,.024),(.061,.016),(.069,.008)],c,BOIS,16)
def dialstand(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.28,.024,.19),c)
 for su in (-1,1):box(m,(x+su*.074,.047,z),(.028,.046,.11),t)
 tour(m,(x,.07,z),[(0,.081),(.012,.091),(.022,.095),(.026,.087),(.020,.078)],c,BOIS,30,boucher=False)
 for i in range(8):
  a=tau*i/8;m.poutre((x+.067*cos(a),.089,z+.067*sin(a)),(x+.077*cos(a),.091,z+.077*sin(a)),.0025,t,LAITON)
 m.poutre((x,.093,z-.052),(x,.093,z+.061),.004,t,LAITON)
def squirrelfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.15),c);m.boule((x+.011,.061,z),(.035,.047,.032),t,BOIS,24,10);m.boule((x+.024,.106,z),(.024,.024,.024),c,BOIS,18,8)
 m.courbe([(x-.018,.038,z),(x-.067,.059,z),(x-.073,.115,z),(x-.049,.148,z),(x-.023,.126,z)],.019,t,BOIS,10)
 for side in (-1,1):
  m.boule((x+.020,.124,z+side*.012),(.009,.014,.009),c,BOIS,14,7)
 m.boule((x+.062,.073,z),(.018,.023,.018),t,BOIS,16,8)
def plumdish(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.08),(.011,.118),(.031,.132),(.036,.122),(.015,.085)],c,ÉMAIL,28,boucher=False)
 for i in range(5):
  a=tau*i/5;m.boule((x+.056*cos(a),.044,z+.049*sin(a)),(.026,.031,.023),t if i%2 else '62546a',BOIS,20,10)
  m.poutre((x+.056*cos(a),.071,z+.049*sin(a)),(x+.056*cos(a),.079,z+.049*sin(a)+.002),.0025,c,BOIS)
def ribbedflasks(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.31,.026,.185),c)
 for i in range(2):
  xx=x+(i-.5)*.135;tour(m,(xx,.026,z),[(0,.042),(.015,.047),(.065,.049),(.103,.035),(.12,.019),(.148,.020)],t,GRÈS,24);tour(m,(xx,.146,z),[(0,.022),(.02,.023),(.023,.018)],c,LAITON,20)
  for j in range(9):
   a=tau*j/9;m.poutre((xx+.048*cos(a),.050,z+.048*sin(a)),(xx+.046*cos(a),.088,z+.046*sin(a)),.003,c,GRÈS)
def balmjar(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.053),(.012,.066),(.068,.070),(.081,.059)],c,ÉMAIL,24);tour(m,(x,.08,z),[(0,.066),(.015,.071),(.024,.055),(.032,.015)],t,GRÈS,24);m.boule((x,.12,z),(.018,.013,.018),c,BOIS,18,8)
 m.poutre((x+.095,.009,z-.061),(x+.095,.014,z+.073),.008,t,BOIS)
def woodtrenchers(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.145;zz=z+(i-.5)*.04
  box(m,(xx,.011,zz),(.112,.022,.173),c)
  for su in (-1,1):
   box(m,(xx+su*.053,.029,zz),(.012,.032,.17),t);box(m,(xx,.029,zz+su*.081),(.106,.032,.011),t)
def ringstack(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.30,.024,.19),c)
 for i in range(3):
  xx=x+(i-1)*.087;h=.065+.018*i;m.poutre((xx,.024,z),(xx,h,z),.009,c,BOIS)
  for j in range(i+1):
   y=.031+j*.014;m.courbe([(xx+.03*cos(a*tau/24),y,z+.03*sin(a*tau/24))for a in range(25)],.005,t if j%2 else c,BOIS,7)
F={f.__name__:f for f in (herbsieve,boundshawl,stamptray,dialstand,squirrelfigure,plumdish,ribbedflasks,balmjar,woodtrenchers,ringstack)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('herbsieve','plumdish','woodtrenchers') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV30'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
