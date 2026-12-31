"""Original household role library. No addresses, no publication, no canon claim.
Y-up and front +Z, all objects modelled at human scale. Compatible with Interieur
and mobilier_variantes. Thirty roles pair distinct occupant story, furniture
programme, colour, and a hero prop composition. The shell/route solver owns
addresses and placement. All surfaces are native mesh geometry (no external assets).
"""
from dataclasses import dataclass
from math import sin,cos,pi,tau
from hashlib import sha256
import random
from mobilier_variantes import Palette,Meuble,choisir,placer,signature_structure
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from profils import tour
from mobilier_interieur import cierge,vase,parchemin,bouquet
from interieurs_001_blender import losange

@dataclass(frozen=True)
class Role:
    title:str
    occupants:str
    ritual:str
    accent:str
    motif:str
    palette:Palette
    table:str
    bed:str
    rangement:str
    hero:str
    private:str
    table_w:float=1.48
    table_d:float=.84
    bed_w:float=1.28

def R(title,occupants,ritual,accent,motif,col,table,bed,stock,hero,priv,w=1.48,d=.84,bw=1.28):
    return Role(title,occupants,ritual,accent,motif,Palette(*col),table,bed,stock,hero,priv,w,d,bw)
ROLES=(
R("Foyer du premier pain","Parents et un enfant","Préparent une collation avant la sortie","ad7558","grain",("8b6545","c6a378","5d4534","b9a36d","d7b689","efe1c3"),"treteaux","alcove","commode","bread","toy",1.56,.86,1.58),
R("Logis du retour au portillon","Couple de marcheurs","Déposent les gourdes, ouvrent la carte des promenades","568e85","route",("69594d","b8ac84","454b46","ae9d65","69968e","dbcdbd"),"etabli","montants","coffre","travel","letters",1.66,.86,1.57),
R("Chambre des mots du soir","Copiste solitaire","Relit une lettre à la chandelle avant de dormir","775774","plume",("533e36","a68166","3f3435","c2a872","8f7090","d9c5af"),"pied_central","montants","etagere","letters","journal",1.18,.83,.98),
R("Foyer des trois bols","Trois compagnons","Partagent un repas, rangent les ustensiles puis préparent leur couche","a96d4c","bol",("9b7455","cca577","624139","b19b62","bd8463","e2d4b8"),"treteaux","alcove","coffre","meal","travel",1.78,.91,1.40),
R("Logis des semis en pots","Couple de cueilleurs","Hydratent les pots avant une sortie de prairie","77915c","feuille",("917d59","c6b689","526041","c6af7c","8eaa64","e0d1ad"),"etabli","alcove","etagere","plants","basket",1.46,.86,1.62),
R("Chambre du rouleau bleu","Jeune aventurière","Plie la cape, compte ses petites provisions de marche","4e7196","etoile",("605b58","b0a798","3f4f62","bda36d","6489bb","ddd9bc"),"pied_central","montants","coffre","gear","textile",1.16,.85,1.05),
R("Maison des douceurs sèches","Une grand-mère et ses petits-enfants","Tri de fruits et petites provisions, jeux après le goûter","bd765b","fruit",("8c6550","bf9a73","694a39","c3aa67","c78d74","e5d6b7"),"treteaux","alcove","commode","fruit","toy",1.61,.91,1.46),
R("Maison des étoffes de voyage","Deux amis voyageurs","Réparent une couture et déposent les roulés d'étoffe","9d695e","trame",("6e5143","b49078","5c403e","b6a36a","b57b70","e4cbb0"),"etabli","montants","coffre","sewing","travel",1.74,.90,1.24),
R("Logis des tisanes en famille","Couple retraité","Infusion partagée près de leurs souvenirs","7c947b","branche",("9a8061","c7bc8f","5c6e56","bba978","92a68b","e3d8ba"),"pied_central","alcove","commode","tea","memory",1.22,.92,1.55),
R("Foyer aux cartes roulées","Deux éclaireurs","Comparer un itinéraire sans modifier la carte canonique","5982a2","route",("6e5847","c7ae83","3d566d","ad9668","6689a4","d7d0bc"),"etabli","montants","etagere","map","gear",1.82,.94,1.17),
R("Maison de la pluie matinale","Famille de frontaliers","Pose les objets mouillés près d'un chiffon et d'une bassine","8d8e9b","goutte",("867567","baafaa","504f52","b5a98b","9597ac","e0dace"),"treteaux","alcove","coffre","wash","textile",1.42,.88,1.56),
R("Appartement du petit jardin","Résidente seule","Arrose les aromates sur le rebord et garde son journal","88a38d","feuille",("a18d6a","cabd91","64785e","b6ae7d","91ab96","ede1c5"),"pied_central","alcove","etagere","herbs","journal",1.16,.78,.99),
R("Foyer des portraits de bois","Parents, un enfant","L'enfant dessine et les parents rangent les petits objets conservés","b38a58","cadre",("8d6a40","c9a373","63452c","bda15f","b99a66","e6d3b2"),"treteaux","baldaquin","commode","drawing","memory",1.68,.87,1.58),
R("Logis du ruban de cuivre","Couple de touristes du plateau","Echange des souvenirs de voyage, enfiles décoratives","b88b63","anneau",("785a43","bca17c","625344","b79a5e","be9a6f","e3d5af"),"pied_central","montants","coffre","memory","letters",1.38,.83,1.61),
R("Maison de l'eau claire","Deux colocataires","Lavent les gobelets et replient les serviettes de table","7197a0","onde",("6c7068","b1b8ab","455c5b","c1aa75","83a6a8","e4e6d4"),"treteaux","montants","etagere","wash","meal",1.62,.92,1.30),
R("Foyer de la première veille","Groupe de jeunes aventuriers","Préparent lanternes portatives et journal de relève","d19d54","flamme",("6c5140","b49870","4c443f","bf9b57","bb925e","e3d4b4"),"etabli","montants","coffre","lanterns","journal",1.76,.90,1.20),
R("Maison des livres repris","Couple de lecteurs","Catalogue privé des livres empruntés, lecture soir","626f94","livre",("6d5a48","b8a183","474d61","bea473","77839b","e6d5b9"),"pied_central","baldaquin","etagere","books","letters",1.38,.87,1.59),
R("Logis des petits nids","Parents, deux enfants","Rangement des jouets, petits dessins et couchettes distinctes","c3a97a","oiseau",("9e8057","d1b987","675940","c2ae70","c5b07f","efe2be"),"treteaux","alcove","coffre","toy","drawing",1.52,.86,1.60),
R("Maison du cercle amical","Colocation de quatre","Jeu de table amical sans règle ni enjeu, repas commun","946483","losange",("664c46","b69780","514458","b9a16f","a07093","ebd6c6"),"pied_central","montants","commode","game","tea",1.64,1.04,1.23),
R("Logis des sacs au seuil","Aventurier et artisan voyageur","Vident les sacs et réparent les liens avant la marche","9b8157","noeud",("7e6345","b7a079","534a3a","b6a06d","ad9367","e4d7b7"),"etabli","montants","coffre","gear","sewing",1.65,.91,1.41),
R("Foyer du dernier courrier","Duo de proches éloignés","Ecrit les nouvelles, cachette de souvenirs et enveloppes","997075","plume",("846259","bd9d85","684a4c","bd9d6c","aa8a99","e5cfc4"),"treteaux","alcove","commode","letters","memory",1.55,.86,1.54),
R("Appartement des bols d'argile","Une personne et un invité","Prepare un repas simple, récipients et bol décoratif modelé","b87f5e","spirale",("896041","c5a17c","63432e","bca56f","c18661","e8d8b8"),"pied_central","montants","etagere","ceramics","tea",1.22,.82,1.21),
R("Maison de l'armoire aux draps","Famille attentive à l'hospitalité","Plie les draps, laisse un coin propre pour un invité","7e8f91","trame",("91806b","c8bc9e","5a6c6e","b6a77a","96aaad","e9e1d0"),"treteaux","baldaquin","commode","textile","wash",1.78,.88,1.60),
R("Foyer des jardins imaginés","Deux jeunes botanistes amateurs","Esquisses et pots décoratifs de retour de prairie","79935b","branche",("88754b","c5b484","526c47","bfad6a","8da76f","e5dabc"),"etabli","alcove","etagere","drawing","plants",1.65,.93,1.34),
R("Petit logis des pièces de bois","Un habitant bricoleur","Réassemble un jouet et des pièces de mobilier privées","ad8969","tenon",("8c674b","b4a07d","55463b","b39f65","b39978","e0d0b1"),"etabli","montants","coffre","woodparts","toy",1.62,.86,1.16),
R("Maison de la réserve d'hiver","Parents et grand-parent","Trie bocaux, provisions, linge chaud avant souper","a57e48","grain",("6f503e","b49a6c","554835","b49a63","b39658","e1d3b2"),"treteaux","alcove","etagere","pantry","textile",1.83,.93,1.58),
R("Chambre du voyage sans hâte","Jeune solitaire","Passe une soirée à relire un souvenir et rouler sa carte","6d838d","etoile",("6f6456","b4a38b","53626b","b2a072","8298a1","e0d9c4"),"pied_central","montants","coffre","memory","map",1.17,.82,1.08),
R("Foyer du seuil accueillant","Couple hébergeant un ami","Prépare tasse et linge de rechange, ouvre coffre privé","a77a8a","cadre",("866855","c4a28a","66546b","c1a477","b0849b","e6d3c8"),"treteaux","baldaquin","commode","tea","travel",1.68,.92,1.58),
R("Maison du matin calme","Couple âgé","Prépare eau, carnet de promenade et petit panier","91a27e","onde",("81745c","c3bd98","68775e","bca97a","9ead94","e8e0c3"),"pied_central","alcove","commode","basket","journal",1.42,.89,1.56),
R("Foyer des constellations","Groupe d'observateurs du ciel","Réalise des tracés d'étoiles fictives, range lanternes et tablettes","6d78ac","etoile",("5a4d53","a69ba1","484b68","b3a073","7d87b5","dcd9d6"),"etabli","montants","etagere","stars","lanterns",1.82,.96,1.28),
)

def role(idx):return ROLES[idx]
def meubler(role,seed,kind):
    """Reusable structural families; unique deterministic active parameters."""
    if kind=='table':return Meuble('table',role.table,role.table_w,role.table_d,.89,seed,role.palette)
    if kind=='bed':return Meuble('lit',role.bed,role.bed_w,2.1,2.12 if role.bed=='baldaquin' else 1.38,seed,role.palette)
    if kind=='stock':
        h={'etagere':1.93,'coffre':.64,'commode':.94}[role.rangement]
        return Meuble('rangement',role.rangement,1.25,.62,h,seed,role.palette)
    if kind=='bench':return choisir('banc',1.22,.48,.56,seed,role.palette)
    raise ValueError(kind)

def bowl(m,x,z,color,r=.108):
    with m.repere(x,-.002,z):tour(m,(0,0,0),[(0,r*.58),(.024,r*.87),(.105,r),(.111,r*.82),(.031,r*.47)],color,ÉMAIL,20,boucher=False,nuance=.025)
def cup(m,x,z,color):
    with m.repere(x,-.002,z):tour(m,(0,0,0),[(0,.044),(.018,.064),(.132,.073),(.136,.058),(.024,.043)],color,ÉMAIL,16,boucher=False,nuance=.024)
    m.fut((x+.067,.085,z),(x+.118,.085,z),.012,.011,color,ÉMAIL,8);m.fut((x+.118,.085,z),(x+.118,.045,z),.011,.011,color,ÉMAIL,8);m.fut((x+.118,.045,z),(x+.063,.045,z),.011,.011,color,ÉMAIL,8)
def book(m,x,z,ang,color,open_=True):
    with m.repere(x,0,z,ang):parchemin(m,0,0,0,.29,.198,ouvert=open_,teinte=color,enluminure=False)
def roll(m,x,z,c,ang=0):
    with m.repere(x,.044,z,ang):
        m.fut((-.18,0,0),(.18,0,0),.045,.045,c,ÉTOFFE,16)
        m.fut((-.04,0,0),(.035,0,0),.047,.047,'725a44',BOIS,16)
def bread(m,x,z,c):
    m.boule((x,.048,z),(.14,.060,.094),c,GRÈS,16,8)
    for t in (-.06,0,.06):m.poutre((x+t-.02,.101,z-.025),(x+t+.02,.101,z+.025),.012,'dcc89e',GRÈS)
def fruit(m,x,z,col,r=.045,y=.046):m.boule((x,y,z),(r,r*.90,r),col,PLEIN,12,6)
def sack(m,x,z,col,h=.22):
    m.boule((x,h*.41,z),(.128,h*.44,.104),col,ÉTOFFE,18,8)
    m.fut((x,h*.78,z),(x,h,z),.046,.028,col,ÉTOFFE,12)
    m.fut((x,h*.79,z),(x,h*.83,z),.049,.049,'806344',BOIS,12)
def box(m,p,s,color,mat=BOIS):m.taille_douce(p,s,color,mat,coupe=min(.016,*[v*.15 for v in s]))
def boards(m,x,z,col,kind):
    # Three shapes not recolors: table board, exercise sheets, star disk.
    if kind=='game':
        box(m,(x,.025,z),(.46,.052,.39),col)
        for i in range(4):
            for j in range(3):box(m,(x+(i-1.5)*.084,.055,z+(j-1)*.084),(.079,.014,.079),'d7c8a9' if (i+j)%2 else '62594a')
        for q in range(4):
            u=x+(-.126+.084*q);v=z+(.084 if q%2 else -.084);tour(m,(u,.060,v),[(0,.022),(.02,.031),(.068,.017),(.095,.026)],'b17a55' if q%2 else 'ddca9f',BOIS,12,boucher=True)
    elif kind=='stars':
        box(m,(x,.027,z),(.39,.052,.33),col)
        for i,a in enumerate((.3,1.3,2.5,4.0,5.4)):
            u=x+.12*cos(a);v=z+.11*sin(a);m.boule((u,.064,v),(.014,.013,.014),'d7b66b',LAITON,8,4)
        for a,b in zip((.3,1.3,2.5,4.0),(1.3,2.5,4.0,5.4)):m.poutre((x+.12*cos(a),.060,z+.11*sin(a)),(x+.12*cos(b),.060,z+.11*sin(b)),.008,'b6a36a',LAITON)
    else:
        box(m,(x,.016,z),(.36,.03,.27),'b2a382')
        for q in range(3):box(m,(x-.09+q*.087,.032,z+.01),(.052,.009,.12),col,ÉTOFFE)
def basket(m,x,z,col):
    tour(m,(x,-.002,z),[(0,.073),(.045,.109),(.15,.128),(.154,.112),(.035,.058)],col,BOIS,20,boucher=False,nuance=.03)
    for k in range(16):
        t=tau*k/16; m.poutre((x+.075*cos(t),.02,z+.075*sin(t)),(x+.128*cos(t+.13),.15,z+.128*sin(t+.13)),.012,'a68a62' if k%2 else '86704e',BOIS)
def garment(m,x,z,col):
    for i in range(3):box(m,(x,.016+i*.027,z),(.32-.018*i,.035,.23+.01*i),col if i%2 else 'c9b99a',ÉTOFFE)
    m.poutre((x-.145,.083,z-.06),(x+.145,.083,z-.06),.010,'decab0',ÉTOFFE)
def toy(m,x,z,col,seed):
    # Wheeled little animal, intended as a child's toy, not a living character.
    m.boule((x,.065,z),(.082,.045,.045),col,BOIS,14,7)
    m.boule((x+.075,.096,z),(.042,.041,.039),col,BOIS,12,6)
    for sx in (-1,1):
        for sz in (-1,1):m.fut((x+sx*.047,.029,z+sz*.045),(x+sx*.047,.029,z+sz*.061),.031,.031,'5c4737',BOIS,12)
    for sz in (-1,1):m.fut((x+.081,.12,z+sz*.020),(x+.09,.15,z+sz*.024),.014,.005,col,BOIS,8)
def herbpot(m,x,z,col,key):
    bowl(m,x,z,col,.083)
    for j in range(5):
        a=j*tau/5+.1*key;h=.12+.03*(j%3);u=x+.04*cos(a);v=z+.04*sin(a)
        m.poutre((x,.085,z),(u,h+.085,v),.006,'758851',BOIS)
        for k in (1,2):m.boule((u+.024*k*cos(a),.09+h*k/3,v+.024*k*sin(a)),(.029,.013,.024),'72934b' if k%2 else 'a2ac5d',PLEIN,10,5)

def hero(m,kind,pal,seed,w=1.48,d=.84):
    """Prop cluster on table centred origin. Bottom ~-2mm intentional contact.
    Host must be .65m wide/deep at x/z positions; roles reserve desk width ≥1.16.
    Produces visibly different object silhouettes, not runtime game mechanics.
    """
    C=pal.ossature;T=pal.tissu;S=pal.sombre;L=pal.contraste
    a=min(.29,w*.21); z=min(.15,d*.19)
    if kind=='bread':bread(m,-a,0,'bd8a52');bread(m,.02,-z,'b57c40');bowl(m,a,z,L)
    elif kind in ('travel','gear'):sack(m,-a,0,T,.25);roll(m,.05,-z,T,.2);cup(m,a,z,L)
    elif kind in ('letters','journal'):book(m,-a,0,.18,S);cierge(m,a,.0,-z,.155,.029,allume=False);box(m,(a,.024,z),(.18,.044,.12),T)
    elif kind=='meal':bowl(m,-a,z,L);bowl(m,a,z,T);bread(m,0,-z,'bf945e');cup(m,a,-z,L)
    elif kind in ('plants','herbs'):herbpot(m,-a,0,T,seed%17);herbpot(m,.07,-z,L,(seed+3)%17);cup(m,a,z,S)
    elif kind=='fruit':bowl(m,-a,z,L,.13);fruit(m,-a,z,'a65d47',.051,.105);fruit(m,-a+.055,z+.02,'c4a755',.045,.103);fruit(m,-a-.04,z-.04,'b08452',.043,.108);basket(m,a,-z,T)
    elif kind=='sewing':garment(m,-a,0,T);roll(m,.12,z,L,.3);m.fut((a,.024,-z),(a,.086,-z),.041,.041,L,BOIS,14)
    elif kind=='tea':vase(m,-a,-.002,-z,.23,T,anse=True,n=20);cup(m,.04,z,L);cup(m,a,z,S)
    elif kind=='map':book(m,-a,0,0,S);roll(m,a,z,L,.5);tour(m,(a,-.002,-z),[(0,.071),(.024,.081),(.035,.077)],pal.metal,LAITON,16,boucher=True);m.poutre((a-.035,.039,-z),(a+.035,.039,-z),.008,S,FER)
    elif kind=='wash':bowl(m,-a,0,T,.15);garment(m,a,0,L)
    elif kind=='drawing':boards(m,-a,0,T,'drawing');book(m,a,-z,.22,S,False);toy(m,a,z,T,seed)
    elif kind=='memory':box(m,(-a,.038,0),(.26,.08,.23),S);box(m,(-a,.109,-z*.2),(.26,.047,.045),C);book(m,a,0,-.17,T);m.boule((-a,.10,0),(.045,.037,.039),pal.metal,LAITON,12,6)
    elif kind=='lanterns':cierge(m,-a,0,-z,.28,.05,allume=True);cierge(m,a,0,z,.17,.035,allume=False);roll(m,.02,-z,L)
    elif kind=='books':book(m,-a,0,.22,S);book(m,a,-z,-.3,T,False);cierge(m,a,0,z,.18,.033,allume=False)
    elif kind=='toy':toy(m,-a,0,T,seed);toy(m,a,-z,L,seed+7);box(m,(.03,.024,z),(.10,.048,.095),C); box(m,(.15,.036,z),(.075,.072,.077),S)
    elif kind=='game':boards(m,-.13,0,S,'game');cup(m,a,z,L)
    elif kind=='ceramics':vase(m,-a,-.002,0,.19,T,anse=True,n=18);bowl(m,a,z,L,.125);cup(m,a,-z,S)
    elif kind=='textile':garment(m,-a,0,T);roll(m,a,z,L,.28);roll(m,a,-z,S,-.25)
    elif kind=='woodparts':
        for i in range(3):box(m,(-a,.035+i*.047,-z*.5),(.27,.055,.10),C if i%2 else S)
        for i in range(3):m.fut((a-.05+i*.045,.008,z-.07),(a-.05+i*.045,.008,z+.08),.012,.012,L,BOIS,10)
        toy(m,a,-z,T,seed)
    elif kind=='pantry':vase(m,-a,-.002,0,.25,T,n=16);sack(m,a,z,L,.20);basket(m,a,-z,S)
    elif kind=='basket':basket(m,-a,0,C);roll(m,a,z,T,.1);cup(m,a,-z,L)
    elif kind=='stars':boards(m,-a,0,S,'stars');cierge(m,a,0,-z,.20,.035,allume=False);book(m,a,z,.2,T,False)
    else:raise ValueError(kind)

def add_hero(d,role,seed,x,z,y,angle=0,kind=None,stem=""):
    """Pose hero at known tabletop top; object meshes are pure static decor."""
    kind=kind or role.hero
    name="Recit"+stem+sha256(f"{seed}:{kind}".encode()).hexdigest()[:12]
    d.serie(name,(x,y-.001,z),angle,hero,kind,role.palette,seed,role.table_w,role.table_d)
    return name

def fingerprint(idx,seed):
    q=role(idx)
    return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
