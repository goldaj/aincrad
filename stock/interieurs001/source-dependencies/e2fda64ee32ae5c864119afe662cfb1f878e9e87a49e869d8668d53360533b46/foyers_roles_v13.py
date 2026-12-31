"""V13 domestic scenes, stronger value/hue palette contrasts and ten new handmade props.
No external assets or addresses. Occupied supports and front witnesses from V8."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v12 import hero as previous
from foyers_details_v8 import folded_cloth
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
# Dark oak/cream, muted teal, saffron/plum and moss/stone contrasting schemes.
P=(('513d2b','ac8959','30261e','b48b45','d3ab69','e8d4af'),('354d44','7d9281','243e36','af9a63','57897c','dbe3d3'),('73453d','b58e77','4b3336','c8a05b','b27379','f0d7c7'),('4b405e','8e81ac','322a46','c4a976','8d709f','e5d9ec'),('745638','c4a870','493222','d3af5b','e0b15f','f1e0b2'),('495467','8da1bf','313c52','c8b188','7897bc','e2e8e9'),('7c4c32','c08d67','593a2c','d2a35d','ac694f','f0d4be'),('50543a','a2ae72','303c29','afa16a','8a9b5b','e3e3bc'),('603e61','ad85a7','3b2b42','c0a184','aa6e9a','edd9e6'),('50443d','a99a88','302b28','c1a17d','b4a08c','e5dbca'))
DATA=(
('Maison du petit pot de miel fictif','Parents et grand-parent','Prépare pot décoratif et cuillère de bois pour repas','honeyjar','mealboard',2),
('Foyer du support à tissu à repriser','Couple de couturiers amateurs','Dispose anneaux et morceau d’étoffe sur cadre de réparation','patchstand','threadreel',1),
('Appartement de la petite cassette de plume','Jeune habitante qui écrit','Range plume décorative et carnet sur petite cassette','lettercase','quillrack',0),
('Refuge des repères de pont miniature','Quatre compagnons','Compose repères fictifs de passage et maquette de pont','bridgeboard','routeposts',3),
('Maison du petit animal à roulettes','Parents et enfant','Conserve jouet de bois sur roulettes et petites pièces','wheeltoy','toycart',2),
('Foyer des piles de bols à fruits','Couple de jardiniers amateurs','Prépare bols empilés et fruits de bois stylisés','fruitbowls','pearcrate',1),
('Refuge des petites sacoches de toile','Trois marcheurs','Range sacoches de toile et rouleaux avant départ','bagstand','scrollstand',3),
('Appartement du plateau à objets de souvenir','Habitante qui aime ranger','Pose souvenir privé et anneau de bois dans plateau gravé','memorytray','keepsakedish',0),
('Maison de la lampe en pierre décorative','Famille et deux amis','Prépare lampe non active et petites tasses sur planche','wicklamp','cupstand',2),
('Foyer de la boîte de dominos fictifs','Couple et enfant','Trie petites pièces de bois décoratives dans boîte','tilebox','slottedgame',2),
('Maison du pot de miel du matin','Couple de retraités','Réunit pot de miel décoratif et portion de pain','honeyjar','braidedbread',1),
('Appartement des reprises sur cadre','Apprentie couturière','Range cadre et tissus prêts pour travail','patchstand','mendingboard',0),
('Maison de la cassette familiale','Famille et invité','Range lettres fictives et cachets décoratifs','lettercase','signetdesk',2),
('Refuge de la tablette des ponts fictifs','Guilde de jeunes voyageurs','Compose maquette de pont et carnet de marche','bridgeboard','routeframe',3),
('Foyer du jouet à roues peintes','Parents et deux enfants','Décore figurine roulante et rubans de fête','wheeltoy','ribbonrack',2),
('Appartement du bol et du fruit','Jeune habitant','Dispose bol et fruit de bois stylisé avant repas','fruitbowls','dishstack',0),
('Maison des sacoches du seuil','Parents et grand-parent','Range sacoches de toile et linge avant sortie','bagstand','travelpack',2),
('Foyer du souvenir sur tablette','Couple de promeneurs','Dépose objets de souvenir fictifs et petits jetons','memorytray','acornmarks',1),
('Maison de la lampe et du bol','Famille et deux visiteurs','Dispose lampe décorative et tasses pour visiteurs','wicklamp','teatray',2),
('Appartement de la boîte aux motifs','Apprenti artiste','Trie petites pièces abstraites et carnet de dessin','tilebox','chalktray',0),
('Foyer du pot et du pain partagé','Famille de trois','Pose pot décoratif et portion de pain fictif','honeyjar','breadcover',2),
('Maison du cadre à pièces de toile','Deux proches et ami','Dispose cadre à réparer et tissus pliés','patchstand','stringframe',1),
('Refuge des nouvelles dans cassette','Trois compagnons','Trie lettres fictives et notes de route dans boîte','lettercase','notechest',3),
('Maison des ponts de souvenir','Couple de retraités','Compose maquette de pont fictif et coupelle','bridgeboard','memorytray',1),
('Appartement de la figurine roulante','Jeune voyageuse','Conserve animal de bois sur roues et petite poupée','wheeltoy','clothdoll',0),
('Maison des fruits de la veillée','Famille et un invité','Dispose bols de fruits décoratifs et paniers','fruitbowls','lunchbasket',2),
('Refuge des sacoches du retour','Quatre compagnons','Rassemble petits sacs et objets de voyage','bagstand','drawstringbag',3),
('Maison du plateau de souvenirs d’enfance','Parents et grand-parent','Conserve souvenirs et petites pièces de bois décoratives','memorytray','tokenchest',2),
('Foyer de la lampe d’accueil','Couple et visiteur','Dispose lampe non active et vase de feuilles stylisées','wicklamp','leafvase',1),
('Maison des dominos de bois d’enfant','Parents et jeune enfant','Range petites pièces de bois et puzzle de table','tilebox','puzzleboard',2),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[i%len(P)];table=('pied_central','treteaux','treteaux','etabli')[size];bed=('montants','baldaquin' if i%2 else 'alcove','alcove','montants')[size];stock=('etagere','commode','coffre','coffre')[(size+i%2)%4];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))
def honeyjar(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.23,.028,.17),c);tour(m,(x-.03,.028,z),[(0,.035),(.021,.055),(.082,.053),(.111,.032),(.114,.026),(.03,.024)],t,ÉMAIL,22,boucher=False);m.boule((x-.03,.146,z),(.036,.012,.036),c,BOIS,18,6);m.poutre((x+.026,.04,z-.052),(x+.081,.04,z+.05),.007,c,BOIS)
def patchstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):m.poutre((x+s*.10,.032,z),(x+s*.10,.18,z),.012,c,BOIS)
 for y in (.075,.17):m.poutre((x-.10,y,z),(x+.10,y,z),.012,c,BOIS)
 box(m,(x,.123,z),(.17,.087,.015),t,ÉTOFFE)
 for i in range(3):m.poutre((x-.07,.092+i*.025,z+.01),(x+.07,.092+i*.025,z+.01),.0035,c,ÉTOFFE)
def lettercase(m,x,z,c,t,seed):
 box(m,(x,.015,z),(.25,.03,.17),c)
 for s in (-1,1):box(m,(x+s*.118,.05,z),(.015,.07,.17),c);box(m,(x,.05,z+s*.078),(.22,.07,.015),c)
 for i in range(4):box(m,(x,.034+i*.009,z),(.17,.009,.12),t,ÉTOFFE)
 box(m,(x,.085,z-.054),(.25,.018,.055),c)
def bridgeboard(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.085,.054,z),(.04,.08,.105),c)
 for i in range(6):xx=x+(i-2.5)*.032;yy=.095+.025*(1-(i-2.5)**2/6.25);box(m,(xx,yy,z),(.032,.025,.095),t)
 for s in (-1,1):m.poutre((x-.096,.12,z+s*.045),(x+.096,.12,z+s*.045),.006,c,BOIS)
def wheeltoy(m,x,z,c,t,seed):
 box(m,(x,.06,z),(.16,.035,.08),c);m.boule((x,.104,z),(.061,.041,.045),t,BOIS,16,8);m.boule((x+.061,.128,z),(.029,.03,.028),t,BOIS,14,7)
 for sx in (-1,1):
  for sz in (-1,1):m.fut((x+sx*.051,.032,z+sz*.041),(x+sx*.051,.032,z+sz*.060),.032,.032,c,BOIS,14)
def fruitbowls(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):xx=x+s*.062;tour(m,(xx,.028,z),[(0,.033),(.015,.051),(.057,.053),(.061,.045),(.023,.026)],t,ÉMAIL,18,boucher=False);m.boule((xx,.072,z),(.031,.03,.031),c,BOIS,14,7)
def bagstand(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):
  xx=x+s*.061;m.boule((xx,.07,z),(.054,.042,.049),t,ÉTOFFE,18,8);m.poutre((xx,.095,z-.024),(xx,.122,z-.008),.007,c,BOIS);m.poutre((xx,.122,z-.008),(xx,.095,z+.024),.007,c,BOIS)
def memorytray(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.24,.028,.17),c)
 for i in range(3):xx=x+(i-1)*.067;m.boule((xx,.049,z),(.021,.019,.024),t,BOIS,14,6)
 for s in (-1,1):m.poutre((x-.10,.036,z+s*.068),(x+.10,.036,z+s*.068),.006,t,BOIS)
def wicklamp(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.21,.028,.16),c);tour(m,(x,.028,z),[(0,.042),(.019,.074),(.051,.071),(.062,.04),(.063,.029),(.022,.031)],t,GRÈS,24,boucher=False);m.poutre((x,.055,z),(x+.055,.07,z),.007,c,ÉTOFFE)
def tilebox(m,x,z,c,t,seed):
 box(m,(x,.014,z),(.25,.028,.17),c)
 for s in (-1,1):box(m,(x+s*.118,.04,z),(.015,.052,.17),c);box(m,(x,.04,z+s*.078),(.22,.052,.015),c)
 for i in range(6):xx=x+(i%3-1)*.061;zz=z+(i//3-.5)*.067;box(m,(xx,.043,zz),(.045,.03,.055),t);m.boule((xx-.011,.061,zz),(.005,.004,.005),c,BOIS,8,4);m.boule((xx+.011,.061,zz),(.005,.004,.005),c,BOIS,8,4)
F={f.__name__:f for f in (honeyjar,patchstand,lettercase,bridgeboard,wheeltoy,fruitbowls,bagstand,memorytray,wicklamp,tilebox)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('honeyjar','fruitbowls','wicklamp') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV13'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
