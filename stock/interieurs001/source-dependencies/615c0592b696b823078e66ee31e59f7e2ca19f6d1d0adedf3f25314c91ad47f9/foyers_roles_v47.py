"""V47 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6c5342', 'd8c6b0', '443528', 'b7a58d', 'b58d68', 'f3e5d6'), ('456760', 'c5d2c7', '2a3e35', 'a4b7a7', '759c88', 'e8f0e7'), ('805344', 'd8c0b1', '4c3029', 'bfa38f', 'c27b5e', 'f4e7da'), ('535b73', 'c6cddd', '34394c', 'aeb2c1', '8d9bc3', 'ecf0f7'), ('6a6b45', 'd5d3b0', '44482a', 'b8ba94', 'a4a961', 'edf0d8'), ('41636b', 'c7d7d9', '29414a', 'a9b9be', '7ba7b6', 'eaf2f3'), ('78593b', 'dec8a3', '503a25', 'c8af79', 'c69a5e', 'f4e8d1'), ('577150', 'cbd7c3', '354932', 'b2c2a3', '8cab79', 'eaf0e4'), ('77566b', 'd9c6d6', '4a3445', 'bea7bc', 'bd87a6', 'f3e8ef'), ('536c5f', 'c7d3c7', '35463a', 'afc0a9', '8daa8b', 'e9f0e9'))
DATA=(
('Logis des planches à coquille du repas', 'Famille de trois', 'Pose portions et planches décorées', 'shellboards', 'mealboard', 2),
('Foyer des bobines à petits glands', 'Couple de voisins', 'Range accessoires privés', 'tasselreels', 'ribbonrack', 1),
('Appartement des livrets cousus à la main', 'Jeune artisane', 'Entretient encriers et carnet', 'stitchedbooklets', 'chalktray', 0),
('Refuge des marches miniatures du parcours', 'Quatre compagnons', 'Compose repères fictifs de passage', 'stairmodels', 'routeposts', 3),
('Maison de l’écureuil sculpté à queue ronde', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'squirrelfigure', 'toycart', 2),
('Foyer des petites soucoupes à coquillage', 'Couple de jardiniers', 'Prépare plateaux de collation', 'shellsaucers', 'fruitboard', 1),
('Refuge des couverts enroulés de route', 'Trois marcheurs', 'Rassemble objets de route et notes', 'utensilwraps', 'travelpack', 3),
('Appartement des plaquettes de tresses cousues', 'Habitante qui aime repriser', 'Range accessoires de couture', 'braidcards', 'needlewheel', 0),
('Maison des cachets de cire décoratifs', 'Famille et deux amis', 'Prépare cachets fictifs et repas', 'sealingblocks', 'handlepots', 2),
('Foyer des jetons hexagones gravés', 'Couple et enfant', 'Trie pièces de jeu en bois', 'honeycombtokens', 'gamecase', 2),
('Maison des planches gravées des aînés', 'Couple de retraités', 'Réunit planches et souvenirs', 'shellboards', 'keepsakerack', 1),
('Appartement des glands de couture et linge', 'Apprentie couturière', 'Range tissus et carnet', 'tasselreels', 'ribbonbook', 0),
('Maison des livrets cousus des histoires', 'Famille et invité', 'Range accessoires de lecture', 'stitchedbooklets', 'folio', 2),
('Refuge des marches miniatures de la carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'stairmodels', 'foldedmap', 3),
('Foyer de l’écureuil taillé et des jouets', 'Parents et deux enfants', 'Décore figurine et jouet', 'squirrelfigure', 'toycart', 2),
('Appartement des soucoupes coquillages de collation', 'Jeune habitant', 'Dispose portions en soucoupe', 'shellsaucers', 'dishrack', 0),
('Maison des couverts enroulés du retour', 'Parents et grand-parent', 'Range équipements de route', 'utensilwraps', 'folio', 2),
('Foyer des plaquettes de tresses de promenade', 'Couple de promeneurs', 'Dépose accessoires de couture', 'braidcards', 'perfumer', 1),
('Maison des cachets de cire des convives', 'Famille et deux visiteurs', 'Dispose décors et coupelles', 'sealingblocks', 'teatray', 2),
('Appartement des hexagones et carnet de jeu', 'Apprenti artiste', 'Trie jetons et carnet', 'honeycombtokens', 'leafpress', 0),
('Foyer des planches à coquille du goûter', 'Famille de trois', 'Pose planches et portions', 'shellboards', 'lunchbasket', 2),
('Maison des glands recousus en veillée', 'Deux proches et ami', 'Range accessoires de reprise', 'tasselreels', 'stringframe', 1),
('Refuge des livrets du guide de piste', 'Trois compagnons', 'Trie accessoires et notes de route', 'stitchedbooklets', 'bootrack', 3),
('Maison des marches en souvenir de voyage', 'Couple de retraités', 'Conserve maquettes et coupelle', 'stairmodels', 'pictureframe', 1),
('Appartement de l’écureuil miniature de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'squirrelfigure', 'clothdoll', 0),
('Maison des soucoupes gravées des cousins', 'Famille et un invité', 'Dispose soucoupes et portions', 'shellsaucers', 'fruitnet', 2),
('Refuge des couverts enroulés du départ', 'Quatre compagnons', 'Rassemble couverts et sacs', 'utensilwraps', 'canteenrack', 3),
('Maison des plaquettes de tresses des anciens', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'braidcards', 'buttoncase', 2),
('Foyer des cachets de cire du jardin', 'Couple et visiteur', 'Dispose cachets et plante', 'sealingblocks', 'flowerpress', 1),
('Maison des hexagones du jeu de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'honeycombtokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+7)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def shellboards(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  m.boule((xx,.034,z),(.053,.012,.060),t,BOIS,26,10)
  for j in range(7):
   a=(-.85+j*1.7/6)
   m.poutre((xx,.046,z-.035),(xx+.045*sin(a),.045,z-.035+.075*cos(a)),.0016,c,BOIS)
  m.courbe([(xx+.047*sin(a),.046,z-.035+.082*cos(a))for a in [(-.85+j*1.7/24)for j in range(25)]],.002,c,BOIS,6)
def tasselreels(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.088
  tour(m,(xx,.022,z-.025),[(0,.023),(.005,.029),(.009,.025),(.045,.018),(.049,.026),(.054,.029)],c,BOIS,22)
  for j in range(7):m.courbe([(xx+.020*cos(a*tau/24),.036+.004*j,z-.025+.020*sin(a*tau/24))for a in range(25)],.0024,t,ÉTOFFE,6)
  m.poutre((xx,.039,z+.012),(xx,.038,z+.036),.003,c,ÉTOFFE)
  for j in range(5):m.poutre((xx,.038,z+.032),(xx+(j-2)*.006,.030,z+.061),.002,t,ÉTOFFE)
def stitchedbooklets(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.137;z0=z+.005
  box(m,(xx,.034,z0),(.101,.024,.135),c)
  for j in range(3):box(m,(xx+.003,.038+j*.006,z0),(.092,.004,.124),'d6c6a9')
  box(m,(xx,.059,z0),(.103,.006,.136),t)
  for j in range(5):m.courbe([(xx-.050,.054,z0-.046+j*.023),(xx-.054,.061,z0-.043+j*.023),(xx-.048,.063,z0-.040+j*.023)],.0018,c,ÉTOFFE,6)
def stairmodels(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.131
  for j in range(4):
   h=.014+.013*j;zz=z-.046+j*.025
   box(m,(xx,.022+h/2,zz),(.090,h,.025),t if j%2 else c)
  for s in(-1,1):
   m.poutre((xx+s*.050,.030,z-.058),(xx+s*.050,.083,z+.040),.004,c,BOIS)
def squirrelfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.15),c)
 m.boule((x,.062,z),(.029,.039,.026),t,BOIS,24,12)
 m.boule((x+.018,.101,z),(.022,.021,.020),c,BOIS,20,10)
 m.courbe([(x-.020,.034,z),(x-.052,.061,z),(x-.066,.091,z),(x-.052,.118,z),(x-.027,.119,z),(x-.022,.106,z)],.013,t,BOIS,12)
 for s in(-1,1):
  m.boule((x+.009,.119,z+s*.012),(.007,.012,.007),t,BOIS,14,7)
  m.boule((x+.028,.107,z+s*.013),(.004,.004,.004),c,BOIS,12,6)
  m.boule((x+.020,.025,z+s*.013),(.014,.008,.010),c,BOIS,16,8)
def shellsaucers(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.137;pts=[]
  for j in range(32):
   a=tau*j/32;rad=.050+.008*cos(6*a);pts.append((xx+rad*cos(a),.027,z+rad*sin(a)))
  for j,(u,v,w)in enumerate(pts):
   a,b,d=pts[(j+1)%32];m.face([(xx,.008,z),(u,v,w),(a,b,d)],t,ÉMAIL)
  m.courbe(pts+[pts[0]],.004,c,ÉMAIL,8)
  for j in range(3):m.boule((xx+(j-1)*.022,.023,z+.010),(.009,.008,.012),'b79a69',BOIS,16,8)
def utensilwraps(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  m.boule((xx,.043,z),(.049,.021,.060),t,ÉTOFFE,26,12)
  for j in range(3):
   u=xx+(j-1)*.022
   m.poutre((u,.048,z+.015),(u,.048,z+.063),.003,c,BOIS)
   m.boule((u,.048,z+.067),(.008,.003,.012),c,BOIS,14,7)
  m.courbe([(xx+.049*cos(a*tau/32),.043+.020*sin(a*tau/32),z-.015)for a in range(33)],.003,c,ÉTOFFE,8)
def braidcards(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  box(m,(xx,.030,z),(.110,.016,.120),c)
  for j in range(3):
   u=xx+(j-1)*.029
   for side in (-1,1):
    m.courbe([(u+side*.006*sin(a*pi/4),.042+.002*cos(a*pi/4),z-.045+a*.006)for a in range(16)],.002,t if j%2 else 'bba17b',ÉTOFFE,7)
def sealingblocks(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086
  tour(m,(xx,.022,z-.015),[(0,.027),(.007,.030),(.017,.027),(.024,.014),(.055,.014),(.062,.020)],c,BOIS,24)
  tour(m,(xx,.022,z+.041),[(0,.014),(.009,.017),(.012,.015)],'b56a54',PLEIN,22)
  for j in range(3):
   a=j*tau/3;m.poutre((xx,.035,z+.041),(xx+.010*cos(a),.035,z+.041+.010*sin(a)),.0015,t,BOIS)
def honeycombtokens(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.080;zz=z+(i//3-.5)*.073;pts=[]
  for j in range(6):
   a=j*tau/6;pts.append((xx+.025*cos(a),zz+.025*sin(a)))
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%6];m.face([(xx,.039,zz),(u,.039,v),(a,.039,b)],t if i%2 else c,BOIS);m.face([(u,.022,v),(a,.022,b),(a,.039,b),(u,.039,v)],c,BOIS);m.face([(xx,.022,zz),(a,.022,b),(u,.022,v)],c,BOIS)
  m.courbe([(xx+.012*cos(a*tau/18),.040,zz+.012*sin(a*tau/18))for a in range(19)],.0015,c,BOIS,6)
F={f.__name__:f for f in (shellboards,tasselreels,stitchedbooklets,stairmodels,squirrelfigure,shellsaucers,utensilwraps,braidcards,sealingblocks,honeycombtokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('shellboards','shellsaucers','utensilwraps') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV47'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
