"""Wave 2 residential programme. New roles and original physical prop families.
The V1 library remains immutable; this module layers new geometries onto it.
No input address, reservation, or real-world copyrighted media.
"""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot,hero as hero_v1
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase,parchemin
from profils import tour
from hashlib import sha256
from math import sin,cos,pi,tau,sqrt
ROLES=(
R("Refuge du pas de porte","Trois éclaireurs","Accrochent les gourdes et vérifient les liens de leurs bottes","84654b","liaison",("715139","b29268","4f4539","bca36e","947b58","e7d4b0"),"etabli","montants","coffre","boots","canteen",1.77,.93,1.22),
R("Maison des nœuds de famille","Parents et un enfant","Préparent un jeu de corde sans enjeu et raccommodent un panier","92976c","cordage",("826d4b","c5b382","5e6145","beaf78","a1aa78","e5dbc2"),"treteaux","alcove","etagere","rope","cart",1.68,.90,1.56),
R("Logis des petites mélodies","Deux compagnons musiciens","Rangent un petit instrument muet et la gazette de famille","745d85","cordes",("604b44","a98b73","4c435d","bc9f67","8c769d","ded0bf"),"pied_central","baldaquin","commode","lyre","musicfolio",1.42,.95,1.54),
R("Maison du panier garni","Une fratrie d'aventuriers","Prépare les légumes de la marmite, répartit les portions","aa8755","feuille",("8f6e45","cab18a","65533c","c3a96e","b89b66","e8d9bc"),"treteaux","montants","etagere","cookprep","spoons",1.80,.92,1.25),
R("Foyer du chemin d'argent","Couple de promeneurs","Dépose petits insignes et carnet de passage dans le vide-poches","8a9295","galet",("746f65","b4b1a3","575a61","afad89","99a3a5","e1ddd2"),"pied_central","alcove","commode","badges","shells",1.36,.9,1.58),
R("Maison de l'écheveau calme","Duo de couturières amateurs","Prépare fil, étoffe repliée et boutons de manteau","b58c55","fil",("926b48","c4a47b","6d5742","c7a969","c39d64","ebdcb8"),"etabli","alcove","coffre","weave","buttons",1.66,.86,1.46),
R("Refuge des lettres pliées","Guilde de cartographes novices","Range les notes roulées et prêtes à porter avant la prochaine randonnée","5f829b","rond",("6b5b4c","bda58b","4b5c6e","b9a575","7394a9","e4dcc7"),"etabli","montants","etagere","sealset","luggage",1.78,.92,1.20),
R("Appartement aux trois flacons","Habitant soigneux","Prépare eau de lavage et baume décoratif, protège les gobelets","91ad9e","goutte",("8d846b","c6c1a8","617c71","b6ae7d","a0baae","e6e2d3"),"pied_central","montants","commode","flasks","comb",1.29,.85,1.16),
R("Maison de l'oiseau de bois","Parents, deux enfants","Fabrique un nichoir miniature et laisse l'enfant peindre ses jouets","c29369","plume",("9e7047","cbaa7d","6a5137","c6ac73","c5a187","eedbc1"),"treteaux","alcove","coffre","birdhouse","cart",1.63,.88,1.57),
R("Logis du feu prêt","Couple de gardiens bénévoles","Range les mèches et le petit chandelier de voyage, sans allumer la nuit","c18b49","flamme",("72523b","b59a6b","5c443a","c2a15d","cb985d","e6d3ac"),"etabli","montants","etagere","lanternstand","candlemould",1.57,.87,1.55),
R("Foyer de la mer imaginée","Deux habitants collectionneurs","Garde coquillages factices, petits galets et dessins de rivière","73a0ad","onde",("77736d","b8b8b1","4d6770","b4a57b","88adb8","dfdfd1"),"pied_central","alcove","commode","shells","pebbles",1.42,.92,1.54),
R("Appartement de l'anneau bleu","Aventurière solitaire","Dépose ses badges décoratifs et ferme sa petite malle au coucher","7087b1","anneau",("6b6058","b1a2a3","454f70","bca278","7c91b9","ded9d1"),"pied_central","montants","coffre","badges","luggage",1.25,.84,1.02),
R("Foyer du livre d'images","Parents et grand-parent","Trie de petites estampes fictives pour la lecture de l'enfant","b58988","page",("8e6259","c4a096","6e4a5b","c2a475","b99ca9","ecdad0"),"treteaux","baldaquin","etagere","stampblock","musicfolio",1.62,.92,1.58),
R("Maison des pièces de lait","Couple de cuisiniers","Dispose une cruche, des bols à bec et une planche de fromage décorative","d0b46e","grain",("8d734d","cbb58a","61523c","c7b479","cebc8f","ece0bf"),"treteaux","alcove","commode","dairy","spoons",1.58,.92,1.58),
R("Foyer du manteau voyageur","Deux amis de randonnée","Préparent boutons, ruban de cuir et besace de départ","846f60","boucle",("765743","b29a7d","51473c","b49b69","a08a78","e3d6c6"),"etabli","montants","coffre","buttons","canteen",1.58,.86,1.25),
R("Maison au carré d'étoffe","Colocation de deux","Assemble une petite tapisserie et échange des cartes décoratives","727f8f","tissage",("746359","b9a99f","565c71","bba781","8d99a7","e9dad1"),"pied_central","alcove","commode","weave","sealset",1.39,.94,1.36),
R("Foyer de la marche légère","Groupe de porteurs de guilde","Range les bottes, les petites malles et leurs rouleaux de carte","897c5b","chemin",("827049","bda67b","545044","b3a16f","a49270","e4d7b6"),"etabli","montants","coffre","luggage","boots",1.84,.96,1.20),
R("Maison du peigne de buis","Deux proches","Prépare un peigne décoratif et un sachet de fleurs séchées","ac9273","dent",("8d6a4d","c6ad90","604e3b","b9a779","b6a48c","e8ddcb"),"pied_central","baldaquin","commode","comb","dried",1.33,.87,1.52),
R("Logis à la cruche de route","Aventurier et compagnon de passage","Remplit les gourdes, remet un bouchon de voyage","668e83","eau",("71715c","b8b498","496762","b9a878","87a99a","e3dfce"),"treteaux","montants","etagere","canteen","flasks",1.61,.91,1.31),
R("Maison du petit chariot","Jeunes parents","Range un chariot jouet, birournage et petits objets dans un coffre","bd8271","roue",("926c53","c6a083","714f43","c3ad72","c99b85","ebd6c0"),"treteaux","alcove","coffre","cart","birdhouse",1.58,.88,1.59),
R("Foyer des mets des berges","Couple de marcheurs","Prépare herbes séchées, portions de fruits et planche en bois","a19c61","feuillage",("8f8055","c3b28a","63704a","bda875","b3a975","e6ddbf"),"etabli","alcove","etagere","dried","cookprep",1.72,.91,1.54),
R("Appartement du plat retourné","Jeune couple","Prépare un repas de lait, sépare la vaisselle à réparer","b59a78","spirale",("896a54","c7b094","6d5748","bfa676","c1ae92","ece1cc"),"pied_central","alcove","commode","dairy","potstand",1.30,.9,1.53),
R("Maison des bourgeons calmes","Résident seul et ami invité","Dépose des pots sur de petits supports et laisse sécher les feuilles","819963","racine",("8b7b55","c5b693","586b4e","c0ad7c","91a77a","e9e1c8"),"treteaux","alcove","etagere","potstand","dried",1.55,.91,1.38),
R("Foyer de la table des récits","Guilde de narrateurs","Prépare ses marques sculptées et symbole de passage fictif","ad876f","sceau",("85604c","bd9d85","634852","bda271","ba9b92","e5d7ca"),"etabli","montants","commode","stampblock","badges",1.82,.9,1.24),
R("Maison du coffre des cordes","Parents et adolescent","Prépare un petit instrument muet et range les cordelettes","a37c55","arc",("72513d","b99a72","5e412f","bda06a","b19468","e4d1ac"),"treteaux","alcove","coffre","lyre","rope",1.72,.92,1.57),
R("Logis des pierres vernies","Couple de collectionneurs amateurs","Garde petites pierres polies et souvenirs de marche décoratifs","86859d","losange",("72686a","b5a8b7","595367","b6a383","9a98b4","e5dce1"),"pied_central","baldaquin","commode","pebbles","shells",1.37,.91,1.53),
R("Foyer du goûter courbe","Une famille et deux invités","Dispose les cuillères, bols et portion prête à partager","bc9472","courbe",("917154","c9a989","6c543f","c5ad78","caab89","f0dfc8"),"treteaux","alcove","etagere","spoons","cookprep",1.83,.96,1.61),
R("Maison du miroir sans verre","Deux habitants","Range coiffure et accessoires métalliques, sans surface optique réelle","9e827f","rond",("7e645d","bda5a2","68535a","bba482","b398a2","eee0d5"),"pied_central","montants","commode","comb","buttons",1.39,.92,1.39),
R("Refuge du soir étoilé","Guilde de quatre randonneurs","Dépose lanternes portatives et notes d'observation fantaisistes","64769c","etoile",("5f5556","b0a7a4","485269","b7a16d","8390b0","e4dbce"),"etabli","montants","coffre","lanternstand","musicfolio",1.82,.95,1.22),
R("Maison des jours de pluie","Couple retraité, un invité","Prépare cirage et chaussures, retourne cruches et supports de séchage","79949d","averse",("706b67","b5b2aa","505e64","bca986","8ea4a9","e5e3d5"),"treteaux","baldaquin","commode","boots","potstand",1.71,.9,1.60),
)

def role(idx):return ROLES[idx]
def vessel(m,x,z,c):
    tour(m,(x,-.002,z),[(0,.056),(.02,.076),(.11,.087),(.165,.042),(.21,.036),(.216,.026),(.035,.045)],c,ÉMAIL,18,boucher=False,nuance=.03)
def canteen(m,x,z,c,t):
    m.boule((x,.093,z),(.10,.094,.048),c,ÉTOFFE,18,8)
    m.fut((x,.175,z),(x,.213,z),.023,.024,'a08b69',BOIS,14)
    m.fut((x,.209,z),(x,.23,z),.031,.031,t,BOIS,14)
    for k in (-1,1):m.poutre((x+k*.06,.035,z+.039),(x+k*.056,.158,z+.039),.009,t,BOIS)
def coil(m,x,z,c,r=.105):
    for j in range(52):
        a=j*tau/26;b=(j+1)*tau/26;rr=r+.006*(j/26)
        m.poutre((x+rr*cos(a),.018+.016*(j/26),z+rr*sin(a)),(x+(rr+.00023)*cos(b),.018+.016*((j+1)/26),z+(rr+.00023)*sin(b)),.020,c,ÉTOFFE)
    m.poutre((x+r,.046,z),(x+r+.065,.015,z+.045),.018,c,ÉTOFFE)
def boot(m,x,z,c,a=0):
    with m.repere(x,0,z,a):
        box(m,(0,.022,.028),(.090,.044,.214),'493b32')
        m.boule((0,.058,.075),(.043,.047,.124),c,ÉTOFFE,16,8)
        tour(m,(0,.034,-.045),[(0,.038),(.058,.046),(.163,.054),(.167,.040),(.074,.029)],c,ÉTOFFE,14,boucher=False,nuance=.02)
        for k in range(3):m.poutre((-.032,.084+k*.02,.025-k*.012),(.030,.088+k*.02,.025-k*.012),.007,'ae9673',ÉTOFFE)
def tiny_cart(m,x,z,c,t):
    box(m,(x,.056,z),(.205,.04,.14),c)
    for dx in (-.075,.075):
        m.fut((x+dx,.035,z-.095),(x+dx,.035,z+.095),.012,.012,t,BOIS,10)
        for dz in (-.084,.084):m.fut((x+dx,.035,z+dz-.01),(x+dx,.035,z+dz+.01),.035,.035,t,BOIS,12)
    box(m,(x,.096,z),(.18,.05,.13),c)
    m.poutre((x+.10,.06,z),(x+.18,.027,z),.017,t,BOIS)
def small_lyre(m,x,z,c,t):
    box(m,(x,.032,z),(.22,.064,.13),t)
    m.boule((x,.10,z),(.10,.072,.036),c,BOIS,18,8)
    for s in (-1,1):m.poutre((x+s*.07,.10,z),(x+s*.108,.27,z),.025,t,BOIS)
    m.poutre((x-.108,.27,z),(x+.108,.27,z),.025,t,BOIS)
    for i in range(5):m.poutre((x+(i-2)*.027,.095,z+.037),(x+(i-2)*.036,.257,z+.015),.004,'d7bc82',LAITON)
def mini_luggage(m,x,z,c,t):
    box(m,(x,.087,z),(.24,.17,.16),c,ÉTOFFE)
    for zz in (-.061,.061):box(m,(x,.087,z+zz),(.248,.174,.017),t)
    m.poutre((x-.08,.175,z),(x-.08,.205,z),.012,t,BOIS);m.poutre((x-.08,.205,z),(x+.08,.205,z),.012,t,BOIS);m.poutre((x+.08,.205,z),(x+.08,.175,z),.012,t,BOIS)
def spoon(m,x,z,c,a):
    with m.repere(x,.015,z,a):
        m.boule((0,0,.052),(.033,.014,.049),c,BOIS,14,7)
        m.poutre((0,0,.020),(0,0,-.091),.012,c,BOIS)
def shell(m,x,z,c,t):
    for j in range(11):
        u=(j-5)*.021;h=.035+.016*cos((j-5)*.22)
        m.boule((x+u,.025+h*.25,z),(.019,h,.051-abs(u)*.15),c if j%2==0 else t,GRÈS,10,5)
def pegframe(m,x,z,c,t):
    for xx in (-.13,.13):box(m,(x+xx,.042,z),(.024,.084,.20),c)
    for zz in (-.095,.095):box(m,(x,.042,z+zz),(.28,.084,.024),c)
    for j in range(12):
        u=x+(j-5.5)*.022;m.poutre((u,.055,z-.089),(u,.055,z+.089),.005,t,ÉTOFFE)
    for j in range(5):
        v=z-.075+j*.022;m.poutre((x-.12,.060+(j%2)*.005,v),(x+.12,.060,v),.018,t if j%2 else 'd8c6a7',ÉTOFFE)
def comb(m,x,z,c):
    box(m,(x,.018,z),(.23,.036,.053),c)
    for k in range(12):m.poutre((x+(k-5.5)*.019,.012,z+.025),(x+(k-5.5)*.019,.008,z+.085),.009,c,BOIS)
def pegseal(m,x,z,c,t):
    for i in (-1,0,1):
        m.fut((x+i*.075,-.002,z),(x+i*.075,.034,z),.031,.031,c,BOIS,12)
        m.fut((x+i*.075,.032,z),(x+i*.075,.09,z),.018,.024,t,BOIS,10)
def birdhouse(m,x,z,c,t):
    box(m,(x,.073,z),(.17,.145,.12),c);m.fut((x,.08,z+.06),(x,.08,z+.077),.031,.031,t,BOIS,14)
    for a in (-1,1):m.poutre((x+a*.105,.146,z),(x,.225,z),.026,t,BOIS,.18)
    m.poutre((x,.057,z+.061),(x,.057,z+.105),.012,t,BOIS)
def badge(m,x,z,c,t):
    for i in range(3):
        q=x+(i-1)*.063;m.fut((q,-.002,z),(q,.014,z),.026,.028,c,LAITON,10);m.boule((q,.020,z),(.014,.007,.010),t,BOIS,8,4)
        m.poutre((q,.013,z+.025),(q+.022,.013,z+.065),.005,t,ÉTOFFE)
def lanternstand(m,x,z,c,t):
    box(m,(x,.025,z),(.17,.052,.13),t)
    m.poutre((x,.052,z),(x,.33,z),.022,c,BOIS)
    m.poutre((x,.33,z),(x+.10,.33,z),.022,c,BOIS)
    m.poutre((x+.10,.33,z),(x+.10,.26,z),.012,t,FER)
    tour(m,(x+.10,.11,z),[(0,.037),(.035,.054),(.12,.047),(.14,.021)],'d8b27d',ÉMAIL,12,boucher=True)
def potstand(m,x,z,c):
    for s in (-1,1):m.poutre((x+s*.077,.01,z-.06),(x+s*.062,.068,z+.05),.022,c,BOIS)
    for dz in (-.06,.06):m.poutre((x-.081,.057,z+dz),(x+.081,.057,z+dz),.017,c,BOIS)
    tour(m,(x,.064,z),[(0,.053),(.03,.07),(.13,.087),(.138,.072),(.034,.04)],'ba8968',ÉMAIL,18,boucher=False,nuance=.02)
def dried(m,x,z,c):
    for j in range(6):
        a=j*tau/6;u=x+.04*cos(a);v=z+.043*sin(a)
        m.poutre((x,.011,z-.075),(u,.045,v+.082),.006,'ad8b61',BOIS)
        for k in (-1,1):m.boule((u+k*.018,.047,v+.058),(.024,.014,.033),c,PLEIN,10,5)
    m.poutre((x-.028,.023,z-.038),(x+.028,.023,z-.038),.008,'bfa67a',ÉTOFFE)
def herbprep(m,x,z,c,t):
    box(m,(x,.021,z),(.29,.042,.20),t)
    for i in range(3):fruit(m,x+(i-1)*.078,z-.04,('a27243','ae9164','839058')[i],.037,.075)
    dried(m,x,z+.04,c)
def buttons(m,x,z,c,t):
    box(m,(x,.015,z),(.25,.03,.19),t,ÉTOFFE)
    for i in range(5):
        for j in (-1,1):m.fut((x+(i-2)*.042,.029,z+j*.03),(x+(i-2)*.042,.042,z+j*.03),.014,.016,c if (i+j)%2 else t,BOIS,12)
def hero(m,kind,pal,seed,w=1.48,d=.84):
    c,t=pal.ossature,pal.tissu;L=pal.contraste;S=pal.sombre;a=min(.26,w*.19);z=min(.13,d*.17)
    if kind=='boots':boot(m,-a,0,c,-.15);boot(m,a,0,S,.18);roll(m,0,-z,t)
    elif kind=='canteen':canteen(m,-a,0,t,S);cup(m,a,z,L);roll(m,a,-z,t)
    elif kind=='rope':coil(m,-a,0,t);basket(m,a,0,c)
    elif kind=='cart':tiny_cart(m,-a,0,c,S);toy(m,a,z,t,seed)
    elif kind=='lyre':small_lyre(m,-a,0,c,S);book(m,a,-z,.1,t)
    elif kind=='musicfolio':
        book(m,-a,0,.10,S);book(m,a,-z,-.22,t,False)
        # neutral decorative ruled tablet, no recognizable melody/notation
        box(m,(a,.017,z),(.15,.03,.10),L);m.poutre((a-.055,.035,z),(a+.055,.035,z),.008,c,BOIS)
    elif kind=='cookprep':herbprep(m,-a,0,t,S);bowl(m,a,z,L);spoon(m,a,-z,c,.28)
    elif kind=='spoons':bowl(m,-a,0,L,.12);spoon(m,a-.065,z,c,-.22);spoon(m,a+.04,-z,t,.31)
    elif kind=='badges':badge(m,-a,0,pal.metal,S);mini_luggage(m,a,0,t,S)
    elif kind=='shells':shell(m,-a,0,L,t);bowl(m,a,z,c);fruit(m,a,z,'b5a288',.024,.08)
    elif kind=='weave':pegframe(m,-a,0,c,t);roll(m,a,z,L);buttons(m,a,-z,S,t)
    elif kind=='buttons':buttons(m,-a,0,c,t);garment(m,a,0,t)
    elif kind=='sealset':pegseal(m,-a,0,c,S);book(m,a,0,.18,t)
    elif kind=='luggage':mini_luggage(m,-a,0,t,c);mini_luggage(m,a,-z,L,S)
    elif kind=='flasks':vessel(m,-a,0,t);vessel(m,a,-z,L);cup(m,a,z,S)
    elif kind=='comb':comb(m,-a,0,c);garment(m,a,-z,t)
    elif kind=='birdhouse':birdhouse(m,-a,0,c,S);toy(m,a,z,t,seed)
    elif kind=='lanternstand':lanternstand(m,-a,0,c,S);cierge(m,a,0,z,.17,.035,allume=False)
    elif kind=='candlemould':
        for i in (-1,0,1):cierge(m,-a+i*.063,0,-z,.10+.03*(i+1),.020,allume=False)
        box(m,(a,.038,z),(.20,.076,.13),S)
        for i in range(3):m.fut((a+(i-1)*.047,.075,z),(a+(i-1)*.047,.095,z),.019,.018,c,BOIS,12)
    elif kind=='pebbles':
        box(m,(-a,.024,0),(.28,.048,.22),S)
        for i,col in enumerate(('a0a6a4','9f8076','7c8f91','baab96','8f786c')):m.boule((-a+(i%3-1)*.072,.081,-.045+(i//3)*.08),(.033,.034,.027+(i%2)*.006),col,GRÈS,12,6)
        book(m,a,0,.15,t,False)
    elif kind=='stampblock':
        for i in range(3):box(m,(-a+(i-1)*.08,.031,-z),(.065,.065,.060),c)
        box(m,(-a,.013,z),(.26,.025,.17),L,ÉTOFFE);badge(m,a,0,pal.metal,t)
    elif kind=='dairy':vessel(m,-a,0,L);box(m,(a,.025,z),(.21,.05,.15),S);m.boule((a,.082,z),(.08,.034,.059),'d4b575',GRÈS,14,7);cup(m,a,-z,t)
    elif kind=='dried':dried(m,-a,0,t);basket(m,a,0,c)
    elif kind=='potstand':potstand(m,-a,0,c);cup(m,a,z,L)
    else:hero_v1(m,kind,pal,seed,w,d)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=""):
    kind=kind or r.hero;name="RecitV2"+stem+sha256(f"{seed}:{kind}".encode()).hexdigest()[:12]
    d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d)
    return name
def fingerprint(idx,seed):
    from mobilier_variantes import signature_structure
    q=role(idx)
    return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
