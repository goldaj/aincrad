"""Wave 5 catalogue: original household stories paired with distinct prop
families and structural layouts, no location allocation or external assets.
"""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v2 import boot,coil,canteen,mini_luggage,spoon,birdhouse,badge,comb,dried,potstand,small_lyre,lanternstand,pegframe
from foyers_roles_v3 import bridge,woodtokens,foldedmap,swatches,writingkit,bedroll,lidded,bookrest,bootbrush,palettepaint
from foyers_roles_v4 import hero as previous,smallpail,pictureframe,basketcover,cakeboard,needlecase,trailmarkers
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
# palette tuples deliberately curated by household roles; each active furniture
# structure plus seed remains independent of color.
P=(
("8d6c53","c1a68b","675342","c0a475","b29579","e8d9be"),
("6e746c","b7bda9","4d6557","b7a982","8ba48f","e3e1cf"),
("6c6675","b2a7bd","514b70","bda681","9a92b1","e5dce7"),
("956b54","c8a68b","6a513e","c2a870","bfa080","ecdbc0"),
("777069","b8b2a5","545f65","b5a780","9aaab0","e4e1d7"),
("8a6c76","c3a6b0","654d62","bea682","bca0b0","eadbe1"),
("82714e","c0b38b","5f6849","bda96e","a4ad7e","e6dfc4"),
("7a614a","bda282","5f4b39","b7a16d","ac9370","e6d6bd"),
("6f757f","b1b8c2","4f5c80","b8a782","9eaac6","e2e4e9"),
("916b5d","c5a190","6e5046","c4ad79","c5a093","efded5"),
("837a5e","bfb798","646c54","b9a97b","aab098","e7e1ca"),
("6e5f65","b1a1b0","544d68","b9a47e","a697af","e7dce5"),
("986f4a","c5a877","6e5138","c3a66d","c3a174","eddebd"),
("757b71","b7bda8","526c5f","b7ac83","94ae96","e4e6d4"),
("8b6a60","c2a79d","6e5351","c1a77b","bda294","eadcd2"),
)
def D(title,occupants,ritual,motif,pal,t,b,s,h,priv,w,d,bw):
    c=P[pal%len(P)]
    return R(title,occupants,ritual,c[4],motif,c,t,b,s,h,priv,w,d,bw)
ROLES=(
D("Refuge des sacs noués au plafond","Quatre compagnons de guilde","Préparent paquetage léger et inventaire de voyage au calme","noeud",0,"etabli","montants","coffre","travelpack","trailmarkers",1.82,.94,1.23),
D("Maison de la petite théière claire","Parents et un grand-parent","Verse l'eau dans des tasses et range les feuilles sèches","goutte",1,"treteaux","alcove","etagere","teatray","dried",1.67,.92,1.58),
D("Appartement du souvenir gravé","Lectrice indépendante","Garde petite plaque gravée, carnet et broche fictive","gravure",2,"pied_central","montants","commode","engravedtokens","badges",1.35,.90,1.06),
D("Maison du poupon de bois","Parents et deux enfants","Rangent poupée de bois, petits cubes et vêtements dépliés","jouet",3,"treteaux","alcove","coffre","clothdoll","cart",1.64,.91,1.58),
D("Foyer des bassines rangées","Deux amis hébergeant un voyageur","Range lavettes, bassine et gobelet pour la toilette","onde",4,"etabli","alcove","commode","washkit","smallpail",1.62,.92,1.43),
D("Logis du carré de laine","Couple de couturiers amateurs","Vérifie le fil sur des bobines et les nuances d'étoffe","laine",5,"pied_central","baldaquin","commode","spoolbasket","swatches",1.43,.93,1.56),
D("Foyer du chemin d'herbes","Deux compagnons cueilleurs","Range plantes séchées et petit paquet de route","feuille",6,"etabli","montants","etagere","herbpacket","travelpack",1.69,.92,1.31),
D("Maison de la réserve de bois","Couple d'artisans retraités","Trie pièces de bois décoratives et repères familiaux","tenon",7,"treteaux","alcove","coffre","repairbox","frameparts",1.65,.91,1.57),
D("Refuge du ciel montant","Groupe de quatre observateurs imaginaires","Prépare lanternes et petits jetons de ciel abstrait","ciel",8,"etabli","montants","coffre","skytokens","lanternstand",1.84,.93,1.23),
D("Maison de la table en rouge","Parents et un invité","Prépare une portion de pain et vaisselle pour trois","repas",9,"treteaux","alcove","commode","mealboard","spoontray",1.77,.94,1.59),
D("Logis du panier de semences","Couple de jardiniers amateurs","Trie sachets de graines décoratifs et pots propres","graine",10,"etabli","alcove","etagere","seedbasket","plantertray",1.62,.90,1.55),
D("Appartement du livre relié","Jeune lecteur","Conserve quelques notes privées et un petit support de lecture","page",11,"pied_central","montants","etagere","folio","bookrest",1.34,.9,1.08),
D("Maison du fruit prêt","Famille de trois","Prépare fruit en parts et réserve de paniers pour la promenade","fruit",12,"treteaux","alcove","etagere","fruitboard","basketcover",1.62,.92,1.57),
D("Refuge des sacs de lavande","Groupe de trois compagnons","Range étoles et petits sachets de senteurs après la marche","sachet",13,"etabli","montants","coffre","herbpacket","bedroll",1.77,.94,1.23),
D("Maison des bobines en rang","Deux proches","Prépare fil, petite boîte et patch de tissu avant veillée","fil",14,"pied_central","baldaquin","commode","spoolbasket","needlecase",1.42,.90,1.56),
D("Foyer du bol en argile","Famille d'hôtes du quartier","Dispose bol, cruche et boîte de service, conserve un coin lecture","bol",3,"treteaux","alcove","etagere","teatray","folio",1.69,.91,1.57),
D("Maison du petit cheval de bois","Parents et enfant rêveur","Range des jouets de bois et une poupée textile, garde coin dessin","animal",0,"treteaux","alcove","coffre","horsefigurine","clothdoll",1.65,.91,1.57),
D("Refuge du carnet de passage","Guildes de trois marcheurs","Rassemble des pages de notes et jetons fictifs avant départ","note",8,"etabli","montants","coffre","folio","trailmarkers",1.80,.94,1.24),
D("Appartement de la trousse grise","Habitant soigneux","Dépose brosse, petit nécessaire de cuir et carnet dans un coin privé","brosse",4,"pied_central","montants","commode","repairbox","bootbrush",1.30,.88,1.08),
D("Maison du jeu des lunes","Couple de collectionneurs","Classe des petits jetons lisses décoratifs sans règle de jeu ni enjeu","lune",2,"pied_central","baldaquin","commode","skytokens","engravedtokens",1.47,.94,1.56),
D("Foyer de l'étoffe au seuil","Famille et invité","Prépare paquets de linge, tasses propres et petit panier","toile",5,"treteaux","alcove","coffre","travelpack","spoolbasket",1.76,.94,1.59),
D("Maison des plantes à dessin","Deux proches","Prépare une tablette colorée et sachets de feuilles pour l'esquisse","dessin",6,"etabli","alcove","etagere","seedbasket","palettepaint",1.64,.91,1.56),
D("Refuge du petit cercle","Groupe d'équipiers","Dispose jetons décoratifs, organise les sacs du soir et les notes","cercle",11,"etabli","montants","coffre","engravedtokens","travelpack",1.79,.93,1.23),
D("Maison du linge et du lait","Couple de cuisiniers","Prépare un linge, plat de lait et tasse pour le matin","pli",12,"treteaux","alcove","commode","mealboard","dairy",1.63,.90,1.57),
D("Appartement du gobelet sec","Jeune habitante","Pose les lavettes et quelques feuilles sèches à portée de la bougie","eau",13,"pied_central","montants","etagere","washkit","herbpacket",1.34,.91,1.06),
D("Foyer des parts du matin","Famille et deux amis","Prépare fruit, pain, bols pour le partage, range les couverts","part",9,"treteaux","alcove","etagere","fruitboard","mealboard",1.80,.96,1.59),
D("Maison du petit cadrier","Couple de bricoleurs amateurs","Garde jetons sculptés et cadre de portrait miniature","cadre",7,"etabli","baldaquin","commode","repairbox","pictureframe",1.64,.9,1.55),
D("Refuge des lanternes au retour","Trois veilleurs de guilde","Range les lanternes et paquetage de nuit, prépare une note","veille",8,"etabli","montants","coffre","lanternkit","bedroll",1.81,.94,1.23),
D("Logis des semis tranquilles","Couple de promeneurs","Trie graines et petits pots, laisse un carnet de l'après-midi","pot",10,"pied_central","alcove","etagere","seedbasket","bookrest",1.45,.93,1.55),
D("Maison des chevaux minuscules","Famille de jeunes enfants","Raconte des histoires en jouets de bois, garde un panier de souvenirs","bois",3,"treteaux","alcove","coffre","horsefigurine","clothdoll",1.66,.92,1.57),
)
def role(idx):return ROLES[idx]
def travelpack(m,x,z,c,t):
    garment(m,x,z,c)
    with m.repere(x,.08,z):
        bedroll(m,0,0,t,'806443')
    for s in (-1,1):m.poutre((x+s*.095,.015,z-.12),(x+s*.095,.132,z+.08),.012,t,ÉTOFFE)
def teatray(m,x,z,c,t):
    box(m,(x,.018,z),(.28,.037,.22),c)
    potx=x-.05
    tour(m,(potx,.035,z),[(0,.045),(.032,.068),(.093,.076),(.136,.04),(.142,.026),(.035,.032)],t,ÉMAIL,18,boucher=False,nuance=.02)
    m.fut((potx+.056,.128,z),(potx+.116,.159,z),.023,.014,t,ÉMAIL,12)
    m.poutre((potx-.060,.105,z),(potx-.105,.105,z),.012,t,ÉMAIL);m.poutre((potx-.105,.105,z),(potx-.104,.058,z),.012,t,ÉMAIL);m.poutre((potx-.104,.058,z),(potx-.056,.058,z),.012,t,ÉMAIL)
    with m.repere(x+.08,.035,z+.045):cup(m,0,0,t)
def engravedtokens(m,x,z,c,t):
    box(m,(x,.020,z),(.25,.041,.19),c)
    for i in range(3):
        q=x+(i-1)*.067;m.fut((q,.039,z),(q,.055,z),.028,.028,t,BOIS,14)
        for s in (-1,1):m.poutre((q+s*.012,.056,z-.012),(q-s*.012,.056,z+.013),.004,c,BOIS)
def clothdoll(m,x,z,c,t):
    m.boule((x,.045,z),(.036,.045,.032),t,ÉTOFFE,16,8)
    m.boule((x,.106,z),(.045,.054,.03),c,ÉTOFFE,16,8)
    m.boule((x,.167,z),(.035,.039,.034),'c49a76',BOIS,14,7)
    for s in (-1,1):m.poutre((x+s*.034,.116,z),(x+s*.071,.068,z),.023,t,ÉTOFFE);m.poutre((x+s*.018,.039,z),(x+s*.038,.007,z+.03),.023,c,ÉTOFFE)
def washkit(m,x,z,c,t):
    bowl(m,x,z,t,.14)
    for i in range(2):box(m,(x-.075,.03+i*.021,z+.03),(.11,.026,.10),c,ÉTOFFE)
def spoolbasket(m,x,z,c,t):
    box(m,(x,.024,z),(.25,.05,.18),c)
    for i in range(4):
        u=x+(i%2-.5)*.084;v=z+(i//2-.5)*.078
        m.fut((u,.046,v),(u,.058,v),.031,.031,c,BOIS,14)
        m.fut((u,.056,v),(u,.11,v),.025,.025,t if i%2 else 'bda58c',ÉTOFFE,16)
        m.fut((u,.11,v),(u,.124,v),.034,.034,c,BOIS,14)
def herbpacket(m,x,z,c,t):
    garment(m,x,z,t);dried(m,x,z+.015,c)
    for q in (-.06,.06):m.poutre((x+q,.09,z-.098),(x+q,.09,z+.095),.008,'bfa57b',ÉTOFFE)
def repairbox(m,x,z,c,t):
    box(m,(x,.027,z),(.27,.055,.18),c)
    for i in range(3):box(m,(x+(i-1)*.081,.059,z-.038),(.066,.033,.074),t)
    for i in range(3):m.fut((x-.08+i*.055,.058,z+.026),(x-.08+i*.055,.058,z+.078),.008,.008,c,BOIS,10)
def skytokens(m,x,z,c,t):
    tour(m,(x,-.002,z),[(0,.124),(.025,.124),(.031,.11)],c,BOIS,20,boucher=True)
    for i in range(6):
        a=i*tau/6;q=x+.075*cos(a);v=z+.075*sin(a)
        m.boule((q,.043,v),(.018,.014,.018),t,LAITON,10,5)
    m.boule((x,.06,z),(.027,.028,.027),'c0ad78',BOIS,14,7)
def mealboard(m,x,z,c,t):
    box(m,(x,.016,z),(.29,.034,.22),c)
    bread(m,x-.063,z-.025,'be9259')
    with m.repere(x+.058,.033,z+.034):bowl(m,0,0,t,.066)
def seedbasket(m,x,z,c,t):
    basket(m,x,z,c)
    for j in range(5):
        a=j*tau/5;m.boule((x+.05*sin(a),.105,z+.05*cos(a)),(.032,.034,.027),t if j%2 else 'bda789',ÉTOFFE,12,6)
def folio(m,x,z,c,t):
    for i in range(3):
        box(m,(x,.015+i*.032,z),(.28-.008*i,.033,.20),c if i%2 else t,ÉTOFFE)
    m.poutre((x-.132,.086,z-.045),(x+.132,.086,z-.045),.009,'d6c6a9',ÉTOFFE)
def fruitboard(m,x,z,c,t):
    box(m,(x,.018,z),(.29,.038,.21),c)
    for j in range(4):
        q=x+(j%2-.5)*.09;v=z+(j//2-.5)*.075
        fruit(m,q,v,('b66a55','c9b05d','8f9c61','ba855a')[j],.038,.073)
    spoon(m,x+.10,z+.05,t,.5)
def horsefigurine(m,x,z,c,t):
    m.boule((x,.075,z),(.083,.039,.043),c,BOIS,18,8)
    m.poutre((x+.048,.09,z),(x+.075,.16,z),.028,c,BOIS)
    m.boule((x+.102,.166,z),(.043,.029,.03),t,BOIS,14,7)
    for sx in (-1,1):
        for sz in (-1,1):m.poutre((x+sx*.047,.059,z+sz*.024),(x+sx*.052,.0,z+sz*.027),.018,t,BOIS)
    for sz in (-1,1):m.poutre((x+.072,.184,z+sz*.017),(x+.067,.216,z+sz*.019),.012,c,BOIS)
    m.poutre((x-.074,.079,z),(x-.116,.04,z),.016,t,BOIS)
def lanternkit(m,x,z,c,t):
    lanternstand(m,x-.06,z,c,t)
    cierge(m,x+.11,0,z+.045,.14,.025,allume=False)
def hero(m,kind,pal,seed,w=1.48,d=.84):
    c,t=pal.ossature,pal.tissu;S=pal.sombre;L=pal.contraste;a=min(.26,w*.19);z=min(.13,d*.17)
    if kind=='travelpack':travelpack(m,-a,0,t,c);mini_luggage(m,a,z,S,L)
    elif kind=='teatray':teatray(m,-a,0,c,t);cup(m,a,z,L)
    elif kind=='engravedtokens':engravedtokens(m,-a,0,c,t);book(m,a,-z,.20,S)
    elif kind=='clothdoll':clothdoll(m,-a,0,t,L);toy(m,a,z,S,seed)
    elif kind=='washkit':washkit(m,-a,0,t,L);cup(m,a,z,S)
    elif kind=='spoolbasket':spoolbasket(m,-a,0,c,t);swatches(m,a,z,L,S)
    elif kind=='herbpacket':herbpacket(m,-a,0,t,L);basket(m,a,z,c)
    elif kind=='repairbox':repairbox(m,-a,0,c,t);woodtokens(m,a,z,S,L)
    elif kind=='skytokens':skytokens(m,-a,0,S,t);book(m,a,-z,.17,L)
    elif kind=='mealboard':mealboard(m,-a,0,c,L);cup(m,a,z,t)
    elif kind=='seedbasket':seedbasket(m,-a,0,c,t);herbpot(m,a,z,L,seed%14)
    elif kind=='folio':folio(m,-a,0,S,t);cierge(m,a,0,z,.18,.033,allume=False)
    elif kind=='fruitboard':fruitboard(m,-a,0,c,t);bowl(m,a,z,L)
    elif kind=='horsefigurine':horsefigurine(m,-a,0,c,S);toy(m,a,z,t,seed)
    elif kind=='lanternkit':lanternkit(m,-a,0,c,S);book(m,a,z,.18,t)
    else:previous(m,kind,pal,seed,w,d)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=""):
    kind=kind or r.hero;name="RecitV5"+stem+sha256(f"{seed}:{kind}".encode()).hexdigest()[:12]
    d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
    from mobilier_variantes import signature_structure
    q=role(idx)
    return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
