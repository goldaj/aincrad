"""V45 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('6b513c', 'd7c6ac', '443226', 'b6a48a', 'b18a61', 'f3e5d2'), ('456760', 'c9d4c9', '293e38', 'a7b9aa', '739e89', 'e9f1eb'), ('7d5144', 'd8beb1', '4b3029', 'bea28d', 'c57a5a', 'f3e5d7'), ('535c70', 'c7ccdb', '34394b', 'acb3bc', '899ac0', 'eef0f5'), ('71693d', 'd5cea2', '4a422a', 'bdb37d', 'ae9f51', 'eee8d0'), ('40606d', 'c7d7da', '28404a', 'a5b8bf', '80a7bd', 'eaf2f4'), ('775b38', 'dcc79b', '503a23', 'c5b07a', 'c29857', 'f4e9d1'), ('53704e', 'c8d6bf', '354a30', 'aec2a1', '88a974', 'eaf0e2'), ('78576a', 'd9c7d2', '4a3543', 'bda5b7', 'bd88a2', 'f2e7ee'), ('50695a', 'c5d0c4', '304135', 'acb9a6', '86a98b', 'e9efe5'))
DATA=(
('Logis des moules à galettes cannelés', 'Famille de trois', 'Trie moules de cuisine et portions', 'waferirons', 'mealboard', 2),
('Foyer des petites cuvettes de teinture privée', 'Couple de voisins', 'Reprise de tissus domestiques', 'dyevatbowls', 'ribbonrack', 1),
('Appartement des plumiers à charnière', 'Jeune artisane', 'Entretient encriers et carnet', 'penboxes', 'chalktray', 0),
('Refuge des repères aux balises de pierre', 'Quatre compagnons', 'Compose repères fictifs de passage', 'stonecairns', 'routeposts', 3),
('Maison de l’escargot à spirale double', 'Parents et enfant', 'Conserve figurine fantastique et jouet', 'snailfigure', 'toycart', 2),
('Foyer des corbeilles de noix fendues', 'Couple de jardiniers', 'Prépare panier de récolte', 'nutcracktrays', 'fruitboard', 1),
('Refuge des housses de gourdes nouées', 'Trois marcheurs', 'Rassemble objets de route et notes', 'bottlecovers', 'travelpack', 3),
('Appartement des dés à coudre gravés', 'Habitante qui aime repriser', 'Range accessoires de couture', 'thimbles', 'needlewheel', 0),
('Maison des petits chanfreins de poterie', 'Famille et deux amis', 'Prépare vaisselle et repas ensemble', 'pitcherrests', 'handlepots', 2),
('Foyer des jetons au soleil découpé', 'Couple et enfant', 'Trie pièces de jeu en bois', 'suntokens', 'gamecase', 2),
('Maison des moules des repas des anciens', 'Couple de retraités', 'Réunit moules et souvenirs', 'waferirons', 'keepsakerack', 1),
('Appartement des cuvettes de teinture et linge', 'Apprentie couturière', 'Range tissus et carnet', 'dyevatbowls', 'ribbonbook', 0),
('Maison des plumiers des notes familiales', 'Famille et invité', 'Range accessoires d’écriture', 'penboxes', 'folio', 2),
('Refuge des balises miniatures en carte', 'Guilde de jeunes voyageurs', 'Compose repères et notes', 'stonecairns', 'foldedmap', 3),
('Foyer de l’escargot miniature et du jouet', 'Parents et deux enfants', 'Décore figurine et jouet', 'snailfigure', 'toycart', 2),
('Appartement des noix fendues du goûter', 'Jeune habitant', 'Dispose noix stylisées en plateau', 'nutcracktrays', 'dishrack', 0),
('Maison des housses de gourdes recousues', 'Parents et grand-parent', 'Range équipements de route', 'bottlecovers', 'folio', 2),
('Foyer des dés à coudre des promeneurs', 'Couple de promeneurs', 'Dépose accessoires de couture', 'thimbles', 'perfumer', 1),
('Maison des supports de cruches des convives', 'Famille et deux visiteurs', 'Dispose cruches et coupelles', 'pitcherrests', 'teatray', 2),
('Appartement des jetons soleil du carnet', 'Apprenti artiste', 'Trie jetons et carnet', 'suntokens', 'leafpress', 0),
('Foyer des galettes de la fête du soir', 'Famille de trois', 'Pose moules et portions', 'waferirons', 'lunchbasket', 2),
('Maison des cuvettes de couleur de veillée', 'Deux proches et ami', 'Dispose tissus repliés', 'dyevatbowls', 'stringframe', 1),
('Refuge des plumiers du guide de piste', 'Trois compagnons', 'Trie accessoires et notes de route', 'penboxes', 'bootrack', 3),
('Maison des balises de souvenir sculptées', 'Couple de retraités', 'Conserve maquettes et coupelle', 'stonecairns', 'pictureframe', 1),
('Appartement de l’escargot de voyage', 'Jeune voyageuse', 'Conserve figurine et poupée', 'snailfigure', 'clothdoll', 0),
('Maison des noix fendues des cousins', 'Famille et un invité', 'Dispose fruits de bois et portions', 'nutcracktrays', 'fruitnet', 2),
('Refuge des housses de gourdes du matin', 'Quatre compagnons', 'Rassemble gourdes, sacs et rouleaux', 'bottlecovers', 'canteenrack', 3),
('Maison des dés gravés du grand-père', 'Parents et grand-parent', 'Conserve accessoires et souvenirs', 'thimbles', 'buttoncase', 2),
('Foyer des supports à cruches du jardin', 'Couple et visiteur', 'Dispose coupelles et plante', 'pitcherrests', 'flowerpress', 1),
('Maison des jetons solaires de l’enfant', 'Parents et jeune enfant', 'Range jetons et jouets', 'suntokens', 'toycart', 2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+1)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size)%3];stock=('etagere','commode','coffre')[(i//3+size)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))











def waferirons(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136;rr=.038+.004*i
  for j in range(18):
   a=tau*j/18;m.courbe([(xx+rr*cos(a),.030,z-.015+rr*sin(a)),(xx+rr*.90*cos(a+.15),.041,z-.015+rr*.90*sin(a+.15))],.0025,'786e58',FER,7)
  tour(m,(xx,.022,z-.015),[(0,rr),(.008,rr),(.017,rr-.005),(.020,rr-.008)],'786e58',FER,28)
  m.poutre((xx,.034,z+.014),(xx,.045,z+.065),.005,c,BOIS)
def dyevatbowls(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  tour(m,(xx,.022,z),[(0,.042),(.009,.051),(.032,.060),(.039,.057),(.011,.040)],c,ÉMAIL,26,boucher=False)
  tour(m,(xx,.035,z),[(0,.043),(.006,.049)],t if i%2 else 'b28767',PLEIN,24)
  m.poutre((xx-.028,.043,z-.021),(xx+.035,.075,z+.041),.004,c,BOIS)
def penboxes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134
  box(m,(xx,.034,z),(.092,.024,.125),c)
  for s in(-1,1):box(m,(xx+s*.043,.048,z),(.008,.028,.125),t)
  for s in(-1,1):box(m,(xx,.048,z+s*.059),(.083,.028,.008),t)
  m.face([(xx-.046,.058,z-.061),(xx+.046,.058,z-.061),(xx+.046,.118,z-.085),(xx-.046,.118,z-.085)],c,BOIS)
  for j in range(3):m.poutre((xx-.026+j*.024,.050,z-.040),(xx-.026+j*.024,.053,z+.042),.0035,t,BOIS)
def stonecairns(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;scale=1+.1*i
  for j in range(4):
   m.boule((xx+(.004 if j%2 else -.003),.033+j*.018*scale,z),(.029-j*.004,.012,.023-j*.003),t if (j+i)%2 else 'acaa99',GRÈS,18,8)
  m.poutre((xx,.096,z),(xx+.007,.105,z),.0025,c,BOIS)
def snailfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.25,.022,.16),c)
 m.boule((x,.037,z),(.070,.015,.029),c,BOIS,24,10)
 m.boule((x-.016,.077,z),(.042,.044,.035),t,BOIS,26,12)
 for side in (-1,1):
  pts=[]
  for j in range(53):
   a=j*tau/32;r=.031*(1-j/55);pts.append((x-.016+r*cos(a),.077+r*sin(a),z+side*.029))
  m.courbe(pts,.002,c,BOIS,7)
 for side in(-1,1):
  m.poutre((x+.056,.047,z+side*.009),(x+.070,.074,z+side*.018),.003,t,BOIS)
  m.boule((x+.070,.075,z+side*.018),(.004,.004,.004),t,BOIS,12,6)
def nutcracktrays(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.079),(.009,.097),(.024,.116),(.029,.112),(.010,.077)],c,BOIS,28,boucher=False)
 for i in range(6):
  a=tau*i/6;xx=x+.047*cos(a);zz=z+.047*sin(a)
  m.boule((xx,.027,zz),(.019,.016,.018),'a4825d',BOIS,18,8)
  m.courbe([(xx+.018*cos(a*pi/12),.040,zz+.017*sin(a*pi/12))for a in range(13)],.0018,c,BOIS,6)
def bottlecovers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.134;h=.080+.013*i
  tour(m,(xx,.022,z),[(0,.033),(.011,.044),(.044,.045),(h-.012,.028),(h,.019)],t if i%2 else c,ÉTOFFE,26)
  tour(m,(xx,.022+h,z),[(0,.018),(.014,.019),(.017,.015)],c,BOIS,20)
  for j in (.028,.050):m.courbe([(xx+.045*cos(a*tau/28),.022+j,z+.045*sin(a*tau/28))for a in range(29)],.003,c,ÉTOFFE,8)
def thimbles(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.086;rr=.021+.002*i
  tour(m,(xx,.022,z),[(0,rr),(.005,rr+.002),(.030,rr),(.039,rr-.006),(.042,.005)],'baa16e',LAITON,28)
  for j in range(10):
   a=tau*j/10
   for y in (.037,.047):m.boule((xx+rr*cos(a),y,z+rr*sin(a)),(.0025,.0025,.0025),t,LAITON,12,6)
def pitcherrests(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.133
  tour(m,(xx,.022,z),[(0,.051),(.009,.058),(.017,.055),(.017,.041),(.006,.039)],c,BOIS,28,boucher=False)
  tour(m,(xx,.039,z),[(0,.032),(.006,.039),(.047,.046),(.068,.034),(.080,.024),(.087,.027),(.089,.022),(.006,.028)],t,ÉMAIL,26,boucher=False)
  m.courbe([(xx+.036,.092,z),(xx+.058,.104,z),(xx+.052,.123,z),(xx+.025,.124,z)],.004,c,ÉMAIL,8)
def suntokens(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.31,.022,.18),c)
 for i in range(6):
  xx=x+(i%3-1)*.08;zz=z+(i//3-.5)*.074;pts=[]
  for j in range(32):
   a=j*tau/32;rad=.022+(.006 if j%4 in(0,1)else 0);pts.append((xx+rad*cos(a),zz+rad*sin(a)))
  for j,(u,v)in enumerate(pts):
   a,b=pts[(j+1)%32];m.face([(xx,.038,zz),(u,.038,v),(a,.038,b)],t if i%2 else c,BOIS);m.face([(u,.022,v),(a,.022,b),(a,.038,b),(u,.038,v)],c,BOIS);m.face([(xx,.022,zz),(a,.022,b),(u,.022,v)],c,BOIS)
F={f.__name__:f for f in (waferirons,dyevatbowls,penboxes,stonecairns,snailfigure,nutcracktrays,bottlecovers,thimbles,pitcherrests,suntokens)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('waferirons','nutcracktrays','pitcherrests') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV45'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
