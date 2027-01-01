"""V52 domestic objects with independent structural combinations, bounded baseline closure."""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v8 import hero as previous
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
P=(('76543f','d6bea6','493124','b5a288','c78e64','eee4d4'),('5c6e5f','ccdbce','38483d','a4b7a3','7d977f','e6eee6'),('734d60','d6becb','503345','c0a3b4','ba8da8','f1e8ed'),('566477','c9d4df','354355','a9b5c5','83a1bc','e8eff5'),('847248','e0d4b8','51452f','c4b897','baae74','f2eddb'),('416568','c5d6d3','294347','9ebcb5','7ba7a6','e5f1ee'),('875942','dec7ad','5e3827','c6a889','cc9266','f5ebdc'),('66654c','cbd1b8','444834','aeb693','8d9f72','e9eee2'),('745970','d8c6df','48364d','bda6c7','a88bb7','f1eaf3'),('4b6a60','c5d6cd','2f473c','a7bdad','80a28e','e8f0ea'))
DATA=(
('Maison — Plats en feuille des collations des dimanches', 'Parents et enfant', 'Dresse les collations familiales', 'leafdishes', 'fruitboard', 2),
('Refuge — Étuis à parchemins des marcheurs des dimanches', 'Trois compagnons', 'Range les lettres avant départ', 'scrollcases', 'foldedmap', 3),
('Foyer — Cuillères à miel tournées des dimanches', 'Couple de retraités', 'Prépare portions et boissons', 'honeydippers', 'lunchbasket', 1),
('Appartement — Cadres de médaillons familiaux des dimanches', 'Une jeune voyageuse', 'Garde mémoire et petits souvenirs', 'locketframes', 'keepsakerack', 0),
('Logis — Plaquettes à pinces de linge des dimanches', 'Famille et grand-parent', 'Trie les étoffes avant pliage', 'clothpegboards', 'needlewheel', 2),
('Foyer — Barques miniatures des enfants des dimanches', 'Deux sœurs', 'Joue et collectionne maquettes', 'toyboats', 'toycart', 1),
('Refuge — Compas à pointe arrondie des guides des dimanches', 'Guide et deux amis', 'Prépare le carnet de trajet', 'routecompass', 'routeposts', 3),
('Maison — Corbeilles emboîtées du repas des dimanches', 'Famille avec invités', 'Range les portions et corbeilles domestiques', 'nestingbaskets', 'fruitnet', 2),
('Appartement — Supports de pinceaux de dessin des dimanches', 'Jeune dessinatrice', 'Range notes et outils personnels', 'brushrest', 'chalktray', 0),
('Maison — Pendeloques goutte du coffret des dimanches', 'Couple et enfant', 'Classe souvenirs et ornements', 'dropearrings', 'perfumer', 2),
('Appartement — Plats en feuille des collations de l’aube', 'Une jeune voyageuse', 'Dresse les collations familiales', 'leafdishes', 'mealboard', 0),
('Logis — Étuis à parchemins des marcheurs de l’aube', 'Famille et grand-parent', 'Range les lettres avant départ', 'scrollcases', 'travelpack', 2),
('Foyer — Cuillères à miel tournées de l’aube', 'Deux sœurs', 'Prépare portions et boissons', 'honeydippers', 'handlepots', 1),
('Refuge — Cadres de médaillons familiaux de l’aube', 'Guide et deux amis', 'Garde mémoire et petits souvenirs', 'locketframes', 'pictureframe', 3),
('Maison — Plaquettes à pinces de linge de l’aube', 'Famille avec invités', 'Trie les étoffes avant pliage', 'clothpegboards', 'ribbonrack', 2),
('Appartement — Barques miniatures des enfants de l’aube', 'Jeune dessinatrice', 'Joue et collectionne maquettes', 'toyboats', 'clothdoll', 0),
('Maison — Compas à pointe arrondie des guides de l’aube', 'Couple et enfant', 'Prépare le carnet de trajet', 'routecompass', 'foldedmap', 2),
('Maison — Corbeilles emboîtées du repas de l’aube', 'Parents et enfant', 'Range les portions et corbeilles domestiques', 'nestingbaskets', 'lunchbasket', 2),
('Refuge — Supports de pinceaux de dessin de l’aube', 'Trois compagnons', 'Range notes et outils personnels', 'brushrest', 'leafpress', 3),
('Foyer — Pendeloques goutte du coffret de l’aube', 'Couple de retraités', 'Classe souvenirs et ornements', 'dropearrings', 'buttoncase', 1),
('Refuge — Plats en feuille des collations du soir partagé', 'Guide et deux amis', 'Dresse les collations familiales', 'leafdishes', 'teatray', 3),
('Maison — Étuis à parchemins des marcheurs du soir partagé', 'Famille avec invités', 'Range les lettres avant départ', 'scrollcases', 'folio', 2),
('Appartement — Cuillères à miel tournées du soir partagé', 'Jeune dessinatrice', 'Prépare portions et boissons', 'honeydippers', 'dishrack', 0),
('Maison — Cadres de médaillons familiaux du soir partagé', 'Couple et enfant', 'Garde mémoire et petits souvenirs', 'locketframes', 'buttoncase', 2),
('Maison — Plaquettes à pinces de linge du soir partagé', 'Parents et enfant', 'Trie les étoffes avant pliage', 'clothpegboards', 'ribbonbook', 2),
('Refuge — Barques miniatures des enfants du soir partagé', 'Trois compagnons', 'Joue et collectionne maquettes', 'toyboats', 'gamecase', 3),
('Foyer — Compas à pointe arrondie des guides du soir partagé', 'Couple de retraités', 'Prépare le carnet de trajet', 'routecompass', 'bootrack', 1),
('Appartement — Corbeilles emboîtées du repas du soir partagé', 'Une jeune voyageuse', 'Range les portions et corbeilles domestiques', 'nestingbaskets', 'mealboard', 0),
('Logis — Supports de pinceaux de dessin du soir partagé', 'Famille et grand-parent', 'Range notes et outils personnels', 'brushrest', 'flowerpress', 2),
('Foyer — Pendeloques goutte du coffret du soir partagé', 'Deux sœurs', 'Classe souvenirs et ornements', 'dropearrings', 'keepsakerack', 1),
)
def role(i):
 title,occ,rit,hero,priv,size=DATA[i];p=P[(i+5)%len(P)];table=('pied_central','treteaux','etabli')[(i+size+2)%3];bed=('montants','alcove','baldaquin')[(i//2+size+1)%3];stock=('etagere','commode','coffre')[(i//3+size+2)%3];w=(1.34,1.58,1.73,1.80)[size]+.01*(i%3);d=.90+.015*(i%4);bw=(1.06,1.56,1.58,1.22)[size]
 return R(title,occ,rit,p[4],hero,p,table,bed,stock,hero,priv,w,d,bw)
ROLES=tuple(role(i)for i in range(len(DATA)))














def leafdishes(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.136
  # shallow elliptical leaf dish with open center
  for j in range(24):
   a=tau*j/24;b=tau*(j+1)/24
   def p(q,k,y):return(xx+k*.046*cos(q),y,z+k*.072*sin(q))
   m.face([p(a,0.22,.004),p(b,.22,.004),p(b,.97,.019),p(a,.97,.019)],t,ÉMAIL)
  m.courbe([(xx+.044*cos(a*tau/32),.020,z+.068*sin(a*tau/32))for a in range(33)],.003,c,ÉMAIL,8)
  m.poutre((xx,.005,z-.046),(xx,.006,z+.046),.0014,c,ÉMAIL)
def scrollcases(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  m.boule((xx,.043,z),(.032,.023,.067),t,ÉTOFFE,26,12)
  m.poutre((xx,.043,z-.078),(xx,.043,z+.078),.008,c,BOIS)
  for s in(-1,1):
   m.courbe([(xx+.033*cos(a*tau/24),.043+.024*sin(a*tau/24),z+s*.045)for a in range(25)],.003,c,ÉTOFFE,7)
def honeydippers(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.075;m.poutre((xx,.030,z-.065),(xx,.032,z+.019),.004,t,BOIS)
  m.boule((xx,.038,z+.041),(.018,.014,.026),t,BOIS,24,10)
  for j in range(4):m.courbe([(xx+.018*cos(a*tau/24),.038+.014*sin(a*tau/24),z+.025+j*.010)for a in range(25)],.002,c,BOIS,6)
def locketframes(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135;box(m,(xx,.033,z),(.092,.022,.116),t)
  m.courbe([(xx+.038*cos(a*tau/28),.046,z+.048*sin(a*tau/28))for a in range(29)],.0045,'b79b64',LAITON,8)
  m.boule((xx,.046,z),(.018,.008,.021),c,BOIS,20,10)
  for s in(-1,1):m.poutre((xx,.047,z),(xx+s*.020,.048,z+.031),.0025,c,BOIS)
def clothpegboards(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.135;box(m,(xx,.034,z),(.106,.022,.13),t)
  for j in range(3):
   zz=z+(j-1)*.038
   for s in(-1,1):m.poutre((xx+s*.018,.047,zz-.025),(xx+s*.006,.061,zz+.024),.0035,c,BOIS)
def toyboats(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.17),c)
 for i in range(2):
  xx=x+(i-.5)*.135
  m.boule((xx,.04,z),(.038,.018,.062),t,BOIS,26,12)
  m.poutre((xx,.051,z),(xx,.126,z),.0045,c,BOIS)
  m.face([(xx,.054,z),(xx,.118,z),(xx+.034,.054,z+.021)],'d6cbb4',ÉTOFFE)
  m.poutre((xx,.071,z-.022),(xx,.071,z+.024),.003,c,BOIS)
def routecompass(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  for s in(-1,1):
   m.poutre((xx,.030,z-.035),(xx+s*.035,.030,z+.061),.0045,'b49b69',LAITON)
   m.boule((xx+s*.035,.03,z+.061),(.0045,.0045,.006),c,BOIS,12,6)
  m.boule((xx,.034,z-.035),(.008,.006,.008),t,LAITON,16,8)
def nestingbaskets(m,x,z,c,t,seed):
 for i in range(2):
  xx=x+(i-.5)*.145
  tour(m,(xx,0,z),[(0,.035),(.008,.044),(.029,.053),(.038,.055),(.039,.048),(.010,.028)],t,BOIS,28,boucher=False)
  for j in range(5):m.courbe([(xx+(.039+j*.003)*cos(a*tau/28),.008+j*.006,z+(.041+j*.003)*sin(a*tau/28))for a in range(29)],.0018,c,BOIS,6)
def brushrest(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.29,.022,.18),c)
 for i in range(2):
  xx=x+(i-.5)*.136
  box(m,(xx,.039,z+.028),(.105,.034,.026),t)
  for j in range(4):
   u=xx+(j-1.5)*.020;m.poutre((u,.030,z-.058),(u,.058,z+.045),.0026,c,BOIS)
   m.boule((u,.060,z+.055),(.004,.004,.014),'c7b496',ÉTOFFE,14,8)
def dropearrings(m,x,z,c,t,seed):
 box(m,(x,.011,z),(.30,.022,.18),c)
 for i in range(3):
  xx=x+(i-1)*.083
  m.courbe([(xx+.023*cos(a*tau/24),.025,z-.039+.023*sin(a*tau/24))for a in range(25)],.0027,'b79b64',LAITON,8)
  m.boule((xx,.034,z+.020),(.018,.012,.030),t,ÉMAIL,20,10)
  m.poutre((xx,.028,z-.017),(xx,.029,z-.010),.0025,c,LAITON)
F={f.__name__:f for f in (leafdishes,scrollcases,honeydippers,locketframes,clothpegboards,toyboats,routecompass,nestingbaskets,brushrest,dropearrings)}
def hero(m,kind,pal,seed,w=1.48,d=.84):
 if kind not in F:return previous(m,kind,pal,seed,w,d)
 c,t=pal.ossature,pal.tissu;a=min(.24,w*.19);z=min(.10,d*.15);F[kind](m,-a,0,c,t,seed)
 cup(m,a,z,pal.contraste) if kind in ('leafdishes','honeydippers','nestingbaskets') else book(m,a,z,.17,pal.sombre)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=''):
 kind=kind or r.hero;name='RecitV52'+stem+sha256(f'{seed}:{kind}'.encode()).hexdigest()[:12];d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
 from mobilier_variantes import signature_structure
 q=role(idx);return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
