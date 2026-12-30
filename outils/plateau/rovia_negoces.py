"""Habiter les quais de Rovia. Les galeries hautes et les négoces s'adaptent
aux maisons et au quai bas. Le canal central, le chemin de halage et les
tabliers en dos d'âne restent libres dans les deux sens.
"""
from fabrique_blender import *
from rovia_palais import *
from rovia_ponts import paves, duc, profil_pont, tablier, CENTRE, IVOIRE_PONT
from rovia_pavillon import colonne
from rovia_rues import beffroi, lampes, banc_fleuri
from rovia_ramees import poterie, arbre, ramee, couleur, HERBES

PIERRE="d1c9b5"
ROSE="efa67f"
PAILLE="f7d489"
CANNELLE="b96236"
TONNEAU="a7794a"
CUIVRE_BRUN="93674b"


def pignon(o,p,u,r,teinte,haut=4.62):
    """Deux consoles inversées raccordent l'attique à la corniche."""
    v=u.cross(Y)
    axes=(u,Y,v)
    for s in (-1.,1.):
        # Courbe de profil et gorge sous la tablette, du grand au petit arc.
        def q(i):
            t=i/24.
            e=t*t*(3.-2.*t)
            return p+u*s*(4.891-3.483*e)+Y*(haut*(.716*t+.041*sin(t*4.*pi)))
        points=[q(j) for j in range(25)]
        for a,b in zip(points,points[1:]):
            f=p+Y*(a.y-p.y)
            h=p+Y*(b.y-p.y)
            for k in (-.22,.19):
                o.face([a+v*k,b+v*k,h+v*k,f+v*k],teinte,CHAUX)
            o.face([a-v*.22,b-v*.22,b+v*.193,a+v*.193],PIERRE,GRÈS)
        for t,h in ((.198,.123),(.308,.055)):
            o.courbe([a+v*t+Y*(.069 if t<.24 else .006) for a in points],h,LIN,GRÈS,7,lisser=True)
        for i in [3.966,5.104]:
            a=p+u*s*i
            o.bloc(a+Y*.289,(.447,.787,.651),IVOIRE_PONT,GRÈS,axes)
            disque(o,a+Y*.784,Y,.392,.193,LIN,GRÈS,8)
            o.boule(a+Y*1.148,(.257,.371,.257),PIERRE,GRÈS,10,5)
    b=p+Y*haut*.716
    cintre(o,b,u,v,1.28,1.11,.243,.688,LIN,GRÈS,25,claveaux=True)
    o.face([b+v*.197+u*1.286*cos(j*pi/24)+Y*1.122*sin(j*pi/24) for j in range(25)],teinte,CHAUX)
    for t,ray,ep in ((0.,.26,.196),(.193,.63,.156),(.321,.127,.146)):
        o.bloc(p+Y*t,(11.624+ray,ep,.611+ray),LIN,GRÈS,axes)
    o.bloc(b-Y*.223,(3.518,.287,.816),LIN,GRÈS,axes)
    a=p+Y*(haut*.368)+v*.248
    disque(o,a,v,.856,.336,IVOIRE,GRÈS,21)
    disque(o,a+v*.183,v,.697,.103,"396d86",ÉMAIL,26)
    anneau(o,a+v*.254,u,Y,.71,.053,OR,LAITON,27)
    for j in range(12):
        b=a+v*.288
        o.fut(b,b+(u*cos(j*tau/12)+Y*sin(j*tau/12))*.681,.043,.031,LIN,GRÈS,5)
    rosace(o,b+v*.061,u,Y,.323,"fcd384",LAITON,7)
    a=p+Y*(haut*.716+1.236)
    disque(o,a+Y*.831,Y,.061,1.81,OR,LAITON,8)
    o.boule(a+Y*.787,(.197,.237,.197),OR,LAITON,9,5)


def attique(g,k):
    """Étage de galerie en retrait de la terrasse ou à l'aplomb des piliers."""
    r=Random(1276+k*433)
    o=g.lot("attiques","Comble%d"%k,"Maisons de marchands",True)
    p=X*0.
    # Les indices portent sur les galeries de la rive. L'attique remplace
    # la toile de l'ancienne terrasse. Les arcades continuent jusqu'à la maison.
    ton=[ROSE,"f7f1d8",PAILLE,"eed7d1","f8ecdf","e7e2cc"][k]
    t=VOLETS[(k+3)%9]
    n=[2,2,1,2,3,1][k]
    h=3.329*n
    prof=[6.425,6.11,4.963,6.311,6.693,4.836][k]
    p=-Z*(7.61-prof)
    m=p-Z*prof*.5
    o.bloc(m+Y*h*.5,(10.862,h,prof),ton,CHAUX)
    for s in (-1,1):
        for j in range(n):
            for a in (-1.719,-4.188):
                q=p+X*5.431*s+Z*a+Y*(.619+j*3.329)
                lucarne(o,q,-Z*s,1.114,2.1,t,r,1,o)
    for j in range(n):
        hauteur=j*3.329
        for i in range(-2,3):
            q=p+Y*(hauteur+.721)+X*i*2.035
            lucarne(o,q,X,1.353,2.096,t,r,[1,3,0,1,4,0][k],o)
            if (i+j+k)%4==0: caisse_fleurs(o,q+Y*.089+Z*.304,X,r.choice(FLEURS),r,7,1.47)
        if j==n-1 and k in [0,1,3,4]:
            balconnet(o,o,p+Y*(hauteur+.206)+Z*.13,X,4.858,r,1+k)
        for y,saillie,dim in [(3.159,.168,.123),(3.288,.362,.112)]:
            o.bloc(m+Y*(hauteur+y),(10.872+saillie,dim,prof+saillie),PIERRE,GRÈS)
    if k==1:
        pignon(o,p+Y*h+Z*.216,X,r,ton)
        toit(o,o,m+Y*h-Z*.427,X,10.744,prof-.888,2.286,r,COUVERTS[k])
    else:
        toit(o,o,m+Y*h,X,10.933,prof,[2.638,2.288,2.591,3.546,3.256,2.347][k],r,
             COUVERTS[k],k in [0,3],ton)
    if k in [0,1,4,5]:
        q=m+X*2.564+Y*(h+.911)-Z*.68
        o.bloc(q+Y*.933,(.787,2.611,.69),PIERRE,BLOC)
        for y in (1.907,2.283,2.532):
            o.bloc(q+Y*y,(1.061,.158,.921),COUVERTS[k],TUILE)
        for s in (-1.,1.): o.bloc(q+Y*2.29+X*s*.284,(.209,.567,.684),LIN,GRÈS)
    g.ajouter("attiques",o)


def tonne(o,p,r,ferme=True,e=1.):
    """Barrique cerclée. Les douves suivent le bouge du fût."""
    def cir(y):
        return (.347+.091*sin(y*pi))*e
    for i in range(7):
        a,b=i/7,(i+1)/7
        o.fut(p+Y*e*a,p+Y*e*b,cir(a),cir(b),TONNEAU,BOIS,14,False)
    for i in range(14):
        u=radial(tau*i/14.)
        pts=[p+Y*e*j/7+u*cir(j/7) for j in range(8)]
        o.courbe(pts,.008*e,"674d35",BOIS,4)
    for i in (.077,.252,.747,.921):
        disque(o,p+Y*i*e,Y,cir(i)+.016*e,.064*e,FER_NOIR,FER,15)
    disque(o,p+Y*.982*e,Y,.347*e,.029*e,TONNEAU if ferme else FONCE,BOIS,14)
    if ferme:
        for i in (-2,-1,0,1,2):
            a=p+Y*e+X*.099*e*i
            t=Z*sqrt(.114-.01*i*i)*e
            o.poutre(a-t,a+t,.012*e,NOIRCI,BOIS)
        disque(o,p+Y*1.014*e+X*.162*e,Y,.061*e,.036*e,FONCE,BOIS,8)


def cagette(o,p,r,k):
    o.bloc(p+Y*.054,(.894,.093,.611),FONCE,BOIS)
    for s in (-1.,1.):
        for j in range(3):
            q=p+Y*(.119+j*.104)
            o.bloc(q+X*s*.451,(.053,.091,.636),CHENE,BOIS)
            o.bloc(q+Z*s*.331,(.93,.094,.041),melange(CHENE,.832+j*.09),BOIS)
        for l in (-1.,1.):
            o.bloc(p+X*s*.39+Z*l*.273+Y*.217,(.069,.434,.062),CHENE,BOIS)
    if k>2: return
    ton=["f5bf38","be462c","8cb13d"][k]
    o.bloc(p+Y*.197,(.871,.268,.583),melange(ton,.41),TERRE)
    for j in range(2):
        for i in range(5-j):
            for s in range(3-j):
                q=point(.17*(i-2.+j*.5),.353+.151*j,.174*(s-1+j*.5))
                q+=Y*r.uniform(-.019,.043)
                o.boule(p+q,(.093,.096 if k else .084,.086),melange(ton,r.uniform(.81,1.196)),FRUIT,7,4)
                if (i+s+j)%3==0:
                    u=radial(r.uniform(0.,tau))
                    feuille(o,p+q+Y*.084,u*.134+Y*.051,u.cross(Y)*.061,r.choice(HERBES))


def reserve(g,k):
    o=g.lot("comptoirs","Cargaison%d"%k,"Commerces",True)
    r=Random(559171+k*17)
    if k<=1:
        tonne(o,X*.061,r,True,1.)
        tonne(o,-X*.926-Z*.123,r,k!=0,.863)
        if k==0: tonne(o,-X*.361+Z*.717,r,True,.793)
        else: cagette(o,X*.043+Y+Z*.17,r,0)
    elif k in (2,3,4):
        cagette(o,-X*.314,r,3)
        cagette(o,-X*.314+Y*.416,r,k-2)
        cagette(o,X*.605+Z*.096,r,(k-1)%3)
    else:
        cagette(o,X*.15,r,3)
        for i in range(6):
            anneau(o,X*.149+Y*(.462+.076*i),X,Z,.374-.017*i,.047,CORDAGE,BOIS,16)
        for i in range(6):
            o.poutre(-X*.356-Z*.248+X*i*.113,-X*.737-Z*.244+Y*2.282+X*i*.115,
                     .107,CHENE,BOIS,.083)
    g.ajouter("comptoirs",o)


def fardage(g,c,p,a,k,e=1.):
    g.pose("comptoirs","Cargaison%d"%k,p,a,e,153)
    c.bloc(p+Y*.455*e-radial(a)*(.416*e if k<2 else 0.),(1.663*e,.922*e,.762*e),PIERRE,PLEIN,rotation(a))


def comptoir(g,k):
    """Tables à la hauteur du quai, avec bouteilles, pain ou instruments."""
    r=Random(67183+k)
    o=g.lot("comptoirs","Store%d"%k,"Commerces",True)
    p=X*0.
    t=["9c3732","ca9443","39858a","c67345","505d99"][k]
    for s in (-1,1):
        q=p+X*s*1.522
        o.bloc(q+Y*1.123,(.146,2.422,.144),FONCE,BOIS)
        for y in (.478,2.118):
            o.bloc(q+Y*y,(.237,.093,.256),t,ÉMAIL)
        o.poutre(q+Y*1.916,q+Y*2.534-Z*.638,.087,CHENE,BOIS)
        o.poutre(q+Y*2.26,q+Y*2.921-Z*1.972,.126,FONCE,BOIS)
        o.bloc(q+Y*1.428-Z*1.97,(.144,2.973,.142),FONCE,BOIS)
        o.bloc(q+Y*.513+Z*.16,(.136,1.01,.636),FONCE,BOIS)
        disque(o,q+Z*.219+Y*.987,Y,.121,.121,OR,LAITON,8)
    o.bloc(p+Y*.489,(3.018,.946,.589),VOLETS[k],BOIS)
    o.bloc(p+Y*1.016,(3.44,.138,.903),CHENE,BOIS)
    o.bloc(p-Y*.003-Z*1.93+Y*.934,(3.13,1.866,.137),t,BOIS)
    for j in range(3):
        q=p-Z*1.749+Y*(.661+.612*j)
        o.bloc(q,(3.131,.083,.466),CHENE,BOIS)
        for m in range(9):
            b=q+X*.32*(m-4)+Y*.046
            haut=r.uniform(.164,.294)
            ton=r.choice(["565b48","377473","d49546","795546","39597e"])
            o.fut(b,b+Y*haut,.126,.118,ton,ÉMAIL,9)
            o.fut(b+Y*haut,b+Y*(haut+.057),.119,.043,ton,ÉMAIL,9)
            disque(o,b+Y*(haut+.127),Y,.047,.142,ton,ÉMAIL,9)
            disque(o,b+Y*(haut+.203),Y,.051,.035,OR,LAITON,7)
    stores(o,p+Y*2.963-Z*2.036,X,3.714,2.79,t,r,.686)
    for i in range(3):
        q=p+Y*1.087+X*1.02*(i-1)
        if k in (0,1): cagette(o,q,r,(i+k)%3)
        if k==2:
            disque(o,q+Y*.043,Y,.431,.071,TONNEAU,BOIS,17)
            for j in range(4):
                o.boule(q+Y*(.195+.07*(j==2))+Z*(j-2.)*.166,(.298,.122,.121),
                        r.choice(["be8037","b06428","efb667"]),FRUIT,9,5)
        if k==3:
            for j in range(6):
                anneau(o,q+Y*(.041+j*.067),X,Z,.321-.019*j,.041,CORDAGE,BOIS,15)
        if k==4:
            for j in (0,1):
                o.fut(q+X*.322*(j-.5),q+X*.322*(j-.5)+Y*.536,.186,.121,
                      CUIVRE_BRUN if j else JADE,ÉMAIL,11)
                anneau(o,q+X*.322*(j-.5)+Y*.481,X,Z,.129,.026,OR,LAITON,12)
    g.ajouter("comptoirs",o)


def etal(g,c,p,a,k):
    g.pose("comptoirs","Store%d"%k,p,a,1.,241)
    c.bloc(p+Y*.491-radial(a).cross(Y)*.688,(3.31,1.02,2.34),FONCE,PLEIN,rotation(a))

# L'index de la maison de l'atlas règle le type du couronnement. Deux ailes
# restent à ciel ouvert pour garder leur belvédère et le store de toile.
COMBLES={129:3,130:0,131:1,133:5,155:3,156:4,157:5,158:2,179:4,180:2,203:0,
         224:1,225:4,226:0,228:3,229:1,251:1,252:3,253:2,254:4,255:0,
         276:2,278:1,279:4,280:2,303:5,304:4}


def sellerie(g,o,c,p,u,s,k,r):
    a=atan2(u.z,u.x)
    v=u.cross(Y)
    # Panneau de bois chantourné, enseigne reconnaissable à hauteur d'œil.
    q=p+u*s*4.74+Y*3.456+v*.152
    o.poutre(q,q+v*1.508,.083,FONTE,FER)
    o.courbe([q+Y*.321,q+v*.438+Y*.341,q+v*1.01+Y*.041,q+v*1.513,q+v*1.595+Y*.148,
              q+v*1.416+Y*.155],.031,OR,LAITON,6)
    b=q+v*1.094-Y*.735
    for t in (1.,-1.):
        f=b+v*.219*t
        o.fut(f,f+Y*.749,.017,.021,FER_NOIR,FER,6)
    disque(o,b,u,.533,.153,VOLETS[k%9],BOIS,14)
    for t in (1.,-1.):
        z=b+u*t*.088
        anneau(o,z,v,Y,.491,.039,OR,LAITON,24)
        if k%3==0: rosace(o,z,v,Y,.369,"ffda83",LAITON,7)
        elif k%3==1:
            anneau(o,z,v,Y,.17,.029,OR,LAITON,16)
            for i in range(9):
                f=v*cos(i*tau/9)+Y*sin(i*tau/9)
                o.poutre(z+f*.23,z+f*.347,.043,OR,LAITON)
        else:
            for i in range(3):
                o.courbe([z+v*.063*(j-4)+Y*(.111*(i-1)+.444-.047*j+.04*sin(.844*j)) for j in range(9)],
                         .034,LIN,GRÈS,5)
    if k%3!=0:
        q=p-u*s*3.161-v*2.841
        etal(g,c,q,a,(k+3)%5)
    else:
        fardage(g,c,p-u*s*3.714-v*2.087,a,k%6)
    if k%2!=1:
        poterie(g,c,p+v*.468-u*1.762,a,r,r.uniform(1.161,1.466))
    if k%4==0:
        lampes(g,c,p+v*1.792+u*5.31,1.109)


def galeries(g,o,c,d):
    r=g.r
    for i,k in COMBLES.items():
        motif,x,z,w,prof,angle=d["batiments"][i]
        if motif!="toit" or abs(x-1040.)>29.: raise ValueError(f"Vérifier la galerie {i}")
        s=1 if x>1040 else -1
        u=Z*s
        v=-X*s
        angle=pi*.5*s
        p=point(1040.+s*11.286,3.,z)
        profondeur=abs(x-1040.)-11.286-prof*.5
        e=profondeur/7.666
        g.pose("attiques","Comble%d"%k,p+Y*5.267,angle,(1.,1.,e))
        # Pas de contact devant la porte de la loggia. Les étals
        # s'enfoncent sous les colonnes pour libérer la berge.
        sellerie(g,o,c,p,u,s,i,r)
        ton=r.choice([0,1,3,4,5,6])
        for j in range(5):
            q=p+v*.692+u*(j-2)*2.172+Y*5.326
            if (i+j)%6==0 and j!=0: continue
            ramee(g,q,angle,r,ton if j%2==0 else r.choice([0,2,3,7]),
                  r.uniform(.891,1.18),r.uniform(.57,1.027),235)
            if j in (0,4):
                g.pose("frondes","Canop%d"%r.randrange(5),q-v*.269+Y*.397,angle+j,
                       (1.347,.651,.823),421)
        if k in [1,3,4]:
            q=p+Y*(5.267+(.206+3.329*(2 if k==4 else 1))+1.01)-v*((1.5 if k==1 else 1.299 if k==3 else .917)-.964)*e
            for f in (-1,1):
                ramee(g,q+u*f*1.153,angle,r,r.choice([0,1,4,5]),.995,.712,194)
        if i in (251,252,156,157,129,224,276,280,303):
            for f in (1.,-1.):
                q=p+u*f*5.617+Y*5.292+v*.082
                ramee(g,q-v*1.41,angle-f*pi*.5,r,4 if i in (251,252,157) else ton,1.38,1.238)
                if f>0: continue
                couleur(g,q-v*.112,angle,r,1.485,ton)
        if i in (224,251,156,179,255):
            # Descente de glycines autour du retour, sans traverser l'arc.
            q=p+u*5.557+Y*5.249+v*.34
            for t in range(3):
                ramee(g,q-Y*.987*t+u*.181*t,angle,r,4,.37,1.221-t*.127)
    # Les volutes d'une maison de rive se lisent depuis le point à la proue.
    for i in [131,157,251,254,279,304]:
        _,x,z,_,prof,_=d["batiments"][i]
        s=1 if x>1040 else -1
        v=-X*s
        p=point(1040+s*9.711,3.,z-4.791)
        if i in (254,251): continue
        arbre(g,c,p,float(i)*.363,r.uniform(.894,1.363),i%4,.645)
        poterie(g,c,p+Z*1.43,s*pi*.5,r,1.17)


def fleurir_ponts(g,d):
    r=g.r
    for i,((x,z),(b,f)) in enumerate(d["passerelles"]):
        a=point(x,3.,z)
        b=point(b,3.,f)
        milieu=(a+b)*.5
        u=(b-a).normalized()
        v=u.cross(Y)
        angle=atan2(u.z,u.x)
        rayon,levee,largeur,ouverture=profil_pont((a-b).length)
        teinte=(i*17%6)
        for s in (-1,1):
            t=angle+(.0 if s==1 else pi)
            for j in range(-4,5):
                if i not in (4,5) and (abs(j)!=3 or i%3==1): continue
                if i==4 and j==0 or i==5 and abs(j)==2: continue
                h=rayon*.189*j
                q=milieu+u*h+Y*tablier(h,rayon,levee)+v*(largeur*.5+.11)*s
                ton=r.choice([0,1,6,7]) if i==4 else teinte
                e=.922 if abs(j)>2 else .741
                ramee(g,q+Y*.378,t,r,ton,r.uniform(.97,1.163),e,195)
                if i in (4,5) and abs(j)>1:
                    ramee(g,q+Y*1.06,t,r,r.choice([teinte,1,2]),.893,.543)
            if i==4:
                for m in (-1.,1.):
                    h=rayon*.879*m
                    q=milieu+u*h+Y*tablier(h,rayon,levee)+v*s*(largeur*.5+.216)
                    couleur(g,q,t,r,1.66,1)
                    ramee(g,q-Y*.048,t,r,7,.851,1.34)


def embarcadere(g,o,c):
    """Petit appontement en retour sous les glycines du pont central."""
    from rovia_quais import navire
    r=g.r
    # Une pente longitudinale aménagée dans une des bandes de madriers.
    p=point(1049.,3.,-3025.29)
    def cote(t):
        return 3.-1.714*max(.0,min(1.,t/6.81))
    n=48
    def q(t):
        return point(p.x-1.314,cote(t),p.z+t)
    for j in range(n):
        t=-1.24+j*.282
        a,b=q(t),q(t+.282)
        ruban(c,a,b,X,2.733,PIERRE,PLEIN)
        ruban(o,a-Y*.113,b-Y*.113,X,2.743,NOIRCI,BOIS)
        sens=(b-a).normalized()
        o.bloc((a+b)*.5-Y*.059,(2.772,.118,(b-a).length-.009),
               r.choice(["925839","ac754d","b58157","976446"]),BOIS,(X,sens.cross(X),sens))
        if j%2==0:
            for s in (-1.,1.):
                disque(o,(a+b)*.5+X*s*1.076,Y,.019,.018,FER_NOIR,FER,6)
    for s in (-1.,1.):
        for j in range(11):
            a=q(-1.09+j*1.31)
            b=q(-1.09+(j+1)*1.31)
            o.poutre(a+X*1.26*s-Y*.153,b+X*1.26*s-Y*.153,.193,FONCE,BOIS)
    for i,z in enumerate((-1.16,1.68,4.582,7.24,11.917)):
        q0=q(z)-X*1.422
        duc(o,q0,Z,.89)
        c.fut(q0-Y*1.334,q0+Y*.863,.128,.119,PIERRE,PLEIN,8)
        if 0<i<=3: cable(o,q0+Y*.733,ancien+Y*.733,.313,.033,CORDAGE,15)
        ancien=q0
    navire(g,o,c,point(1044.447,1.,-3016.423),X,"Ardoise",pi,r)
    navire(g,o,c,point(1044.867,1.,-3022.776),X,"Cinabre",.0,r)
    # Étagère de citrons sur la jetée, en dehors de la descente.
    fardage(g,c,point(1048.323,1.286,-3013.91),pi,2)
    poterie(g,c,point(1048.498,1.286,-3014.827),pi,r,1.146,1)
    g.eclairer(point(1048.437,4.531,-3013.64),"ffd091",5.714,.969)
    # Sur la rive opposée, un auvent et une triple banquette entre deux amarres.
    p=point(1031.,3.,-3019.633)
    for j in (-1.,0.,1.):
        b=p+X*.433+Z*3.351*j
        for t in (-1,1):
            a=b+Z*1.675*t
            o.bloc(a+Y*1.638,(.164,3.387,.164),FONCE,BOIS)
            disque(o,a+Y*2.828,Y,.146,.114,OR,LAITON,8)
            c.fut(a,a+Y*3.28,.116,.106,PIERRE,PLEIN,6)
        stores(o,b-X*2.467+Y*3.732,-Z,3.393,2.937,"e4b468",r,.61)
        o.bloc(b-Y*.141-X*.893,(2.142,.329,3.397),CHENE,BOIS)
        ramee(g,b-X*.067+Y*3.317,-pi*.5,r,1 if j==0 else 6,1.361,.496)
        o.bloc(b+Y*.417-X*.387,(.583,.842,2.563),CHENE,BOIS)
        c.bloc(b+Y*.417-X*.387,(.583,.842,2.563),PIERRE)
        for n in range(5):
            q=b+Y*.976-X*.359+Z*(n-2)*.476
            o.boule(q,(.222,.116,.211),r.choice(["dc9c53","c1773e","7e8943"]),FRUIT,9,5)


def gare(g,o,c):
    """Le débarcadère, ses cordages et ses voiles roulées."""
    r=g.r
    for s in (-1.,1.):
        angle=-s*pi*.5
        u=Z*s
        v=-X*s
        for j,t in enumerate((-3224.62,-3215.4,-3209.76,-3204.13)):
            p=point(1040.+s*14.19,3.,t)
            if j in (0,3):
                q=p+v*3.736
                lampes(g,c,q,1.178)
                poterie(g,c,q+Z*.839,angle,r,1.26,1)
                poterie(g,c,q-Z*.767,angle,r,.941,4)
            if j==0:
                arbre(g,c,p-v*1.643,s*.341,1.878,3,.941)
                fardage(g,c,p+Z*.49,angle,0)
                continue
            if j!=2:
                q=p-v*2.914
                etal(g,c,q,angle+pi,(j+int(s))%5)
                for k in (-1.,1.): poterie(g,c,q+u*k*2.076,angle,r,1.161)
            else: arbre(g,c,p-v*3.213,angle,1.419,0)
        # Bord du canal et pavage d'une frise continue du débarcadère à la rue.
        for h,largeur,ton in [(.008,.483,PIERRE),(.011,.231,"6d7773"),(.014,.081,LIN)]:
            p=point(1040.+s*10.428,3.+h,-3213.45)
            paves(o,p,Z,28.499,largeur,ton,1.462)
        for j in range(7):
            p=point(1040.+s*10.441,3.017,-3225.6+3.871*j)
            disque(o,p,Y,.313,.041,IVOIRE,GRÈS,16)
            rosace(o,p+Y*.024,X,-Z,.296,JADE,ÉMAIL,8)
        for j in range(4):
            q=point(1040.+s*9.87,3.,-3218.84+3.22*j)
            if j%2==0: fardage(g,c,q,angle,3 if j==0 else 1)
            else:
                poterie(g,c,q,angle,r,1.34)
                couleur(g,q+Z*.848,angle,r,1.23)
            ramee(g,q+v*.397-Y*.183,angle,r,7,.866,.438)
        q=point(1040.+s*11.63,3.,-3207.749)
        arbre(g,c,q,s*.641,1.518,2,.831)
        # Cinquante centimètres de jeu entre l'allège et les bacs.
        for i in range(5):
            q=point(1040+s*10.372,3.,-3196.61+i*4.114)
            if abs(q.z+3180.)<5. and s<0.: continue
            if i%2==0: poterie(g,c,q,angle,r,1.441,2)
            else: g.pose("etalages","Banc004",q,angle,1.,113)
    # Coulisses du panorama entre le nord et le portail.
    for x,z,k,taille in [(1006.,-3203.,1,.966),(1078.,-3193.,1,1.161),
                          (1095.41,-2960.37,1,1.448),(970.,-3034.,1,.978)]:
        beffroi(g,c,point(x,3.,z),k,taille)


def negoces(sortie):
    g=Fabrique("Negoces004","rovia",sortie)
    d=json.loads((sortie/"jeu/monde/rovia.json").read_text(encoding="utf-8"))
    for i in range(6):
        attique(g,i)
        reserve(g,i)
        if i<5: comptoir(g,i)
    o=g.lot("escale","CommercesDuCanal")
    c=g.contact("escale","CommercesDuCanal")
    galeries(g,o,c,d)
    fleurir_ponts(g,d)
    embarcadere(g,o,c)
    gare(g,o,c)
    g.ajouter("escale",o,c)
    g.finir(point(1040.,3.,-3074.),176.)
