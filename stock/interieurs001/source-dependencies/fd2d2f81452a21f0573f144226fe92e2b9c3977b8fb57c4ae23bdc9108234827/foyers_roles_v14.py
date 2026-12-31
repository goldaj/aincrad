"""V14 roles with original forms and optional supported woven wall embellishment.
Distinct domestic rituals, scenes and palette; no address allocation."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v13 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('523f30','b8946b','312821','bf9d65','cba978','e8d7b8'),('3c574a','91a391','2f3c30','b4a675','81a48c','dee6d0'),('704d48','ba9689','4b353a','c5a274','bc8791','eed9cd'),('554562','a08bb5','362b45','c1ab82','a181b0','e6dbee'),('815e3e','c6ab78','513c2c','c9a364','cea267','ede0c2'),('46566b','9faac5','313d52','bdb092','8ba3c4','e7e8e4'),('824f3a','c99174','573b2f','c8a373','c18969','f0d7c4'),('545f3e','a8ad7b','364129','afa775','94aa6b','e4e6cc'),('65415d','b58eae','452d47','c1a68b','ba80b1','ebdce7'),('51473e','b0a090','302b25','bda58b','bca68d','e7ded2'))
DATA=(
('Maison du plat à petites brioches','Parents et grand-parent','Prépare plat de brioches de bois décoratives et vaisselle','briochetray','mealboard',2),
('Foyer du support aux petites bobines','Couple de couturiers amateurs','Dispose bobines de fil sur support et linge à repriser','spindleboard','patchstand',1),
('Appartement du carnet de voyage en étui','Jeune habitante qui écrit','Range carnet fictif et plume dans étui de bois','travelnotebook','quillcase',0),
('Refuge des repères aux petites arches','Quatre compagnons','Compose repères fictifs de passage et petites arches','archmodels','bridgeboard',3),
('Maison du petit renard de bois','Parents et enfant','Conserve figurine de renard stylisé et petits jouets','foxfigure','wheeltoy',2),
('Foyer du pot de fruits conservés','Couple de jardiniers amateurs','Range pots de fruits stylisés et service du soir','fruitjars','pearcrate',1),
('Refuge du support de manteaux miniature','Trois marcheurs','Compose petits manteaux décoratifs, range sacoches','coatmini','bagstand',3),
('Appartement de la coupelle aux souvenirs roses','Habitante qui aime ranger','Pose objets privés dans petite coupelle et carnet','shellmemory','memorytray',0),
('Maison du chandelier de bois','Famille et deux amis','Prépare chandelier décoratif non actif, tasses et repas','candlebase','cupstand',2),
('Foyer de la boîte à petites figurines','Couple et enfant','Trie figurines en bois dans petite boîte décorative','figurinebox','tilebox',2),
('Maison des brioches du matin','Couple de retraités','Réunit brioches décoratives et portions de pain','briochetray','breadcover',1),
('Appartement du support à bobines claires','Apprentie couturière','Range bobines et petites broches de tissu','spindleboard','broochpanel',0),
('Maison des carnets de la famille','Famille et invité','Range carnet fictif et lettres décoratives','travelnotebook','letterbundle',2),
('Refuge de la tablette des petites arches','Guilde de jeunes voyageurs','Compose maquettes de passage et carnet de marche','archmodels','routeframe',3),
('Foyer du renard et des rubans','Parents et deux enfants','Décore figurine de bois et rubans de fête','foxfigure','festoon',2),
('Appartement du pot de fruits du matin','Jeune habitant','Dispose pots décoratifs et bol pour repas','fruitjars','dishstack',0),
('Maison des manteaux miniatures du seuil','Parents et grand-parent','Range objets décoratifs autour du vêtement et linge','coatmini','clothstand',2),
('Foyer du souvenir en petite coupelle','Couple de promeneurs','Dépose objets de souvenir fictifs et petits jetons','shellmemory','acornmarks',1),
('Maison du chandelier de bienvenue','Famille et deux visiteurs','Dispose chandelier non actif et tasses pour visiteurs','candlebase','teatray',2),
('Appartement de la boîte à personnages de bois','Apprenti artiste','Trie petites figurines abstraites et dessins','figurinebox','chalktray',0),
('Foyer du plat de brioches partagé','Famille de trois','Pose portions décoratives et vaisselle','briochetray','lunchbasket',2),
('Maison du cadre à bobines du soir','Deux proches et ami','Dispose bobines et fils sur support de bois','spindleboard','stringframe',1),
('Refuge des notes dans étui','Trois compagnons','Trie carnets fictifs et notes de route dans étui','travelnotebook','notechest',3),
('Maison des arches du souvenir','Couple de retraités','Compose petites arches fictives et tablette privée','archmodels','memorytray',1),
('Appartement de la figurine de renard','Jeune voyageuse','Conserve renard de bois et petite poupée textile','foxfigure','clothdoll',0),
('Maison des pots de fruits de la veillée','Famille et un invité','Dispose fruits stylisés conservés et paniers','fruitjars','fruitbowls',2),
('Refuge des mini manteaux de voyage','Quatre compagnons','Rassemble objets décoratifs de tenue et petits sacs','coatmini','drawstringbag',3),
('Maison de la coupelle des aïeux','Parents et grand-parent','Conserve souvenirs et petites pièces de bois décoratives','shellmemory','tokenchest',2),
('Foyer du chandelier et du vase','Couple et visiteur','Dispose chandelier non actif et vase de feuilles','candlebase','leafvase',1),
('Maison des figurines à ranger','Parents et jeune enfant','Range figurines de bois et plateau de jeu décoratif','figurinebox','puzzleboard',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def briochetray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(3):xx=x+(i-1)*.067;m.boule((xx,.060,z),(.039,.032,.045),t,GRÈS,18,8);m.boule((xx,.084,z),(.019,.017,.024),t,GRÈS,14,7)
def spindleboard(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for i in range(3):xx=x+(i-1)*.067;m.poutre((xx,.03,z),(xx,.16,z),.008,c,BOIS);m.fut((xx,.044,z),(xx,.112,z),.029,.029,t,ÉTOFFE,14);m.boule((xx,.044,z),(.035,.008,.035),c,BOIS,14,5);m.boule((xx,.112,z),(.035,.008,.035),c,BOIS,14,5)
def travelnotebook(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.117,.042,z),(.015,.056,.17),c)
 box(m,(x,.044,z),(.17,.032,.12),t,ÉTOFFE);m.poutre((x-.08,.063,z),(x+.08,.063,z),.006,c,BOIS)
def archmodels(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):
  xx=x+s*.061
  for v in (-1,1):m.poutre((xx+v*.039,.028,z),(xx+v*.039,.09,z),.012,c,BOIS)
  for i in range(10):a=i*pi/10;b=(i+1)*pi/10;m.poutre((xx+.039*cos(a),.09+.039*sin(a),z),(xx+.039*cos(b),.09+.039*sin(b),z),.012,t,BOIS)
def foxfigure(m,x,z,c,t,seed):
 m.boule((x,.056,z),(.063,.044,.032),t,BOIS,18,8);m.boule((x+.056,.11,z),(.034,.031,.028),t,BOIS,16,7)
 for s in (-1,1):m.poutre((x+.041,.132,z+s*.014),(x+.037,.16,z+s*.023),.012,c,BOIS)
 m.poutre((x+.079,.108,z),(x+.103,.10,z),.012,c,BOIS)
 for sx in (-1,1):
  for sz in (-1,1):m.poutre((x+sx*.035,.033,z+sz*.017),(x+sx*.035,.004,z+sz*.019),.011,c,BOIS)
 m.courbe([(x-.055,.053,z),(x-.087,.08,z+.021),(x-.115,.105,z+.039)],.015,t,BOIS,7)
def fruitjars(m,x,z,c,t,seed):
 box(m,(x,.012,z),(.25,.024,.17),c)
 for i in range(3):
  xx=x+(i-1)*.069;h=.095+.012*((i+seed)%3);tour(m,(xx,.024,z),[(0,.025),(.02,.031),(h-.022,.033),(h,.026),(h,.018),(.034,.019)],t,ÉMAIL,18,boucher=False);m.boule((xx,h+.023,z),(.027,.008,.027),c,BOIS,14,6)
def coatmini(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.16),c)
 for s in (-1,1):
  xx=x+s*.058;m.poutre((xx,.028,z),(xx,.19,z),.009,c,BOIS);m.poutre((xx-.039,.18,z),(xx+.039,.18,z),.009,c,BOIS);box(m,(xx,.125,z),(.065,.11,.022),t,ÉTOFFE)
  for v in (-1,1):m.poutre((xx+v*.025,.17,z),(xx+v*.048,.115,z),.012,t,ÉTOFFE)
def shellmemory(m,x,z,c,t,seed):
 tour(m,(x,-.002,z),[(0,.044),(.018,.075),(.05,.085),(.055,.075),(.022,.035)],t,ÉMAIL,22,boucher=False)
 for i in range(4):a=i*tau/4;m.boule((x+.037*cos(a),.048,z+.037*sin(a)),(.017,.015,.017),c,BOIS,14,6)
def candlebase(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.17),c)
 for s in (-1,1):xx=x+s*.060;m.boule((xx,.045,z),(.038,.017,.038),c,BOIS,16,7);m.poutre((xx,.058,z),(xx,.14,z),.017,t,ÉTOFFE);m.poutre((xx,.14,z),(xx,.155,z),.004,c,BOIS)
def figurinebox(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.117,.044,z),(.015,.06,.17),c);box(m,(x,.044,z+s*.078),(.22,.06,.015),c)
 for i in range(4):xx=x+(i-1.5)*.05;m.boule((xx,.045,z),(.019,.017,.019),t,BOIS,14,6);m.poutre((xx,.053,z),(xx,.09,z),.010,c,BOIS);m.boule((xx,.105,z),(.012,.014,.012),t,BOIS,12,6)
F={f.__name__:f for f in (briochetray,spindleboard,travelnotebook,archmodels,foxfigure,fruitjars,coatmini,shellmemory,candlebase,figurinebox)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('briochetray','fruitjars','candlebase') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV14'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
