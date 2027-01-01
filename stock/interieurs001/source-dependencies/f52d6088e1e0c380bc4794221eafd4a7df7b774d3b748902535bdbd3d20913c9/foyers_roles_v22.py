"""V22 household roles, alternative table/bed/stock structural combinations.
Ten original everyday arrangements from timber, earthenware and textiles."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v21 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('79684e','cec7b6','493d2d','c1a47a','ae936c','ede6d7'),('51675f','b8c5bd','364b42','b6a48b','8eaa9b','e4e9e3'),('805d53','d0b8ae','513d39','c0a184','b88f83','f1e4dc'),('64566b','bdb7cb','473a53','b6a486','a588b2','e9e4ed'),('746745','cbbf9d','51482f','c4b183','b4a265','ebe3d0'),('506571','b7c6ce','364b58','b3a68c','81a4b7','e5edf0'),('895f45','d0bd9e','5a3e30','c8a576','ba8969','f0dfc7'),('62694a','c7c7a6','414a32','b9ae78','a9af78','ece9d4'),('72556a','cbb5c3','50394a','c3a69a','b588a0','efdfeb'),('5e5b55','c3beb0','3c3a35','b8aa94','a59e8e','eae6dc'))
DATA=(
('Maison du cadre à herbes sèches','Deux parents et grand-parent','Conserve plantes stylisées séchées sur support de table','herbdryframe','mealboard',2),
('Foyer des anneaux de serviette','Couple de voisins','Prépare anneaux décoratifs et serviettes de table','napkinrings','threadreel',1),
('Appartement du plateau à pastilles peintes','Jeune artisane','Organise petites pièces peintes de bois','painttokens','chalktray',0),
('Refuge des arches de bois à deux piliers','Quatre compagnons','Compose repères fictifs d’arches et carnet','archmarkers','routeframe',3),
('Maison du petit poisson sculpté','Parents et enfant','Conserve figurine de poisson et jouet','fishfigure','wheeltoy',2),
('Foyer de la coupelle à noix','Couple de jardiniers','Range noix stylisées et portions du repas','walnutdish','orchardtray',1),
('Refuge des petits rouleaux de corde','Trois marcheurs','Rassemble petits rouleaux de corde avant départ','cordspools','travelpack',3),
('Appartement de la boîte à épingles','Habitante qui aime repriser','Range épingles factices et tissus','pincase','groomtray',0),
('Maison du gobelet à double anse','Famille et deux amis','Prépare vaisselle et gobelets à deux anses','doublecup','jugstand',2),
('Foyer du damier en pièces rondes','Couple et enfant','Trie pièces rondes sur damier décoratif','roundchecker','wheelcase',2),
('Maison du cadre aromatique des aïeux','Couple de retraités','Réunit cadre décoratif et pièces de mémoire','herbdryframe','mirrorkit',1),
('Appartement des anneaux de cuisine','Apprentie couturière','Range anneaux et carnet de couture','napkinrings','leafnotebook',0),
('Maison des pastilles de souvenir','Famille et invité','Range pastilles et petit carnet fictif','painttokens','folio',2),
('Refuge des arches de repère de la carte','Guilde de jeunes voyageurs','Compose arches fictives et notes','archmarkers','travelnotebook',3),
('Foyer du poisson et du chariot','Parents et deux enfants','Décore figurine de poisson et chariot','fishfigure','toycart',2),
('Appartement des noix de bois','Jeune habitant','Dispose noix stylisées sur plat','walnutdish','dishstack',0),
('Maison des bobines anciennes','Parents et grand-parent','Range bobines de corde et notes privées','cordspools','folio',2),
('Foyer des épingles et des rubans','Couple de promeneurs','Dépose épingles factices et flacon décoratif','pincase','perfumer',1),
('Maison des deux anses des invités','Famille et deux visiteurs','Dispose gobelets et tasses','doublecup','teatray',2),
('Appartement des pièces du damier','Apprenti artiste','Trie pièces en bois et carnet','roundchecker','leafmarkcase',0),
('Foyer des herbes sèches du soir','Famille de trois','Pose cadre de plantes et panier','herbdryframe','lunchbasket',2),
('Maison des serviettes de la veillée','Deux proches et ami','Dispose anneaux et tissus repliés','napkinrings','stringframe',1),
('Refuge des pastilles de repère de voyage','Trois compagnons','Trie pastilles décoratives et notes de route','painttokens','packcradle',3),
('Maison des arches de souvenir','Couple de retraités','Compose arches miniatures et coupelle','archmarkers','memorytray',1),
('Appartement du petit poisson de poche','Jeune voyageuse','Conserve figurine et poupée textile','fishfigure','clothdoll',0),
('Maison des noix de la fête','Famille et un invité','Dispose noix stylisées et panier','walnutdish','fruitbowls',2),
('Refuge des bobines rangées pour demain','Quatre compagnons','Rassemble cordons, sacs et rouleaux','cordspools','parcelrack',3),
('Maison de la boîte à épingles des aïeux','Parents et grand-parent','Conserve boîte textile et pièces de mémoire','pincase','tokenchest',2),
('Foyer du gobelet et des feuilles du seuil','Couple et visiteur','Dispose gobelet et vase de feuilles au seuil','doublecup','leafvase',1),
('Maison du damier de l’enfant','Parents et jeune enfant','Range pièces décoratives et blocs','roundchecker','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+8)%len(P)]
 # V22 no longer fixes furniture schema to household size: supported actual structural families.
 table=('pied_central','treteaux','etabli')[(i+size)%3];bed=('montants','alcove','baldaquin')[(i//2+size)%3];stock=('etagere','commode','coffre')[(i//3+size)%3]
 w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def herbdryframe(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.094,.026,z),(x+s*.094,.115,z),.010,c,BOIS)
 m.poutre((x-.094,.115,z),(x+.094,.115,z),.007,c,BOIS)
 for i in range(3):
  xx=x+(i-1)*.059;m.poutre((xx,.064,z),(xx,.116,z),.004,t,BOIS)
  for s in (-1,1):m.boule((xx+s*.011,.079+s*.007,z),(.015,.006,.022),t,ÉTOFFE,14,6)
def napkinrings(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),t,ÉTOFFE)
 for i in range(2):
  xx=x+(i-.5)*.11;m.boule((xx,.044,z),(.042,.023,.052),c,ÉTOFFE,20,8)
  m.courbe([(xx+.044*cos(a*tau/24),.044+.024*sin(a*tau/24),z)for a in range(25)],.006,t,BOIS,7)
def painttokens(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),c)
 for i in range(6):
  xx=x+(i%3-1)*.064;zz=z+(i//3-.5)*.065;tour(m,(xx,.024,zz),[(0,.023),(.005,.026),(.018,.021)],t if i%2 else c,BOIS,18)
  for j in range(3):a=tau*j/3;m.boule((xx+.01*cos(a),.043,zz+.01*sin(a)),(.005,.002,.005),c if i%2 else t,ÉMAIL,12,5)
def archmarkers(m,x,z,c,t,seed):
 box(m,(x,.013,z),(.25,.026,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.115;r=.038;pts=[(xx+r*cos(a*pi/12),.065+r*sin(a*pi/12),z)for a in range(13)]
  for s in (-1,1):m.poutre((xx+s*r,.026,z),(xx+s*r,.065,z),.011,t,BOIS)
  m.courbe(pts,.011,t,BOIS,8)
def fishfigure(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.20,.022,.12),c);m.boule((x-.012,.048,z),(.073,.028,.026),t,BOIS,22,10)
 for s in (-1,1):m.boule((x+.067,.048+s*.014,z),(.027,.016,.009),c,BOIS,16,6)
 m.boule((x-.056,.057,z+.023),(.007,.006,.005),c,BOIS,12,6)
def walnutdish(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.059),(.013,.083),(.034,.091),(.035,.081),(.016,.064)],c,ÉMAIL,22,boucher=False)
 for i in range(5):
  a=tau*i/5;xx=x+.038*cos(a);zz=z+.038*sin(a);m.boule((xx,.039,zz),(.021,.026,.021),t,BOIS,18,8);m.courbe([(xx+.019*cos(j*pi/8),.04+.024*sin(j*pi/8),zz)for j in range(9)],.0025,c,BOIS,5)
def cordspools(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),c)
 for i in range(3):
  xx=x+(i-1)*.066;h=.035+i*.006;tour(m,(xx,.024,z),[(0,.025),(.007,.026),(.01,.021),(h,.021),(h+.007,.026),(h+.014,.025)],c,BOIS,18)
  for j in range(3):m.courbe([(xx+.022*cos(a*tau/20),.034+j*.007,z+.022*sin(a*tau/20))for a in range(21)],.004,t,ÉTOFFE,6)
def pincase(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),c);m.boule((x-.035,.039,z),(.058,.024,.039),t,ÉTOFFE,20,8)
 for i in range(4):
  xx=x-.035+(i-1.5)*.015;m.poutre((xx,.052,z),(xx+.005,.081,z+.012),.0025,c,FER);m.boule((xx+.005,.081,z+.012),(.004,.004,.004),c,BOIS,12,5)
def doublecup(m,x,z,c,t,seed):
 tour(m,(x,0,z),[(0,.038),(.018,.051),(.082,.054),(.087,.049),(.087,.038),(.02,.031)],t,ÉMAIL,24,boucher=False)
 for s in (-1,1):m.courbe([(x+s*.048,.026,z),(x+s*.075,.04,z),(x+s*.075,.066,z),(x+s*.051,.076,z)],.007,c,LAITON,7)
def roundchecker(m,x,z,c,t,seed):
 box(m,(x,.010,z),(.22,.020,.17),c)
 for i in range(4):
  for j in range(3):
   xx=x+(i-1.5)*.05;zz=z+(j-1)*.05;box(m,(xx,.021,zz),(.048,.003,.048),t if (i+j)%2 else c,BOIS)
 for i,j in ((0,0),(1,2),(2,0),(3,2)):
  xx=x+(i-1.5)*.05;zz=z+(j-1)*.05;tour(m,(xx,.0225,zz),[(0,.019),(.007,.02),(.01,.018)],c if i%2 else t,BOIS,16)
F={f.__name__:f for f in (herbdryframe,napkinrings,painttokens,archmarkers,fishfigure,walnutdish,cordspools,pincase,doublecup,roundchecker)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('walnutdish','doublecup','napkinrings') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV22'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
