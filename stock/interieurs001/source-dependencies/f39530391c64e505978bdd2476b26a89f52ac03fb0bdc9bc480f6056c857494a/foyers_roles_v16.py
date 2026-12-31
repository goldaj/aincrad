"""V16 lower-chroma neutral wood/plaster and deliberate small textile accent.
Original prop geometry, private rug and wall textile detail retained. No addresses.
"""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v15 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
# Wood/neutral plank/low value frame/bronze/controlled accent/pale plaster.
P=(('645849','c0b49c','494039','b6a17b','a18f70','e9e2d4'),('5e665b','b4b9a8','424a41','afa27f','81968c','e1e4dc'),('765c50','c2ada0','51433e','c2aa84','b1847c','ece0d7'),('645b6d','bfb8c8','464052','bbab92','9987a9','e9e5e9'),('7b6850','cbbd9e','584939','c3ad7a','b8a26b','eee6d4'),('576673','b7c1c6','424b58','b7ad92','889cb1','e7e9e6'),('795c4c','c7b1a0','55443a','c0ab85','b88f76','efdfd3'),('626a4c','bdc0aa','464c39','ada67e','9ca37a','e8e8d8'),('6a5968','c5b7c1','4b3d4d','bea996','a98ba4','ece3e8'),('60564e','bfb3a6','453d38','b9a58b','a79a89','e9e0d7'))
DATA=(
('Maison du plat à petites galettes','Parents et grand-parent','Prépare galettes en bois décoratives et service du repas','flatbreadtray','mealboard',2),
('Foyer du support à fils tressés','Couple de couturiers amateurs','Dispose bobines et fil tressé sur cadre de réparation','braidframe','spindleboard',1),
('Appartement du signet à motif de feuille','Jeune habitante qui lit','Range signets de bois en forme de feuille et carnet','leafmarkcase','readingstand',0),
('Refuge des repères aux petits moulins','Quatre compagnons','Compose repères fictifs de moulins miniatures et carnet','millmodels','towerboard',3),
('Maison de la petite figurine de lièvre','Parents et enfant','Conserve figurine de lièvre stylisé et petits jouets','harefigure','wheeltoy',2),
('Foyer du plat de pommes et poires','Couple de jardiniers amateurs','Range fruits de bois stylisés dans grand plat','orchardtray','pearcrate',1),
('Refuge de la tablette des paquets de toile','Trois marcheurs','Rassemble petits paquets de toile liés avant départ','parcelrack','drawstringbag',3),
('Appartement de la petite brosse et du peigne','Habitante qui aime ranger','Pose brosse et peigne décoratifs sur plateau privé','groomtray','washkit',0),
('Maison de la petite cruche aux tasses','Famille et deux amis','Prépare cruche décorative et tasses pour visiteurs','jugstand','cupstand',2),
('Foyer de la boîte de roues de jouet','Couple et enfant','Trie roues de bois décoratives dans compartiments','wheelcase','toycart',2),
('Maison des galettes du matin','Couple de retraités','Réunit galettes décoratives et petites portions','flatbreadtray','breadcover',1),
('Appartement des tresses de fil clair','Apprentie couturière','Range fils tressés et petites broches de tissu','braidframe','broochpanel',0),
('Maison des signets végétaux de famille','Famille et invité','Range signets fictifs et lettres décoratives','leafmarkcase','letterbundle',2),
('Refuge de la tablette des moulins fictifs','Guilde de jeunes voyageurs','Compose maquettes de moulins fictifs et notes','millmodels','routeframe',3),
('Foyer du lièvre et de la poupée','Parents et deux enfants','Décore figurine de lièvre et poupée textile','harefigure','clothdoll',2),
('Appartement du plat de fruits clairs','Jeune habitant','Dispose fruits stylisés et bol de repas','orchardtray','dishstack',0),
('Maison des petits paquets de tissu','Parents et grand-parent','Range paquets de toile et cahier d’apprentissage','parcelrack','folio',2),
('Foyer du peigne et de la brosse du soir','Couple de promeneurs','Dépose brosse décorative et petits flacons','groomtray','perfumer',1),
('Maison de la cruche et des visiteurs','Famille et deux visiteurs','Dispose cruche décorative et tasses pour accueil','jugstand','teatray',2),
('Appartement des roues de bois à ranger','Apprenti artiste','Trie roues décoratives et carnet de dessin','wheelcase','chalktray',0),
('Foyer du plateau de galettes partagé','Famille de trois','Pose portions de galettes décoratives et vaisselle','flatbreadtray','lunchbasket',2),
('Maison des fils tressés de la veillée','Deux proches et ami','Dispose cadre et fils colorés sur support','braidframe','stringframe',1),
('Refuge des signets en feuille','Trois compagnons','Trie signets fictifs dans boîte et notes de route','leafmarkcase','travelnotebook',3),
('Maison des petits moulins de souvenir','Couple de retraités','Compose moulins miniatures fictifs et coupelle','millmodels','memorytray',1),
('Appartement du lièvre miniature','Jeune voyageuse','Conserve figurine de lièvre de bois et jouet','harefigure','woodhouse',0),
('Maison du plat de fruits de la veillée','Famille et un invité','Dispose fruits stylisés et panier de provisions','orchardtray','fruitbowls',2),
('Refuge des paquets bien liés','Quatre compagnons','Rassemble paquets de toile et petits sacs de voyage','parcelrack','travelpack',3),
('Maison du peigne des aïeux','Parents et grand-parent','Conserve peigne et petites pièces de mémoire fictives','groomtray','tokenchest',2),
('Foyer de la cruche et du vase','Couple et visiteur','Dispose cruche décorative et vase de feuilles au seuil','jugstand','leafvase',1),
('Maison des roues du jeu d’enfant','Parents et jeune enfant','Range roues de jouet et blocs de bois décoratifs','wheelcase','blockcase',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def flatbreadtray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(3):xx=x+(i-1)*.067;m.boule((xx,.045,z),(.039,.017,.045),t,GRÈS,18,8);m.boule((xx,.056,z),(.018,.006,.02),c,GRÈS,12,5)
def braidframe(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.10,.03,z),(x+s*.10,.16,z),.012,c,BOIS)
 for y in (.075,.155):m.poutre((x-.10,y,z),(x+.10,y,z),.012,c,BOIS)
 for k in range(3):
  pts=[(x-.095+i*.019,.115+.020*sin(i*.7+k*tau/3),z+.009*cos(i*.7+k*tau/3))for i in range(11)]
  m.courbe(pts,.007,t if k%2 else c,ÉTOFFE,6)
def leafmarkcase(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.111,.041,z),(.015,.052,.17),c)
 for i in range(4):xx=x+(i-1.5)*.043;m.poutre((xx,.036,z-.064),(xx,.038,z+.043),.006,c,BOIS);m.boule((xx,.046,z+.035),(.018,.009,.038),t if i%2 else c,BOIS,14,6)
def millmodels(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):
  xx=x+s*.062;box(m,(xx,.08,z),(.067,.105,.067),c);m.boule((xx,.137,z),(.047,.025,.047),t,BOIS,16,6)
  for i in range(4):a=i*pi/2+.24;m.poutre((xx,.139,z+.039),(xx+.059*cos(a),.139+.059*sin(a),z+.039),.009,t,BOIS)
def harefigure(m,x,z,c,t,seed):
 m.boule((x,.065,z),(.054,.048,.036),t,BOIS,18,8);m.boule((x+.044,.11,z),(.031,.029,.026),c,BOIS,16,7)
 for s in (-1,1):m.poutre((x+.035,.13,z+s*.014),(x+.023,.19,z+s*.019),.009,t,BOIS)
 for sx in (-1,1):
  for sz in (-1,1):m.boule((x+sx*.028,.02,z+sz*.017),(.016,.02,.019),c,BOIS,12,6)
 m.boule((x-.052,.068,z),(.019,.019,.019),t,BOIS,12,6)
def orchardtray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(5):xx=x+(i%3-1)*.066;zz=z+(i//3-.5)*.07;m.boule((xx,.062,zz),(.029,.034,.031),t if i%2 else c,BOIS,16,8);m.poutre((xx,.094,zz),(xx+.004,.106,zz),.004,c,BOIS)
def parcelrack(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(2):xx=x+(i-.5)*.119;box(m,(xx,.055,z),(.108,.070,.13),t,ÉTOFFE);m.poutre((xx-.05,.093,z),(xx+.05,.093,z),.006,c,BOIS);m.poutre((xx,.093,z-.06),(xx,.093,z+.06),.006,c,BOIS)
def groomtray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c);box(m,(x-.045,.044,z),(.095,.03,.075),t)
 for i in range(4):
  for j in range(3):m.poutre((x-.077+i*.018,.060,z-.024+j*.023),(x-.077+i*.018,.078,z-.024+j*.023),.004,c,BOIS)
 box(m,(x+.061,.036,z-.020),(.085,.012,.030),t)
 for i in range(7):xx=x+.023+i*.012;m.poutre((xx,.04,z-.010),(xx,.04,z+.039),.004,c,BOIS)
def jugstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c);tour(m,(x-.042,.028,z),[(0,.031),(.017,.045),(.078,.044),(.116,.029),(.12,.022),(.03,.022)],t,ÉMAIL,20,boucher=False)
 for i in range(8):a=i*pi/8;b=(i+1)*pi/8;m.poutre((x-.005+.021*sin(a),.104+.029*cos(a),z),(x-.005+.021*sin(b),.104+.029*cos(b),z),.007,c,BOIS)
 tour(m,(x+.073,.028,z),[(0,.025),(.013,.032),(.052,.031),(.052,.025),(.018,.020)],c,ÉMAIL,16,boucher=False)
def wheelcase(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.117,.043,z),(.015,.058,.17),c)
 for i in range(6):xx=x+(i%3-1)*.064;zz=z+(i//3-.5)*.061;m.boule((xx,.048,zz),(.023,.018,.023),t,BOIS,14,6);m.boule((xx,.063,zz),(.007,.005,.007),c,BOIS,8,4)
F={f.__name__:f for f in (flatbreadtray,braidframe,leafmarkcase,millmodels,harefigure,orchardtray,parcelrack,groomtray,jugstand,wheelcase)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('flatbreadtray','orchardtray','jugstand') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV16'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
