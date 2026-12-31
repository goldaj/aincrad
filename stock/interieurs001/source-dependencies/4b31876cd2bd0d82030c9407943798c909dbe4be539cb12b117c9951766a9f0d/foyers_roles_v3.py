"""Wave 3 household roles with new combinations and genuine prop geometries.
Immutable earlier role libraries are used as fallback, no address generation.
"""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v2 import hero as previous,boot,coil,canteen,mini_luggage,spoon,birdhouse,badge,comb,dried,potstand,small_lyre,lanternstand,pegframe
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase,parchemin
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
ROLES=(
R("Refuge du textile gris","Quatre équipiers de guilde","Rangent les couvertures roulées et les sacs de nuit","81958b","roulé",("796857","b9b19e","52685f","b9a375","8ca79b","e7e0cc"),"etabli","montants","coffre","bedroll","luggage",1.77,.91,1.25),
R("Maison des tasses alignées","Famille accueillante","Prépare des tasses propres sur un petit support et sert la soupe","bb925e","anse",("987449","c5a77b","6d5740","bea36b","c7a779","ead8b8"),"treteaux","alcove","etagere","mugstand","cookprep",1.62,.92,1.57),
R("Foyer du levain oublié","Parents et adolescent","Pétrit une collation de voyage, conserve la farine dans un pot couvert","b79970","grain",("8b6a48","c4ae88","63503b","bda575","bcab89","e8d9bc"),"etabli","alcove","commode","bakingprep","lidded",1.70,.96,1.55),
R("Logis du livre de routes","Couple de marcheurs","Roule et déplie une carte fictive, compare les repères sans modifier le canon","66869d","carte",("696356","b2aa95","486274","b1a57d","7c9aaf","e1ddc8"),"pied_central","baldaquin","etagere","foldedmap","canteen",1.54,.95,1.54),
R("Maison de la petite armature","Résident bricoleur","Assemble des pièces de cadres privés et vérifie les assemblages","9a7958","cadre",("8f694e","b6a07c","56483d","b8a16b","b39671","e4d3bb"),"etabli","montants","coffre","frameparts","woodparts",1.66,.86,1.18),
R("Foyer du dessin des bois","Famille de promeneurs","Dessine une feuille sur une tablette, garde un cadre de bois sculpté","93a166","feuille",("8b7b50","c0ba8d","61744f","c5b07a","9dac77","e8dfc7"),"treteaux","alcove","commode","palettepaint","birdhouse",1.65,.91,1.58),
R("Refuge du repas tôt","Groupe de quatre voyageurs","Dispose les portions de route dans des assiettes et boit à la même table","be895b","bol",("90684a","c5a17b","6c5139","bf9e62","ca9d75","ead6b6"),"treteaux","montants","coffre","travelmeal","bedroll",1.83,.98,1.24),
R("Appartement du linge safran","Jeune résidente","Trie des échantillons de tissus, soigne une couture avant la promenade","c49b58","tissu",("8e724b","c5b18a","65533c","c2ab6f","d0b672","ebdfc2"),"pied_central","alcove","commode","swatches","sewing",1.32,.90,1.16),
R("Foyer des petits symboles","Deux aventuriers","Pose des jetons décoratifs, prépare les sacs d'équipement avant départ","978ca4","sceau",("726169","b7a4af","5d526a","b7a47c","a99db5","e5dbe2"),"etabli","montants","coffre","woodtokens","badges",1.72,.92,1.36),
R("Maison du pot de sel","Duo de proches","Prépare la table, répartit les provisions dans des pots décoratifs","a8a082","pot",("88806c","c3b9a3","656854","c0ae86","b7b29b","e6e1d3"),"pied_central","alcove","etagere","lidded","spoons",1.46,.92,1.53),
R("Refuge du linge prêt","Guilde de quatre itinérants","Enroule les étoffes et dispose une lanterne de travail avant le repos","8e7488","trame",("765b61","b79ca5","5d4d69","bca27b","a58aa7","e9d8e0"),"etabli","montants","coffre","clothbag","lanternstand",1.74,.90,1.23),
R("Maison du petit établi de jardin","Couple âgé","Prépare une mini treille de pot et range les feuilles sèches","81a178","treille",("827653","c3b99a","5c7359","bcae78","99b28c","e6dfc9"),"etabli","alcove","etagere","gardenlattice","dried",1.64,.90,1.57),
R("Appartement du livre ouvert","Un habitant lecteur","Laisse un livre sur un vrai chevalet, dispose une bougie non allumée","88799d","page",("6b5b59","a99daa","54486c","bda477","9a8eb0","e4dbe3"),"pied_central","montants","etagere","bookrest","letters",1.34,.88,1.04),
R("Foyer de la vaisselle du midi","Parents et un grand-parent","Laisse des bols de différentes formes et un petit porte-serviette","a87d73","onde",("886453","c5a599","6d4e4c","bea77c","bd9a91","ebd9ce"),"treteaux","baldaquin","commode","dishrack","mugstand",1.67,.9,1.58),
R("Logis des semelles ferrées","Deux marcheurs","Dépose une brosse et les chaussures sur la table basse après le chemin","7f7e71","semelle",("756857","b7aa93","565b54","b4a178","9c9b8a","e2d9c7"),"etabli","montants","coffre","bootbrush","boots",1.62,.90,1.38),
R("Maison aux cuillères sculptées","Une famille et deux amis","Trie les cuillères et bols propres avant une longue soirée ensemble","bd956e","courbe",("946f53","c7ae89","6d5141","c2ac78","caa98c","eee0c8"),"treteaux","alcove","commode","spoontray","travelmeal",1.74,.95,1.58),
R("Foyer des cartes du jour","Colocation de deux chercheurs de chemins","Compare les petits galets sur une carte imaginaire et plie les feuilles","6f979e","voie",("71817a","b7c1bc","46636c","b1ad85","88b0b7","e1e4dc"),"etabli","montants","etagere","foldedmap","pebbles",1.68,.92,1.32),
R("Maison du bonnet replié","Couple en promenade","Répare un bouton et laisse une petite poche de tissu sur le coffre","9a7888","couture",("80645d","bea39d","65515e","bca478","ad91a1","e9dbd8"),"pied_central","alcove","commode","clothbag","buttons",1.37,.91,1.57),
R("Refuge des figurines de route","Groupe de trois compagnons","Range de petits objets de souvenir, une maquette de pont et son carnet","bd9768","pont",("8d684b","c5aa86","654f3c","bfa473","ccaf86","e9d9be"),"etabli","montants","coffre","bridge","woodtokens",1.81,.94,1.27),
R("Logis de l'écritoire calme","Deux élèves chercheurs","Conserve tablette à écrire et cadre de portrait familial","a08b81","plume",("81655a","bfa99e","66505b","bfa782","b6a29c","ebdfd6"),"pied_central","alcove","commode","writingkit","frameparts",1.40,.91,1.53),
R("Maison de l'eau tiède","Famille de jardiniers amateurs","Prépare des récipients et une bassine à plantes posées sur supports","91a99f","eau",("817f6b","bfc5ad","5b776e","b4ae7f","a2b9ae","e6e4d4"),"treteaux","alcove","etagere","washcloth","gardenlattice",1.66,.91,1.58),
R("Appartement des rubans de bois","Résident collectionneur","Trie de petits souvenirs sculptés, ouvre une boîte et une lettre","a38966","bois",("80664d","bda686","665742","c3ab77","b5a080","e8dcc5"),"pied_central","montants","coffre","woodtokens","memory",1.33,.88,1.11),
R("Foyer des quatre torchons","Couple d'hôtes bénévoles","Prépare les torchons, les pots de réserve et un support de bols","7e9c94","linge",("72816e","b8bda8","526c65","b4a97b","9ab6a9","e4e6d5"),"treteaux","alcove","commode","dishrack","swatches",1.73,.95,1.58),
R("Maison du pont sculpté","Parents et enfant rêveur","L'enfant reconstruit un pont miniature et range ses pièces de jouet","cb9d77","pont",("937153","c7aa91","6c5240","c7af78","cfa88b","efddc5"),"treteaux","alcove","coffre","bridge","cart",1.65,.90,1.57),
R("Foyer de la broche d'escale","Jeune couple","Prépare des broches décoratives et son carnet avant une sortie","747a9f","broche",("655b63","a9a2ad","505775","b5a17b","8996b6","e2dce2"),"etabli","baldaquin","commode","badges","writingkit",1.60,.91,1.57),
R("Maison des feuilles de cuivre","Couple amateur d'art","Prépare pigments fictifs, un cadre de papier et petits essais en métal","b99b6f","pigment",("8d6949","c4a982","66503d","c6a66f","c6ae87","ebd9bd"),"etabli","alcove","etagere","palettepaint","stampblock",1.68,.91,1.57),
R("Refuge des sacs propres","Groupe d'aventuriers","Plie la toile, range les petits sacs et tasses prêtes à partir","8e9576","poche",("7e765c","b9b59d","636e53","b9a879","a2ab8c","e5e0cb"),"etabli","montants","coffre","clothbag","travelmeal",1.78,.93,1.21),
R("Logis de la fenêtre douce","Jeune résident","Laisse le livre ouvert, un pot couvert et un torchon près du seuil","8a929a","lumiere",("77736d","b9b2b1","606575","bca884","a3a6b0","e5e0dc"),"pied_central","alcove","commode","bookrest","potstand",1.41,.91,1.35),
R("Maison de la cuisine pliée","Famille et un invité","Rassemble panier de préparation, bol rempli et lavettes rangées","bc9270","bol",("8e6e50","c3a78a","6e523f","c1a876","c5a38c","eadcc8"),"treteaux","baldaquin","etagere","bakingprep","washcloth",1.78,.95,1.58),
R("Foyer du matin de printemps","Couple de promeneurs","Pose les fleurs et porte-livres, prépare le panier pour le premier départ","a2a478","bourgeon",("8e7c56","c6bd96","677458","bcac7c","b4b993","e8e3c9"),"pied_central","alcove","etagere","gardenlattice","basket",1.47,.94,1.55),
)

def role(idx):return ROLES[idx]
def bedroll(m,x,z,c,t):
    with m.repere(x,.066,z):
        m.fut((-.18,0,0),(.18,0,0),.067,.067,c,ÉTOFFE,20)
        for sx in (-.10,.10):m.fut((sx-.013,0,0),(sx+.013,0,0),.069,.069,t,BOIS,20)
        # visible end layers geometric spiral
        for k in range(25):
            a=k*tau/12;b=(k+1)*tau/12;ra=.008+k*.002;rb=ra+.002
            m.poutre((.181,ra*cos(a),ra*sin(a)),(.181,rb*cos(b),rb*sin(b)),.004,t,ÉTOFFE)
def lidded(m,x,z,c,t):
    tour(m,(x,-.002,z),[(0,.064),(.02,.092),(.13,.11),(.19,.084),(.198,.068),(.038,.041)],c,ÉMAIL,20,boucher=False,nuance=.025)
    tour(m,(x,.184,z),[(0,.091),(.025,.092),(.042,.056),(.045,.018),(.064,.022)],t,BOIS,18,boucher=True)
def mugstand(m,x,z,c,t):
    box(m,(x,.017,z),(.23,.034,.18),c)
    for sx in (-.075,.075):m.poutre((x+sx,.033,z),(x+sx,.18,z),.019,t,BOIS)
    m.poutre((x-.095,.18,z),(x+.095,.18,z),.020,c,BOIS)
    for sx in (-.065,.065):cup(m,x+sx,z+.043,t)
def foldedmap(m,x,z,c,t):
    for i in range(3):
        q=x+(i-1)*.075;box(m,(q,.013+i*.003,z),(.080,.016,.20),t if i%2 else 'decba5',ÉTOFFE)
        for j in range(2):m.poutre((q-.034,.023+i*.003,z-.06+j*.06),(q+.034,.023+i*.003,z-.025+j*.06),.005,c,BOIS)
    roll(m,x+.015,z-.12,c,.05)
def frameparts(m,x,z,c,t):
    for s in (-1,1):
        m.poutre((x+s*.102,.019,z-.071),(x+s*.102,.019,z+.071),.025,c,BOIS)
        m.poutre((x-.11,.019,z+s*.082),(x+.11,.019,z+s*.082),.024,c,BOIS)
    box(m,(x,.007,z),(.201,.014,.145),t,ÉTOFFE)
    for i in range(3):m.fut((x-.063+i*.062,.008,z+.105),(x-.063+i*.062,.008,z+.142),.008,.008,c,BOIS,8)
def bakingprep(m,x,z,c,t):
    box(m,(x,.016,z),(.30,.034,.235),c)
    bread(m,x-.063,z-.033,'c1905b');bread(m,x+.066,z+.03,'b3824f')
    m.fut((x-.115,.045,z+.08),(x+.115,.045,z+.08),.025,.025,t,BOIS,16)
def palettepaint(m,x,z,c,t):
    m.boule((x,.024,z),(.145,.027,.093),c,BOIS,24,8)
    for i,col in enumerate(('bc7b55','77918b','c5ac73','b59987','dfc9a2')):m.boule((x+(i-2)*.048,.053,z-.01+(i%2)*.03),(.017,.011,.017),col,PLEIN,10,5)
    for i in range(3):m.poutre((x-.1,.042,z+.10+i*.019),(x+.11,.043,z+.09+i*.019),.008,t,BOIS)
def swatches(m,x,z,c,t):
    for i in range(4):box(m,(x-.09+i*.058,.012+i*.004,z),(.074,.023,.18),[c,t,'cbb89c','827e70'][i],ÉTOFFE)
    for i in range(4):m.poutre((x-.09+i*.058,.026+i*.004,z+.045),(x-.09+i*.058,.026+i*.004,z+.085),.004,'d5c4a8',ÉTOFFE)
def woodtokens(m,x,z,c,t):
    box(m,(x,.020,z),(.24,.040,.17),c)
    for i in range(5):
        q=x+(i-2)*.041;m.fut((q,.038,z),(q,.049+.012*(i%3),z),.018,.02,t,BOIS,10)
        m.boule((q,.052+.012*(i%3),z),(.009,.005,.009),c,BOIS,8,4)
def clothbag(m,x,z,c,t):
    m.boule((x,.092,z),(.123,.091,.087),c,ÉTOFFE,20,10)
    m.fut((x,.167,z),(x,.196,z),.047,.031,c,ÉTOFFE,14)
    m.fut((x,.169,z),(x,.183,z),.049,.049,t,ÉTOFFE,16)
    m.poutre((x-.026,.184,z),(x-.085,.133,z+.041),.010,t,ÉTOFFE)
    m.poutre((x+.026,.184,z),(x+.087,.136,z+.04),.010,t,ÉTOFFE)
def gardenlattice(m,x,z,c,t):
    herbpot(m,x,z+.04,t,4)
    for sx in (-.078,.078):m.poutre((x+sx,.02,z-.06),(x+sx,.24,z-.06),.017,c,BOIS)
    for h in (.09,.16,.23):m.poutre((x-.08,h,z-.06),(x+.08,h,z-.06),.012,c,BOIS)
def bookrest(m,x,z,c,t):
    for s in (-1,1):m.poutre((x+s*.105,.015,z-.09),(x+s*.105,.13,z+.065),.020,c,BOIS)
    m.poutre((x-.13,.035,z-.08),(x+.13,.035,z-.08),.025,c,BOIS)
    box(m,(x,.065,z),(.26,.05,.16),t,ÉTOFFE)
    for s in (-1,1):box(m,(x+s*.061,.098,z),(.115,.015,.15),'d6c6a7',ÉTOFFE)
def dishrack(m,x,z,c,t):
    for s in (-1,1):m.poutre((x+s*.10,.012,z-.09),(x+s*.10,.012,z+.09),.020,c,BOIS)
    for j in range(5):
        q=x-.095+.047*j
        for dz in (-.06,.06):m.poutre((q,.018,z+dz),(q,.140,z+dz),.013,c,BOIS)
    for j in range(3):
        with m.repere(x-.052+j*.047,.073,z,pi/2):
            m.fut((0,0,-.013),(0,0,.013),.061,.061,t,ÉMAIL,14)
def bootbrush(m,x,z,c,t):
    box(m,(x,.015,z),(.18,.030,.076),c)
    for i in range(8):
        for j in range(3):m.poutre((x-.07+i*.02,.028,z+(j-1)*.019),(x-.07+i*.02,.067,z+(j-1)*.019),.008,t,ÉTOFFE)
def spoontray(m,x,z,c,t):
    box(m,(x,.018,z),(.25,.037,.20),c)
    for i in (-1,0,1):
        with m.repere(x+i*.071,.036,z,0):spoon(m,0,0,t,.1*i)
def bridge(m,x,z,c,t):
    box(m,(x,.023,z),(.29,.048,.12),t)
    for sx in (-.10,.10):box(m,(x+sx,.047,z),(.053,.054,.15),c)
    for sx in (-.11,0,.11):
        for sz in (-.059,.059):m.poutre((x+sx,.047,z+sz),(x+sx,.107,z+sz),.011,c,BOIS)
    for sz in (-.06,.06):m.poutre((x-.12,.105,z+sz),(x+.12,.105,z+sz),.012,t,BOIS)
def writingkit(m,x,z,c,t):
    box(m,(x,.012,z),(.24,.026,.18),t,ÉTOFFE)
    m.fut((x-.085,-.002,z-.04),(x-.085,.05,z-.04),.026,.028,c,ÉMAIL,14)
    m.poutre((x-.02,.029,z+.05),(x+.105,.056,z-.03),.008,c,BOIS)
    m.boule((x+.087,.052,z-.022),(.056,.010,.017),'d5c1a5',ÉTOFFE,12,6)
def hero(m,kind,pal,seed,w=1.48,d=.84):
    c,t=pal.ossature,pal.tissu;S=pal.sombre;L=pal.contraste;a=min(.26,w*.19);z=min(.13,d*.17)
    if kind=='bedroll':bedroll(m,-a,0,t,c);sack(m,a,z,S,.24)
    elif kind=='mugstand':mugstand(m,-a,0,c,t);bowl(m,a,z,L)
    elif kind=='bakingprep':bakingprep(m,-a,0,c,L);lidded(m,a,0,t,S)
    elif kind=='foldedmap':foldedmap(m,-a,0,c,L);canteen(m,a,z,t,S)
    elif kind=='frameparts':frameparts(m,-a,-z,c,t);toy(m,a,z,S,seed)
    elif kind=='palettepaint':palettepaint(m,-a,0,c,S);book(m,a,-z,.1,t)
    elif kind=='travelmeal':bowl(m,-a,0,L);bowl(m,a,z,t);bread(m,.0,-z,'b48852');cup(m,a,-z,S)
    elif kind=='swatches':swatches(m,-a,0,c,t);roll(m,a,z,L)
    elif kind=='woodtokens':woodtokens(m,-a,0,c,t);mini_luggage(m,a,0,S,t)
    elif kind=='lidded':lidded(m,-a,0,t,c);lidded(m,a,-z,L,S)
    elif kind=='clothbag':clothbag(m,-a,0,t,c);bedroll(m,a,z,L,S)
    elif kind=='gardenlattice':gardenlattice(m,-a,0,c,t);vase(m,a,-.002,-z,.20,L,n=18)
    elif kind=='bookrest':bookrest(m,-a,0,c,S);cierge(m,a,0,z,.17,.03,allume=False)
    elif kind=='dishrack':dishrack(m,-a,0,c,L);garment(m,a,0,t)
    elif kind=='bootbrush':boot(m,-a,0,t);bootbrush(m,a,z,S,L);cup(m,a,-z,L)
    elif kind=='spoontray':spoontray(m,-a,0,c,t);bowl(m,a,z,L)
    elif kind=='bridge':bridge(m,-a,0,c,t);woodtokens(m,a,z,S,L)
    elif kind=='writingkit':writingkit(m,-a,0,c,L);book(m,a,-z,.18,S)
    elif kind=='washcloth':bowl(m,-a,0,t,.145);garment(m,a,z,L);cup(m,a,-z,S)
    else:previous(m,kind,pal,seed,w,d)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=""):
    kind=kind or r.hero;name="RecitV3"+stem+sha256(f"{seed}:{kind}".encode()).hexdigest()[:12]
    d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
    from mobilier_variantes import signature_structure
    q=role(idx)
    return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
