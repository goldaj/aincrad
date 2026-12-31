"""Wave 4 residential variants, no addresses. Uses earlier model families plus
new framed keepsakes, practical small assemblies and genuine varied prop shapes.
"""
from foyers_roles import R,Role,Palette,meubler,box,bowl,cup,book,roll,bread,fruit,sack,basket,garment,toy,herbpot
from foyers_roles_v2 import boot,coil,canteen,mini_luggage,spoon,birdhouse,badge,comb,dried,potstand,small_lyre,lanternstand,pegframe
from foyers_roles_v3 import hero as previous,bridge,woodtokens,foldedmap,swatches,writingkit,bedroll,lidded,bookrest,bootbrush,palettepaint
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,ÉMAIL,PLEIN
from mobilier_interieur import cierge,vase
from profils import tour
from hashlib import sha256
from math import sin,cos,tau,pi,sqrt
ROLES=(
R("Refuge de la table des volontaires","Collectif de trois habitants","Prépare les tâches du quartier, suspend les insignes et range le journal","6e8f91","jalon",("72675c","b7b1a0","4c6066","b9a67d","87a4a8","e4e0d2"),"etabli","montants","coffre","pinboard","writingkit",1.82,.94,1.22),
R("Maison des carreaux de couleur","Parents, un grand-parent","Garde petits carreaux décoratifs, prépare une boîte de souvenirs privés","aa8867","carreau",("8b6a51","c3a78a","6e5747","c3a375","bba084","e9d8c0"),"treteaux","alcove","commode","tilesouvenir","memory",1.64,.91,1.57),
R("Logis du pli de velours","Deux marcheurs","Raccommode la toile du sac et prépare un petit nécessaire de couture","9b7894","pli",("785a63","b79ca9","63516c","bca47c","ae91b0","e8d6e0"),"pied_central","baldaquin","coffre","needlecase","clothbag",1.45,.92,1.56),
R("Maison du seau clair","Couple de jardiniers amateurs","Prépare eau de rinçage et plantes de fenêtre, range torchons","7b9ca1","eau",("768074","b3c0b9","4f6b6d","b8ac84","92b3b8","e1e4d7"),"treteaux","alcove","etagere","smallpail","washcloth",1.62,.92,1.57),
R("Foyer du goûter en parts","Famille de trois","Partage une petite galette en parts décoratives, range le panier","b99a61","partage",("95794f","c5b28a","6a552f","c1ab72","c6b27b","ebdeb9"),"treteaux","alcove","commode","cakeboard","spoontray",1.67,.9,1.57),
R("Refuge des guides de ruelle","Trois éclaireurs amateurs","Consulte des repères graphiques fictifs, range cordes et gourdes","7d8764","balise",("7e7458","b8b59a","56664b","b3a779","93a17c","e5dec7"),"etabli","montants","coffre","trailmarkers","rope",1.77,.91,1.23),
R("Appartement des rubans noués","Habitante solitaire","Dépose lacets décoratifs, peigne et poche de toile avant repos","a8909d","noeud",("8a6e71","c4a8b1","6a5366","bca684","bc9fad","ecdee4"),"pied_central","montants","commode","bowribbons","comb",1.32,.90,1.06),
R("Maison du dessin encadré","Parents et un enfant","Encadre un petit dessin d'étoiles fictives, range les crayons","818da9","cadre",("77716e","b5b4be","525d7b","b7a982","98a6bf","e5e2e8"),"treteaux","alcove","commode","pictureframe","palettepaint",1.65,.91,1.59),
R("Foyer du petit panier d'aube","Couple âgé","Prépare un panier pour une promenade, dispose les tasses et lingettes","95a37b","vannerie",("85825d","c1c19d","617654","bda97c","a8b795","e8e5cb"),"pied_central","alcove","etagere","basketcover","mugstand",1.46,.92,1.58),
R("Logis du plateau des fleurs","Deux habitants jardiniers","Place une jardinière miniature de feuilles et pot couvert","8fa46b","feuille",("877d54","c3bf91","59734c","bba875","a6b27c","e7e1c4"),"etabli","alcove","etagere","plantertray","gardenlattice",1.60,.91,1.56),
R("Refuge des semelles au sec","Colocation de quatre","Laisse chaussures et languettes de cuir à sécher, prépare sacs","867b6c","semelle",("72614e","b7a790","574d41","b6a175","a2947e","e3d9ca"),"etabli","montants","coffre","shoetray","boots",1.74,.94,1.24),
R("Maison des petites cloches","Couple amateur de concerts","Dispose un grelot de table muet et range l'instrument sans son","b88e67","cloche",("846044","bfa386","68513d","c2a16d","c5a480","e9d9c2"),"pied_central","baldaquin","commode","bellstand","lyre",1.43,.93,1.55),
R("Foyer du livre et de l'eau","Deux proches","Pose le livre et un récipient à eau propre pour lire au calme","7f9298","page",("76776e","b5b9b2","55666d","b8a980","9cadb2","e3e1d7"),"pied_central","alcove","etagere","bookrest","smallpail",1.40,.91,1.42),
R("Maison des bocaux d'automne","Famille attentive à sa réserve","Vérifie les bocaux d'herbes séchées, noue le paquet de marche","ac8f5d","graine",("947349","c6a976","645335","c4ab70","bda16e","eadabc"),"treteaux","alcove","etagere","jarcrate","dried",1.65,.92,1.57),
R("Foyer de l'encre violette","Couple de lecteurs","Prépare un carnet et petit support d'encre, garde une lettre pliée","8a7b9f","plume",("74616d","b6a4b7","5b4e72","bda481","a094b2","e6dce5"),"etabli","montants","commode","inkset","letters",1.58,.89,1.36),
R("Maison du chiffon damier","Parents et un enfant","Plie la toile, utilise une petite grille de tissage et des jouets","b5918a","trame",("946d62","c7a69f","6e514e","c0a57b","c7a6a4","eedbd5"),"treteaux","alcove","coffre","swatchloom","toy",1.65,.91,1.56),
R("Refuge du banc de passage","Collectif d'hôtes de guilde","Prépare une mini boîte d'accueil et des jetons décoratifs, garde la note","75877a","accueil",("7c7163","b9b4a0","526b5c","b9a779","93a99a","e2e0cd"),"etabli","montants","coffre","welcomechest","woodtokens",1.79,.94,1.24),
R("Appartement au pot couvert","Résident solitaire","Range flacons et bol sur un petit support, laisse un motif personnel","c19f7e","pot",("967153","c7ac92","6c5240","c3aa7a","c9ac95","efdfcb"),"pied_central","montants","commode","lidded","tilesouvenir",1.36,.91,1.09),
R("Maison de la technique de poche","Deux voyageurs curieux","Range maquette de pont et fils noués dans une trousse de bois","9c9b83","assemblage",("827861","bfbba0","676b57","b7a87a","afad95","e8e3cf"),"etabli","alcove","coffre","frameparts","bridge",1.64,.90,1.48),
R("Foyer des étuis de route","Couple d'aventuriers","Prépare les étuis de laines et verifie boucles de sacs avant départ","9c825f","boucle",("806149","bda27e","5d4c38","bda36d","af966e","e6d8bb"),"treteaux","montants","coffre","needlecase","bedroll",1.62,.91,1.41),
R("Maison du pain posé","Famille élargie","Dispose une collation de farine cuite et un support pour vaisselle","b99368","gobelet",("98734d","c8aa82","6e5138","c3ad76","c5a37c","eee0c1"),"treteaux","alcove","etagere","cakeboard","dishrack",1.79,.96,1.59),
R("Logis des souvenirs du pont","Deux habitants","Dépose petite maquette et coquillages factices près d'un cadre","7b9ea1","pont",("717b72","b7bba9","526e68","b9a982","94afb1","e3e4d4"),"pied_central","baldaquin","commode","pictureframe","bridge",1.47,.94,1.55),
R("Maison des perles de pluie","Couple de promeneurs","Range seau, brosse et torchon prêt pour l'après-course","869baa","goutte",("787b7b","bec1ba","5a6c85","bfae86","9aafbd","e6e5df"),"etabli","alcove","etagere","smallpail","bootbrush",1.60,.91,1.54),
R("Refuge de la constellation d'amis","Guilde de quatre","Laisse petits symboles d'orientation fictifs et une note de veille","817fa7","etoile",("675d68","b3a9bc","514c77","bda780","9b96bc","e5dfea"),"etabli","montants","coffre","trailmarkers","pinboard",1.81,.94,1.25),
R("Maison des petites boîtes bleues","Parents et enfant","Classe petits cadeaux et rubans dans une boîte familiale","839bb6","boîte",("77706a","b4b3b4","506581","bca880","9cb0c9","e4e2e4"),"treteaux","alcove","commode","welcomechest","bowribbons",1.64,.92,1.56),
R("Logis de l'étoffe à motifs","Deux colocataires","Examine une petite grille de laine, range tasses et réserve","a88da2","motif",("8b6a72","c3a7b2","6b526d","bda785","bca2b9","eadbe5"),"pied_central","alcove","coffre","swatchloom","swatches",1.45,.91,1.37),
R("Maison au jardin de cuivre","Couple de jardiniers amateurs","Prépare un support de plantes et les petites attaches décoratives","90a27b","tige",("898063","bdba99","617557","b9aa7d","a5b08c","e6e0cb"),"etabli","alcove","etagere","plantertray","potstand",1.63,.90,1.55),
R("Foyer du rouleau de messager","Trois amis de guilde","Prépare le carnet et l'encre, garde les marques de passage fictives","a68e72","lettre",("826b52","bda88d","665846","bdab7c","baa38a","e9ddc9"),"etabli","montants","coffre","inkset","sealset",1.73,.92,1.22),
R("Logis des petits bols du soir","Jeune couple","Prépare un dîner simple avec bocaux ouverts, laisse les torchons propres","b58976","bol",("906b59","c4a091","715244","c0aa7a","c39a87","ecd9ce"),"pied_central","alcove","etagere","jarcrate","travelmeal",1.43,.92,1.54),
R("Maison de la cloche du matin","Couple âgé","Dispose un grelot décoratif et un panier, regarde ses souvenirs privés","b3a178","grelot",("88754f","c4b38d","6e694d","c1ae7b","bdaf8b","eadfc4"),"pied_central","baldaquin","commode","bellstand","basketcover",1.49,.95,1.56),
)
def role(idx):return ROLES[idx]
def pinboard(m,x,z,c,t):
    box(m,(x,.115,z-.035),(.24,.23,.033),c);box(m,(x,.016,z),(.23,.032,.13),t)
    for i in range(3):box(m,(x+(i-1)*.067,.135,z-.011),(.047,.082,.013),t if i%2 else 'decba5',ÉTOFFE)
    for i in range(3):m.fut((x+(i-1)*.067,.171,z-.005),(x+(i-1)*.067,.171,z+.003),.011,.011,c,BOIS,10)
def tilesouvenir(m,x,z,c,t):
    box(m,(x,.025,z),(.25,.05,.20),c)
    for i in range(3):
        for j in range(2):
            box(m,(x+(i-1)*.064,.052,z+(j-.5)*.064),(.060,.023,.060),t if (i+j)%2 else 'cdbb92',ÉMAIL)
def needlecase(m,x,z,c,t):
    box(m,(x,.027,z),(.25,.054,.15),c);garment(m,x,z,t)
    for i in range(3):m.poutre((x-.10+i*.045,.101,z-.04),(x-.08+i*.045,.101,z+.075),.005,'bfa783',FER)
def smallpail(m,x,z,c,t):
    tour(m,(x,-.002,z),[(0,.068),(.02,.080),(.16,.103),(.17,.089),(.03,.055)],c,BOIS,18,boucher=False,nuance=.025)
    for i in range(13):
        a=i*pi/12;b=(i+1)*pi/12
        m.poutre((x+.10*cos(a),.145+.11*sin(a),z),(x+.10*cos(b),.145+.11*sin(b),z),.012,t,BOIS)
def cakeboard(m,x,z,c,t):
    tour(m,(x,-.002,z),[(0,.13),(.026,.13),(.033,.12)],c,BOIS,24,boucher=True)
    for j in range(5):
        a=j*tau/5;b=(j+1)*tau/5
        pts=[(x,.033,z),(x+.103*cos(a+.03),.033,z+.103*sin(a+.03)),(x+.103*cos(b-.03),.033,z+.103*sin(b-.03))]
        m.face(pts,t,GRÈS);m.face([(q[0],.067,q[2])for q in pts[::-1]],'cfac6d',GRÈS)
        for k in range(3):
            u,v=pts[k],pts[(k+1)%3];m.face([u,v,(v[0],.067,v[2]),(u[0],.067,u[2])],t,GRÈS)
def trailmarkers(m,x,z,c,t):
    box(m,(x,.024,z),(.29,.048,.20),c)
    for i in range(3):
        q=x+(i-1)*.077;m.fut((q,.046,z),(q,.105,z),.015,.014,c,BOIS,10)
        box(m,(q,.101,z+.025),(.06,.046,.017),t if i%2 else 'cdbb8b')
def bowribbons(m,x,z,c,t):
    for i in range(3):
        q=x+(i-1)*.065
        for s in (-1,1):m.boule((q+s*.025,.026,z),(.034,.014,.026),c if i%2 else t,ÉTOFFE,14,7)
        m.boule((q,.029,z),(.012,.017,.012),t,ÉTOFFE,10,5)
def pictureframe(m,x,z,c,t):
    box(m,(x,.025,z),(.26,.05,.12),c);box(m,(x,.133,z-.022),(.19,.21,.03),c)
    box(m,(x,.131,z-.001),(.161,.176,.015),t,ÉTOFFE)
    for j in range(4):m.boule((x+.058*cos(j*tau/4),.133+.055*sin(j*tau/4),z+.009),(.012,.012,.008),'b0a177',LAITON,8,4)
def basketcover(m,x,z,c,t):
    basket(m,x,z,c);box(m,(x,.148,z),(.221,.022,.18),t,ÉTOFFE)
    m.poutre((x-.083,.166,z-.045),(x+.083,.166,z-.045),.009,'deceb1',ÉTOFFE)
def plantertray(m,x,z,c,t):
    box(m,(x,.035,z),(.28,.071,.18),c)
    for sx in (-.066,.066):
        with m.repere(x+sx,.07,z):herbpot(m,0,0,t,2+int(sx>0))
def shoetray(m,x,z,c,t):
    box(m,(x,.017,z),(.28,.035,.23),c)
    with m.repere(x,.032,z):boot(m,-.06,0,t,.08);boot(m,.062,0,c,-.08)
def bellstand(m,x,z,c,t):
    box(m,(x,.023,z),(.18,.046,.12),c)
    m.poutre((x-.065,.043,z),(x-.065,.27,z),.020,c,BOIS)
    m.poutre((x-.065,.27,z),(x+.045,.27,z),.020,c,BOIS)
    m.poutre((x+.045,.27,z),(x+.045,.235,z),.009,t,LAITON)
    tour(m,(x+.045,.127,z),[(0,.052),(.037,.037),(.102,.019),(.108,.012)],t,LAITON,18,boucher=False)
def jarcrate(m,x,z,c,t):
    box(m,(x,.026,z),(.30,.052,.18),c)
    for sx in (-.067,.067):
        with m.repere(x+sx,.05,z):tour(m,(0,-.002,0),[(0,.052),(.018,.062),(.13,.065),(.14,.047)],t,ÉMAIL,16,boucher=True)
        m.fut((x+sx,.188,z),(x+sx,.218,z),.052,.052,c,BOIS,14)
def inkset(m,x,z,c,t):
    box(m,(x,.018,z),(.24,.036,.16),c)
    for sx in (-.063,.063):
        tour(m,(x+sx,.033,z),[(0,.035),(.024,.043),(.073,.029),(.08,.02)],t,ÉMAIL,14,boucher=True)
    m.poutre((x-.085,.043,z+.055),(x+.083,.063,z+.055),.007,'d2bca0',BOIS)
def swatchloom(m,x,z,c,t):
    pegframe(m,x,z,c,t)
    m.fut((x-.10,.083,z+.09),(x+.10,.083,z+.09),.016,.016,c,BOIS,14)
def welcomechest(m,x,z,c,t):
    box(m,(x,.058,z),(.26,.116,.17),c)
    box(m,(x,.122,z),(.27,.025,.17),t)
    for j in range(3):m.fut((x+(j-1)*.06,.132,z),(x+(j-1)*.06,.149,z),.023,.024,'bfa16a',LAITON,12)
def hero(m,kind,pal,seed,w=1.48,d=.84):
    c,t=pal.ossature,pal.tissu;S=pal.sombre;L=pal.contraste;a=min(.26,w*.19);z=min(.13,d*.17)
    if kind=='pinboard':pinboard(m,-a,0,c,t);writingkit(m,a,z,S,L)
    elif kind=='tilesouvenir':tilesouvenir(m,-a,0,c,t);book(m,a,-z,.13,S)
    elif kind=='needlecase':needlecase(m,-a,0,c,t);swatches(m,a,z,S,L)
    elif kind=='smallpail':smallpail(m,-a,0,c,t);garment(m,a,0,L)
    elif kind=='cakeboard':cakeboard(m,-a,0,c,'b98b51');bowl(m,a,z,L)
    elif kind=='trailmarkers':trailmarkers(m,-a,0,c,t);roll(m,a,z,L)
    elif kind=='bowribbons':bowribbons(m,-a,0,t,S);comb(m,a,z,c)
    elif kind=='pictureframe':pictureframe(m,-a,0,c,L);book(m,a,z,.14,t)
    elif kind=='basketcover':basketcover(m,-a,0,c,t);cup(m,a,z,S)
    elif kind=='plantertray':plantertray(m,-a,0,c,t);cup(m,a,-z,L)
    elif kind=='shoetray':shoetray(m,-a,0,c,t);bootbrush(m,a,z,S,L)
    elif kind=='bellstand':bellstand(m,-a,0,c,pal.metal);book(m,a,z,.17,t)
    elif kind=='jarcrate':jarcrate(m,-a,0,c,t);roll(m,a,-z,L)
    elif kind=='inkset':inkset(m,-a,0,c,t);book(m,a,z,.18,S)
    elif kind=='swatchloom':swatchloom(m,-a,0,c,t);roll(m,a,z,L)
    elif kind=='welcomechest':welcomechest(m,-a,0,c,t);badge(m,a,z,pal.metal,S)
    else:previous(m,kind,pal,seed,w,d)
def add_hero(d,r,seed,x,z,y,angle=0,kind=None,stem=""):
    kind=kind or r.hero;name="RecitV4"+stem+sha256(f"{seed}:{kind}".encode()).hexdigest()[:12]
    d.serie(name,(x,y-.001,z),angle,hero,kind,r.palette,seed,r.table_w,r.table_d);return name
def fingerprint(idx,seed):
    from mobilier_variantes import signature_structure
    q=role(idx)
    return dict(title=q.title,occupants=q.occupants,ritual=q.ritual,hero=q.hero,private=q.private,motif=q.motif,geometry={k:signature_structure(meubler(q,seed+i,k))for i,k in enumerate(('table','bed','stock','bench'))})
